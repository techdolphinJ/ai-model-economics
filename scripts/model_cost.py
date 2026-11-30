#!/usr/bin/env python3
"""按公开 API 快照核算文本模型 token 成本。

不做汇率转换；币种、接入路由和吞吐档必须由调用者明确选择。
数据源：references/model_prices.json（快照超过 90 天自动告警）。
"""

import argparse
import datetime as dt
import json
import sys
from pathlib import Path
from zoneinfo import ZoneInfo


ROOT = Path(__file__).resolve().parent
CATALOG = ROOT.parent / "references" / "model_prices.json"
MODES = ("standard", "batch", "flex", "priority", "fast", "ultrafast", "peak", "off-peak")
SNAPSHOT_ZONE = "Asia/Taipei"


def load_catalog():
    with CATALOG.open(encoding="utf-8") as f:
        return json.load(f)


def model_key(row, model=None):
    return f"{row['vendor']}/{row['route']}/{model or row['model']}"


def find_model(catalog, requested):
    needle = requested.casefold()
    candidates = [
        row for row in catalog["models"]
        if needle in model_key(row).casefold() or any(
            needle in model_key(row, alias).casefold() for alias in row.get("aliases", [])
        )
    ]
    exact = [row for row in candidates if needle == model_key(row).casefold()]
    if len(exact) == 1:
        return exact[0]
    exact = [
        row for row in candidates
        if needle == row["model"].casefold() or any(
            needle in (alias.casefold(), model_key(row, alias).casefold())
            for alias in row.get("aliases", [])
        )
    ]
    if len(exact) == 1:
        return exact[0]
    if exact:
        candidates = exact
    if len(candidates) == 1:
        return candidates[0]
    if not candidates:
        raise ValueError(f"Model not found: {requested}. Use --list for full keys.")
    raise ValueError("Ambiguous model name. Provide the full vendor/route/model:\n  " + "\n  ".join(model_key(r) for r in candidates))


def price_table(row, as_of, now):
    def has_started(change):
        zone = change.get("timezone", SNAPSHOT_ZONE)
        pricing_date = as_of or now.astimezone(ZoneInfo(zone)).date()
        return change["effective_date"] <= pricing_date.isoformat()

    change = max(
        (change for change in row.get("scheduled_prices", []) if has_started(change)),
        key=lambda change: change["effective_date"],
        default=None,
    )
    if change is None:
        return row, None
    changes = {key: change[key] for key in ("prices", "source", "lifecycle", "pricing_note", "price_status") if key in change}
    return {**row, **changes}, change


def price(row, mode, input_tokens, cached_input_tokens, output_tokens, requests=0):
    if cached_input_tokens > input_tokens:
        raise ValueError("Cached input tokens cannot exceed input tokens.")
    rates = row["prices"].get(mode)
    if not rates:
        available = ", ".join(row["prices"])
        raise ValueError(f"No public price — returned as null, not estimated. Available modes: {available}")
    if rates.get("input") is None or rates.get("output") is None:
        raise ValueError("No public price — returned as null, not estimated.")

    cached_rate = rates.get("cached_input")
    if cached_input_tokens and cached_rate is None:
        raise ValueError("No public price — returned as null, not estimated.")

    uncached = input_tokens - cached_input_tokens
    per_million = 1_000_000
    items = [
        ("Uncached input", uncached, rates["input"]),
        ("Cached input", cached_input_tokens, cached_rate or 0),
        ("Output", output_tokens, rates["output"]),
    ]
    total = sum(tokens / per_million * unit for _, tokens, unit in items)
    request_fee = row.get("request_fee_per_1k")
    if requests and request_fee is not None:
        items.append(("Request surcharge", requests, request_fee, "per 1K requests"))
        total += requests / 1_000 * request_fee
    return items, total


def main():
    ap = argparse.ArgumentParser(description="Public API text-token cost calculator")
    ap.add_argument("--model", help="Full or unique vendor/route/model key")
    ap.add_argument("--input-tokens", type=int, default=0)
    ap.add_argument("--cached-input-tokens", type=int, default=0)
    ap.add_argument("--output-tokens", type=int, default=0)
    ap.add_argument("--requests", type=int, default=0, help="Request count; included only when the SKU publishes a per-request surcharge")
    ap.add_argument("--mode", default="standard", choices=MODES)
    ap.add_argument("--as-of", type=dt.date.fromisoformat, help="Billing date override (YYYY-MM-DD). Defaults to today in the published billing zone or Asia/Taipei.")
    ap.add_argument("--list", action="store_true", help="List catalog SKUs and billing modes")
    args = ap.parse_args()
    catalog = load_catalog()
    now = dt.datetime.now(ZoneInfo(SNAPSHOT_ZONE))
    today = now.date()

    if args.list:
        for row in catalog["models"]:
            dated_row, _ = price_table(row, args.as_of, now)
            modes = ",".join(dated_row["prices"])
            state = dated_row["lifecycle"]
            if dated_row.get("price_status"):
                state += f"; {dated_row['price_status']}"
            print(f"{model_key(row)}  [{row['currency']}; {modes}; {state}]")
        return
    if not args.model:
        ap.error("--model is required (or use --list)")

    try:
        row = find_model(catalog, args.model)
        snapshot = dt.date.fromisoformat(row["snapshot_date"])
        if args.as_of and args.as_of < snapshot:
            raise ValueError(f"No runtime price before snapshot {snapshot}. See pricing_history.py for sourced annotations.")
        row, change = price_table(row, args.as_of, now)
        items, total = price(row, args.mode, args.input_tokens, args.cached_input_tokens, args.output_tokens, args.requests)
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        sys.exit(2)

    age = (today - snapshot).days
    if age > catalog["stale_after_days"]:
        print(f"⚠️ Snapshot {snapshot} is {age} days old. Verify the official page before formal pricing.\n")

    print(f"Cost: {total:.6f} {row['currency']}")
    print(f"Pricing basis: {model_key(row)} | {args.mode} | snapshot {snapshot} ({age} days old)")
    if change:
        print(f"Rates effective {change['effective_date']}.")
    print("| Item | Usage | Unit price | Subtotal |")
    print("|---|---:|---:|---:|")
    for item in items:
        if len(item) == 4:
            label, units, unit, basis = item
            cost = units / 1_000 * unit
            print(f"| {label} | {units:,} requests | {unit:g} {row['currency']}/{basis} | {cost:.6f} {row['currency']} |")
        else:
            label, tokens, unit = item
            print(f"| {label} | {tokens:,} tokens | {unit:g} {row['currency']}/1M tokens | {tokens / 1_000_000 * unit:.6f} {row['currency']} |")
    print(f"\nSource: {row['source']}")
    print("Rate limit: See the provider's account-specific limits and the catalog record.")
    print(f"Lifecycle: {row['lifecycle']}")
    if row.get("pricing_note"):
        print(f"Pricing conditions: {row['pricing_note']}")
    if row.get("request_fee_per_1k") is not None and not args.requests:
        print("⚠️ This SKU has a per-request surcharge; --requests was not supplied, so it is excluded from the total.")
    if row.get("notes"):
        print("Note: See the catalog record and official source for SKU-specific constraints.")


if __name__ == "__main__":
    main()
