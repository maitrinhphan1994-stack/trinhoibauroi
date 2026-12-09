# Clip 25: render.py KHÔNG tonemap → cắt sẵn khúc nguồn HDR thành mp4 SDR 1080x1920 ở $T/src/ rồi đặt source_dir = $T/src.
# File .mov iPhone mới có 2 luồng tiếng: apple_apac (ffmpeg không giải mã được) + aac → map luồng aac.
# Cảnh kí giấy: kéo dọc 5% (scale 1080:2016 rồi crop 1920) cho dáng cao — Mira muốn "lưng thẳng, người trông cao".
D="<thư mục video gốc>"; T=~/video-tools/tmp/clip25; mkdir -p $T/src
TM="zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p"
aac(){ ~/video-tools/bin/ffprobe -v error -select_streams a -show_entries stream=index,codec_name -of csv=p=0 "$1" | grep aac | head -1 | cut -d, -f1; }
~/video-tools/bin/ffmpeg -v error -y -ss 33 -t 9.5 -i "$D/IMG_7943.mov" -map 0:v:0 -map 0:$(aac "$D/IMG_7943.mov") -vf "$TM,scale=1080:2016:flags=lanczos,crop=1080:1920:0:30,unsharp=5:5:0.6:5:5:0" -c:v libx264 -crf 12 -c:a aac $T/src/sign.mp4
~/video-tools/bin/ffmpeg -v error -y -t 33 -i "$D/IMG_7943.mov" -map 0:v:0 -map 0:$(aac "$D/IMG_7943.mov") -vf "$TM,scale=1080:2016:flags=lanczos,crop=1080:1920:0:30,unsharp=5:5:0.6:5:5:0" -c:v libx264 -crf 12 -c:a aac $T/src/pov.mp4
~/video-tools/bin/ffmpeg -v error -y -ss 3 -t 6 -i "$D/IMG_7948.mov" -map 0:v:0 -map 0:$(aac "$D/IMG_7948.mov") -vf "$TM,scale=1080:1920:flags=lanczos,unsharp=5:5:0.6:5:5:0" -c:v libx264 -crf 12 -c:a aac $T/src/papers.mp4
~/video-tools/bin/ffmpeg -v error -y -ss 8.5 -t 9 -i "$D/IMG_7948.mov" -map 0:v:0 -map 0:$(aac "$D/IMG_7948.mov") -vf "$TM,scale=1080:1920:flags=lanczos,unsharp=5:5:0.6:5:5:0" -c:v libx264 -crf 12 -c:a aac $T/src/papers2.mp4
