#!/usr/bin/env bash
# ai-daily-gzh 发布前机械质检脚本 v4（v16：元话语禁词新增预告类；其余沿用）
# Author: Doral (github.com/Doral2026)
set -uo pipefail
PY="$(command -v python3 || command -v python)"

TITLE="${1:-}"
SUMMARY="${2:-}"
HTML="${3:-}"
COVER="${4:-}"
FAIL=0

# 1. 标题字数闸 20-26
TN=$("$PY" -c "print(len('''${TITLE}'''))" 2>/dev/null || echo 0)
if [ "$TN" -lt 20 ] || [ "$TN" -gt 26 ]; then
  echo "FAIL 标题字数 ${TN}（需 20-26）: ${TITLE}"; FAIL=1
else
  echo "PASS 标题字数 ${TN}"
fi

# 2. 标题夸大禁词
if printf '%s' "$TITLE" | grep -qE '紧急通知|官方刚刚宣布|正式封杀|一夜破万|90% ?的|月入 ?10 ?万|月入十万|删前速看|震惊全网'; then
  echo "FAIL 标题命中夸大禁词: ${TITLE}"; FAIL=1
else
  echo "PASS 标题禁词"
fi

# 3. 摘要栏 ≤54 字
SN=$("$PY" -c "print(len('''${SUMMARY}'''))" 2>/dev/null || echo 0)
if [ "$SN" -gt 54 ]; then
  echo "FAIL 摘要栏 ${SN} 字（上限 54）"; FAIL=1
else
  echo "PASS 摘要栏 ${SN} 字"
fi

# 4. HTML lint
if [ -n "$HTML" ] && [ -f "$HTML" ]; then
  if grep -qE '<style|class=|id=|:before|:after|<script|@import' "$HTML"; then
    echo "FAIL HTML 含违禁项"; FAIL=1
  else
    echo "PASS HTML lint"
  fi
else
  echo "SKIP HTML"
fi

# 5. 封面行宽逐行 ≤6 字
if [ -n "$COVER" ] && [ -f "$COVER" ]; then
  if ! "$PY" - "$COVER" << 'PYEOF'
import sys
lines = [l.strip() for l in open(sys.argv[1]) if l.strip()]
bad = [(i+1, l, len(l)) for i, l in enumerate(lines) if len(l) > 6]
if bad:
    print("FAIL 封面行超宽:", bad); sys.exit(1)
print("PASS 封面行宽", [len(l) for l in lines])
PYEOF
  then FAIL=1; fi
else
  echo "SKIP 封面"
fi

# 6. 元话语扫描（v16：新增预告类禁词；v19.8：自动剥三连互动区——三连区引导语是 v19 强制组件，豁免）
if [ -n "$HTML" ] && [ -f "$HTML" ]; then
  BODY=$(python -c "import re,sys; t=open(sys.argv[1],encoding='utf-8').read(); print(re.sub(r'<!--.*?(三连|互动).*?-->.*?(<!--.*?参考.*?-->|$)', '', t, flags=re.S))" "$HTML" 2>/dev/null || cat "$HTML")
  if printf '%s' "$BODY" | grep -qE '评论区|留言|点赞|在看|转发|照常更新|记得关注|别急着划走|唯一想让你记住|如图所示|本文由 AI 辅助|全文的重点|先别急|明天聊聊|明日|预告'; then
    echo "FAIL 元话语命中:"
    printf '%s' "$BODY" | grep -oE '.{0,20}(评论区|留言|点赞|在看|转发|照常更新|记得关注|别急着划走|唯一想让你记住|如图所示|本文由 AI 辅助|全文的重点|先别急|明天聊聊|明日|预告).{0,20}' | head -3
    FAIL=1
  else
    echo "PASS 元话语扫描"
  fi
fi

if [ "$FAIL" -eq 0 ]; then
  echo "=== 质检全过，可交付 ==="
  exit 0
else
  echo "=== 存在硬伤，打回修改后重跑 ==="
  exit 1
fi
