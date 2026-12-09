#!/bin/bash
# Thay toàn bộ tiếng gốc bằng nhạc (Mira muốn bỏ hẳn tiếng gốc), chuẩn -14 LUFS.
# Dùng: bash add_music.sh <video-khong-nhac.mp4> <nhac.wav> <video-co-nhac.mp4>
~/video-tools/bin/ffmpeg -v error -y -i "$1" -i "$2" \
  -filter_complex "[1:a]aresample=48000,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]" \
  -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart "$3"
