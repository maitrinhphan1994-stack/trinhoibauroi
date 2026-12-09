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

## Giữ đồng bộ giữa các máy

Trước khi làm:
```bash
git pull
```
Sau khi Claude sửa skill hoặc học thêm điều mới:
```bash
./sync-memory.sh && git add -A && git commit -m "Cập nhật skill/memory" && git push
```

Ghi chú: một số file trong `examples/` còn đường dẫn tuyệt đối của máy cũ (`/Users/mira/...`) — đó là ví dụ để Claude copy rồi sửa, không cần chạy nguyên.
