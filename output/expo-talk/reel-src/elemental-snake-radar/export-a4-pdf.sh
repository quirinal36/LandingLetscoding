#!/bin/sh
# print-a4.html을 가로 A4 PDF 한 장으로 출력한다.
#   sh export-a4-pdf.sh   →  ../../엘리멘탈 스네이크 - 미래역량 A4.pdf
# 게임 화면은 원본 녹화 26.8초(점수 6, 다음 원소는 질소) 정지 화면이다.
# 일반 Chrome(--headless=new)은 이 PDF를 쓰지 못하고 멈춰서 Playwright의 chrome-headless-shell을 쓴다.
set -e
cd "$(dirname "$0")"
[ -f assets/elemental-snake-still.png ] || ffmpeg -nostdin -v error -y -ss 26.8 -i ../../엘리멘탈스네이크.mp4 -frames:v 1 \
  -vf "crop=520:572:196:8,scale=-2:1200:flags=lanczos" assets/elemental-snake-still.png
SHELL_BIN="${SHELL_BIN:-$(ls "$HOME"/Library/Caches/ms-playwright/chromium_headless_shell-*/*/chrome-headless-shell | tail -1)}"
OUT="../../엘리멘탈 스네이크 - 미래역량 A4.pdf"
PROFILE="$(mktemp -d)"
perl -e 'alarm shift; exec @ARGV' 60 "$SHELL_BIN" --disable-gpu --user-data-dir="$PROFILE" --no-pdf-header-footer \
  --virtual-time-budget=5000 --print-to-pdf="$OUT" "file://$PWD/print-a4.html" 2>/dev/null
rm -rf "$PROFILE"
echo "OK $OUT"
