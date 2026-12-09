import subprocess,os,glob,json
FF=os.path.expanduser('~/video-tools/bin/ffmpeg');FP=FF.replace('ffmpeg','ffprobe')
R="/Users/mira/Library/CloudStorage/OneDrive-Personal(2)/6. Tiktok-Utube Project/2. Trinh Ơi Bầu Rồi - code/1-video-goc/25. Chụp ảnh review Mạnh Tùng"
TM="zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,"
BAR=2.4;H=1.2;LAST=3.2
# anh, video, giay ket, zoom video, cropx, cropy, zoom anh, cropx anh, cropy anh
P=[('IMG_8665','IMG_6620',4.0,1.71,488,621,1,100,0),
   ('IMG_8667','IMG_6628',15.7,1.175,124,282,1,100,0),
   ('IMG_8668','IMG_6647',7.8,1.35,180,76,1,150,0),
   ('IMG_8669','IMG_6651',8.0,1.345,255,1,1.1,130,100),
   ('IMG_8671','IMG_6661',18.8,1.143,66,84,1,100,0)]
enc=['-an','-c:v','libx264','-preset','fast','-crf','13','-pix_fmt','yuv420p','-r','30']
L=[]
for i,(ph,v,t,z,cx,cy,pz,px,py) in enumerate(P):
    f=glob.glob(f"{R}/1. Background video/{v}.*")[0]
    tr=subprocess.run([FP,'-v','error','-select_streams','v:0','-show_entries','stream=color_transfer','-of','csv=p=0',f],capture_output=True,text=True).stdout.strip()
    w,h=round(1080*z/2)*2,round(1920*z/2)*2
    vf=(TM if 'arib' in tr else '')+f"scale={w}:{h}:flags=lanczos,crop=1080:1920:{cx}:{cy},setsar=1,fps=30,format=yuv420p,fade=t=out:st={H-.07:.2f}:d=0.07:color=white"
    o=f'seg/a{i}.mp4';subprocess.run([FF,'-v','error','-y','-ss',str(t-H),'-t',str(H),'-i',f,'-map','0:v:0','-vf',vf]+enc+[o],check=True);L.append(o)
    d=H if i<len(P)-1 else LAST;n=int(d*30)
    hh=round(3840*pz/2)*2
    vf=(f"scale=-2:{hh}:flags=lanczos,crop=2160:3840:{px*2}:{py*2},"
        f"zoompan=z='1+0.035*on/{n}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d={n}:s=1080x1920:fps=30,format=yuv420p,fade=t=in:st=0:d=0.24:color=white")
    o=f'seg/b{i}.mp4';subprocess.run([FF,'-v','error','-y','-i',f"{R}/3. Edited videos/{ph}.JPG",'-vf',vf,'-frames:v',str(n)]+enc+[o],check=True);L.append(o)
    print(ph,flush=True)
open('l2.txt','w').write(''.join(f"file '{x}'\n" for x in L))
subprocess.run([FF,'-v','error','-y','-f','concat','-safe','0','-i','l2.txt','-c','copy','base2.mp4'],check=True)
