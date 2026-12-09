#!/bin/bash
# Cài môi trường dựng clip "Trinh Ơi Bầu Rồi" trên một máy Mac mới.
# Chạy từ thư mục repo:  bash setup.sh
#   - tải uv + ffmpeg/ffprobe + gh vào ~/video-tools/bin, đăng nhập GitHub
#   - tạo ~/video-tools/whisper-venv (faster-whisper) và analysis-venv (librosa…)
#   - nối skill vào ~/.claude/skills (symlink -> sửa ở repo là máy dùng luôn)
#   - chép memory vào ~/.claude/projects/<thư mục repo>/memory
set -euo pipefail
REPO="$(cd "$(dirname "$0")" && pwd)"
VT="$HOME/video-tools"
mkdir -p "$VT/bin" "$VT/tmp" "$HOME/.claude/skills"

# 1. uv
if [ ! -x "$VT/bin/uv" ]; then
  echo "→ Cài uv"
  curl -LsSf https://astral.sh/uv/install.sh | env UV_INSTALL_DIR="$VT/bin" UV_NO_MODIFY_PATH=1 sh
fi
UV="$VT/bin/uv"
export UV_PYTHON_INSTALL_DIR="$VT/python"

# 2. ffmpeg / ffprobe (bản tĩnh cho Mac Apple Silicon, martin-riedl.de)
for t in ffmpeg ffprobe; do
  if [ ! -x "$VT/bin/$t" ]; then
    echo "→ Tải $t"
    tmp="$(mktemp -d)"
    url="$(curl -sL https://ffmpeg.martin-riedl.de/ | grep -oE "/download/macos/arm64/[0-9]+_[0-9.]+/$t\.zip" | head -1)"
    [ -n "$url" ] || { echo "Không tìm thấy link $t — tải tay ở https://ffmpeg.martin-riedl.de"; exit 1; }
    curl -L -o "$tmp/$t.zip" "https://ffmpeg.martin-riedl.de$url"
    unzip -q -o "$tmp/$t.zip" -d "$tmp" && mv "$tmp/$t" "$VT/bin/$t" && chmod +x "$VT/bin/$t"
    xattr -d com.apple.quarantine "$VT/bin/$t" 2>/dev/null || true
    rm -rf "$tmp"
  fi
done

# 2b. GitHub CLI (gh) + đăng nhập, để git push/pull không hỏi mật khẩu
if [ ! -x "$VT/bin/gh" ]; then
  echo "→ Tải GitHub CLI (gh)"
  tmp="$(mktemp -d)"
  url="$(curl -s https://api.github.com/repos/cli/cli/releases/latest | grep -oE 'https://[^"]*macOS_arm64\.zip' | head -1)"
  [ -n "$url" ] || { echo "Không tìm thấy link gh — tải tay ở https://cli.github.com"; exit 1; }
  curl -sSL -o "$tmp/gh.zip" "$url"
  unzip -q -o "$tmp/gh.zip" -d "$tmp" && cp "$tmp"/*/bin/gh "$VT/bin/gh" && chmod +x "$VT/bin/gh"
  xattr -d com.apple.quarantine "$VT/bin/gh" 2>/dev/null || true
  rm -rf "$tmp"
fi
if ! "$VT/bin/gh" auth status -h github.com >/dev/null 2>&1; then
  echo "→ Đăng nhập GitHub: mã 8 ký tự hiện bên dưới (đã chép vào clipboard)."
  echo "  Mở https://github.com/login/device, dán mã, bấm Authorize — script tự chạy tiếp."
  "$VT/bin/gh" auth login --hostname github.com --git-protocol https --web --skip-ssh-key < /dev/null
fi
"$VT/bin/gh" auth setup-git

# 3. Môi trường Python
if [ ! -x "$VT/whisper-venv/bin/python" ]; then
  echo "→ Tạo whisper-venv"
  "$UV" venv -q --python 3.12 "$VT/whisper-venv"
  "$UV" pip install -q --python "$VT/whisper-venv/bin/python" faster-whisper numpy scipy soundfile
fi
if [ ! -x "$VT/analysis-venv/bin/python" ]; then
  echo "→ Tạo analysis-venv"
  "$UV" venv -q --python 3.12 "$VT/analysis-venv"
  "$UV" pip install -q --python "$VT/analysis-venv/bin/python" librosa numpy scipy soundfile pillow
fi

# 4. Skill: symlink về repo
SK="$HOME/.claude/skills/edit-trinh-oi-bau-roi"
if [ -e "$SK" ] && [ ! -L "$SK" ]; then
  mkdir -p "$HOME/.claude/skills-backup"
  mv "$SK" "$HOME/.claude/skills-backup/edit-trinh-oi-bau-roi-$(date +%Y%m%d%H%M%S)"
  echo "→ Đã cất skill cũ sang ~/.claude/skills-backup/"
fi
ln -sfn "$REPO/.claude/skills/edit-trinh-oi-bau-roi" "$SK"
echo "→ Skill: $SK -> repo"

# 5. Memory: Claude Code đặt tên thư mục theo đường dẫn (ký tự lạ -> '-')
ENC="$(printf '%s' "$REPO" | perl -CSA -MUnicode::Normalize -ne 'print NFC($_) =~ s/[^A-Za-z0-9]/-/gr')"
MEM="$HOME/.claude/projects/$ENC/memory"
mkdir -p "$MEM"
cp -n "$REPO"/memory/*.md "$MEM"/ 2>/dev/null || true
cp "$REPO/memory/MEMORY.md" "$MEM/MEMORY.md"
echo "→ Memory chép vào $MEM"

mkdir -p "$REPO/1-video-goc"
echo "Xong. Mở thư mục repo trong Claude Code và nói \"Edit Trinh oi bau roi\"."
