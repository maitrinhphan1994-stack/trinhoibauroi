import json, os, subprocess, sys
T = os.path.expanduser("~/video-tools/tmp/clip18")
SRC = "/Users/mira/Library/CloudStorage/OneDrive-SharedLibraries-OneDrive-Personal/6. Tiktok-Utube Project/2. Trinh Ơi Bầu Rồi - code/1-video-goc/18. Đi khám thai"
FF = os.path.expanduser("~/video-tools/bin/ffmpeg")
TM = "zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p"
cfg = json.load(open(f"{T}/config.json"))
segs, FADE = cfg["segments"], cfg["fade"]
only = sys.argv[1:]
if only == ['merge']:
    segs_skip=True
  # build only given segment indexes (for testing)
for i, s in enumerate(segs):
    if only and (only==['merge'] or str(i) not in only): continue
    out = f"{T}/seg/s{i}.mp4"
    if s["file"].endswith(".PNG"):
        fc = (f"[0:v]crop=720:800:220:880,scale=w='trunc(1080*(1+0.03*t)/2)*2':h=-2:eval=frame:flags=lanczos[fg];"
              f"color=black:s=1080x1920:r=30[bg];[bg][fg]overlay=x=(W-w)/2:y=780-h/2:eval=frame:shortest=1,fps=30,format=yuv420p,setsar=1")
        args = [FF,"-v","error","-y","-loop","1","-framerate","30","-t",str(s["dur"]),"-i",f"{SRC}/{s['file']}",
                "-filter_complex",fc,"-t",str(s["dur"])]
    else:
        z = s.get("zoom",1.0); sw, sh = int(1080*z/2+.5)*2, int(1920*z/2+.5)*2
        cx, cy = int((sw-1080)*s.get("x",0.5)), int((sh-1920)*s.get("y",0.0))
        vf = f"{TM},fps=30,scale={sw}:{sh}:flags=lanczos,crop=1080:1920:{cx}:{cy},unsharp=5:5:0.6:5:5:0,setsar=1"
        if s.get("blur"):  # che dòng tên bệnh nhân trên màn hình siêu âm
            bx, by, bw, bh = s["blur"]
            fc = f"[0:v]{vf},split[a][b];[b]crop={bw}:{bh}:{bx}:{by},boxblur=12:3[bb];[a][bb]overlay={bx}:{by},format=yuv420p"
        else:
            fc = f"[0:v]{vf},format=yuv420p"
        args = [FF,"-v","error","-y","-ss",str(s["start"]),"-t",str(s["dur"]),"-i",f"{SRC}/{s['file']}","-filter_complex",fc]
    args += ["-an","-c:v","libx264","-preset","fast","-crf","12",out]
    subprocess.run(args, check=True); print("seg", i, s["file"])
if only and only!=['merge']: sys.exit()
# ghép hình
starts, t = [], 0.0
for i, s in enumerate(segs):
    starts.append(t); t += s["dur"] - FADE
total = round(t + FADE, 3)
args = [FF,"-v","error","-y"]
for i in range(len(segs)): args += ["-i", f"{T}/seg/s{i}.mp4"]
n = len(segs); args += ["-i", f"{T}/audio_mix.wav"]
fc, prev = [], "0:v"
for i in range(1, n):
    fc.append(f"[{prev}][{i}:v]xfade=transition=fade:duration={FADE}:offset={starts[i]:.3f}[x{i}]"); prev = f"x{i}"
for j, tx in enumerate(cfg["texts"]):
    args += ["-loop","1","-framerate","30","-t",f"{tx['dur']:.3f}","-i",f"{T}/txt/{tx['name']}.png"]
    fi = tx.get("fadein", 0.2); fo = max(tx["dur"]-0.2, 0)
    fin = f"fade=t=in:st=0:d={fi}:alpha=1," if fi > 0.02 else ""
    fc.append(f"[{n+1+j}:v]format=rgba,{fin}fade=t=out:st={fo:.3f}:d=0.2:alpha=1,setpts=PTS-STARTPTS+{tx['start']:.3f}/TB[t{j}]")
    fc.append(f"[{prev}][t{j}]overlay=eof_action=pass[o{j}]"); prev = f"o{j}"
fc.append(f"[{prev}]format=yuv420p[vout]")
args += ["-filter_complex",";\n".join(fc),"-map","[vout]","-map",f"{n}:a","-t",str(total),
         "-c:v","libx264","-preset","slow","-crf","16","-profile:v","high","-pix_fmt","yuv420p",
         "-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709",
         "-movflags","+faststart","-c:a","aac","-b:a","192k",cfg["output"]]
subprocess.run(args, check=True); print("xong", total)
