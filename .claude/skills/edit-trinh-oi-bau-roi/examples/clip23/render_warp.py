import json,numpy as np,subprocess,sys
T="/Users/mira/video-tools/tmp/clip23b/"; FF="/Users/mira/video-tools/bin/ffmpeg"
src,out=sys.argv[1],sys.argv[2]; XF=0.2
w=json.load(open(T+"warp.json")); G0,GL=w["G0"],w["GL"]; virt=np.array(w["virt"])
TM="zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p"
W,H,fps=1080,1920,30
plan=[]
for v in virt:
    if v<G0-XF/2: plan.append([(round(v*fps),1.0)])
    elif v<G0+XF/2:
        a=(v-(G0-XF/2))/XF; plan.append([(round(v*fps),1-a),(round((v+GL)*fps),a)])
    else: plan.append([(round((v+GL)*fps),1.0)])
need={}
for k,p in enumerate(plan):
    for i,_ in p: need[i]=max(need.get(i,-1),k)
dec=subprocess.Popen([FF,"-v","error","-i",src,"-vf",TM+",format=rgb24","-f","rawvideo","-"],stdout=subprocess.PIPE)
enc=subprocess.Popen([FF,"-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(fps),"-i","-","-c:v","libx264","-crf","16","-preset","slow","-pix_fmt","yuv420p","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709",out],stdin=subprocess.PIPE)
cache={}; ri=0
for k,p in enumerate(plan):
    mx=max(i for i,_ in p)
    while ri<=mx:
        b=dec.stdout.read(W*H*3)
        if len(b)<W*H*3: break
        if ri in need: cache[ri]=np.frombuffer(b,np.uint8).reshape(H,W,3)
        ri+=1
    f=sum(cache[min(i,max(cache))].astype(np.float32)*wt for i,wt in p)
    enc.stdin.write(np.clip(f+0.5,0,255).astype(np.uint8).tobytes())
    for i in [i for i in cache if need[i]<=k]: del cache[i]
enc.stdin.close(); enc.wait(); dec.kill()
print("frames",len(plan))
