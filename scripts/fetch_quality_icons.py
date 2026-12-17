# -*- coding: utf-8 -*-
"""下载两套高质感 SVG 图标库：
1. Lucide（线性描边，stroke=currentColor 可继承主色）→ assets/icons-lucide/
2. Phosphor duotone（双色填充，点缀用）→ assets/icons-duotone/
"""

# Copyright (c) 2026 Doral · MIT · github.com/Doral2026/Doral-ai-daily-gzh
__author__ = "Doral"

import urllib.request, os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # skill 根目录

LUCIDE = {
    # AI / 思考
    "brain": "brain", "cpu": "cpu", "bot": "bot", "sparkles": "sparkles",
    "lightbulb": "lightbulb", "wand": "wand-sparkles", "flask": "flask-conical",
    # 数据 / 增长
    "chart-column": "chart-column", "chart-line": "chart-line", "chart-bar": "chart-bar",
    "trending-up": "trending-up", "trending-down": "trending-down", "database": "database",
    "layers": "layers", "clipboard": "clipboard-list", "pie-chart": "chart-pie",
    # 安全 / 隐私
    "lock": "lock", "key": "key-round", "shield-check": "shield-check",
    "shield-alert": "shield-alert", "scan": "scan-face", "eye": "eye", "file-lock": "file-lock",
    # 商业 / 钱
    "banknote": "banknote", "coins": "coins", "wallet": "wallet", "gem": "gem",
    "hand-coins": "hand-coins", "building": "building-2", "cart": "shopping-cart",
    # 工具 / 技术
    "gear": "settings", "wrench": "wrench", "code": "code", "terminal": "terminal",
    "git-branch": "git-branch", "laptop": "laptop", "phone": "smartphone", "globe": "globe",
    "package": "package", "cloud": "cloud",
    # 状态 / 标记
    "check-circle": "circle-check", "x-circle": "circle-x", "info": "info",
    "flame": "flame", "zap": "zap", "rocket": "rocket", "bell": "bell", "clock": "clock",
    "calendar": "calendar", "flag": "flag", "target": "target", "trophy": "trophy",
    "award": "award", "pin": "map-pin", "search": "search",
    # 内容 / 沟通
    "message": "message-circle", "memo": "file-text", "book": "book-open",
    "newspaper": "newspaper", "link": "link", "send": "send", "pen": "pen-line",
    "paperclip": "paperclip", "megaphone": "megaphone", "quote": "quote",
    # 生活 / 场景
    "coffee": "coffee", "graduate": "graduation-cap", "users": "users",
    "handshake": "handshake", "gift": "gift", "heart": "heart", "star": "star",
    "hourglass": "hourglass", "thumbs-up": "thumbs-up", "compass": "compass",
}

PHOSPHOR = {
    # 点缀精选：双色更有层次，用于封面/数据卡/三连区等强调位
    "brain": "brain", "rocket-launch": "rocket-launch", "newspaper": "newspaper-clipping",
    "shield-check": "shield-check", "chart-up": "chart-line-up", "coins": "coins",
    "lightbulb": "lightbulb", "warning": "warning-circle", "sparkle": "sparkle",
    "wallet": "wallet", "search": "magnifying-glass", "gear": "gear",
    "chat": "chat-circle-text", "coffee": "coffee", "graduate": "graduation-cap",
    "trophy": "trophy", "globe": "globe-hemisphere-west", "target": "crosshair",
}


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "skill-icon-fetcher"})
    return urllib.request.urlopen(req, timeout=20).read()


def grab(kind, mapping, urltpl, outdir):
    d = os.path.join(BASE, outdir)
    os.makedirs(d, exist_ok=True)
    ok, fail = [], []
    for name, fname in mapping.items():
        try:
            data = fetch(urltpl.format(f=fname))
            if b"<svg" in data or b"<svg " in data:
                with open(os.path.join(d, name + ".svg"), "wb") as fh:
                    fh.write(data)
                ok.append(name)
            else:
                fail.append((name, fname, "no svg"))
        except Exception as e:
            fail.append((name, fname, str(e)[:50]))
    print(f"[{kind}] OK {len(ok)}/{len(mapping)} -> {outdir}")
    for f_ in fail:
        print("  FAIL:", f_)
    return ok, fail


grab("lucide", LUCIDE,
     "https://raw.githubusercontent.com/lucide-icons/lucide/main/icons/{f}.svg",
     "assets/icons-lucide")

grab("phosphor-duotone", PHOSPHOR,
     "https://raw.githubusercontent.com/phosphor-icons/core/main/assets/duotone/{f}-duotone.svg",
     "assets/icons-duotone")
