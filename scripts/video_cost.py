#!/usr/bin/env python3
"""火山方舟视频生成成本计算器

按官方公式核算：
    token 用量 = (输入视频时长 + 输出视频时长) x 宽 x 高 x 帧率 / 1024
    价格 = token 单价 x token 用量

同时输出限流校验与 SKU 生命周期状态。

价格快照：2026-11-30（来源 references/volcengine.md）
超过 90 天后结果仅供量级参考，需重新抓取官方价目。
"""

import argparse
import datetime
import sys
from zoneinfo import ZoneInfo

SNAPSHOT = datetime.date(2026, 11, 30)
STALE_DAYS = 90

# 分辨率 -> (宽, 高)。Seedance 2.0 系列的 480p 官方示例使用不同的像素口径。
RES = {
    "480p": (854, 480),
    "720p": (1280, 720),
    "1080p": (1920, 1080),
    "4k": (3840, 2160),
}

FPS = 24  # 火山视频模型全线锁定 24 fps

# model -> 规格
#   prices: {分辨率组: (不含输入视频单价, 含输入视频单价)}  元/百万token
#   res: 支持的分辨率
#   rpm/concurrency: (企业, 个人)
MODELS = {
    "seedance-2.5": {
        "prices": {"480p": (70.0, 42.0), "720p": (70.0, 42.0),
                   "1080p": (77.0, 46.0), "4k": (31.0, 19.0)},
        "res": ["480p", "720p", "1080p", "4k"],
        "duration": (4, 30),
        "rpm": {"default": (600, 180), "4k": (15, 15)},
        "concurrency": {"default": (10, 3), "4k": (1, 1)},
    },
    "seedance-2.5-flash": {
        "prices": {"480p": (46.0, 28.0), "720p": (46.0, 28.0)},
        "res": ["480p", "720p"],
        "duration": (4, 30),
        "rpm": {"default": (600, 180)},
        "concurrency": {"default": (10, 3)},
    },
    "seedance-2.0": {
        "prices": {"480p": (46.0, 28.0), "720p": (46.0, 28.0),
                   "1080p": (51.0, 31.0), "4k": (26.0, 16.0)},
        "res": ["480p", "720p", "1080p", "4k"],
        "duration": (4, 15),
        "rpm": {"default": (600, 180), "4k": (15, 15)},
        "concurrency": {"default": (10, 3), "4k": (1, 1)},
    },
    "seedance-2.0-fast": {
        "prices": {"480p": (37.0, 22.0), "720p": (37.0, 22.0)},
        "res": ["480p", "720p"],
        "duration": (4, 15),
        "rpm": {"default": (600, 180)},
        "concurrency": {"default": (10, 3)},
    },
    "seedance-2.0-mini": {
        "prices": {"480p": (23.0, 14.0), "720p": (23.0, 14.0)},
        "res": ["480p", "720p"],
        "duration": (4, 15),
        "rpm": {"default": (600, 180)},
        "concurrency": {"default": (10, 3)},
    },
    "seedance-1.5-pro": {"prices": None, "lifecycle": "retired", "coverage_status": "pending_official_source"},
    "seedance-1.0-pro-fast": {"prices": None, "lifecycle": "retired", "coverage_status": "pending_official_source"},
    "seedance-1.0-pro": {"prices": None, "lifecycle": "retired", "coverage_status": "pending_official_source"},
}


def staleness():
    days = (datetime.datetime.now(ZoneInfo("Asia/Taipei")).date() - SNAPSHOT).days
    return days, days > STALE_DAYS


def compute(model, res, out_dur, in_dur=0.0, audio=False, count=1, account="个人"):
    spec = MODELS[model]
    if spec["prices"] is None:
        return None, f"{model} is {spec['lifecycle']}. No public price — returned as null ({spec['coverage_status']})."
    if res not in spec["res"]:
        return None, f"{model} does not support {res} (supported: {'/'.join(spec['res'])})"

    lo, hi = spec["duration"]
    warn = []
    if not (lo <= out_dur <= hi):
        warn.append(f"Duration {out_dur}s is outside {model}'s supported range of {lo}–{hi}s")

    w, h = RES[res]
    tokens = (in_dur + out_dur) * w * h * FPS / 1024

    unit = spec["prices"][res][1 if in_dur > 0 else 0]
    basis = "with input video" if in_dur > 0 else "without input video"

    price = tokens / 1_000_000 * unit
    if res == "480p" and model.startswith("seedance-2.0"):
        warn.append("480p is an estimate; official text-to-video examples are approximately 4–5% higher")
    if in_dur > 0:
        warn.append("The official minimum billable tokens for input video may raise the actual cost")

    key = "4k" if res == "4k" and "4k" in spec["rpm"] else "default"
    idx = 1 if account == "个人" else 0
    rpm = spec["rpm"][key][idx]
    conc = spec["concurrency"][key][idx]

    return {
        "tokens": tokens, "unit": unit, "basis": basis,
        "unit_price": price, "total": price * count, "count": count,
        "rpm": rpm, "concurrency": conc, "dims": f"{w}x{h}",
        "retiring": False, "replacement": None,
        "warn": warn,
    }, None


def main():
    p = argparse.ArgumentParser(description="Volcengine Ark video-generation cost calculator")
    p.add_argument("--model", default="seedance-2.0")
    p.add_argument("--res", default="720p", choices=list(RES))
    p.add_argument("--duration", type=float, default=5, help="Output-video duration in seconds")
    p.add_argument("--input-duration", type=float, default=0, help="Input-video duration in seconds; use 0 for text-to-video")
    p.add_argument("--audio", action="store_true", help="Legacy option for seedance-1.5-pro")
    p.add_argument("--count", type=int, default=1, help="Clip count")
    p.add_argument("--account", default="个人", choices=["个人", "企业"])
    p.add_argument("--list", action="store_true", help="List all models")
    a = p.parse_args()

    if a.list:
        print(f"Volcengine video models (snapshot {SNAPSHOT})\n")
        for m, s in MODELS.items():
            if s["prices"] is None:
                print(f"  {m:<20} {s['lifecycle']} | {s['coverage_status']} (no current public price)")
                continue
            print(f"  {m:<20} {'/'.join(s['res']):<28} {s['duration'][0]}~{s['duration'][1]}s")
        return

    if a.model not in MODELS:
        print(f"Unknown model {a.model}. Available: {', '.join(MODELS)}", file=sys.stderr)
        sys.exit(1)

    r, err = compute(a.model, a.res, a.duration, a.input_duration,
                     a.audio, a.count, a.account)
    if err:
        print(err, file=sys.stderr)
        sys.exit(1)

    days, stale = staleness()
    if stale:
        print(f"⚠️ Snapshot {SNAPSHOT} is {days} days old. This is directional only; refresh official pricing before formal quoting.\n")

    print(f"Cost: {a.count} clips × {a.res} / {a.duration}s → **{r['total']:.2f} CNY**")
    print(f"\nPricing basis: compute cost | snapshot {SNAPSHOT} ({days} days old)\n")
    print("Unit price breakdown")
    print("| Item | Value |")
    print("|---|---|")
    print(f"| Model | {a.model} |")
    print(f"| Spec | {a.res} ({r['dims']}) / {FPS}fps / {a.duration}s |")
    print(f"| Pricing basis | {r['basis']} |")
    print(f"| Usage | {r['tokens']:,.0f} tokens |")
    print(f"| Unit price | {r['unit']:.2f} CNY/1M tokens |")
    print(f"| Per clip | {r['unit_price']:.2f} CNY |")
    print(f"| × {a.count} clips | **{r['total']:.2f} CNY** |")

    print(f"\nRate limit ({'personal' if a.account == '个人' else 'enterprise'} account)")
    print(f"Max RPM {r['rpm']} | concurrency {r['concurrency']}")
    if r["concurrency"] <= 1:
        print("⚠️ concurrency is 1: serial generation only; unsuitable for batch production")
    else:
        print(f"Estimated at 1 minute per clip: theoretical ceiling ≈ {r['concurrency'] * 60} clips/hour")

    print("\nSKU status")
    print(f"{a.model} active")

    for w in r["warn"]:
        print(f"\nNote: {w}")

    print("\nNOT included")
    print("- Creative and scripting, review and reshoots, compliance, subtitles, and localization")
    print("- Failed generations are not billed; successful retry attempts are billed per clip")


if __name__ == "__main__":
    main()
