"""Ghép GIỌNG NÓI từ nhiều lần thu: chọn câu, cắt ngập ngừng/kéo dài chữ/khoảng lặng.
Chạy: ~/video-tools/whisper-venv/bin/python build_voice.py ~/video-tools/tmp/clip<số>
Cần trong thư mục làm việc:
  audio/<IMG>.wav    16 kHz mono (tách bằng ffmpeg -vn -ac 1 -ar 16000) — để đo to/nhỏ
  a48/<IMG>.wav      48 kHz mono đã lọc tạp âm: -af "highpass=f=80,afftdn=nr=14:nf=-40:tn=1"
  transcript2.json   {"IMG_xxxx": [[ [start,end,chữ,p], ...], ...]}  (gộp output transcribe.py --fillers của từng file)
  pieces.json        [{"id","f","a","b","gap2", "nocut"?, "drop"?:[[a,b]]}]  — a/b theo giờ của audio/*.wav
Ra: voice2_raw.wav (chưa tăng tốc) + timeline2.json (mỗi khúc: file, a, b, t = giờ trên bản ghép CHƯA tăng tốc).
Sau đó: ffmpeg -i voice2_raw.wav -af "atempo=1.2,loudnorm=I=-14:TP=-1.5:LRA=9" -ar 48000 voice2.wav
Quy tắc cắt: mỗi chữ chỉ giữ tối đa 0,34s/âm tiết + 0,12s (bỏ phần kéo dài "ờ"); khoảng lặng ≥0,15s trong câu bị cắt;
giữa các khúc trong câu chèn 0,07s, cuối câu dùng gap2.
"""
import json, wave, numpy as np, os, re, sys
T = os.path.expanduser(sys.argv[1])  # thư mục làm việc ~/video-tools/tmp/clip<số>
P = json.load(open(f"{T}/pieces.json"))
TR = json.load(open(f"{T}/transcript2.json"))
WORDS = {f: [w for seg in v for w in seg] for f, v in TR.items()}
def load(p):
    w = wave.open(p); return np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32), w.getframerate()
VM = {}
def vmask(f):
    if f not in VM:
        x, sr = load(f"{T}/audio/{f}.wav"); hop = int(sr*0.01); n = len(x)//hop
        db = 20*np.log10(np.sqrt((x[:n*hop].reshape(n,hop)**2).mean(1))+1e-6)
        VM[f] = db > np.percentile(db,10)+12
    return VM[f]
def syl(w):
    w = w.strip(".,!?…").lower()
    if w in ("20",): return 2
    if w in ("32",): return 3
    if w in ("comment",): return 2
    if w.isdigit(): return 1
    return 1
SR = 48000; GAP_IN = 0.07
out=[]; tl=[]; t=0.0
for p in P:
    v = vmask(p["f"])
    ws = [w for w in WORDS[p["f"]] if w[1] > p["a"]+0.08 and w[0] < p["b"]-0.08]
    keep = []
    for k,(s,e,txt,_) in enumerate(ws):
        s = max(s, p["a"]); e = min(e, p["b"])
        fs, fe = int(s/0.01), int(e/0.01)
        idx = np.where(v[fs:fe])[0]
        if len(idx) == 0:
            vs, ve = s, e
        else:
            vs, ve = (fs+idx[0])*0.01, (fs+idx[-1]+1)*0.01
            i0 = fs+idx[0]; lim = max(int(p["a"]/0.01), i0-30)
            while i0-1 >= lim and v[i0-1]: i0 -= 1
            vs = i0*0.01
        mx = 0.34*syl(txt) + 0.12
        if ve - vs > mx: ve = vs + mx
        keep.append([max(vs-0.03, p['a']), ve+0.03, txt])
    if p.get("nocut"):
        keep = [[p["a"], p["b"], " ".join(k[2] for k in keep)]]
    # merge words that are close
    merged=[]
    for a,b,txt in keep:
        if any(d0<=a<=d1 for d0,d1 in p.get("drop",[])): continue
        if merged and a - merged[-1][1] < 0.10:
            merged[-1][1] = max(merged[-1][1], b); merged[-1][2] += " "+txt
        else:
            merged.append([a,b,txt])
    # split chunks at internal silences >= 0.15s
    split=[]
    for a,b,txt in merged:
        fa, fb = int(a/0.01), int(b/0.01); seg = v[fa:fb]; cur = a; i = 0
        while i < len(seg):
            if not seg[i]:
                j = i
                while j < len(seg) and not seg[j]: j += 1
                if j - i >= 15 and i > 0 and j < len(seg):
                    split.append([cur, (fa+i)*0.01+0.03, txt]); cur = (fa+j)*0.01-0.03
                i = j
            else: i += 1
        split.append([cur, b, txt])
    merged = split
    x, sr = load(f"{T}/a48/{p['f']}.wav")
    for j,(a,b,txt) in enumerate(merged):
        y = x[int(a*SR):int(b*SR)].copy(); fl=int(0.012*SR)
        y[:fl]*=np.linspace(0,1,fl); y[-fl:]*=np.linspace(1,0,fl)
        out.append(y); tl.append({"id":p["id"],"f":p["f"],"a":round(a,3),"b":round(b,3),"t":round(t,3),"txt":txt})
        t += b-a
        g = GAP_IN if j < len(merged)-1 else p["gap2"]
        out.append(np.zeros(int(g*SR),np.float32)); t += g
y = np.concatenate(out)
w = wave.open(f"{T}/voice2_raw.wav","wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes(np.clip(y,-32768,32767).astype(np.int16).tobytes()); w.close()
json.dump(tl, open(f"{T}/timeline2.json","w"), ensure_ascii=False, indent=0)
for r in tl: print(r["id"], r["a"], r["b"], round(r["t"],2), r["txt"])
print("total", round(t,2))
