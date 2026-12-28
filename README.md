# Doral-ai-daily-gzh

**Automated pipeline: AI news → polished WeChat Official Account article, six quality gates.**

中文 | [English](./README.en.md)

[![Version](https://img.shields.io/badge/version-v19.8-blue)](#-快速开始)
[![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20WorkBuddy-lightgrey)](#-快速开始)
[![Python](https://img.shields.io/badge/python-3.10%2B-green)](#-依赖)
[![License](https://img.shields.io/badge/license-MIT%20%2B%20CC--BY--NC-orange)](#-许可与致谢)

> AI 资讯 → 读者视角公众号文章，全自动流水线：**自动选题 → 写稿 → 去AI味 → 核验 → 排版 → 机器总闸 → 复制即发成品包**。

一个面向 [WorkBuddy](https://www.workbuddy.cn) / Agent Skill 体系的公众号自动化写作技能。每天从 AI 热榜双窗口（24h + 7d）拉取数据，按「普通人闸门」评分选题，产出符合微信排版约束的高质感文章——莫兰迪低饱和配色、组件化版式、双版本交付（预览版 + 公众号粘贴版），全程由脚本机器闸把关。

> **🧩 适用客户端**：本 Skill 遵循通用 Agent Skills 规范，**Trae CN · Qoder · WorkBuddy · Claude Code · Codex · Cursor** 等任意支持 Skills 的 Agent 客户端均可使用——将本仓库 `skills/<技能目录>/`（或根目录的 `SKILL.md` + `references/` + `scripts/`）装入对应客户端的技能目录即可，安装路径细节见各客户端文档。（深度自动化依赖 WorkBuddy 定时任务；其他客户端可手动运行 `scripts/run_gates.py` 等脚本复用流水线）

## 🖼 成品预览

![封面预览](examples/2026-12-17-astra-遮图换法/封面图-235.png)

**预览版 HTML 实际渲染效果**（浏览器打开成品文件截图）：

![排版效果截图](docs/screenshot/preview-top.png)

> 📄 完整长图见 [`docs/screenshot/preview-full.png`](docs/screenshot/preview-full.png)（整篇文章从头到尾）· 粘贴版首屏见 [`docs/screenshot/paste-top.png`](docs/screenshot/paste-top.png)

真实成品案例（含全部过程产物）：[`examples/2026-12-17-astra-遮图换法/`](examples/2026-12-17-astra-遮图换法/) —— 打开其中的 `2026-12-17-astra-遮图换法.html` 即可在浏览器查看最终排版效果。

| 阶段产物 | 文件 |
|---|---|
| 定稿文字稿 | [`稿子.md`](examples/2026-12-17-astra-遮图换法/稿子.md) |
| 选题决策记录 | [`选题.md`](examples/2026-12-17-astra-遮图换法/选题.md) |
| 执行日志 | [`运行日志.md`](examples/2026-12-17-astra-遮图换法/运行日志.md) |
| 公众号粘贴版 | [`2026-12-17-astra-遮图换法-公众号粘贴版.html`](examples/2026-12-17-astra-遮图换法/2026-12-17-astra-遮图换法-公众号粘贴版.html) |

## ✨ 核心特性

- **双窗口选题**：AI HOT 24h 榜（追热点）+ 7d 榜（挖深度），WebSearch 补 ≥3 组生活向关键词，候选并入统一评分池
- **普通人闸门**：候选强制分类「生活向/行业向」，生活向且当晚可行动者加分；每周 ≥2 期必须是普通人看完能动手的选题
- **六方信源核验**：主选题至少 4-6 个独立信源交叉验证，夸大表述不采信，反方素材强制入文
- **去AI味检测**：集成 [lieflat-less-ai-tone](https://github.com/larashero3-dotcom/lieflat-less-ai-tone)（520 万字语料），A/B 级句式自动改写复测，破折号/分号指纹限流
- **组件化排版**：杂志封面卡、横滑目录、数据卡、金句框、三连区、参考资料卡，全部内联样式、微信粘贴安全
- **莫兰迪配色系统**：七大题材 × 低饱和灰调色板，周配色日历 + 题材路由 + 连用 2 期疲劳闸
- **SVG 图标库**：Lucide 76 枚 + Phosphor duotone 18 枚，占位符注入，`currentColor` 与正文配色自动联动
- **双版本交付**：预览版（完整 SVG 排版）+ 粘贴版（SVG → 粘贴安全字符装饰，应对公众号剥 `<svg>` 的平台行为）

## 🔄 流水线

```mermaid
flowchart LR
    A[AI HOT 24h+7d<br/>双窗口拉取] --> B[WebSearch<br/>生活向补检索]
    B --> C{普通人闸门<br/>评分选题}
    C --> D[六方信源核验]
    D --> E[写稿<br/>字数分档/元话语禁令]
    E --> F[detect.py<br/>去AI味检测]
    F --> G[组件化排版<br/>莫兰迪配色/图标注入]
    G --> H{run_gates.py<br/>机器总闸}
    H -- 任一 FAIL --> E
    H -- 全 PASS --> I[封面图 + 配图提示词<br/>台账回填]
    I --> J[成品包 7 项交付]
```

## 🚀 快速开始

### 安装

1. 将 `ai-daily-gzh/` 整个目录放入 Agent Skill 目录（WorkBuddy：`~/.workbuddy/skills/`）
2. 确认运行环境：
   - **Python 3.10+**（校验脚本）
   - **Git Bash**（`aihot_fetch.sh` / `qc_check.sh` 两个 bash 脚本）
3. 在 Agent 会话中说：**「加载并执行 ai-daily-gzh 技能」**或触发词「AI 日报」

### 运行

```bash
# 机器总闸（排版完成后、交付前必跑，任一 FAIL 退出码 1）
python scripts/run_gates.py "<标题>" "<摘要>" <article.html> --draft <稿子.md>

# 单独使用各闸门
python scripts/validate_gzh_html.py <article.html>   # 排版产物校验
python scripts/make_paste_version.py <article.html>  # 生成公众号粘贴版
python scripts/component_lint.py                     # 组件库源头扫描
python vendor/lieflat-less-ai-tone/scripts/detect.py <稿子.md>  # 去AI味检测
```

### 发布到公众号

浏览器打开 `-公众号粘贴版.html` → 渲染页面全选复制 → 公众号编辑器粘贴。
⚠️ 不要用公众号的 Markdown 导入（会丢失全部自定义排版）。

## 📁 目录结构

```
ai-daily-gzh/
├── SKILL.md                        # 技能主文档（流程/红线/自检清单/硬绑定表）
├── references/                     # 规则层
│   ├── filters.json                # 选题评分/闸门/配色唯一真值
│   ├── judgment-engine.md          # 角度生成八步
│   ├── format-rules.md             # 写稿规则（字数分档/下划线密度/元话语）
│   ├── ui-components.md            # 排版组件库 + 莫兰迪题材配色矩阵
│   ├── icons-index.md              # SVG 图标分类速查
│   └── less-ai-tone-integration.md # 去AI味集成细则
├── templates/
│   └── wechat-theme.html           # v19 排版骨架
├── scripts/
│   ├── run_gates.py                # ⭐ 机器总闸（detect→qc→validate→paste）
│   ├── aihot_fetch.sh              # AI HOT 榜单拉取
│   ├── qc_check.sh                 # 机械质检（标题/摘要/元话语）
│   ├── validate_gzh_html.py        # 排版产物校验
│   ├── make_paste_version.py       # 粘贴版生成
│   ├── component_lint.py           # 组件库反模式扫描
│   ├── inline_icon.py              # SVG 图标注入
│   └── fetch_quality_icons.py      # 图标库更新
├── assets/
│   ├── icons-lucide/               # Lucide 76 枚（ISC）
│   └── icons-duotone/              # Phosphor duotone 18 枚（MIT）
├── examples/                       # 📷 真实成品案例
│   └── 2026-12-17-astra-遮图换法/
└── vendor/
    └── lieflat-less-ai-tone/       # 去AI味检测（CC BY-NC 4.0）
```

## 🛡 质量保障

所有产物交付前必须通过机器总闸 `run_gates.py`，四道闸门任一 FAIL 即整体打回：

| 闸门 | 检查内容 |
|---|---|
| 去AI味检测 | A/B 级 AI 指纹句式清零、破折号 ≤2/千字 |
| qc 机械质检 | 标题 20-26 字、夸大禁词、摘要、元话语零命中 |
| 排版产物校验 | leaf 结构、微信兼容铁律、ERROR 清零 |
| 粘贴版生成 | SVG 全量转换、残留为 0 |

写稿阶段另有：字数分档（tutorial 1200-1800 等）、信源利益标注、首屏三秒法则、金句 ≤25 字、普通人闸门周配额。规则全文见 `references/`。

## 📄 许可与致谢

- 本仓库技能代码与规则：**MIT**（vendor 除外）
- [`vendor/lieflat-less-ai-tone/`](vendor/lieflat-less-ai-tone/) 来自开源项目 [larashero3-dotcom/lieflat-less-ai-tone](https://github.com/larashero3-dotcom/lieflat-less-ai-tone)（作者 shiujan），许可 **CC BY-NC 4.0**（署名-非商业）；商业使用请至 [lieflat.work](https://lieflat.work) 获取授权
- 排版组件与微信兼容校验：核心机制移植自 [isjiamu/gzh-design-skill](https://github.com/isjiamu/gzh-design-skill)（gzh-design-v2 公众号排版引擎），杂志封面卡、横滑目录、数据卡等组件库精华与微信实测经验均源于此
- 图标：[Lucide](https://lucide.dev)（ISC）、[Phosphor Icons](https://phosphoricons.com)（MIT）
- 数据源：AI HOT 榜单

## 🧰 更多顺手工具（Doral 出品）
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

## 关于作者

**多乐Doral** — 专注为办公人群与企业老板打造顺手的 AI 智能体工作台、RAG 知识库、业务台账与实用 Agent Skills。

- GitHub：[https://github.com/Doral2026](https://github.com/Doral2026)
- 微信：`DORAL2026`

---

<!-- Crafted by Doral (多乐) · github.com/Doral2026 · 搬运请保留本署名与 LICENSE / Keep this attribution and the LICENSE when mirroring. -->
<p align="right"><sub>Crafted with ♥ by <a href="https://github.com/Doral2026">Doral</a></sub></p>