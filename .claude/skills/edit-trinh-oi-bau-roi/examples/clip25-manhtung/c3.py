import subprocess,os,glob,json
FF=os.path.expanduser('~/video-tools/bin/ffmpeg');FP=FF.replace('ffmpeg','ffprobe')
R="/Users/mira/Library/CloudStorage/OneDrive-Personal(2)/6. Tiktok-Utube Project/2. Trinh Ơi Bầu Rồi - code/1-video-goc/25. Chụp ảnh review Mạnh Tùng"
TM="zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,"
D=.24
# kieu, nguon, giay/offset, do dai, zoom
SC=[('v','IMG_6661',14.0,2.3,1.12),('v','IMG_6648',5.0,2.0,1),('v','IMG_6651',18.0,2.0,1),('v','IMG_6654',6.6,2.2,1),
    ('v','IMG_6655',12.8,2.0,1),('v','IMG_6658',5.0,2.0,1),('v','IMG_6661',4.6,2.3,1),('v','IMG_6662',3.6,2.0,1),
    ('p','IMG_8671',.5,2.4,1),('p','IMG_8670',.5,2.2,1),('p','IMG_8669',.5,3.4,1)]
enc=['-an','-c:v','libx264','-preset','fast','-crf','13','-pix_fmt','yuv420p','-r','30']
st=[0]
for s in SC: st.append(round(st[-1]+s[3],3))
json.dump(st,open('st3.json','w'))
for i,(k,n,t,d,z) in enumerate(SC):
    dd=d+(D if i<len(SC)-1 else 0);o=f's3/{i:02d}.mp4'
    if k=='p':
        m=int(dd*30)+2
        vf=f"scale=-2:3840:flags=lanczos,crop=2160:3840:(iw-2160)*{t}:0,zoompan=z='1+0.05*on/{m}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d={m}:s=1080x1920:fps=30,format=yuv420p"
        cmd=[FF,'-v','error','-y','-i',f"{R}/3. Edited videos/{n}.JPG",'-vf',vf,'-frames:v',str(m)]+enc+[o]
    else:
        f=glob.glob(f"{R}/1. Background video/{n}.*")[0]
        tr=subprocess.run([FP,'-v','error','-select_streams','v:0','-show_entries','stream=color_transfer','-of','csv=p=0',f],capture_output=True,text=True).stdout.strip()
        w,h=int(1080*z/2)*2,int(1920*z/2)*2
        vf=(TM if 'arib' in tr else '')+f"scale={w}:{h}:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,setsar=1,fps=30,format=yuv420p"
        cmd=[FF,'-v','error','-y','-ss',str(t),'-t',f'{dd:.3f}','-i',f,'-map','0:v:0','-vf',vf]+enc+[o]
    subprocess.run(cmd,check=True);print(i,n,flush=True)
a=[];fc=[];p='0:v'
for i in range(len(SC)):a+=['-i',f's3/{i:02d}.mp4']
for i in range(1,len(SC)):
    tr='fadewhite' if SC[i][2]==.5 and i==8 else 'fade'
    fc.append(f"[{p}][{i}:v]xfade=transition={tr}:duration={D}:offset={st[i]:.3f}[x{i}]");p=f'x{i}'
subprocess.run([FF,'-v','error','-y']+a+['-filter_complex',';'.join(fc),'-map',f'[{p}]','-t',str(st[-1]),'-c:v','libx264','-preset','fast','-crf','13','-pix_fmt','yuv420p','base3.mp4'],check=True)
print(st)
