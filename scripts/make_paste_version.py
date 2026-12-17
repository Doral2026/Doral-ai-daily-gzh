# -*- coding: utf-8 -*-
"""生成公众号粘贴版 HTML。

背景：公众号编辑器粘贴时会剥掉全部 <svg> 标签（平台行为），卡片/配色/内联样式可存活。
本脚本把文章中的内联 SVG 图标替换为「粘贴能存活的高质感字符装饰」：
  - 13px 封面底条图标  → ◆（白色，继承底条文字色）
  - 15px 数据卡标题    → ▍（主色竖标）
  - 15px 三连引导语    → ✦（主色）
  - 20px 三连区三枚    → 描边圆圈字（赞 / 看 / 转，颜色沿用原图标色）

用法：python make_paste_version.py <article.html>
输出：同目录 <原名>-公众号粘贴版.html
"""

# Copyright (c) 2026 Doral · MIT · github.com/Doral2026/Doral-ai-daily-gzh
__author__ = "Doral"

import re
import os
import sys

CIRCLE_CHARS = ["赞", "看", "转"]


def convert(html):
    # 图标统一结构：<span leaf="…行内容…"><span style="…Npx…"><svg…</svg> </span>文字…</span>
    # 只替换内层图标 span，leaf 外壳与文字原样保留。
    # 1) 三连区三枚 20px 图标 → 描边圆圈字
    pat20 = re.compile(
        r'<span style="display:inline-block;width:20px;height:20px;'
        r'vertical-align:-3[.]6px;overflow:hidden;line-height:1;color:(#[0-9a-fA-F]{6});">'
        r"\s*<svg .*?</svg>\s*</span>",
        re.S,
    )
    state = {"i": 0}

    def sub20(m):
        c = m.group(1)
        ch = CIRCLE_CHARS[state["i"]] if state["i"] < len(CIRCLE_CHARS) else "·"
        state["i"] += 1
        return (
            '<span style="display:inline-block;width:22px;height:22px;'
            'border:1px solid %s;border-radius:50%%;text-align:center;'
            'font-size:11px;font-weight:700;line-height:21px;'
            'box-sizing:border-box;color:%s;"><span leaf="">%s</span></span>'
            % (c, c, ch)
        )

    html, n20 = pat20.subn(sub20, html)

    # 2) 封面底条 13px 白色图标 → ◆（继承底条白字色）
    pat13 = re.compile(
        r'<span style="display:inline-block;width:13px;height:13px;'
        r'vertical-align:-2[.]3px;overflow:hidden;line-height:1;color:#ffffff;">'
        r"\s*<svg .*?</svg>\s*</span>",
        re.S,
    )
    html, n13 = pat13.subn("◆", html, count=1)

    # 3) 两枚 15px 主色图标：第一处（数据卡标题）→ ▍，第二处（三连引导语）→ ✦
    pat15 = re.compile(
        r'<span style="display:inline-block;width:15px;height:15px;'
        r'vertical-align:-2[.]7px;overflow:hidden;line-height:1;color:#[0-9a-fA-F]{6};">'
        r"\s*<svg .*?</svg>\s*</span>",
        re.S,
    )
    singles = ["▍", "✦"]
    idx = {"i": 0}

    def sub15(m):
        ch = singles[idx["i"]] if idx["i"] < len(singles) else "◆"
        idx["i"] += 1
        return ch

    html, n15 = pat15.subn(sub15, html)

    return html, {"trio": n20, "bottom": n13, "single15": n15}


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    src = sys.argv[1]
    html = open(src, encoding="utf-8").read()
    html, stats = convert(html)
    # 粘贴版不应再含任何 svg
    assert "<svg" not in html, "still has svg after conversion!"
    root, ext = os.path.splitext(src)
    dst = root + "-公众号粘贴版" + ext
    open(dst, "w", encoding="utf-8").write(html)
    print("paste-safe version ->", dst)
    print("converted:", stats, "| svg remaining: 0")


if __name__ == "__main__":
    main()
