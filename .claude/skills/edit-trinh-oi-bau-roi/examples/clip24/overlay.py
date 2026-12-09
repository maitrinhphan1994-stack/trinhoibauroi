import json, subprocess, sys
T=json.load(open('texts.json'))['texts']; out=sys.argv[1]
args=['/Users/mira/video-tools/bin/ffmpeg','-v','error','-y','-i','base.mp4']
fc=[]; prev='0:v'
for j,t in enumerate(T):
    args+=['-loop','1','-framerate','30','-t',f"{t['start']+t['dur']+0.1:.3f}",'-i',f"txt/{t['name']}.png"]
    e=t['start']+t['dur']
    fc.append(f"[{prev}][{j+1}:v]overlay=enable='between(t,{t['start']:.3f},{e:.3f})':eof_action=pass[o{j}]"); prev=f'o{j}'
open('ov.txt','w').write(';'.join(fc))
args+=['-/filter_complex','ov.txt','-map',f'[{prev}]','-map','0:a','-c:v','libx264','-crf','16','-preset','medium','-pix_fmt','yuv420p','-c:a','copy','-movflags','+faststart',out]
subprocess.run(args,check=True)
