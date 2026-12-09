# Chữ kiểu meme: "cap" = chữ trắng trơn trên nền đen (caption trên đầu), "big" = chữ trắng đậm viền đen + bóng.
# Dùng: python meme_text.py <cap|big> <size> <cy> <out.png> "dòng 1\ndòng 2" [emoji-size emoji-x emoji-y emoji]
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H, CX = 1080, 1920, 510
style, SIZE, CY, out, text = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4], sys.argv[5].replace("\\n", "\n")
f = ImageFont.truetype("/System/Library/Fonts/SFNS.ttf", SIZE)
f.set_variation_by_name("Bold" if style == "big" else "Medium")
ef = ImageFont.truetype("/System/Library/Fonts/Apple Color Emoji.ttc", 160)


def emoji(ch, s):
    im = Image.new("RGBA", (220, 220), (0, 0, 0, 0)); ImageDraw.Draw(im).text((0, 0), ch, font=ef, embedded_color=True)
    im = im.crop(im.getbbox()); return im.resize((s, s), Image.LANCZOS)


def parts(ln):
    o, b = [], ""
    for ch in ln:
        if ord(ch) > 0x1F000:
            if b: o.append(("t", b)); b = ""
            o.append(("e", ch))
        elif ord(ch) == 0xFE0F: continue
        else: b += ch
    if b: o.append(("t", b))
    return o


d0 = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
ES = int(SIZE * 1.05)
wid = lambda ps: sum(d0.textlength(x, font=f) if k == "t" else ES + 8 for k, x in ps)
lines = text.split("\n"); lh = int(SIZE * 1.25); top = CY - lh * len(lines) // 2
img = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
d, ds, emos = ImageDraw.Draw(img), ImageDraw.Draw(sh), []
for i, ln in enumerate(lines):
    ps = parts(ln); x = CX - wid(ps) / 2; y = top + i * lh
    print(ln, int(wid(ps)))
    for k, v in ps:
        if k == "t":
            if style == "big":
                ds.text((x, y + 5), v, font=f, fill=(0, 0, 0, 190), stroke_width=9, stroke_fill=(0, 0, 0, 190))
                d.text((x, y), v, font=f, fill="white", stroke_width=6, stroke_fill="black")
            else:
                d.text((x, y), v, font=f, fill="white")
            x += d0.textlength(v, font=f)
        else:
            emos.append((emoji(v, ES), (int(x + 8), int(y + SIZE * 0.1)))); x += ES + 8
sh = sh.filter(ImageFilter.GaussianBlur(6)); img = Image.alpha_composite(sh, img)
for e, p in emos: img.alpha_composite(e, p)
if len(sys.argv) > 9:
    s = int(sys.argv[6]); img.alpha_composite(emoji(sys.argv[9], s), (int(sys.argv[7]), int(sys.argv[8])))
img.save(out)
