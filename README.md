# ai-model-economics

> **Related work — the AI go-global toolkit:** [AI Model Economics](https://github.com/techdolphinJ/ai-model-economics) (cost) → [AI Vendor Commercialization Matrix](https://github.com/techdolphinJ/ai-vendor-commercialization-matrix) (vendor selection) → [AI Go Global Compliance Map](https://github.com/techdolphinJ/ai-go-global-compliance-map) (compliance & landing).

> **cost-model** — a cross-vendor reference for AI model economics

## Install as a skill

```bash
npx skills add https://github.com/techdolphinJ/ai-model-economics --skill cost-model
```

Works with Codex, Kimi Code, Gemini CLI, and other local coding agents. Send this repository's HTTPS URL to an agent and ask it to use the `cost-model` skill.

> **Use the full HTTPS URL.** Do not use `techdolphinJ/ai-model-economics` shorthand; shorthand can trigger an SSH clone failure.

## Quick start

```bash
python3 scripts/model_cost.py --list
python3 scripts/model_cost.py --model 'OpenAI/Direct API/gpt-5.6-terra' --input-tokens 1000000 --output-tokens 100000
```

The short-context example totals 1 million input tokens across requests of up to 272K input tokens each. The calculator returns `Cost: 3.200000 USD`.

Choose the SKU for each request's context tier, then sum usage for requests in that tier. Select `--mode peak` or `--mode off-peak` for time-based pricing. OpenAI accepts both `--mode fast` and the legacy `--mode priority` for the same rates. `--as-of YYYY-MM-DD` selects published dated rates, including the December 1 Gemini change.

A cross-vendor reference for AI model economics — pricing, regional availability, and price history, with every number bound to an official source. Built for Claude Code, Codex, and any agent that reads `SKILL.md`.

## What this does

You're about to build something on an LLM, and someone asks: *how much will this actually cost to run?* You open a pricing page. It looks like a table. It isn't.

**cost-model** uses **2026-11-30 (Asia/Taipei)** snapshots for text pricing, regional availability, infrastructure, and Volcengine video and multimodal pricing. The text catalog covers **22 vendors and 133 SKUs**. The calculators account for rate limits and retirement status and distinguish token spend from full delivery cost.

**Added 2026-12-09:** GLM-5.4, MiniMax-M4, qwen4-35b-a3b and step-5 in their existing CNY routes. The 2026-11-30 baseline is retained for unchanged rates and auxiliary catalogs; the supplement uses official-source evidence supplied by J, not a fresh check of every source.

It doesn't just look up prices. It knows which prices you're not allowed to compare.

It also records officially documented regional availability without conflating two different facts: where an account may access an API, and where a cloud route can process inference.

For current-price SKUs with qualifying official evidence, it also keeps a separate historical price note: effective date, exact before/after rate, and official provenance. A SKU without that note still has a complete current-price snapshot; historical evidence is supplementary, not a coverage requirement.

## Demo 1 — annual text workload

A support workflow makes one Claude Sonnet 5.5 call per ticket. For 12 million tickets a year at 2,000 input and 500 output tokens per call, use the annual token totals.

```bash
python3 scripts/model_cost.py --model 'Anthropic/Direct API/claude-sonnet-5-5' \
  --input-tokens 24000000000 --output-tokens 6000000000
```

```
Cost: 108000.000000 USD
Pricing basis: Anthropic/Direct API/claude-sonnet-5-5 | standard | snapshot 2026-11-30
| Item | Usage | Unit price | Subtotal |
|---|---:|---:|---:|
| Uncached input | 24,000,000,000 tokens | 2 USD/1M tokens | 48000.000000 USD |
| Cached input | 0 tokens | 0.1 USD/1M tokens | 0.000000 USD |
| Output | 6,000,000,000 tokens | 10 USD/1M tokens | 60000.000000 USD |
```

At eight hours a day across 250 business days, the average workload requires 100 RPM, 200K input TPM and 50K output TPM. Check peak demand against the organization's model limits. The estimate covers input and output tokens. Cache writes, tool use, and support operations have separate costs. [Claude pricing](https://platform.claude.com/docs/en/about-claude/pricing) · [Rate limits](https://platform.claude.com/docs/en/api/rate-limits)

## Demo 2 — video pricing

This example estimates a batch of 200 clips with Seedance 2.0 mini, at 720p, five seconds each, without input video. It uses the official unit price from the 2026-11-30 snapshot. [Ark video pricing](https://ark.volcengine.com/region:cn-beijing/docs/model-pricing)

```
Cost: 200 clips × 720p / 5.0s → **496.80 CNY**

Pricing basis: compute cost | snapshot 2026-11-30 (0 days old)

Unit price breakdown
| Item | Value |
|---|---|
| Model | seedance-2.0-mini |
| Spec | 720p (1280x720) / 24fps / 5.0s |
| Pricing basis | without input video |
| Usage | 108,000 tokens |
| Unit price | 23.00 CNY/1M tokens |
| Per clip | 2.48 CNY |
| × 200 clips | **496.80 CNY** |

```

Check the account's current quota before committing to a delivery schedule. [Ark model list](https://docs.volcengine.com/docs/ark/model-list?lang=zh)

## Key features

- **Refuses to guess** — no public price for a SKU? It returns `null`, not a made-up number. In cost work, *"I don't know"* beats a confident wrong answer.
- **Won't compare the incomparable** — never adds USD to RMB, never mixes direct-API prices with cloud-routed ones, never lets a preview SKU anchor a long-term plan.
- **Rate limit as a first-class axis** — flagship RPM can be 1/60th of the older tier. The cheaper tier is often the only one that can actually handle volume.
- **Compute ≠ delivery** — forces an explicit "not included" line, so token cost never gets quoted as project cost.
- **Prices are dated and expire** — snapshots carry a date; anything past 90 days warns before it answers.
- **Regional availability stays source-bound** — account-country allowlists and service-deployment regions are stored as different claim types. Missing official evidence remains `pending_official_source`, never a guessed restriction.
- **Official price-change notes where evidence exists** — historical events never overwrite current prices. They are a supplementary annotation for matching SKUs, recorded only when an official source supplies an effective date and exact before/after values; no history does not make a current price incomplete.

## Clone manually

```bash
git clone https://github.com/techdolphinJ/ai-model-economics.git ~/.codex/skills/cost-model
chmod +x ~/.codex/skills/cost-model/scripts/*.py
```

Then just talk to your agent — say "cost", "how much", "which is cheaper", "can it handle the load" — and it loads automatically.

## Usage

Run the calculators directly:

```bash
# List every priceable SKU across all vendors
python3 scripts/model_cost.py --list

# One text call, with cache hits and batch pricing
python3 scripts/model_cost.py --model 'OpenAI/Direct API/gpt-5.6-terra' \
  --input-tokens 1000000 --cached-input-tokens 400000 --output-tokens 200000 --mode batch

# A GPU instance
python3 scripts/infrastructure_cost.py --sku 'p5.4xlarge' --units 24

# Volcengine video generation, with rate-limit and retirement checks
python3 scripts/video_cost.py --model seedance-2.0-mini --res 720p --duration 5 --count 200

# Regional availability: official records only
python3 scripts/regional_availability.py --list
python3 scripts/regional_availability.py --vendor OpenAI
python3 scripts/regional_availability.py --country CN

# Optional official price-change note for a current-price SKU
# Check this separately by SKU; it is not used in cost calculations.
python3 scripts/pricing_history.py --list
python3 scripts/pricing_history.py --vendor 'Moonshot AI'
python3 scripts/pricing_history.py --sku gemini-4-carbon
```

Or in conversation:

```
> "We're moving our summarization pipeline off GPT-5.6 onto something cheaper.
   Same quality tier. What are the options and what do they cost per million tokens?"
```

The agent reads the references, runs the numbers, and — this is the point — tells you what it *couldn't* price rather than inventing a figure.

## What's covered

| | |
|---|---|
| **Direct API** | OpenAI · Anthropic · Google Gemini · xAI · Mistral · Cohere |
| **China models** | Alibaba · Baidu · Tencent · Zhipu · MiniMax · Moonshot Kimi · DeepSeek · StepFun · SenseTime · Volcengine Ark |
| **Cloud-routed** | AWS Bedrock · Azure AI Foundry · Vertex AI *(kept separate — never interchangeable with direct)* |
| **Open-source gateways** | Groq · Together *(priced by route, never backfilled to origin vendor)* |
| **Infrastructure** | AWS Capacity Blocks · Azure VM · GCP GPU · Alibaba PTU · Baidu compute units · Huawei pending price |
| **Multimodal** | Volcengine full stack — text / video / image / 3D / agent / KB / rate limits |
| **Regional availability** | 22 vendors, with separate records for account access and service deployment |
| **Current-price annotations** | Official before-and-after rates and effective dates for 33 events across 10 reviewed vendors |

## Under the hood

Progressive disclosure — `SKILL.md` is a concise method (~180 lines); prices load on demand.

| File | What it holds |
|---|---|
| `SKILL.md` | The method: costing framework, three axes, staleness checks, output format |
| `references/multivendor-text-api.md` | 22-vendor official source index |
| `references/model_prices.json` | 133 text SKU records, machine-readable |
| `references/infrastructure_prices.json` | GPU / instance / reserved throughput |
| `references/regional_availability.json` | Official regional-availability records, claim type, route scope, and source metadata |
| `references/pricing_history.json` | Optional official price-change annotations for a current-price snapshot: SKU events, effective dates, before/after prices, and provenance |
| `references/volcengine.md` | Volcengine multimodal + rate limits + retirement list |
| `references/coverage-audit.md` | What's covered, what's deliberately `null`, and the no-mixing rules |
| `scripts/*.py` | Three calculators, a regional-availability inspector, and an optional price-history-note inspector |

Every price links to an official source. Snapshots are dated. Vendors change prices — the official page always wins.

> Not a formal quote or procurement/financial advice. Prices are snapshots and expire — verify current vendor pricing before any commercial decision.

## Why these rules

These aren't features. They're constraints — things the tool refuses to do.

A cost tool that will guess a missing price, or add USD to RMB to look complete, is worse than useless: it's *confidently wrong*, and a wrong quote does more damage than no quote. This one would rather return less and be right.

## Credits

The method — the costing framework, the discipline about what must never be compared — comes from years of work in cross-border commercialization. The data collection and code were done with a coding agent. What matters isn't who typed it; it's whether every number holds up when you click the source.

## License

MITNC-1.0 (MIT + NO CLAUDE) — see [LICENSE](LICENSE).
