# -*- coding: utf-8 -*-
"""内联图标注入器（v3：emoji 文本方案）

⚠️ v3 变更（2026-12-10）：公众号网页版「浏览器打开 HTML → 复制 → 粘贴」会剥掉全部
<svg> 标签（v2 的内联 SVG 方案图标全部消失，实测）。v3 起占位符展开为 emoji 纯文本
字符——emoji 是文本节点，粘贴 100% 保留。

用法（占位符语法与 v2 完全兼容，排版流程不变）：
  [[LICON:name:size]]            name 见下方 EMOJI_MAP；size 为字号 px
  [[DICON:name:size]]            同 LICON（别名兼容，duotone 语义已弃）
  [[LICON:chart-column:15]]      例

- emoji 本身彩色，span 的 color 属性对 emoji 无效（无需传色，颜色参数被忽略）
- size 13-16px 适合行内点缀，三连区 20px
"""

# Copyright (c) 2026 Doral · MIT · github.com/Doral2026/Doral-ai-daily-gzh
__author__ = "Doral"

import os
import re
import sys

# Lucide/Phosphor 图标名 → emoji 映射（覆盖全部常用名，未收录的回退 ◆）
EMOJI_MAP = {
    # AI / 思考
    "brain": "🧠", "cpu": "🔩", "bot": "🤖", "sparkles": "✨", "sparkle": "✨",
    "lightbulb": "💡", "wand": "🪄", "flask": "🧪",
    # 数据 / 增长
    "chart-column": "📊", "chart-line": "📈", "chart-bar": "📊",
    "chart-up": "📈", "trending-up": "📈", "trending-down": "📉",
    "database": "🗄️", "layers": "🧱", "clipboard": "📋", "pie-chart": "🥧",
    # 安全 / 隐私
    "lock": "🔒", "key": "🔑", "shield-check": "🛡️", "shield-alert": "🛡️",
    "scan": "🔍", "eye": "👀", "file-lock": "🔏",
    # 商业 / 钱
    "banknote": "💵", "coins": "🪙", "wallet": "👛", "gem": "💎",
    "hand-coins": "🤲", "building": "🏢", "cart": "🛒",
    # 工具 / 技术
    "gear": "⚙️", "wrench": "🔧", "code": "💻", "terminal": "🖥️",
    "git-branch": "🌿", "laptop": "💻", "phone": "📱", "globe": "🌍",
    "package": "📦", "cloud": "☁️",
    # 状态 / 标记
    "check-circle": "✅", "x-circle": "❌", "info": "ℹ️", "flame": "🔥",
    "zap": "⚡", "rocket": "🚀", "rocket-launch": "🚀", "bell": "🔔",
    "clock": "🕐", "calendar": "📅", "flag": "🚩", "target": "🎯",
    "trophy": "🏆", "award": "🏅", "pin": "📍", "search": "🔍",
    # 内容 / 沟通
    "message": "💬", "memo": "📝", "book": "📖", "newspaper": "📰",
    "link": "🔗", "send": "✈️", "pen": "✒️", "paperclip": "📎",
    "megaphone": "📣", "quote": "❝",
    # 生活 / 场景
    "coffee": "☕", "graduate": "🎓", "users": "👥", "handshake": "🤝",
    "gift": "🎁", "heart": "❤️", "star": "⭐", "hourglass": "⏳",
    "thumbs-up": "👍", "compass": "🧭",
    # 三连区（语义别名）
    "share-2": "✈️", "like": "👍",
}

PAT = re.compile(
    r"\[\[(LICON|DICON):([a-z0-9\-]+):([0-9]+)(:#[0-9a-fA-F]{6}|:\{\{主色\}\})?\]\]"
)


def inject(html):
    def repl(m):
        name, size = m.group(2), int(m.group(3))
        emoji = EMOJI_MAP.get(name, "◆")
        return '<span leaf="" style="font-size:%dpx;line-height:1;">%s</span>' % (size, emoji)

    html, n = PAT.subn(repl, html)
    return html, n


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    path = sys.argv[1]
    html = open(path, encoding="utf-8").read()
    html, n = inject(html)
    open(path, "w", encoding="utf-8").write(html)
    print("injected %d emoji icons into %s" % (n, path))


if __name__ == "__main__":
    main()
