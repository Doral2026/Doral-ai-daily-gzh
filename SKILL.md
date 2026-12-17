---
name: "ai-daily-gzh"
description: "AI 资讯→公众号文章全自动流水线：自动选题→写作→核验→排版→交付复制即发成品。触发词：AI 日报、ai-daily-gzh。"
author: Doral
source: https://github.com/Doral2026/Doral-ai-daily-gzh
---

# Doral-ai-daily-gzh：AI 资讯 → 读者视角公众号文章（全自动交付）

> ⚙️ 本 Skill 与客户端解耦：Trae CN / Qoder / WorkBuddy / Claude Code / Codex / Cursor 等支持 Agent Skills 规范的客户端均可装载使用。

**默认全自动一段式**（定时拆两段：09:00 段一选题写稿 / 09:10 段二排版交付）。流程沿用 v16，本版（v19.8，2026-12-17）在 v19.7 之上完成「工程化收口」：新增**阶段→必读文件硬绑定表**与**机器总闸 `scripts/run_gates.py`**（串 detect→qc→validate→paste，任一 FAIL 退出码 1，全 PASS 才许交付）；成品包 7 项清单入文；judgment-engine.md 声明 filters.json 为评分唯一真值；qc 元话语检查自动豁免三连互动区（修复与 v19 强制组件的规则打架）；qc_check.sh python3/python 自动回退；修复 less-ai-tone-integration.md 对 semantic-criteria.md 的断链（实际位于 vendor）；修正「图标一律 emoji」旧表述与 SVG 占位符机制的矛盾。**真实成品案例见 `examples/` 目录（含完整产物与执行日志）。**

## 版本注记：v19.7 两项升级（2026-12-17）

- **⑮ 全系莫兰迪配色**：题材配色矩阵七色板全部换为莫兰迪低饱和灰调（雾蓝/灰豆绿/陶土/暖石灰/灰青/驼金/干玫瑰，色值见 `references/ui-components.md`），周配色日历基准统一「莫兰迪扁平」。题材路由与疲劳闸机制不变；莫兰迪色板饱和度低，强调对比靠字重与实线下划线，主色大字字重一律 800。
- **⑯ 去AI味检测环节（less-ai-tone）**：写稿定稿后、qc 前，跑 `python vendor/lieflat-less-ai-tone/scripts/detect.py <稿子.md>`（vendor 副本出处 larashero3-dotcom/lieflat-less-ai-tone，作者 shiujan，**CC BY-NC 4.0** 需署名，商用须 lieflat.work 授权）。A/B 级白名单命中按最小改动原则自动改写并复测，C/X/H 级按公众号场景豁免跳过，F 指纹（破折号>2/千字削量、分号拆句）按规则处理。适配细则与速查表见 `references/less-ai-tone-integration.md`。写稿阶段即避开「不是A而是B」对举、提示语冒号、翻译腔长定语，从源头减少改写量。

## 历史版本注记（v11-v19.7）

v11-v16 沿用；**v17**：①Part 章节英文副题强制在场 ②金句框内容改为收尾金句本体（简短上口）③交付成品包必附配图提示词；**v18**：④首屏导语卡（Hero Header）强制在场；**v19**：⑤新增 `references/ui-components.md` 组件库（杂志封面卡、横滑目录 toc-scroll、数据卡 KEY NUMBERS、金句框居中卡、编号清单、流程卡、三连互动区、参考资料卡），`templates/wechat-theme.html` 改为 v19 骨架 ⑥排版必须先读 ui-components.md：硬数字必用数据卡、2+ 章节必放横滑目录、每篇必放三连区 ⑦允许内联 flex 与 linear-gradient（微信实测可用），装饰性空元素必须 `<span leaf=""><br></span>` 占位；**v19.1**：⑧题材配色矩阵——按文章主题匹配主色（周配色日历为基准，题材命中 ui-components.md 矩阵即覆盖，连续 2 期同色回基准）⑨双脚本校验闭环——`scripts/component_lint.py` 扫组件库源头（改组件库后必跑）、`scripts/validate_gzh_html.py` 扫排版产物（交付前必跑，ERROR 清零才交付，WARNING 需逐条处理），均移植自 gzh-design-v2；**v19.2**：⑩图标库升级（v19.3，2026-11-29）——弃用 Fluent Emoji（emoji 风格泛滥），改用两套高质感线性/双色 SVG：`assets/icons-lucide/`（**Lucide 76 枚，ISC**，线性描边，业界标杆）+ `assets/icons-duotone/`（**Phosphor duotone 18 枚，MIT**，双色透明度，仅限强调位）。占位符 `[[LICON:名:尺寸[:颜色]]]` / `[[DICON:名:尺寸[:颜色]]]`，产出后必跑 `scripts/inline_icon.py` 注入。核心机制：SVG 用 currentColor 填色，**颜色继承文字色，与周配色日历/题材配色矩阵自动联动**；无 id/渐变/clipPath，天然微信安全。每篇 2-4 处（数据卡标题/警告框信息块引导符/封面底条/三连区，章节标题与正文禁用），分类速查与题材联想见 `references/icons-index.md`；**v19.4**（2026-11-30）：⑪**普通人闸门**（audience_gate）——选题评分前先给候选分类「生活向/行业向」，生活向且可行动性 5 分总分 +2、4 分 +1；每周至少 2 期主选题必须「生活向且可行动性≥4」（查台账近 7 天，未满足则强制选生活向最高分者，行业向强 A 让位为副选题）；生活向选题正文必含「今晚就能试」行动清单 ⑫**生活向数据源**（life_sources）——AI HOT 榜单偏行业，选题阶段必须用 WebSearch 补 ≥3 组生活向关键词检索（App 新功能/AI 诈骗/价格变动/就业影响等，组表在 filters.json），候选并入评分池。规则全文见 filters.json `audience_gate` 与 `life_sources`；**v19.5**（2026-11-30）：⑬评分体系向生活落地倾斜（`life_scoring_guide`）——「利益相关」按普通人钱包/时间/安全标准打分（行业格局类最高 3 分），「可行动性」以"看完当晚能否动手"为标尺，行业大事件故事分不再天然占优；闸门 bonus 加大：life 且行动 5 → **+3**、行动 4 → **+2**；life 与 industry 总分差 ≤2 时 life 优先；**v19.6**（2026-12-10）：⑭**公众号粘贴版必交付**——实测公众号编辑器粘贴时会剥掉全部 `<svg>` 标签（平台行为），SVG 图标贴不进去。交付时必跑 `python scripts/make_paste_version.py <article.html>` 生成 `-公众号粘贴版.html`（SVG 图标→粘贴安全字符装饰：底条 ◆ / 数据卡标题 ▍ / 引导语 ✦ / 三连区描边圆圈字「赞·看·转」），卡片/配色/下划线全部保留。发布操作：**浏览器打开粘贴版 → 渲染页面全选复制 → 公众号编辑器粘贴**；禁用公众号的 Markdown 导入（会丢全部自定义排版）。

## 平台红线

- 微信 2026-04：不得用 AI **替代真人**完成创作与发布。
- 《AI 生成合成内容标识办法》2025-09-01 施行。
- 《互联网广告管理办法》2023-05-01 施行，涉合作必须标注。

## v19 新增：UI 组件库（排版先读组件库）

排版阶段（段二或一段式的排版环节）**必须先读 `references/ui-components.md`**，按其骨架顺序组装，全部组件跟随周配色日历当日主色：

1. **杂志封面卡**（升级 v18 导语卡：划线旧认知行 + 渐变装饰条 + 渐变品牌底条）
2. **横滑目录 toc-scroll**：2+ 章节必放，紧跟封面（第一卡主色渐变高亮，末卡 PART ///）
3. **数据卡 KEY NUMBERS**：文中有硬数字必用（2×2 或横排数字卡），**禁止"一行文字 + ｜ 分隔"拼凑数据卡**
4. **章节标题卡片化**：大数字 + PART + 竖线分隔 + 中文标题 + 英文副题（v17 四件套不变，视觉升级）
5. **收尾金句框**：居中虚线卡 + 主色下划线高亮（内容规则沿用 v17）
6. **三连互动区**：每篇必放，在参考资料之前，图标一律 emoji（👍 👀 ✈️）
7. **参考资料卡**：浅灰圆角卡 + REFERENCES 标签行

**微信兼容铁律**（违反即打回）：禁 style/script/class/id/position/float/@media/grid/**手写 `<svg>`**；图标一律占位符 `[[LICON:名:尺寸]]`/`[[DICON:名:尺寸]]`，产出后必跑 `scripts/inline_icon.py` 注入 SVG，交付前必跑 `scripts/make_paste_version.py` 生成粘贴版（SVG→粘贴安全字符装饰）；允许内联 flex 与 linear-gradient；装饰性空元素必须内含 `<span leaf=""><br></span>`；不在 `<strong>` 上打 font-size/border-bottom；同一 `<p>` 不混多个字号；正文关键词下划线统一 `border-bottom:2px solid {{下划线色}};font-weight:600;`。

## v18 新增：首屏导语卡（Hero Header）

**正文第一个元素必须是导语卡**——读者不点开正文看不到封面图，导语卡就是"文内封面"。作用：3 秒内给出系列辨识度 + 大标题冲击 + 一句话钩子 + 全文概况与阅读成本。规格详见 format-rules.md「首屏导语卡」一节，六元素缺一即打回：系列标签+期数 / 大号标题（双行，关键词粗下划线）/ 一句话钩子 / 概况路线 / 信息条（部分数·阅读时长·字数）/ 标签 chips（≤2 枚）。

## v17 三项修正

### 修正一：Part 章节英文副题强制在场

样板骨架的每个 Part 章节标题 = 大数字 + PART 标签 + **中文标题 + 英文副题**（全大写、字距 2.5px、辅助色）。v16 实跑中英文副题漏排——从 v17 起**英文副题与中文标题同为必备元素**，段二排版自检项：每个 Part 块必须四件齐（数字/PART/中文/英文），缺一即打回。英文副题从中文标题意译（如「货架是什么」→ THE SHELF、「冷启动现实」→ COLD START、「入场判断」→ GO OR NO-GO）。

### 修正二：金句框内容 = 收尾金句本体，且必须简短上口

**金句框（全文唯一一级记忆点）放的就是收尾金句那一句，禁止另写一段长句说教。** 金句标准收紧：

- **10-20 字，一句说完，能被读者原样转述**（例：「技能是资产，货架不是护城河。」✓）
- 禁止：超过 25 字；带「你解决的，是不是……」式反问绕弯；两句叠加；说教味解释
- 判断法：读者能不能原样打给朋友？打不了 → 重写
- 收尾位（∞ / END 上方）不再重复金句（金句框已承载），只留 END 标签——避免同一句出现两次
- 段一写稿时即产出金句候选（从判断句提炼），段二排版时放入金句框并自检字数

### 修正三：交付成品包必附配图提示词

**段二交付时，除了 HTML 与封面图，必须在对话里输出本次封面/配图的完整生图提示词**（一段文字，用户可自行复用或改风格重生成）。格式：

```
配图提示词：<完整提示词原文>
```

来源即 seedream 实际使用的 prompt，原样粘贴不改写。此为交付成品包第 ⑤ 项（v14 起共 6 项 → v17 起 7 项）。

## 其余流程

Phase A/B/C/D/E、疑问链结构、字数分档、判断式下划线（密度区间+护栏）、信源利益标注、差异化切口、首屏三秒、三件套一致性、元话语禁令、周配色日历、轮换阈值 2、收尾金句固定组件、半成品降级、台账一句话回填、定时拆两段——全部沿用 v16。

## 阶段→必读文件硬绑定（v19.8，缺读即打回）

每个阶段开工前，下表左侧文件**必须先完整读入再动手**，禁止凭记忆或感觉执行；右侧闸门脚本**必须实际运行**，禁止只在心里过一遍：

| 阶段 | 必读文件 | 必跑脚本/动作 |
|---|---|---|
| ① 数据拉取 | — | `bash scripts/aihot_fetch.sh 24h <out>` + `bash scripts/aihot_fetch.sh 7d <out>`；WebSearch 生活向 ≥3 组（组表=filters.json `life_sources`） |
| ② 选题评分 | `references/filters.json`（scoring/audience_gate/life_scoring_guide/color_calendar/topic_color_routing 唯一真值）+ `references/judgment-engine.md`（角度生成八步） | 每个候选按 filters.json 打分并记录分项 |
| ③ 写稿 | `references/format-rules.md`（字数分档/首屏三秒/下划线密度/元话语禁令） | 字数落档核验；写完跑 `python vendor/lieflat-less-ai-tone/scripts/detect.py <稿子.md>` |
| ④ 去AI味 | `references/less-ai-tone-integration.md` | detect.py A/B 级改写复测，改动记录入运行日志 |
| ⑤ 排版 | `references/ui-components.md` + `references/icons-index.md` + `templates/wechat-theme.html` | `python scripts/inline_icon.py` 注入图标 |
| ⑥ 校验交付 | — | **`python scripts/run_gates.py <标题> <摘要> <html>` 机器总闸全 PASS**（内部串 qc→validate→paste，含产物校验与粘贴版生成） |

**成品包 7 项交付清单**（缺一不算完成）：① 预览版 HTML ② 公众号粘贴版 HTML ③ 封面图（2.35:1 已裁）+ 原图 ④ 封面文案.txt ⑤ 配图提示词（对话内原文交付）⑥ 稿子.md + 选题.md + raw-aihot 原始数据 ⑦ article-ledger.csv 台账回填。

## 发布前自检清单（v19.7 版）

机械六检 / 内容七检 / 结构三检+标题提炼闸 / **普通人闸门**（候选已分类 life/industry、加分已计入、周配额已核：近 7 天 life 主选题 <2 时本次强制 life 最高分者）/ **去AI味检测**（detect.py A/B 级清零、F 破折号 ≤2/千字、改动记录入运行日志，细则见 less-ai-tone-integration.md）/ **排版七检**（v18 六检 + 硬数字有数据卡、2+ 章节有横滑目录、三连区在场）/ **金句框=收尾金句本体且 ≤25 字** / 下划线密度 / 首屏三秒+三件套一致性 / 信源利益标注 / 字数 / 元话语零命中 / **题材配色命中莫兰迪矩阵** / **`validate_gzh_html.py` 产物校验 ERROR 清零（WARNING 逐条处理）** / **`make_paste_version.py` 生成公众号粘贴版（交付成品必含双版本：预览版 + 粘贴版）** / 交付含配图提示词 / 人工发布。
