# Tìm cú nhấn (bass hit) trong nhạc trend để cắt cảnh đúng nhịp (clip 25, nhạc "Manifest").
# Mira quay màn hình trình sửa TikTok đang phát nhạc (file "Âm thanh.mov") → tách luồng aac thành wav.
# In mức bass (dưới 150Hz) mỗi 0,1s dạng "chỉ_số:dB"; chỗ nhảy từ ~-30 lên ~-13 = cú nhấn (clip 25: 4,0s và 7,7s).
F="$1"; OUT=${2:-nhac.wav}
A=$(~/video-tools/bin/ffprobe -v error -select_streams a -show_entries stream=index,codec_name -of csv=p=0 "$F" | grep aac | head -1 | cut -d, -f1)
~/video-tools/bin/ffmpeg -v error -y -i "$F" -map 0:$A -vn -ac 2 -ar 48000 "$OUT"
~/video-tools/bin/ffmpeg -v info -i "$OUT" -af "lowpass=f=150,asetnsamples=4800,astats=metadata=1:reset=1,ametadata=print:key=lavfi.astats.Overall.RMS_level:file=-" -f null - 2>/dev/null \
 | grep RMS | cut -d= -f2 | awk '{printf "%d:%.0f ", (NR-1), $1} NR%20==0{print ""}'
# Ghép nhạc vào bản không chữ:  ffmpeg -i video.mp4 -i nhac.wav -map 0:v -map 1:a -c:v copy -af "afade=t=out:st=<cuối-0,4>:d=0.4" -c:a aac -shortest out.mp4
