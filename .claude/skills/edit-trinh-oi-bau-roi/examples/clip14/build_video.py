import json, os, subprocess, sys
T = os.path.expanduser(os.environ.get("CLIP_DIR", "~/video-tools/tmp/clip14"))
SRC = "/Users/mira/Library/CloudStorage/OneDrive-SharedLibraries-OneDrive-Personal/6. Tiktok-Utube Project/2. Trinh Ơi Bầu Rồi - code/1-video-goc/14. Em bé cầu vồng"
OUT = sys.argv[1]; FF = os.path.expanduser("~/video-tools/bin/ffmpeg")
FILES = {"IMG_7416":"IMG_7416.MP4","IMG_7417":"IMG_7417.mov","IMG_7418":"IMG_7418.MP4","IMG_7419":"IMG_7419.mov",
         "IMG_7412":"IMG_7412.MP4","IMG_7420":"IMG_7420.MP4","IMG_7421":"IMG_7421.MP4","IMG_6995":"IMG_6995.MOV",
         "IMG_6978":"IMG_6978.mov","IMG_7401":"IMG_7401.MOV","US":"1791639105296-063360647006f2zl744jkrkn1tl.MP4"}
AOFF = {"IMG_7416":0.209,"IMG_7418":0.166,"IMG_7417":0.0,"IMG_7419":0.0}
HDR = {"IMG_6995","IMG_6978","IMG_7401"}
SP = 1.2; FADE = 0.3
tl = json.load(open(f"{T}/timeline2.json"))
UNTIL = [x for x in json.load(open(f"{T}/texts2.json")) if x["name"]=="s06"][0]["start"]
TOTAL = round(json.load(open(f"{T}/voice_total.json")) + 0.6, 3)
# visual per (piece id, index within piece) -> b-roll; None index = whole piece
BR = {
 ("A",None): {"f":"IMG_6995","s":6.6,"zoom":1.1,"y":0.45},
 ("C",0): {"f":"IMG_6978","s":1.0,"zoom":1.0,"y":0.3},
 ("C",1): {"f":"IMG_6978","s":1.0,"zoom":1.0,"y":0.3,"cont":True},
 ("C",2): {"f":"IMG_7401","s":17.5,"zoom":1.0,"y":0.5,"until":UNTIL},
 ("H1",None): {"f":"IMG_7401","s":58.5,"zoom":1.0,"y":0.5},
 ("H2",None): {"f":"IMG_7401","s":58.5,"zoom":1.0,"y":0.5,"cont":True},
 ("I2",None): {"f":"IMG_7412","s":1.4},
 ("J2",None): {"f":"IMG_7421","s":1.2,"zoom":1.25,"y":0.6},
 ("J3",None): {"f":"US","s":30.0},
 ("K",None): {"f":"US","s":30.0,"cont":True},
 ("L1",None): {"f":"IMG_7420","s":4.0},
 ("L2",None): {"f":"IMG_7420","s":4.0,"cont":True},
 ("L3",None): {"f":"US","s":805.0},
}
# special: within L2, "Mình nhả vía" (index>=2) -> 7412 leaning in
BR[("L2",2)] = {"f":"IMG_7412","s":19.6}; BR[("L2",3)] = {"f":"IMG_7412","s":19.6,"cont":True}
idx = {}; clips = []
for i, r in enumerate(tl):
    k = idx.get(r["id"], 0); idx[r["id"]] = k + 1
    t0 = r["t"]/SP; t1 = tl[i+1]["t"]/SP if i+1 < len(tl) else TOTAL
    br = BR.get((r["id"], k)) or BR.get((r["id"], None))
    if r["id"] == "C":
        S5 = [x for x in json.load(open(f"{T}/texts2.json")) if x["name"]=="s05"][0]["start"]
        br = {"f":"IMG_6978","s":24.6,"zoom":1.0,"y":0.3} if t0 < S5 - 0.05 else {"f":"IMG_7401","s":17.5,"zoom":1.0,"y":0.5,"until":UNTIL}
        if t0 >= UNTIL - 0.05: br = None
    if br:
        key = (br["f"], br["s"])
        if br.get("until") and t0 < br["until"] < t1:
            if clips and clips[-1].get("key") == key: clips[-1]["t1"] = br["until"]
            else: clips.append(dict(br, t0=t0, t1=br["until"], key=key, speed=1.0))
            clips.append({"f":r["f"],"s":r["a"]+AOFF[r["f"]]+(br["until"]-t0)*SP,"t0":br["until"],"t1":t1,"speed":SP,"sync":True})
            continue
        if clips and clips[-1].get("key") == key:
            clips[-1]["t1"] = t1; continue
        if br.get("cont") and clips and clips[-1]["f"] == br["f"]:
            clips[-1]["t1"] = t1; clips[-1]["key"] = key; continue
        clips.append(dict(br, t0=t0, t1=t1, key=key, speed=1.0))
    else:
        clips.append({"f":r["f"],"s":r["a"]+AOFF[r["f"]],"t0":t0,"t1":t1,"speed":SP,"sync":True})
groups = []
for c in clips:
    if groups and groups[-1][-1]["f"] == c["f"] and c.get("sync") and groups[-1][-1].get("sync"):
        groups[-1].append(c)
    else:
        groups.append([c])
for g in groups:  # zoom toggle on real jump cuts (>0.6s source jump)
    z = 0
    for k, c in enumerate(g):
        if not c.get("sync"): continue
        if k > 0:
            p = g[k-1]
            if c["s"] - (p["s"] + (p["t1"]-p["t0"])*SP) > 0.6: z ^= 1
        c["zoom"], c["y"] = (1.07, 0.1) if z else (1.0, 0.0)
def vf_for(c, d):
    f = c["f"]
    if f == "PHOTO":
        return None
    pre = "zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p," if f in HDR else ""
    sp = f"setpts=(PTS-STARTPTS)/{c['speed']}," if c["speed"] != 1 else "setpts=PTS-STARTPTS,"
    if f == "US":
        return pre + sp + "fps=30,crop=680:800:220:80,scale=1080:1270:flags=lanczos,pad=1080:1920:0:170:black,setsar=1,format=yuv420p"
    w, h = (1080,1920) if f in HDR else (1320,1760)
    kk = max(1080/w, 1920/h) * c.get("zoom",1.0)
    sw, sh = int(w*kk/2+.5)*2, int(h*kk/2+.5)*2
    cx, cy = int((sw-1080)*c.get("x",0.5)), int((sh-1920)*c.get("y",0.0))
    sharp = ",unsharp=5:5:0.9:5:5:0" if f in ("IMG_7416","IMG_7417","IMG_7418","IMG_7419","IMG_7420","IMG_7421") else ",unsharp=5:5:0.4:5:5:0"
    return pre + sp + f"fps=30,scale={sw}:{sh}:flags=lanczos,crop=1080:1920:{cx}:{cy}{sharp},setsar=1,format=yuv420p"
for gi, g in enumerate(groups):
    out = f"{T}/g2/g{gi:02d}.mp4"; last = gi == len(groups)-1
    if g[0]["f"] == "PHOTO":
        d = g[0]["t1"] - g[0]["t0"] + FADE
        fc = (f"[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=30:2,eq=brightness=-0.08[bg];"
              f"[0:v]crop=2200:1350:450:800,scale=w='trunc(1020*(1+0.04*t)/2)*2':h=-2:eval=frame:flags=lanczos[fg];"
              f"[bg][fg]overlay=x=(W-w)/2:y=760-h/2:eval=frame,fps=30,format=yuv420p,setsar=1")
        args = [FF,"-v","error","-y","-loop","1","-framerate","30","-t",f"{d:.3f}","-i",f"{T}/IMG_6969.jpg","-filter_complex",fc]
    else:
        args = [FF,"-v","error","-y"]; fc = []
        for k, c in enumerate(g):
            d = c["t1"] - c["t0"] + (FADE if (k == len(g)-1 and not last) else 0)
            args += ["-ss", f"{c['s']:.3f}", "-t", f"{d*c['speed']+0.1:.3f}", "-i", f"{SRC}/{FILES[c['f']]}"]
            fc.append(f"[{k}:v]{vf_for(c, d)},trim=duration={d:.3f},setpts=PTS-STARTPTS[v{k}]")
        fc.append("".join(f"[v{k}]" for k in range(len(g))) + f"concat=n={len(g)}:v=1:a=0")
        args += ["-filter_complex", ";".join(fc)]
    args += ["-an","-c:v","libx264","-preset","fast","-crf","12","-pix_fmt","yuv420p",out]
    subprocess.run(args, check=True)
    print(f"g{gi:02d} {g[0]['f']} {g[0]['t0']:.2f}-{g[-1]['t1']:.2f} n={len(g)}")
texts = json.load(open(f"{T}/texts2.json"))
args = [FF,"-v","error","-y"]
for gi in range(len(groups)): args += ["-i", f"{T}/g2/g{gi:02d}.mp4"]
n = len(groups); args += ["-i", f"{T}/voice2.wav"]
fc = []; prev = "0:v"
for gi in range(1, n):
    fc.append(f"[{prev}][{gi}:v]xfade=transition=fade:duration={FADE}:offset={groups[gi][0]['t0']:.3f}[x{gi}]"); prev = f"x{gi}"
for j, tx in enumerate(texts):
    args += ["-loop","1","-framerate","30","-t",f"{tx['dur']:.3f}","-i",f"{T}/txt2/{tx['name']}.png"]
    fi = tx.get("fadein", 0.12); fo = max(tx["dur"]-0.12, 0)
    fin = f"fade=t=in:st=0:d={fi}:alpha=1," if fi > 0.02 else ""
    fc.append(f"[{n+1+j}:v]format=rgba,{fin}fade=t=out:st={fo:.3f}:d=0.12:alpha=1,setpts=PTS-STARTPTS+{tx['start']:.3f}/TB[t{j}]")
    fc.append(f"[{prev}][t{j}]overlay=eof_action=pass[o{j}]"); prev = f"o{j}"
fc.append(f"[{prev}]format=yuv420p[vout]"); fc.append(f"[{n}:a]apad[aout]")
args += ["-filter_complex", ";\n".join(fc), "-map","[vout]","-map","[aout]","-t",str(TOTAL),
         "-c:v","libx264","-preset","slow","-crf","16","-profile:v","high","-pix_fmt","yuv420p",
         "-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709",
         "-movflags","+faststart","-c:a","aac","-b:a","192k", OUT]
subprocess.run(args, check=True)
