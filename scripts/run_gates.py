#!/usr/bin/env python3
"""ai-daily-gzh 机器总闸（v19.8）
一条龙串联：去AI味检测(可选) -> qc 机械质检 -> 排版产物校验 -> 粘贴版生成。
任一环 FAIL 即整体退出码 1，全 PASS 才允许交付。
用法:
  python scripts/run_gates.py "<标题>" "<摘要>" <article.html> [--draft 稿子.md]
路径基于脚本所在 skill 根目录解析，与当前工作目录无关。
"""

# Copyright (c) 2026 Doral · MIT · github.com/Doral2026/Doral-ai-daily-gzh
__author__ = "Doral"

import argparse
import os
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = lambda *a: os.path.join(ROOT, *a)

results = []  # (name, status, detail)


def record(name, ok, detail=""):
    results.append((name, "PASS" if ok else "FAIL", detail))
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f" — {detail}" if detail else ""))
    return ok


def run(cmd, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", **kw)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("title")
    ap.add_argument("summary")
    ap.add_argument("html")
    ap.add_argument("--draft", help="稿子.md 路径，提供则先跑去AI味检测")
    args = ap.parse_args()

    if not os.path.isfile(args.html):
        print(f"ERROR: 找不到产物 {args.html}")
        sys.exit(2)

    # 1. 去AI味检测（可选环节，有 --draft 才跑；检测脚本报命中不算 FAIL，由人工按细则改写）
    if args.draft:
        det = P("vendor", "lieflat-less-ai-tone", "scripts", "detect.py")
        if os.path.isfile(det):
            r = run([sys.executable, det, args.draft])
            hits = "A/B" in r.stdout
            record("去AI味检测 detect.py", True, "有命中，须按 less-ai-tone-integration.md 改写复测" if hits else "干净")
        else:
            record("去AI味检测 detect.py", False, "vendor 副本缺失")

    # 2. qc 机械质检（bash 脚本）
    qc = P("scripts", "qc_check.sh")
    bash = shutil.which("bash")
    if bash and os.path.isfile(qc):
        r = run([bash, qc, args.title, args.summary, args.html], cwd=P("scripts"))
        ok = r.returncode == 0
        record("qc 机械质检 qc_check.sh", ok, "全过" if ok else "有 FAIL，详见上方输出:\n" + r.stdout[-800:])
    else:
        record("qc 机械质检 qc_check.sh", False, "本机无 bash，请手动执行 bash scripts/qc_check.sh")

    # 3. 排版产物校验
    val = P("scripts", "validate_gzh_html.py")
    r = run([sys.executable, val, args.html])
    ok = r.returncode == 0
    record("排版产物校验 validate_gzh_html.py", ok, r.stdout.strip().splitlines()[-1] if r.stdout.strip() else "")

    # 4. 粘贴版生成
    mk = P("scripts", "make_paste_version.py")
    r = run([sys.executable, mk, args.html])
    ok = r.returncode == 0
    svg_left = "svg remaining: 0" in r.stdout
    record("粘贴版生成 make_paste_version.py", ok and svg_left, "SVG 残留 0" if ok and svg_left else r.stdout.strip()[-200:])

    fails = [x for x in results if x[1] == "FAIL"]
    print(f"\n===== 总闸汇总: {len(results) - len(fails)}/{len(results)} PASS =====")
    if fails:
        for n, _, d in fails:
            print(f"  ✗ {n}: {d[:120]}")
        sys.exit(1)
    print("✅ 机器总闸全 PASS，允许交付。")


if __name__ == "__main__":
    main()
