#!/bin/bash
# Clip 22 - dựng kiểu meme theo clip mẫu: nền đen + caption trên + video giữa, xen cảnh Mira.
set -e
FF=~/video-tools/bin/ffmpeg; T=~/video-tools/tmp/clip22; cd $T
D="/Users/mira/Library/CloudStorage/OneDrive-SharedLibraries-OneDrive-Personal/6. Tiktok-Utube Project/2. Trinh Ơi Bầu Rồi - code/1-video-goc/22. Xem em bé đạp mà em bé đứng yên"
OUT="${OUT:-$T/out_v6.mp4}"
TM="zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p"
ENC="-c:v libx264 -crf 16 -preset slow -pix_fmt yuv420p -r 30 -an"
BG="color=black:s=1080x1920:r=30"
# 1) siêu âm bé "quậy tung chảo" (Pexels 3099937): 2 khúc vẫy tay đạp chân, lặp tới-lui (boomerang), tua 1,8x,
#    phóng cận, rung lắc, đổi màu xanh như mẫu; dải giữa 1080x760 ở y=560
$FF -v error -y -ss 24.3 -t 1.1 -i dl/us_3099937.mp4 -ss 15.9 -t 1.1 -i dl/us_3099937.mp4 -f lavfi -t 3.2 -i $BG -loop 1 -t 3.2 -i txt3/t1.png -filter_complex \
 "[0:v]crop=700:493:450:170,setpts=PTS-STARTPTS,split=3[a1][a2][a3];[a2]reverse[ar];[1:v]crop=700:493:450:170,setpts=PTS-STARTPTS,split[b1][b2];[b2]reverse[br];\
  [a1][ar][b1][br][a3]concat=n=5:v=1:a=0,setpts=PTS/1.8,fps=30,scale=1150:810:flags=lanczos,\
  crop=1080:760:35+30*sin(t*31):25+20*sin(t*23+1),hue=h=190:s=0.55,eq=contrast=1.15:brightness=0.03,unsharp=5:5:0.5[u];\
  [2][u]overlay=0:560[b];[b][3]overlay=0:0,format=yuv420p" -t 3.2 $ENC s1.mp4
# 2) Mira cầm điện thoại quay bụng
$FF -v error -y -ss 0.3 -t 2.0 -i "$D/IMG_7728.mov" -loop 1 -t 2.0 -i txt3/t2.png -filter_complex \
 "[0:v]$TM,scale=1080:1920:flags=lanczos,unsharp=5:5:0.6:5:5:0[v];[v][1]overlay=0:0,format=yuv420p" -t 2.0 $ENC s2.mp4
# 3) gấu mèo đứng hình — lấy từ clip mẫu (giây 7,55–8,9), cắt né nút TikTok bên phải, giữ khung cuối cho đủ 2,4s
$FF -v error -y -ss 7.55 -t 1.35 -i "$D/me trying to record - sample.MP4" -f lavfi -t 2.4 -i $BG -loop 1 -t 2.4 -i txt3/t3.png -filter_complex \
 "[0:v]fps=30,crop=1100:774:0:910,scale=1080:760:flags=lanczos,unsharp=5:5:0.7,tpad=stop_mode=clone:stop_duration=1.2[u];[1][u]overlay=0:560[b];[b][2]overlay=0:0,format=yuv420p" -t 2.4 $ENC s3.mp4
# 4) Mira bó tay
$FF -v error -y -ss 1.5 -t 2.6 -i "$D/IMG_7729.mov" -loop 1 -t 2.6 -i txt3/t4.png -filter_complex \
 "[0:v]$TM,scale=1080:1920:flags=lanczos,unsharp=5:5:0.6:5:5:0[v];[v][1]overlay=0:0,format=yuv420p" -t 2.6 $ENC s4.mp4
# ghép: mờ 0,15s giữa các cảnh, riêng cảnh meerkat (cú chốt) cắt thẳng
$FF -v error -y -i s1.mp4 -i s2.mp4 -i s3.mp4 -i s4.mp4 -filter_complex \
 "[0]settb=AVTB[p];[1]settb=AVTB[q];[p][q]xfade=transition=fade:duration=0.15:offset=3.05[a];[a]settb=AVTB,fps=30[a2];[2]settb=AVTB,fps=30[c];[a2][c]concat=n=2:v=1:a=0,settb=AVTB,fps=30[b];[3]settb=AVTB,fps=30[d];[b][d]xfade=transition=fade:duration=0.15:offset=7.1,format=yuv420p[v]" \
 -map "[v]" -c:v libx264 -crf 16 -preset slow -movflags +faststart "$OUT"
~/video-tools/bin/ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT"
