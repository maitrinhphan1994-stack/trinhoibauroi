---
name: edit-trinh-oi-bau-roi
description: Edit Trinh oi bau roi — dựng clip TikTok/Shorts dọc 9:16 cho kênh mẹ bầu "Trinh Ơi Bầu Rồi" của Mira từ video iPhone trong `2. Trinh Ơi Bầu Rồi - code/1-video-goc/<số>. <chủ đề>/`: hook 2 giây đầu thật mạnh, kể chuyện bằng chữ trên màn hình (nằm trong vùng an toàn TikTok), chuyển cảnh mờ dần, nhạc tự soạn không bản quyền đa dạng theo style (hài, dễ thương, sôi động, chill, tò mò, piano buồn/vui); làm theo clip mẫu Mira gửi + tải hình/video miễn phí (Pexels) và dịch chữ sang tiếng Việt; clip có giọng kể (voice-over) thì ghép câu hay nhất, cắt ngập ngừng, tăng tốc 1,2x, phụ đề từng câu, b-roll; clip khoe/review dịch vụ với 1 khối chữ cố định, nhiều góc POV, cắt cảnh theo nhạc trend Mira gửi, xếp lại cảnh để đăng lại không bị báo trùng. Dùng khi Mira nói "Edit Trinh oi bau roi", "làm clip số X", "dựng clip mẹ bầu", hoặc nhắc tới một thư mục clip trong kênh Trinh Ơi Bầu Rồi.
---

# Edit Trinh oi bau roi

Mira (chủ kênh, xưng "t/mình", gọi Claude là "bà/m") không biết code, nói tiếng Việt → trả lời tiếng Việt, ngắn gọn, tự chạy lệnh. Thông tin công cụ + quy tắc chung: `CLAUDE.md` ở thư mục dự án và thư mục kênh. Kênh: chia sẻ dễ thương, đời thường, KHÔNG dạy đạo lý; mục tiêu TikTok Shop affiliate. Kế hoạch: `../Claude cowork/channel-plan-2026.md`.

## Thư mục
`<dự án>/2. Trinh Ơi Bầu Rồi - code/`
- `1-video-goc/<số>. <chủ đề>/` — file iPhone (`IMG_xxxx.MOV`). KHÔNG sửa/xoá/đổi tên.
- `2-kich-ban/<số>. <chủ đề> - kịch bản.md` — kịch bản + bảng dựng (thời gian | hình | chữ).
- `3-thanh-pham/<tên thư mục gốc>.mp4` — bản không nhạc; sửa theo góp ý thì lưu bản mới `... - V2.mp4`, `- V3`… **KHÔNG ghi đè bản cũ** (Mira dặn ở clip 14); `... - V2 có nhạc.mp4` — bản có nhạc.
- File tạm: `~/video-tools/tmp/clip<số>/` (config.json, txt/, nhạc). Giữ tới khi Mira chốt rồi mới dọn.
- Sau khi đăng, Mira **tự dọn `3-thanh-pham/`, chỉ giữ 1 bản chốt mỗi clip**, và có thể đổi tên thư mục gốc thêm đuôi ` done` (vd `25. … done/`) → tìm thư mục theo số đầu (`ls | grep "^25"`), đừng tưởng file mất.

### Bản Mira chốt (file còn lại trong `3-thanh-pham/`, xem 21/10/2026)
| Clip | Bản giữ | Ghi chú |
|---|---|---|
| 3 Bạn bảo tháo nhẫn | V4 (11,8s) | khung đầy, chữ chia 2 khúc (trên đầu + dưới cằm) hiện suốt clip, né nhẫn/vòng; Mira chê bản thu nhỏ hình + nền mờ |
| 2 Sổ nhật kí | V5 (14,7s) | gọn nhất: bỏ "Tuần 20", bỏ cảnh siêu âm có mèo — Mira chuộng bản ngắn hơn V3 |
| 8 Nhớ mất em bé | V2 có nhạc | |
| 9 Lái xe | V6 (16,8s) | |
| 11 Ăn gì vào con | V4 (19,2s) | |
| 12 Chiếc giường | V4 | lọc màu đêm vừa |
| 14 Em bé cầu vồng | V4 | |
| 18 Đi khám thai | V6 + bản V1 | |
| 20 Ăn trứng | V5 | 1 khối chữ |
| 21 Quay lại cộng đồng | V5 có nhạc | 1 khối chữ, 2 cảnh |
| 22 Em bé đứng yên | V6 có nhạc | meme |
| 23 Tặng quà 20-10 | V6 | + clip 23 "Hai chị em…" (lip-sync) |
| 24 Đạo lý sống với ck | V4 | talking-head |
| 25 Vinmec | V9 có nhạc Manifest | không chữ, canh theo nhạc trend |
| 25 Chụp ảnh review Mạnh Tùng | V7 (có nhạc + không nhạc, 1p50) | voice 1,2x giữ tiếng nền thật (không chèn im số 0, Mira chê giựt); nhạc nền piano ấm không trống, nhỏ hơn voice ~17 dB theo clip mẫu; hết voice thì show ảnh edited; có thêm clip số 2 (biến hình tách tách) và clip số 3 (POV chồng) `examples/clip25-manhtung/` |
| 26 Học lớp tiền sản Vinmec | bản "có nhạc" (V1, 9,75s) | OOTD váy, chốt ngay vòng 1: 5 cảnh đi hành lang mặt tươi + góc nghiêng mặt đi về phía sáng, 1 khối chữ size 50 cy 1200, nhạc `soidong --seed 26`, mờ 0,3s (`examples/clip26/`) |
Xu hướng: bản chốt thường là bản **ngắn nhất/gọn nhất** sau nhiều vòng cắt; format **1 khối chữ cố định** (20, 21, 25) được dùng nhiều; Mira hay tự gắn nhạc/chữ trong app.

## Những điều Mira ĐÃ YÊU CẦU (luôn áp dụng)
1. **Hook 2 giây đầu là quan trọng nhất** — clip trước bị bỏ 40% ở giây thứ 2. Cách đã dùng:
   - Khung hình ĐẦU TIÊN đã là cảnh cảm xúc mạnh nhất (cận mặt, nhìn thẳng camera). Không có giây "khởi động".
   - Chữ hook hiện ngay từ frame 0 (hộp trắng chữ đen, ngắn, đọc trong 1 giây), vd "Tháng 2, mình mất con…". Trong config đặt `"fadein": 0` cho chữ hook (render.py bỏ hiệu ứng hiện dần → frame 0 có đủ chữ).
   - Clip 2: cảnh hook chỉ giữ khoảnh khắc mạnh (~1,6s, cắt trước khi nhìn camera) rồi vào nội dung ngay; **chữ hook 2 dòng giữ ~2,5s** (2,8s bị chê dài, 1,9s chưa kịp đọc), được phép kéo sang đầu cảnh sau.
   - ~1,1s hiện dòng thứ 2 kiểu **bỏ lửng / gây tò mò** (hộp hồng), vd "và điều kỳ diệu 3 tháng sau".
   - Không nói là có số liệu "phân tích hàng triệu clip" — nói thật là dựa trên mẫu hook phổ biến.
2. **Từng giây đều có giá trị, không lê thê**: tổng ~13–16s; mỗi câu chữ 2,5–3,5s rồi đổi cảnh; cắt chọn đoạn ngắn, cảm xúc nhất từ clip dài. Cảnh đứng lâu → tách 2 đoạn + punch-in (zoom 1.12) cho có chuyển động.
3. **Khung TikTok 1080x1920, chữ không bị che**: phóng to + cắt cho đầy khung (không viền đen), giữ chất lượng (lanczos, CRF 16). Vùng an toàn chữ: **y 250–1450, x 60–960** (tâm x 510). Không đặt chữ đè lên mặt; chọn vùng trống (nền trên, ngực, bụng) tuỳ cảnh. Kiểm tra bằng ảnh có tô đỏ vùng cấm (bước 5).
4. **Chuyển cảnh mượt**: cắt thẳng bị chê "kì cục" → dùng mờ dần (xfade fade) 0,4s; lúc chuyển cảm xúc (buồn→vui) 0,6s. Chữ hiện/mờ nhẹ 0,25s (riêng hook hiện ngay).
5. **Chọn đúng khoảnh khắc Mira muốn**: vd cảnh vui chỉ lấy đoạn *cúi nhìn em bé cười*, KHÔNG lấy đoạn ngẩng đầu lên. Xem kỹ bằng contact sheet có mốc giờ trước khi chọn.
6. **Không để câu chữ rớt 1 chữ lẻ xuống dòng** — dùng `\n` ngắt chủ động hoặc rút gọn câu (make_text.py có cảnh báo).
7. **Nhạc**:
   - Mira muốn **bỏ hẳn tiếng gốc**, chỉ còn nhạc (bản V2). Bản không nhạc vẫn giữ tiếng gốc để Mira có thể tự chọn nhạc trong app.
   - Bài nổi tiếng (River Flows in You, A Thousand Years…) có bản quyền → không tải/chèn; chỉ gợi ý để Mira tự gắn trong app TikTok.
   - Apple Loops trên máy toàn RnB/EDM, ghép 2 loop khác giọng bị chê "trớt quớt" → **KHÔNG dùng lại**.
   - **Nhạc phải ĐA DẠNG theo style từng clip, KHÔNG BẢN QUYỀN** (Mira yêu cầu ở clip 22 — không phải clip nào cũng piano). Dùng `scripts/music.py <phong-cách> out.wav <giây>` (tự tổng hợp bằng numpy → không dính bản quyền/Content ID):

     | Style clip | Phong cách |
     |---|---|
     | Hài, meme, quê độ, "đứng hình" | `hai`; đoạn im lặng ngượng dùng `ve` (tiếng dế); câu chốt thất vọng dùng `thatvong` (kèn oa oa oa oaaa) hoặc `thatvong2` (vĩ cầm buồn), cần cảnh cuối ≥2,2s cho trọn câu (marimba + pizzicato + mõ; `--freeze T` = nhạc tắt cái bụp + boing + kèn "oa oa" từ giây T) |
     | Em bé, nhật kí, đồ sơ sinh, dễ thương | `dethuong` (hộp nhạc ru 3/4) |
     | Khoe đồ, OOTD, tập thể dục, quẩy, unbox | `soidong` (trống + vỗ tay + pluck) |
     | Đời thường, vlog, ăn uống, skincare, review | `chill` (lofi e-piano) |
     | Câu đố, "trai hay gái?", hồi hộp, tò mò | `tomo` (pizzicato giọng thứ + tích tắc, kết trưởng) |
     | Vui nhẹ nhàng, biết ơn | `vui` (piano) |
     | Buồn → vui (sảy thai, kỷ niệm) | `piano.py <out> <giây> <giây-chuyển-vui>` |

     **Thêm `scripts/music2.py`** (11/2026, Mira chê nhạc "chỉ có 1 bài, tởm quá" ở clip 16): `game8bit` (nhạc game 8-bit nhanh — hợp clip tua nhanh/montage) và `ukulele` (quạt chả + vỗ tay + huýt sáo — vlog vui). **Luôn làm 2–3 bản nhạc khác kiểu cho Mira chọn** + bản im lặng để Mira gắn nhạc trend trong app; tránh dùng mãi `soidong`.
     Clip mới nên đổi phong cách/`--seed` để các clip không nghe giống hệt nhau. Nhạc ngoài (Pixabay Music…) chỉ dùng khi Mira đồng ý — dễ bị TikTok quét nhầm bản quyền.
   - **Câu nhạc phải trọn vẹn**: hợp âm kết cần ngân ≥1,7s trước khi hết video → nếu thiếu, kéo dài cảnh cuối (Mira đã yêu cầu thêm 2s cảnh xoa bụng cho trọn câu).
   - Claude không nghe được âm thanh → nói rõ và nhờ Mira nghe thử.
8. Chuyện riêng tư/xúc động (vd sảy thai): giọng chữ nhẹ nhàng, chân thật, theo lời của Mira; voice-over chỉ dùng giọng thật của Mira (không giọng máy).
9. **Không lấy cảnh setup máy** (tay với ra chỉnh điện thoại, mặt sát cam lúc mới bấm quay) và **không lặp cảnh giống nhau** (vd 2 cảnh xoa bụng liền nhau) — Mira chê ở clip 16. Soát từng cảnh trước khi dựng.
10. Clip tập thể dục/nhiều động tác: Mira thích **montage phô hết các động tác, tua nhanh** (clip 16 V3: mỗi động tác 2,7s gốc tua 3x → 0,9s, mờ 0,12s; bản không nhạc thay tiếng gốc bằng im lặng vì tiếng tua nhanh bị chíp chíp).

## Clip có GIỌNG NÓI / voice-over (Mira chốt ở clip 14 "Em bé cầu vồng")
Mira thu giọng nói trước camera nhiều lần (ngập ngừng, lặp câu). Yêu cầu đã chốt:
1. **Tách giọng và hình**: dựng đường tiếng riêng trước, rồi đặt hình theo mốc giọng.
2. **Chọn lần nói hay nhất** cho mỗi câu khi bị trùng; **cắt hết ngập ngừng**: khoảng lặng, "ờ à", chữ kéo dài, chữ vấp/lặp (vd "các mom nào cũng… cũng đã và đang" → chỉ còn 1 chữ "cũng"). Hai chữ của 1 từ không được bị tách xa (vd "chăm … sóc").
3. **Tăng tốc giọng 1,2x** (`atempo=1.2`) — Mira chốt "tốc độ vậy ok". Cảnh khớp miệng thì hình cũng tăng 1,2x.
4. **Lọc tạp âm** (`highpass=f=80,afftdn=nr=14:nf=-40:tn=1`) + `loudnorm I=-14`.
5. **Ít cảnh mặt đang nói** — môi dễ lệch giọng. Dùng b-roll (cảnh xoa bụng, đứng khoe bụng, gia đình, siêu âm…) cho phần lớn video; cảnh nói chỉ ở vài câu chốt. Đoạn kêu gọi cuối ("các mom comment xin vía…") **không** dùng clip mặt đang nói.
6. **B-roll phải khớp nghĩa câu nói** (vd câu "khi mình biết có em" → đúng khúc chồng cầm que thử, mặt bất ngờ; không lấy khúc không liên quan). Xem contact sheet fps=2 để chọn đúng giây.
7. **Đúng thời gian thật**: xem ngày quay (`ffprobe … creation_time`, `sips -g creation` cho ảnh). Cảnh tháng 2 (lần mang thai trước) đặt ở đoạn kể tháng 2, không gắn nhãn "tháng 5".
8. **Phụ đề mọi câu nói** (shadow, cy 1345, ≤2 dòng, sửa chính tả theo lời thật, vd "ngã uỳnh uỵch") + nhãn hồng cho từng ý (cy 1170) + nhãn kêu gọi comment ở cuối.
9. **Hook hiện ĐỦ CẢ 2 DÒNG ngay frame 0**, không hiệu ứng hiện dần (fadein ≤0,02 → bỏ fade, nếu không frame 0 trống chữ).
10. **Độ nét**: không punch-in mạnh trên cảnh nói (tối đa 1.07); thêm `unsharp=5:5:0.9:5:5:0` cho clip iPhone 1320x1760.

Bẫy kỹ thuật đã gặp:
- **Không dùng `sidechaincompress` để giảm nhạc dưới giọng**: khi giọng im hẳn (số 0) một lúc, nó tắt luôn nhạc → nhạc cụt mất hợp âm kết (Mira bắt lỗi ở clip 18). Dùng đường cong âm lượng tự tính (numpy, giảm ~60% trong các đoạn có giọng, chuyển 0,15–0,25s) — xem `examples/clip18/`.
- **Tiếng trễ hơn hình**: nhiều file iPhone có audio `start_time` 0,15–0,21s (`ffprobe -show_entries stream=codec_type,start_time`). Wav tách ra bắt đầu từ mẫu đầu tiên → giờ trong wav + start_time = giờ hình. Không cộng thì môi lệch giọng.
- Video iPhone HDR (HLG, `arib-std-b67`) → tonemap: `zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p`.
- Whisper kéo dài mốc chữ che chỗ ngập ngừng → kết hợp đo to/nhỏ (`scripts/voice/vad.py`). Mốc bắt đầu chữ của whisper hay trễ → lùi về đầu vùng có tiếng (tránh mất chữ đầu, vd "Tầm").
- Không biết khúc nhỏ nói gì → cắt khúc đó ra wav và chép lời riêng (`scripts/voice/check_snippets.py <thư-mục-wav>`). Câu "Hãy subscribe…/Cảm ơn/xin chào" = whisper bịa trên tiếng vấp/im lặng.
- Kiểm tra bản ghép bằng whisper KHÔNG prompt (prompt có "sảy thai" làm whisper bịa chữ "thai").
- Siêu âm 1162x924: cắt bỏ chữ phòng khám/tên bệnh nhân (`crop=680:800:220:80`), nền đen, đặt giữa khung.

Quy trình voice-over (`scripts/voice/`, ví dụ đầy đủ `examples/clip14/`):
1. Tách `audio/` (16k) + `a48/` (48k lọc ồn) cho mọi file có tiếng; `transcribe.py --fillers` từng file → gộp `transcript2.json`; xem contact sheet.
2. Chọn câu → `pieces.json` (id, file, a, b, gap2). `build_voice.py <thư mục>` → `atempo=1.2,loudnorm` → `voice2.wav`.
3. `transcribe.py voice2.wav voice2_words.json` (không --fillers) → đọc lại xem đủ chữ, không lặp/ngập ngừng; sửa pieces và lặp lại.
4. Phụ đề neo theo chữ đầu câu (`examples/clip14/make_texts.py`, tìm chuỗi chữ thay vì số thứ tự vì whisper đổi số).
5. Hình: `examples/clip14/build_video.py` — bảng `BR` (id câu → b-roll), `AOFF` (lệch tiếng), `FILES`; cảnh khớp miệng tự lấy theo `timeline2.json`. Copy sang `~/video-tools/tmp/clip<số>/`, sửa rồi chạy với `CLIP_DIR=…`.
6. Soát frame 0 (hook đủ chữ), các mốc chuyển cảnh, vùng an toàn; gửi bản `- V<n>.mp4`.

## Quy trình

### 1. Xem video gốc
```
~/video-tools/bin/ffprobe -v error -show_entries format=duration:stream=codec_type,width,height,pix_fmt -of compact "<file>"
~/video-tools/bin/ffmpeg -v error -y -i "<file>" -vf "fps=1,scale=240:-1,drawtext=fontfile=/System/Library/Fonts/Supplemental/Arial.ttf:text='%{pts\:flt}':x=5:y=5:fontsize=20:fontcolor=yellow:box=1,tile=8x2" ~/video-tools/tmp/clip<số>/sheet.jpg
```
Xem ảnh bằng Read. Cần chi tiết nét mặt → `fps=2` + `crop` vùng mặt. Video iPhone thường không có lời; nếu có thì chép lời bằng faster-whisper (medium, int8, `language='vi'`; dòng "Hãy subscribe cho kênh…" là ảo giác của whisper khi im lặng).

### 2. Kịch bản
- Hỏi Mira câu chuyện/cảm xúc muốn truyền tải nếu chưa rõ; đề xuất mạch (vd buồn → nhớ lại → bước ngoặt → biết ơn).
- Thiếu cảnh cho phần cảm xúc nào (vd phần vui) → xin Mira quay/gửi thêm.
- Ghi bảng dựng vào `2-kich-ban/<số>. <chủ đề> - kịch bản.md`.

### 3. Viết config.json
Copy `examples/clip8.json` → `~/video-tools/tmp/clip<số>/config.json`, sửa `source_dir`, `output`, `segments`, `transitions`, `texts`.
Canh giờ chữ: `python3 scripts/render.py config.json txt --plan` in mốc từng đoạn; đặt chữ đổi đúng lúc bắt đầu chuyển mờ (đầu đoạn - transition).

### 4. Dựng
```
S=~/.claude/skills/edit-trinh-oi-bau-roi/scripts; T=~/video-tools/tmp/clip<số>; mkdir -p $T/txt
~/video-tools/bin/uv run -q --with pillow python -I $S/make_text.py $T/config.json $T/txt
python3 $S/render.py $T/config.json $T/txt                        # → bản không nhạc (giữ tiếng gốc)
~/video-tools/whisper-venv/bin/python $S/music.py <phong-cách> $T/nhac.wav <tổng-giây>   # chọn phong cách theo bảng ở mục 7
# (buồn→vui: $S/piano.py $T/nhac.wav <tổng-giây> <giây-chuyển-vui>)
bash $S/add_music.sh "<bản không nhạc>.mp4" $T/nhac.wav "<tên> - V2 có nhạc.mp4"
```
`<giây-chuyển-vui>` = offset xfade vào cảnh vui (mốc "Đoạn N" in ra ở --plan). piano.py cảnh báo nếu video quá ngắn cho hợp âm kết.

### 5. Kiểm tra trước khi gửi
- Ảnh vùng an toàn (đỏ = bị UI TikTok che):
```
~/video-tools/bin/ffmpeg -v error -y -i out.mp4 -vf "select='eq(n\,5)+eq(n\,120)+eq(n\,300)',drawbox=x=0:y=0:w=1080:h=230:color=red@0.3:t=fill,drawbox=x=0:y=1480:w=1080:h=440:color=red@0.3:t=fill,drawbox=x=960:y=700:w=120:h=780:color=red@0.3:t=fill,scale=300:-1,tile=3x1" -fps_mode passthrough check.jpg
```
- Soát: chữ không đè mặt, không dòng 1 chữ lẻ, chữ cuối còn hiện tới hết video, cảnh đúng khoảnh khắc Mira muốn.
- Âm lượng từng giây (không có khoảng nhạc tắt): `-af "asetnsamples=48000,astats=metadata=1:reset=1,ametadata=print:key=lavfi.astats.Overall.RMS_level"`.

### 6. Giao
- Gửi bằng SendUserFile (display render), tóm tắt ngắn: hook làm gì, mạch, chữ an toàn.
- Gợi ý khi đăng: chọn khung đầu làm ảnh bìa; caption + hashtag (#mebau …); nếu muốn nhạc thịnh hành thì đăng bản không nhạc rồi chọn nhạc trong app (tìm "sad piano"…; tài khoản doanh nghiệp chỉ có thư viện nhạc thương mại).
- Sửa theo góp ý → lưu bản mới `- V<n>` (KHÔNG ghi đè, xem mục Thư mục); cập nhật file kịch bản.

## Clip làm theo MẪU + hình/video tải trên mạng (clip 22)
Mira gửi clip mẫu (thường file `... sample.MP4` trong thư mục clip) và bảo "làm y chang":
- Xem mẫu bằng contact sheet fps=4 để lấy đúng mạch + nhịp từng cảnh; **dịch hết chữ sang tiếng Việt** (văn nói tự nhiên, không dịch word-by-word).
- Hình còn thiếu (siêu âm, con vật meme…) → tải từ kho **miễn phí dùng thương mại**: Pexels (`curl -L -A "Mozilla/5.0…" https://www.pexels.com/download/video/<id>/` tải được trực tiếp; tìm id bằng trình duyệt trong app: `fetch('/search/videos/<từ khoá>/')` rồi lọc `/video/<tên>-<id>/`), Pixabay. **Không dùng** meme gốc của người khác, Wikimedia của BS Moroder (cấm dùng mạng xã hội), Adobe/Shutterstock. Ghi link nguồn vào file kịch bản. File tải để ở `~/video-tools/tmp/clip<số>/dl/`.
- Kho miễn phí thường không có đúng cảnh như mẫu (vd siêu âm 3D bé quẫy dữ) → lấy cảnh gần nhất rồi "độ": chọn khúc chuyển động mạnh nhất (đo `tblend=difference,signalstats` YAVG), boomerang, tua nhanh, rung, chỉnh màu giống mẫu.
- Mẫu meme thì giữ format meme: nền đen + chữ trắng trên + video giữa (dải 1080x760 ở y=560), cắt thẳng ở cú chốt cho đúng nhịp hài; khung đầu tiên là cảnh mạnh nhất (bỏ đoạn "khởi động" của mẫu). Script: `examples/clip22/build.sh` + `meme_text.py` (`cap` = chữ trắng trơn, `big` = chữ đậm viền đen, hỗ trợ emoji Apple).

## Clip NÓI CHUYỆN THẲNG CAMERA dài (talking-head, clip 24)
Mira vừa makeup vừa nói 2–3 phút, muốn **giữ nguyên nội dung + giọng**, chỉ cắt à ờ/khoảng lặng, tăng tốc, phụ đề, **giữ vài đoạn biểu cảm nhìn camera**. Khác clip 14: không b-roll, cắt hình + tiếng CÙNG LÚC (jump cut). Script `examples/clip24/`:
1. Tách `audio/<số>.wav` 16k, `transcribe.py --fillers` → `tr_<số>.json`; xem contact sheet.
2. `cuts.json`: mỗi file `a/b` (vùng giữ), `drop` (tiếng "ơ…", câu bị lặp), `keep` (biểu cảm nhìn camera — tìm bằng ảnh tile khung giữa các khoảng lặng dài). `seg.py`: VAD + **giữ chắc mọi chữ whisper p≥0,5** (chỉ dùng VAD thì mất chữ nói nhỏ như "mà mấy", "kiếm"); khoảng lặng >0,3s rút còn ~0,22s.
3. `SPEED=1.25 build.py` (Mira chốt 1,25x cho clip nói chuyện): trim từng đoạn, đổi khung 1.0/1.06 ở chỗ cắt >0,6s cho đỡ giật, tonemap HDR, afade 12ms chống click, loudnorm -14.
4. Chép lời bản đã cắt (KHÔNG pipe qua `head` — transcribe.py bị ngắt trước khi ghi json) → `texts.py` (phụ đề neo theo số thứ tự chữ) → make_text.py → `overlay.py`.
5. Hook trắng + hồng ở trên (cy 300/395, vùng trời trên đầu), nhãn hồng nhỏ "Phần 2 · …" suốt clip, cuối "Mấy bà thấy sao? Comment nha". Clip này KHÔNG nhạc.
- Văn nói miền Nam của Mira, whisper hay nghe sai: "tủi thân" (tuổi thân), "rửng mỡ" (rắn mỡ), "quá trời quá đất" (chờ quá đất), "đa số" (ba số), "tiếc/uổng tiền", "mắc gì", "trâu như chồng" (châu), "Hôm nọ" (nay), "vốn có" (muốn có); "con tê tê" là đúng lời Mira. Chữ chưa chắc → liệt kê cho Mira nghe lại.

## Clip NHÉP MIỆNG (lip-sync) theo âm thanh clip mẫu (clip 23)
Mira nhép theo âm thanh trend (file quay KHÔNG có tiếng), miệng lệch dần. `examples/clip23/`: `mouth.py` (mediapipe 0.10.14 qua uv, độ mở môi 13–14 / chiều cao mặt) → `dtw.py` (khớp với độ to lời, bước dốc 0,5–2) → `warp.py A0 A1 G0 GL sigma` (làm mượt Gauss 0,25s; rút khoảng nghỉ dài G0..G0+GL bằng chuyển mờ 0,2s) → `render_warp.py` (chọn khung gần nhất, tonemap) → đo lại `lag.py`, sửa lệch còn lại bằng `fixlag.py` → ghép tiếng mẫu từ A0. `plot2.py` vẽ miệng vs nhạc để soát.

## Clip KHOE / review dịch vụ, ĐĂNG LẠI, canh NHẠC TREND (clip 25 "Vinmec")
Mira đi kí gói sinh + lưu tế bào gốc, anh quay nhiều góc. `examples/clip25/` (`prep_src.sh`, `config_v9.json`, `make_bigtext2.py`, `beats.sh`, `text_v5/v6.txt`).
- **Chọn cảnh**: cảnh kí giấy phải **thấy rõ mặt**, ngồi thẳng nhất có thể; "người trông cao" → kéo dọc 5% (`scale=1080:2016,crop=1080:1920:0:30`). Thêm **nhiều góc POV chồng quay vòng quanh** (sau lưng, 2 bên hông, chính diện xa, cận mặt) mỗi góc 1,0–1,4s, mờ 0,2–0,3s.
- **Chữ: 1 khối cố định suốt clip từ frame 0, KHÔNG nhảy câu** (Mira: "xuất hiện đúng 1 lần"), giữ đúng lời Mira gõ. Thông tin quan trọng (ngày khuyến mãi) → `[[20-22/10]]` vàng, **chỉ to x1.2** (x1.5 bị chê to quá, làm dòng dài ngoằng; giữ nguyên cách xếp dòng). Emoji Apple sau chữ (🤣🤣 = "cười nghiêng ngả"). Size 46, cy ~1185, mỗi dòng ≤880px.
- **Không nhạc** khi Mira nói "k cần nhạc" → chỉ xuất bản tiếng gốc (đừng làm sẵn bản có nhạc).
- **Clip flop → đăng lại**: Mira nghi chữ "giảm 10%" (giống quảng cáo) bị TikTok hạn chế → bỏ "giảm %/khuyến mãi" khỏi chữ (chỉ là phỏng đoán, nói rõ). Để tránh bị đánh "nội dung lặp lại": đổi thứ tự cảnh, lấy khúc khác trong video gốc, phóng 1.06 vài cảnh, **cảnh đầu và cảnh cuối KHÔNG được lấy cùng 1 khúc** (Mira bắt lỗi "y chang nhau"). Mira có thể bỏ hết chữ để tự ghi trong app.
- **Canh theo nhạc trend**: Mira quay màn hình trình sửa TikTok đang phát nhạc (`Âm thanh.mov`) → `beats.sh` tách luồng aac + in mức bass mỗi 0,1s → cú nhấn (vd 4,0s, 7,7s). Mạch Mira muốn: **đầu = cảnh đứng/đi lại (nhạc dạo), tới cao trào mới vào cảnh chính (kí giấy)**; cú nhấn sau rơi vào cảnh cận mặt. Đặt mốc bắt đầu mờ ~0,15s trước cú nhấn. Mira **giữ bản có nhạc trend** (V9 có nhạc Manifest) để đăng — vẫn nhắc rủi ro bản quyền và cách chọn lại nhạc trong app.
- Kỹ thuật: `.mov` iPhone mới có luồng `apple_apac` (ffmpeg không giải mã) + `aac` → luôn `-map` luồng aac. render.py không tonemap → cắt sẵn nguồn SDR vào `$T/src/` (`prep_src.sh`). Chữ khoá giờ bằng `texts=[{name:"m", start:0, dur:<tổng>, fadein:0}]`; không chữ thì `texts=[]`.

## Ví dụ đã làm
`examples/clip24/` — **Clip 24 "Đạo lý sống với ck"** (talking-head, V4 Mira chốt, 97,5s, 1,25x, phần 2 của clip 9): hook "Phần 2: Lái ô tô đi khám thai 1 mình" + "…mà bị mấy bà cãi quá trời!".

`examples/clip22/`, **Clip 22 "Xem em bé đạp mà em bé đứng yên"** (meme theo mẫu, **V6 Mira chốt**, 9,7s, chọn kèn `thatvong` hơn vĩ cầm; nền V4 = siêu âm Pexels, KHÔNG lấy V5 (siêu âm cắt thẳng từ clip mẫu `crop=1060:746:0:832` vì Mira chê cảnh Pexels độ lại "chưa quậy" — Pexels/Pixabay/Mixkit/Giphy đều không có siêu âm 3D bé quẫy mạnh): siêu âm bé quẫy (Pexels 3099937, boomerang 2 khúc, tua 1,8x, phóng cận, rung `crop=…+30*sin(t*31)`, màu xanh `hue=h=190:s=0.55`) "Con tui, lúc tui đang bận: 😂" → Mira cầm máy quay bụng "Tui lấy máy ra quay 📹" (V4: **tiếng gốc** của clip Mira, nâng +8dB — Mira không muốn im lặng hẳn) → cắt thẳng sang **gấu mèo cắt từ chính clip mẫu** (Mira: meme gấu mèo kênh nào cũng xài; bản trên Giphy chỉ 480px, mờ hơn bản cắt từ mẫu) "Con tui..." + **tiếng dế** (`music.py ve`) → Mira bó tay "DẸPPPP!!!" (chữ to 120) + kèn "oaaa" (đuôi của `music.py hai 9 --freeze 5.05`). Mira thích xưng "tui", câu ngắn kiểu meme. Tiếng ghép từng đoạn bằng ffmpeg atrim/apad/concat.

`examples/clip2.json` — **Clip 2 "Làm sổ nhật kí cho em bé"** (config là V3 18,25s; bản cuối Mira giữ là **V5 14,7s** — bỏ chữ "Tuần 20", cảnh siêu âm có mèo và câu "Sau này con lớn…", nhạc `piano.py 14.7 7.2`; không giọng đọc): hun tấm siêu âm + hook "Điều mình TIẾC NHẤT lần mang bầu trước: / không kịp làm cái này cho con" → sổ dán siêu âm → dán ảnh → miết tay → viết "Tuần 20" → cắt siêu âm có mèo ("Mỗi tấm siêu âm là một lần mẹ được gặp con" — Mira không thích chữ đùa kiểu "anh mèo giám sát", muốn câu sâu lắng) → kết cúi lật sổ (Mira không muốn cảnh cuối nhìn camera). Nhạc: `piano.py 18.25 9.5`, mix nhỏ `loudnorm=I=-26:TP=-6` thay cho add_music.sh (-14 bị chê to); chỉ xuất bản có nhạc.

`examples/clip14/` — **Clip 14 "Em bé cầu vồng"** (voice-over, V4 57,7s): trượt tuyết + hook "Ngã uỳnh uỵch cả chục cú / …mà không biết đang có bầu" → "20 tuần rồi" (khớp miệng) → tháng 2: chồng cầm que thử bất ngờ + cả nhà ôm nhau → "vẫn bị sảy thai" (mặt nói) → 3 điều (nhãn hồng, xen gia đình/xoa bụng/đứng khoe bụng) → siêu âm 3D "Tháng 5, con quay lại rồi" → kêu gọi comment xin vía trên b-roll, kết siêu âm 3D.

`examples/clip20/` — **Clip 20 "Ăn trứng cho ck con khác"** (hài, V5 Mira chốt, 9,3s). V1 5 cảnh + nhiều câu chữ đổi liên tục bị chê "dài dòng". Mira gửi mẫu TikTok đang trend → **format "1 cảnh liền + 1 khối chữ to"**: cảnh mặt diễn cảm xúc (cắn trứng → chán đời → mếu nhìn camera) chạy liền, MỘT khối chữ trắng viền đen + emoji Apple 🥺🥲 hiện suốt clip từ frame 0, xưng "t", văn nói như caption (giữ đúng lời Mira gõ). Chữ tạo bằng `make_bigtext.py <text.txt> <size> <cy> <out.png>` (dòng trống = cách nửa dòng giữa 2 đoạn — Mira muốn tách 2 đoạn), rồi render.py với text `fadein: 0`. Size 52, mỗi dòng ≤880px. Nhạc `piano_vui.py`. Mira thử lọc da trắng hồng (bilateral+eq+colorbalance) nhưng KHÔNG chọn → mặc định không lọc da.

`examples/clip18/` — **Clip 18 "Đi khám thai"** (V5 Mira duyệt, bản giữ cuối cùng là V6; 16,8s, giữ giọng thật bác sĩ + piano_vui nhỏ). Hook: màn hình siêu âm (zoom cắt bỏ mặt bác sĩ, làm mờ tên/mã bệnh nhân bằng `blur` trong config) + BS đố "trai hay gái?" → cảnh 3D + chữ hồng "Các mom đoán xem…" (Mira không muốn lộ giới tính) → câu đùa của BS + 🤣🤣🤣 dòng riêng bên dưới (emoji Apple ghép lên PNG chữ) → Mira nghe "các chỉ số đều bình thường" → quay ra cười → ảnh 3D + "Mom thấy con giống bố hay mẹ?". Mira bỏ cảnh "Và đây là con của mình". Thuật ngữ: Mira dùng "CTC" (chiều dài đầu mông) thay vì "chiều dài của con".

`examples/clip8.json` — **Clip 8 "Xem clip ngta nhớ mất em bé số 1"** (Mira chốt "chuẩn luôn"): sảy thai 2/2026 → có em bé lại 5/2026. 15,8s:
cận mặt khóc + hook "Tháng 2, mình mất con…" / "và điều kỳ diệu 3 tháng sau" → lau nước mắt ("Giờ thấy mẹ khác mất con, mình vẫn khóc như vậy") → xoa bụng punch-in ("Mình đã nghĩ phải lâu lắm mới dám mong lại…") → mờ 0,6s sang cúi nhìn bụng cười ("Vậy mà tháng 5, con quay lại với mẹ rồi" → "Cảm ơn con đã đến. Mẹ thương con nhiều lắm"). Nhạc: `piano.py 15.77 8.25`, bỏ tiếng gốc.

`examples/clip12/` — **Clip 12 "Bầu mà ck ko mua cho chiếc giường"** (hài, V2 Mira duyệt "thấy hay đó", 12,4s). V1 kể 6 cảnh nhiều chữ bị chê "dài dòng, hook chưa gây tò mò". V2: 1 cảnh liền (dậy đi tè từ đệm sát đất) + hook câu hỏi "Bầu 20 tuần, không có giường / đi tè lúc 2h sáng mất bao lâu?" + **đồng hồ bấm giờ chạy từ frame 0** (drawtext thêm sau render, `timer.txt`, chạy bằng `ffmpeg -/vf timer.txt`) dừng "10,9 giây" + chữ 1–3 từ theo động tác ("chống…", "nghỉ giữa hiệp…") → kết "Chồng ơi, mua giường đi mà!". Nhạc `piano_vui.py` (vui suốt bài). Bài học: clip hài → ít chữ, hook dạng câu đố/đếm giờ để giữ người xem tới cuối.
- Muốn cảnh "ban đêm": lọc màu trên video nguồn trước khi render (clip 12 V4 Mira chọn: gamma 0.66, sat 0.68, ngả xanh nhẹ, vignette PI/4.5 — gamma 0.52 bị chê tối mặt) để chữ không bị tối theo.
