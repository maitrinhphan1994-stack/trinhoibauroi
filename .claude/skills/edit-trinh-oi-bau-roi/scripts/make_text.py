"""Tạo lớp chữ PNG trong suốt 1080x1920 cho video (chữ tiếng Việt, font SF Pro Bold).

Chạy:  ~/video-tools/bin/uv run -q --with pillow python -I make_text.py config.json <thư-mục-png>
Đọc mục "texts" trong config.json. Mỗi chữ:
  {"name": "h1", "style": "box_white" | "box_pink" | "shadow", "text": "...", "size": 72, "cy": 1250}
  - "\n" trong text = xuống dòng bắt buộc. cy = toạ độ y tâm khối chữ.
  - Vùng an toàn TikTok: y 250–1450, x 60–960 (tâm x mặc định 510, lệch trái tránh cột nút).
"""
import json, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1080, 1920
CX = 510  # lệch trái 30px so với giữa để tránh cột nút bên phải


def font(size):
    f = ImageFont.truetype("/System/Library/Fonts/SFNS.ttf", size)
    try:
        f.set_variation_by_name("Bold")
    except Exception:
        pass
    return f


def wrap(draw, text, f, maxw):
    lines = []
    for para in text.split("\n"):
        cur = ""
        for w in para.split(" "):
            t = (cur + " " + w).strip()
            if draw.textlength(t, font=f) <= maxw:
                cur = t
            else:
                lines.append(cur)
                cur = w
        lines.append(cur)
    return lines


def box_style(text, size, cy, fg, bg, maxw=880):
    """Kiểu TikTok: mỗi dòng 1 hộp bo góc (dùng cho hook)."""
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    f = font(size)
    lines = wrap(d, text, f, maxw)
    lh = int(size * 1.32)
    padx, pady = 26, 12
    top = cy - len(lines) * lh // 2
    for i, ln in enumerate(lines):
        tw = d.textlength(ln, font=f)
        y = top + i * lh
        d.rounded_rectangle([CX - tw / 2 - padx, y - pady + 4, CX + tw / 2 + padx, y + lh - pady + 2], radius=18, fill=bg)
    for i, ln in enumerate(lines):
        tw = d.textlength(ln, font=f)
        d.text((CX - tw / 2, top + i * lh), ln, font=f, fill=fg)
    return img, lines


def shadow_style(text, size, cy, maxw=840):
    """Chữ trắng viền đen + bóng mờ (dùng cho các câu kể chuyện)."""
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    f = font(size)
    lines = wrap(d, text, f, maxw)
    lh = int(size * 1.25)
    top = cy - len(lines) * lh // 2
    sh = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ds = ImageDraw.Draw(sh)
    for i, ln in enumerate(lines):
        tw = d.textlength(ln, font=f)
        ds.text((CX - tw / 2, top + i * lh + 3), ln, font=f, fill=(0, 0, 0, 230), stroke_width=7, stroke_fill=(0, 0, 0, 230))
    sh = sh.filter(ImageFilter.GaussianBlur(6))
    img = Image.alpha_composite(sh, img)
    d = ImageDraw.Draw(img)
    for i, ln in enumerate(lines):
        tw = d.textlength(ln, font=f)
        d.text((CX - tw / 2, top + i * lh), ln, font=f, fill="white", stroke_width=3, stroke_fill=(0, 0, 0, 255))
    return img, lines


cfg = json.load(open(sys.argv[1]))
out = sys.argv[2]
for t in cfg["texts"]:
    st = t.get("style", "shadow")
    if st == "box_white":
        img, lines = box_style(t["text"], t["size"], t["cy"], "black", (255, 255, 255, 245))
    elif st == "box_pink":
        img, lines = box_style(t["text"], t["size"], t["cy"], "white", (226, 64, 110, 240))
    else:
        img, lines = shadow_style(t["text"], t["size"], t["cy"])
    img.save(f"{out}/{t['name']}.png")
    warn = "  <-- KIỂM TRA: có dòng chỉ 1 chữ lẻ" if any(len(l.split()) == 1 for l in lines) and len(lines) > 1 else ""
    print(f"{t['name']}: {len(lines)} dòng {lines}{warn}")
