# Trinh Ơi Bầu Rồi — bộ công cụ dựng clip

Kênh TikTok/Shorts mẹ bầu **Trinh Ơi Bầu Rồi**. Repo này giữ những thứ để Claude Code dựng clip giống nhau trên mọi máy:

| Thư mục | Nội dung |
|---|---|
| `.claude/skills/edit-trinh-oi-bau-roi/` | Skill "Edit Trinh oi bau roi": `SKILL.md` (quy trình, phong cách, bài học từng clip), `scripts/` (render, chữ, giọng kể, nhạc), `examples/` (config/script các clip đã làm) |
| `memory/` | Ghi nhớ của Claude về sở thích của Mira (không thu nhỏ hình, không tự soạn nhạc…) |
| `setup.sh` | Cài môi trường trên máy mới |
| `sync-memory.sh` | Gom memory mới của máy này về repo |

**Không có trong repo:** video gốc/video xuất (`1-video-goc/`, `*.mp4`, `*.mov`…) — vẫn để trên OneDrive.

## Máy mới (Mac Apple Silicon)

```bash
git clone https://github.com/maitrinhphan1994-stack/trinhoibauroi.git "2. Trinh Ơi Bầu Rồi - code"
cd "2. Trinh Ơi Bầu Rồi - code"
bash setup.sh
```

`setup.sh` tạo `~/video-tools/` (uv, ffmpeg, ffprobe, gh, `whisper-venv`, `analysis-venv`), đăng nhập GitHub (mở https://github.com/login/device, dán mã script in ra, bấm Authorize), nối skill vào `~/.claude/skills/` bằng symlink, và chép memory vào thư mục project của Claude. Sau đó bỏ video vào `1-video-goc/<số>. <chủ đề>/` (hoặc clone repo ngay trong thư mục OneDrive đã có video) và nói với Claude: **"Edit Trinh oi bau roi, làm clip số X"**.

Font chữ dùng font hệ thống macOS (`/System/Library/Fonts/SFNS.ttf`), nên cần máy Mac.

## Tự đồng bộ giữa các máy

Không cần làm tay. Khi mở thư mục repo trong Claude Code, hook trong `.claude/settings.json` sẽ chạy `auto-sync.sh`:

- **Mở phiên mới** → kéo bản mới nhất từ GitHub (skill, memory của máy khác) về máy này.
- **Claude làm xong mỗi lượt** → gom memory của máy này, commit mọi thay đổi trong repo rồi đẩy lên GitHub (chạy ngầm).

Nhật ký ở `.git/auto-sync.log`. Nếu hai máy sửa cùng một chỗ cùng lúc (xung đột), script dừng và báo; nhờ Claude xem log để gộp tay.

Chạy tay khi cần: `./auto-sync.sh push`

Lần đầu mở repo trên máy mới, Claude Code sẽ hỏi có tin thư mục này không: chọn tin thì hook mới chạy.

Ghi chú: một số file trong `examples/` còn đường dẫn tuyệt đối của máy cũ (`/Users/mira/...`) — đó là ví dụ để Claude copy rồi sửa, không cần chạy nguyên.
