# Doral-ai-daily-gzh

English | [中文](./README.md)

[![Version](https://img.shields.io/badge/version-v19.8-blue)](#-quick-start)
[![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20WorkBuddy-lightgrey)](#-quick-start)
[![Python](https://img.shields.io/badge/python-3.10%2B-green)](#-quick-start)
[![License](https://img.shields.io/badge/license-MIT%20%2B%20CC--BY--NC-orange)](#-license--acknowledgments)

> AI news → reader-perspective WeChat Official Account articles, a fully automated pipeline: **auto topic selection → drafting → AI-tone removal → fact-check → typesetting → machine quality gates → copy-and-publish final package**.

An automated WeChat article-writing skill built for the [WorkBuddy](https://www.workbuddy.cn) / Agent Skill ecosystem. Each run pulls data from the AI hot lists in two time windows (24h + 7d), scores topics through a "general-reader gate", and produces a high-quality article that fits WeChat's typesetting constraints — Morandi low-saturation palette, component-based layout, dual delivery (preview version + paste version), all gated by script-based machine checks.

> **🧩 Compatible clients**: This skill follows the universal Agent Skills spec and works in **Trae CN, Qoder, WorkBuddy, Claude Code, Codex, Cursor** — any agent client that supports Skills. Load the `skills/<dir>/` folder (or `SKILL.md` + `references/` + `scripts/`) into your client's skills directory. (Deep automation relies on WorkBuddy scheduled tasks; in other clients, run `scripts/run_gates.py` and other scripts manually to reuse the pipeline.)

## 🖼 Preview

![Cover preview](examples/2026-12-17-astra-遮图换法/封面图-235.png)

**Actual rendering of the preview HTML** (screenshot of the finished file opened in a browser):

![Typesetting screenshot](docs/screenshot/preview-top.png)

> 📄 Full-length image: [`docs/screenshot/preview-full.png`](docs/screenshot/preview-full.png) (the entire article from top to bottom) · paste-version first screen: [`docs/screenshot/paste-top.png`](docs/screenshot/paste-top.png)

Real finished case (with all intermediate artifacts): [`examples/2026-12-17-astra-遮图换法/`](examples/2026-12-17-astra-遮图换法/) — open `2026-12-17-astra-遮图换法.html` inside it to view the final typesetting in a browser.

| Artifact | File |
|---|---|
| Final article draft | [`稿子.md`](examples/2026-12-17-astra-遮图换法/稿子.md) |
| Topic decision record | [`选题.md`](examples/2026-12-17-astra-遮图换法/选题.md) |
| Execution log | [`运行日志.md`](examples/2026-12-17-astra-遮图换法/运行日志.md) |
| WeChat paste version | [`2026-12-17-astra-遮图换法-公众号粘贴版.html`](examples/2026-12-17-astra-遮图换法/2026-12-17-astra-遮图换法-公众号粘贴版.html) |

## ✨ Core Features

| Feature | Description |
|---|---|
| Dual-window topic selection | AI HOT 24h list (chasing trends) + 7d list (digging for depth), plus ≥3 lifestyle-oriented keyword groups via WebSearch; all candidates merged into one scoring pool |
| General-reader gate | Candidates are forcibly classified as "lifestyle / industry"; lifestyle topics actionable the same evening earn bonus points; at least 2 issues per week must be topics ordinary readers can act on |
| Six-source fact-check | The main topic is cross-verified by at least 4–6 independent sources; exaggerated claims are rejected; opposing material is mandatory in the article |
| AI-tone removal | Integrated [lieflat-less-ai-tone](https://github.com/larashero3-dotcom/lieflat-less-ai-tone) (5.2M-word corpus); grade A/B AI-fingerprint sentence patterns are auto-rewritten and re-audited; dash/semicolon fingerprints are rate-limited |
| Component-based typesetting | Magazine cover card, swipeable table of contents, data cards, quote boxes, triple-column sections, reference cards — all inline styles, WeChat paste-safe |
| Morandi color system | Seven topic categories × low-saturation grey palettes, weekly color calendar + topic routing + fatigue gate after 2 consecutive issues |
| SVG icon library | 76 Lucide icons + 18 Phosphor duotone icons injected via placeholders, `currentColor` auto-synced with the body colors |
| Dual delivery | Preview version (full SVG typesetting) + paste version (SVG → paste-safe character decorations, guarding against WeChat stripping `<svg>`) |

## 🔄 Pipeline

```mermaid
flowchart LR
    A[AI HOT 24h+7d<br/>dual-window fetch] --> B[WebSearch<br/>lifestyle retrieval]
    B --> C{General-reader gate<br/>scoring & selection}
    C --> D[Six-source fact-check]
    D --> E[Drafting<br/>length tiers / meta-language ban]
    E --> F[detect.py<br/>AI-tone detection]
    F --> G[Component typesetting<br/>Morandi palette / icon injection]
    G --> H{run_gates.py<br/>machine gate}
    H -- any FAIL --> E
    H -- all PASS --> I[Cover image + illustration prompts<br/>ledger backfill]
    I --> J[7-item final package]
```

## 🚀 Quick Start

### Install

1. Put the whole `ai-daily-gzh/` directory into your Agent Skill directory (WorkBuddy: `~/.workbuddy/skills/`)
2. Confirm the runtime environment:
   - **Python 3.10+** (validation scripts)
   - **Git Bash** (for the two bash scripts `aihot_fetch.sh` / `qc_check.sh`)
3. Say **"load and run the ai-daily-gzh skill"** in an Agent session, or use the trigger phrase "AI 日报" (AI daily)

### Run

```bash
# Machine gate (mandatory after typesetting and before delivery; any FAIL exits with code 1)
python scripts/run_gates.py "<title>" "<summary>" <article.html> --draft <稿子.md>

# Individual gates
python scripts/validate_gzh_html.py <article.html>   # typesetting artifact validation
python scripts/make_paste_version.py <article.html>  # generate the WeChat paste version
python scripts/component_lint.py                     # component library source scan
python vendor/lieflat-less-ai-tone/scripts/detect.py <稿子.md>  # AI-tone detection
```

### Publish to WeChat

Open the `-公众号粘贴版.html` file in a browser → select all on the rendered page and copy → paste into the WeChat Official Account editor.
⚠️ Do not use WeChat's Markdown import (it strips all custom typesetting).

## 📄 License & Acknowledgments

- Skill code & rules in this repo: **MIT** (excluding `vendor/`)
- [`vendor/lieflat-less-ai-tone/`](vendor/lieflat-less-ai-tone/) comes from the open-source project [larashero3-dotcom/lieflat-less-ai-tone](https://github.com/larashero3-dotcom/lieflat-less-ai-tone) (author shiujan), licensed **CC BY-NC 4.0** (attribution, non-commercial); for commercial use, obtain authorization from [lieflat.work](https://lieflat.work)
- Typesetting components & WeChat-compat validation: core mechanisms ported from [isjiamu/gzh-design-skill](https://github.com/isjiamu/gzh-design-skill) (the gzh-design-v2 typesetting engine) — the magazine cover card, horizontal TOC, key-number cards and the whole component library trace back to it
- Icons: [Lucide](https://lucide.dev) (ISC), [Phosphor Icons](https://phosphoricons.com) (MIT)
- Data source: AI HOT lists

## 🧰 More handy tools (by Doral)

| Repo | What it does |
|---|---|
| [Doral-pdf-to-pptx](https://github.com/Doral2026/Doral-pdf-to-pptx) | Turn NotebookLM-style AI slide PDFs into fully editable PPTX |
| [Doral-slides](https://github.com/Doral2026/Doral-slides) | One prompt → fully editable .pptx deck (python-pptx) |
| [Doral-plain-voice](https://github.com/Doral2026/Doral-plain-voice) | Strip AI tone, rewrite like a human (Chinese & English) |
| [Doral-art-poster](https://github.com/Doral2026/Doral-art-poster) | 22 tested art-poster prompt styles, auto-routed |
| [cailun-skill](https://github.com/Doral2026/cailun-skill) | Distill course videos into searchable notes & docs |
| [paoding-skill](https://github.com/Doral2026/paoding-skill) | Distill messy folders & docs into SOP skills |
| [Doral-Addictive-Storytelling](https://github.com/Doral2026/Doral-Addictive-Storytelling) | Audit & rewrite short-video scripts |
| [Doral-ai-daily-gzh](https://github.com/Doral2026/Doral-ai-daily-gzh) | AI news → WeChat article, automated pipeline |
| [Doral-colab-model-suite](https://github.com/Doral2026/Doral-colab-model-suite) | WAV2LIP & IndexTTS suites on Google Colab |

> 全套索引见 [doral.asia](https://doral.asia) · 官网首页 [github.com/Doral2026](https://github.com/Doral2026)

## About the Author

**Doral (`多乐Doral`)** — builds practical AI agent workbenches, RAG knowledge bases, business ledgers and reusable Agent Skills for office teams and business owners.

- GitHub: [https://github.com/Doral2026](https://github.com/Doral2026)
- WeChat: `DORAL2026`

---

<!-- Crafted by Doral (多乐) · github.com/Doral2026 · 搬运请保留本署名与 LICENSE / Keep this attribution and the LICENSE when mirroring. -->
<p align="right"><sub>Crafted with ♥ by <a href="https://github.com/Doral2026">Doral</a></sub></p>
