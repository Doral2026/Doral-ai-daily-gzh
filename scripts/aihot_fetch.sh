#!/usr/bin/env bash
# ai-daily-gzh 数据拉取脚本 v2 —— AI HOT API v1
# 用法: bash aihot_fetch.sh [24h|7d，默认 24h] [输出文件路径，缺省打印到终端]
# 依赖: curl, jq。匿名 GET，必须带浏览器 User-Agent。
# Author: Doral (github.com/Doral2026)
set -euo pipefail

WINDOW="${1:-24h}"
OUT="${2:-}"
BASE="https://aihot.news/api/v1"
UA="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"

fetch_url() {
  curl -sSL --compressed --max-time 30 -H "User-Agent: ${UA}" "$1"
}

render() {
  jq -r '.items[] | "### \(.title)\n- 分类: \(.category) ｜ 来源: \(.source.name // "") ｜ 发布: \(.publishedAt)\n- 原文: \(.links.original // "")\n- 站内: \(.links.aihot // "")\n- 摘要: \(.summary // "")\n- 精选理由: \(.reason // "")\n"' <<< "$1"
}

JSON="$(fetch_url "${BASE}/items?mode=selected&window=${WINDOW}&limit=100")" \
  || { echo "items 接口失败，请走降级链：/api/v1/dailies/latest → web_search" >&2; exit 1; }

if jq -e '.type' <<< "$JSON" >/dev/null 2>&1; then
  echo "API 返回错误：$(jq -r '.title // ""' <<< "$JSON") — $(jq -r '.detail // ""' <<< "$JSON")" >&2
  exit 1
fi

OUT_TXT="$(render "$JSON")"
TOTAL=$(printf '%s' "$JSON" | jq '.items | length')

for i in 1 2; do
  NEXT=$(printf '%s' "$JSON" | jq -r '.nextCursor // empty')
  [ -z "$NEXT" ] && break
  JSON="$(fetch_url "${BASE}/items?mode=selected&window=${WINDOW}&limit=100&cursor=${NEXT}")"
  OUT_TXT="${OUT_TXT}\n$(render "$JSON")"
  TOTAL=$((TOTAL + $(printf '%s' "$JSON" | jq '.items | length')))
done

if [ -n "$OUT" ]; then
  mkdir -p "$(dirname "$OUT")"
  printf '%s\n' "$OUT_TXT" > "$OUT"
  echo "已写入: $OUT（共 ${TOTAL} 条，窗口 ${WINDOW}）"
else
  printf '%s\n' "$OUT_TXT"
  echo "共 ${TOTAL} 条，窗口 ${WINDOW}" >&2
fi
