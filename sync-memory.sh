#!/bin/bash
# Gom memory Claude của máy này về repo (chạy trước khi commit), để máy khác pull về.
set -euo pipefail
REPO="$(cd "$(dirname "$0")" && pwd)"
ENC="$(printf '%s' "$REPO" | perl -CSA -MUnicode::Normalize -ne 'print NFC($_) =~ s/[^A-Za-z0-9]/-/gr')"
MEM="$HOME/.claude/projects/$ENC/memory"
[ -d "$MEM" ] || { echo "Chưa có memory ở $MEM"; exit 0; }
cp "$MEM"/*.md "$REPO/memory/"
echo "Đã chép memory từ $MEM về repo/memory. Xem lại MEMORY.md rồi commit."
