#!/bin/sh
# print-a4.html을 가로 A4 PDF 한 장으로 출력한다.
#   sh export-a4-pdf.sh   →  ../../나이트 런 - 미래역량 A4.pdf
# 게임 화면은 play-and-capture.mjs로 직접 플레이하며 찍은 captures/08-boss-appears.png(보스 등장 장면)다.
# 일반 Chrome(--headless=new)은 이 PDF를 쓰지 못하고 멈춰서 Playwright의 chrome-headless-shell을 쓴다.
set -e
cd "$(dirname "$0")"
[ -f assets/knight-run-still.png ] || cp captures/08-boss-appears.png assets/knight-run-still.png
SHELL_BIN="${SHELL_BIN:-$(ls "$HOME"/Library/Caches/ms-playwright/chromium_headless_shell-*/*/chrome-headless-shell | tail -1)}"
OUT="../../나이트 런 - 미래역량 A4.pdf"
PROFILE="$(mktemp -d)"
perl -e 'alarm shift; exec @ARGV' 60 "$SHELL_BIN" --disable-gpu --user-data-dir="$PROFILE" --no-pdf-header-footer \
  --virtual-time-budget=5000 --print-to-pdf="$OUT" "file://$PWD/print-a4.html" 2>/dev/null
rm -rf "$PROFILE"
echo "OK $OUT"
