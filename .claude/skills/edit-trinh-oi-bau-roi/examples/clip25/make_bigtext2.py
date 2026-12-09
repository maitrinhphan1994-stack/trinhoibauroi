# Khối chữ cố định suốt clip (như clip20/make_bigtext.py) + [[...]] = chữ vàng to hơn để làm nổi bật (mặc định x1.2) + emoji Apple
# Chạy: uv run --with pillow python -I make_bigtext2.py text.txt <size> <cy> out.png [BIG]
import sys, re
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H,CX=1080,1920,510
SIZE=int(sys.argv[2]); CY=int(sys.argv[3]); BIG=float(sys.argv[5]) if len(sys.argv)>5 else 1.2  # Mira: x1.5 to quá, x1.2 vừa
def fnt(s):
    f=ImageFont.truetype("/System/Library/Fonts/SFNS.ttf",s); f.set_variation_by_name("Bold"); return f
f=fnt(SIZE); fb=fnt(int(SIZE*BIG))
ef=ImageFont.truetype("/System/Library/Fonts/Apple Color Emoji.ttc",160)
def emoji(ch):
    im=Image.new("RGBA",(200,200),(0,0,0,0)); ImageDraw.Draw(im).text((0,0),ch,font=ef,embedded_color=True)
    im=im.crop(im.getbbox()); s=int(SIZE*1.05)
    return im.resize((s,s),Image.LANCZOS)
lines=open(sys.argv[1]).read().strip().split("\n")
GAP=0.55
def parts(ln):
    out=[]
    for i,seg in enumerate(re.split(r"\[\[|\]\]",ln)):
        if i%2: out.append(("b",seg)); continue
        buf=""
        for ch in seg:
            if ord(ch)>0x1F000:
                if buf: out.append(("t",buf)); buf=""
                out.append(("e",ch))
            else: buf+=ch
        if buf: out.append(("t",buf))
    return out
d0=ImageDraw.Draw(Image.new("RGBA",(10,10)))
def w1(k,v): return d0.textlength(v,font=f) if k=="t" else d0.textlength(v,font=fb) if k=="b" else SIZE*1.05
lh=int(SIZE*1.22); lhb=int(SIZE*BIG*1.12)
ys=[];hs=[];y=0
for ln in lines:
    h=lh*GAP if ln.strip()=="" else (lhb if "[[" in ln else lh)
    ys.append(y); hs.append(h); y+=h
top=CY-int(y)//2
img=Image.new("RGBA",(W,H),(0,0,0,0)); sh=Image.new("RGBA",(W,H),(0,0,0,0))
ds=ImageDraw.Draw(sh); d=ImageDraw.Draw(img); emos=[]
for i,ln in enumerate(lines):
    if not ln.strip(): continue
    ps=parts(ln); x=CX-sum(w1(*p) for p in ps)/2; yb=top+ys[i]+hs[i]-lh  # căn đáy dòng
    for k,v in ps:
        if k=="e":
            emos.append((emoji(v),(int(x),int(yb+SIZE*0.12)))); x+=SIZE*1.05; continue
        ff,col,st=(fb,(255,222,40),7) if k=="b" else (f,"white",5)
        # căn chân chữ: chữ to dịch lên theo chênh lệch baseline
        yy=yb-(fb.getmetrics()[0]-f.getmetrics()[0]) if k=="b" else yb
        ds.text((x,yy+4),v,font=ff,fill=(0,0,0,200),stroke_width=st+3,stroke_fill=(0,0,0,200))
        d.text((x,yy),v,font=ff,fill=col,stroke_width=st,stroke_fill="black")
        x+=w1(k,v)
    print(ln, int(sum(w1(*p) for p in ps)))
sh=sh.filter(ImageFilter.GaussianBlur(5)); img=Image.alpha_composite(sh,img)
for e,p in emos: img.alpha_composite(e,p)
img.save(sys.argv[4])
