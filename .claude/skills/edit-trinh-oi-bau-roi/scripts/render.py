"""Dựng video 9:16 từ config.json: ghép các đoạn bằng chuyển cảnh mờ dần + phủ lớp chữ PNG.

Chạy:  python3 render.py config.json <thư-mục-png> [--plan]
  --plan : chỉ in mốc thời gian của từng đoạn (để canh giờ chữ), không dựng.

config.json (xem examples/clip8.json):
  source_dir   thư mục video gốc
  output       file thành phẩm (bản KHÔNG nhạc, giữ tiếng gốc)
  segments     [{file, start, dur, zoom=1.0, x=0.5, y=0.0}]
               zoom>1 = phóng to (punch-in); x/y = vị trí khung cắt (0 = trái/trên, 0.5 = giữa, 1 = phải/dưới)
  transitions  độ dài chuyển mờ giữa các đoạn (giây), số lượng = số đoạn - 1
  texts        [{name, start, dur, fadein}]   (thời gian tính theo video thành phẩm)
"""
import json, subprocess, sys, os

FF = os.path.expanduser("~/video-tools/bin/ffmpeg")
FP = os.path.expanduser("~/video-tools/bin/ffprobe")
cfg = json.load(open(sys.argv[1]))
txtdir = sys.argv[2]
segs, trans = cfg["segments"], cfg["transitions"]
assert len(trans) == len(segs) - 1, "transitions phải ít hơn segments 1 phần tử"


def probe(path):
    out = subprocess.run([FP, "-v", "error", "-select_streams", "v:0", "-show_entries",
                          "stream=width,height,pix_fmt:stream_side_data=rotation", "-of", "json", path],
                         capture_output=True, text=True).stdout
    s = json.loads(out)["streams"][0]
    w, h = s["width"], s["height"]
    rot = 0
    for sd in s.get("side_data_list", []):
        rot = int(sd.get("rotation", 0))
    if abs(rot) == 90:
        w, h = h, w
    return w, h, s.get("pix_fmt", "").startswith("yuvj")


# mốc thời gian
starts, t = [], 0.0
for i, s in enumerate(segs):
    starts.append(t)
    t += s["dur"] - (trans[i] if i < len(trans) else 0)
total = round(t, 3)
for i, s in enumerate(segs):
    end = starts[i] + s["dur"]
    print(f"Đoạn {i+1}: {starts[i]:.2f}s → {end:.2f}s  ({s['file']} từ {s['start']}s)")
print(f"Tổng: {total}s")
if "--plan" in sys.argv:
    sys.exit()

args = [FF, "-v", "error", "-y"]
fc = []
for i, s in enumerate(segs):
    path = os.path.join(cfg["source_dir"], s["file"])
    args += ["-ss", str(s["start"]), "-t", str(s["dur"]), "-i", path]
    w, h, full = probe(path)
    k = max(1080 / w, 1920 / h) * s.get("zoom", 1.0)
    sw, sh = int(w * k / 2 + 0.5) * 2, int(h * k / 2 + 0.5) * 2
    cx, cy = int((sw - 1080) * s.get("x", 0.5)), int((sh - 1920) * s.get("y", 0.0))
    rng = ":in_range=full:out_range=tv" if full else ""
    fc.append(f"[{i}:v]fps=30,scale={sw}:{sh}:flags=lanczos{rng},crop=1080:1920:{cx}:{cy},"
              f"setsar=1,format=yuv420p,settb=1/30[v{i}]")
    fc.append(f"[{i}:a]aresample=48000[a{i}]")

# chuyển mờ hình + tiếng
prev_v, prev_a, acc = "v0", "a0", segs[0]["dur"]
for i in range(1, len(segs)):
    d = trans[i - 1]
    fc.append(f"[{prev_v}][v{i}]xfade=transition=fade:duration={d}:offset={acc - d:.3f}[x{i}]")
    fc.append(f"[{prev_a}][a{i}]acrossfade=d={d}[y{i}]")
    prev_v, prev_a = f"x{i}", f"y{i}"
    acc = acc - d + segs[i]["dur"]

# lớp chữ: hiện/mờ nhẹ
n = len(segs)
for j, tx in enumerate(cfg["texts"]):
    args += ["-loop", "1", "-framerate", "30", "-t", str(tx["dur"]), "-i", os.path.join(txtdir, tx["name"] + ".png")]
    fi, fo = tx.get("fadein", 0.25), max(tx["dur"] - 0.25, 0)
    fin = f"fade=t=in:st=0:d={fi}:alpha=1," if fi > 0.02 else ""  # fadein 0 = hiện đủ chữ ngay frame 0 (hook)
    fc.append(f"[{n+j}:v]format=rgba,{fin}fade=t=out:st={fo:.3f}:d=0.25:alpha=1,"
              f"setpts=PTS-STARTPTS+{tx['start']}/TB[t{j}]")
    fc.append(f"[{prev_v}][t{j}]overlay=eof_action=pass[o{j}]")
    prev_v = f"o{j}"
fc.append(f"[{prev_v}]format=yuv420p[vout]")
fc.append(f"[{prev_a}]alimiter=limit=0.7[aout]")

args += ["-filter_complex", ";\n".join(fc), "-map", "[vout]", "-map", "[aout]", "-t", str(total),
         "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-profile:v", "high", "-pix_fmt", "yuv420p",
         "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
         "-movflags", "+faststart", "-c:a", "aac", "-b:a", "192k", cfg["output"]]
r = subprocess.run(args)
sys.exit(r.returncode)
