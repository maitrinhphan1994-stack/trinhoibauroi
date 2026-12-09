#!/bin/bash
# Tự đồng bộ repo Trinh Ơi Bầu Rồi với GitHub. Claude Code gọi tự động qua hook
# (.claude/settings.json): mở phiên -> "pull", xong mỗi lượt -> "push".
#   pull : gom memory máy này, kéo bản mới từ GitHub, chép memory mới về máy
#   push : như pull, rồi commit + đẩy mọi thay đổi (skill, memory, script) lên GitHub
# Chạy tay cũng được:  ./auto-sync.sh push
MODE="${1:-push}"
REPO="$(cd "$(dirname "$0")" && pwd)"
cd "$REPO" || exit 0
LOG="$REPO/.git/auto-sync.log"
LOCK="$REPO/.git/auto-sync.lock"
[ -d .git ] || exit 0
# Chỉ 1 lần chạy cùng lúc
if ! mkdir "$LOCK" 2>/dev/null; then
  # khoá cũ quá 10 phút thì bỏ
  if [ -n "$(find "$LOCK" -maxdepth 0 -mmin +10 2>/dev/null)" ]; then rmdir "$LOCK"; mkdir "$LOCK" || exit 0; else exit 0; fi
fi
trap 'rmdir "$LOCK" 2>/dev/null' EXIT
exec 3>&1 >>"$LOG" 2>&1
echo "=== $(date '+%F %T') $MODE ($(hostname -s))"
export GIT_TERMINAL_PROMPT=0
GITC=(git -c user.name="Trinh Oi Bau Roi auto-sync" -c user.email="366779467+maitrinhphan1994-stack@users.noreply.github.com")

ENC="$(printf '%s' "$REPO" | perl -CSA -MUnicode::Normalize -ne 'print NFC($_) =~ s/[^A-Za-z0-9]/-/gr')"
MEM="$HOME/.claude/projects/$ENC/memory"

# 1. Memory máy này -> repo (chỉ file mới hơn)
if [ -d "$MEM" ]; then
  for f in "$MEM"/*.md; do
    [ -e "$f" ] || continue
    b="$(basename "$f")"
    if [ ! -e "memory/$b" ] || [ "$f" -nt "memory/$b" ]; then cp -p "$f" "memory/$b"; fi
  done
fi

# 2. Commit thay đổi của máy này
git add -A
if ! git diff --cached --quiet; then
  CHANGED="$(git diff --cached --name-only | sed 's#.*/##' | sort -u | head -5 | paste -sd, -)"
  "${GITC[@]}" commit -q -m "Tự đồng bộ từ $(hostname -s): $CHANGED"
fi

# 3. Kéo bản mới (rebase); xung đột thì huỷ và báo
if ! git pull -q --rebase --autostash origin main; then
  git rebase --abort 2>/dev/null
  echo "!! Xung đột khi pull — cần xử lý tay"
  echo '{"systemMessage":"auto-sync: GitHub có thay đổi xung đột với máy này, chưa đồng bộ được. Nhờ Claude xem .git/auto-sync.log."}' >&3 2>/dev/null
  exit 0
fi

# 4. Đẩy lên (chỉ ở chế độ push, hoặc khi pull mà máy đang có commit chưa đẩy)
if [ "$(git rev-list --count origin/main..HEAD 2>/dev/null)" != "0" ]; then
  git push -q origin main && echo "-> đã push"
fi

# 5. Memory repo -> máy này (nhận ghi nhớ từ máy khác)
mkdir -p "$MEM"
for f in memory/*.md; do
  b="$(basename "$f")"
  if [ ! -e "$MEM/$b" ] || [ "$f" -nt "$MEM/$b" ]; then cp -p "$f" "$MEM/$b"; fi
done
echo "ok"
