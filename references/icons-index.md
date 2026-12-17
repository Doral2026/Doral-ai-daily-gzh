# 图标库使用索引（v19.4：emoji 纯文本方案）

⚠️ **v19.4 变更（2026-12-10 实测）**：公众号网页版编辑器在「浏览器打开 HTML → 复制 → 粘贴」时**会剥掉全部 `<svg>` 标签**。v19.3 的 Lucide/Phosphor 内联 SVG 方案图标全部丢失，已禁用。图标一律用 emoji 纯文本字符——emoji 是文本节点，粘贴 100% 保留。

`assets/icons-lucide/`、`assets/icons-duotone/` SVG 源文件保留仅作设计参考，**不得内联进正文**。

## 用法（占位符注入，语法与 v19.3 兼容）

排版时在目标位置写占位符，产出 HTML 后运行 `python scripts/inline_icon.py <article.html>`（脚本 v3 会展开为 emoji）：

```
[[LICON:newspaper:13]]              → 📰（13px）
[[LICON:chart-column:15]]           → 📊
[[DICON:sparkle:15]]                → ✨（DICON 为兼容别名，语义已弃）
```

- emoji 本身彩色，颜色参数无效（忽略），不再有 currentColor 联动
- size 建议 12-20px（正文旁 13-16px，三连区图标 20px）

## 常用映射速查（完整表见 inline_icon.py 的 EMOJI_MAP）

| 场景 | 图标名 → emoji |
|---|---|
| 封面期数旁 | newspaper → 📰 |
| KEY NUMBERS 数据卡标题 | chart-column / chart-line / trending-up → 📊 📈 |
| 警告框 | shield-alert / warning → 🛡️ ⚠️ |
| 信息块 | lightbulb / brain / info → 💡 🧠 ℹ️ |
| 三连区（20px） | thumbs-up → 👍、eye → 👀、share-2 → ✈️ |
| 三连区引导语旁 | sparkles → ✨ |
| 安全题材 | lock → 🔒、key → 🔑、shield-check → 🛡️ |
| 变现题材 | banknote → 💵、coins → 🪙、wallet → 👛、gem → 💎 |
| 工具题材 | gear → ⚙️、code → 💻、rocket → 🚀 |

## 点缀位置（每篇 2-4 处，宁少勿多）

KEY NUMBERS 数据卡标题、警告框/信息块引导符、封面品牌底条期数旁、三连区。其余位置（章节标题、正文、金句框）**禁止加图标**——图标是点缀，不是主角。

## 题材 → 图标联想

- 安全/隐私 → 🛡️ 🔒 👀 🔍
- 开源/工具 → ⚙️ 🔧 💻 🚀
- 实测/评测 → 🎯 📊 🧪
- 商业/变现 → 💵 🪙 👛 💎
- 生活/教育 → 🎓 📖 ☕
- 深度分析 → 🧱 🗄️ 🔍（保持克制，可不加）
