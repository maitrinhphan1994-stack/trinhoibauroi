import json, subprocess, os, sys
SPEED=float(os.environ.get('SPEED','1.2'))
SRC=os.path.expanduser("~/Library/CloudStorage/OneDrive-SharedLibraries-OneDrive-Personal/6. Tiktok-Utube Project/2. Trinh Ơi Bầu Rồi - code/1-video-goc/24. Đạo lý sống với ck")
FILES=['7832','7833','7834','7835']
S=json.load(open('segs.json'))
args=['/Users/mira/video-tools/bin/ffmpeg','-v','error','-y']
for f in FILES: args+=['-i',f'{SRC}/IMG_{f}.MOV']
fc=[]; z=1.0; prev=None; tl=[]; t=0
for k,s in enumerate(S):
    i=FILES.index(s['f']); d=s['b']-s['a']
    # đổi khung (punch-in nhẹ) khi cắt bỏ >0,6s hoặc đổi file → che bước nhảy
    if prev and (prev['f']!=s['f'] or s['a']-prev['b']>0.6): z = 1.06 if z==1.0 else 1.0
    cw,ch=int(1080/z)//2*2,int(1920/z)//2*2; cx=(1080-cw)//2; cy=int(650*(1-1/z))
    fc.append(f"[{i}:v]trim={s['a']}:{s['b']},setpts=PTS-STARTPTS,scale=1080:1920,crop={cw}:{ch}:{cx}:{cy},scale=1080:1920:flags=lanczos,setsar=1[v{k}]")
    fc.append(f"[{i}:a]atrim={s['a']}:{s['b']},asetpts=PTS-STARTPTS,afade=t=in:d=0.012,afade=t=out:st={d-0.012:.3f}:d=0.012[a{k}]")
    tl.append({**s,'t':round(t/SPEED,3),'z':z}); t+=d; prev=s
fc.append(''.join(f'[v{k}][a{k}]' for k in range(len(S)))+f'concat=n={len(S)}:v=1:a=1[cv][ca]')
fc.append(f"[cv]zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,unsharp=5:5:0.6:5:5:0,setpts=PTS/{SPEED},fps=30[vo]")
fc.append(f"[ca]highpass=f=80,afftdn=nr=14:nf=-40:tn=1,atempo={SPEED},loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000[ao]")
open('fc.txt','w').write(';\n'.join(fc))
args+=['-/filter_complex','fc.txt','-map','[vo]','-map','[ao]','-c:v','libx264','-crf','16','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','base.mp4']
json.dump(tl,open('timeline.json','w'),indent=0)
subprocess.run(args,check=True); print('total',round(t/SPEED,2))
