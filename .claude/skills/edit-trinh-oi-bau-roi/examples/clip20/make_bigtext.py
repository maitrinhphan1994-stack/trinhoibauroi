# Khối chữ trắng viền đen + emoji Apple (kiểu TikTok mẫu Mira gửi)
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H,CX=1080,1920,510
SIZE=int(sys.argv[2]); CY=int(sys.argv[3])
f=ImageFont.truetype("/System/Library/Fonts/SFNS.ttf",SIZE)
f.set_variation_by_name("Bold")
ef=ImageFont.truetype("/System/Library/Fonts/Apple Color Emoji.ttc",160)
def emoji(ch):
    im=Image.new("RGBA",(200,200),(0,0,0,0)); ImageDraw.Draw(im).text((0,0),ch,font=ef,embedded_color=True)
    im=im.crop(im.getbbox()); s=int(SIZE*1.05)
    return im.resize((s,s),Image.LANCZOS)
lines=open(sys.argv[1]).read().strip().split("\n")
GAP=0.55  # dòng trống = khoảng cách nửa dòng giữa 2 đoạn
EMO={"🥺","🥲","😮‍💨"}
def parts(ln):
    out=[];buf=""
    for ch in ln:
        if ch in EMO or ord(ch)>0x1F000:
            if buf: out.append(("t",buf)); buf=""
            out.append(("e",ch))
        else: buf+=ch
    if buf: out.append(("t",buf))
    return out
d0=ImageDraw.Draw(Image.new("RGBA",(10,10)))
def width(ps): return sum(d0.textlength(x,font=f) if k=="t" else SIZE*1.05 for k,x in ps)
lh=int(SIZE*1.22)
ys=[];y=0
for ln in lines:
    ys.append(y); y+=lh*(GAP if ln.strip()=="" else 1)
top=CY-int(y)//2
img=Image.new("RGBA",(W,H),(0,0,0,0)); sh=Image.new("RGBA",(W,H),(0,0,0,0))
ds=ImageDraw.Draw(sh); d=ImageDraw.Draw(img); emos=[]
for i,ln in enumerate(lines):
    if not ln.strip(): continue
    ps=parts(ln); x=CX-width(ps)/2; y=top+ys[i]
    for k,v in ps:
        if k=="t":
            ds.text((x,y+4),v,font=f,fill=(0,0,0,200),stroke_width=8,stroke_fill=(0,0,0,200))
            d.text((x,y),v,font=f,fill="white",stroke_width=5,stroke_fill="black")
            x+=d0.textlength(v,font=f)
        else:
            emos.append((emoji(v),(int(x),int(y+SIZE*0.12)))); x+=SIZE*1.05
    print(ln, int(width(ps)))
sh=sh.filter(ImageFilter.GaussianBlur(5)); img=Image.alpha_composite(sh,img)
for e,p in emos: img.alpha_composite(e,p)
img.save(sys.argv[4])
