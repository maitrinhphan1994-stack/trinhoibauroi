"""Chép lời có mốc thời gian TỪNG CHỮ (faster-whisper medium).
Chạy: ~/video-tools/whisper-venv/bin/python transcribe.py <in.wav> <out.json> [--fillers]
  out.json: list các câu, mỗi câu là list [start, end, chữ, độ tin cậy]
  --fillers: thêm initial_prompt "Ờ, à, ừm…" để whisper bớt nuốt tiếng ngập ngừng (dùng cho file GỐC).
  Lưu ý: KHÔNG đưa từ khoá chủ đề vào prompt khi kiểm tra bản ghép (whisper sẽ bịa chữ, vd "thai").
"""
import sys, json
from faster_whisper import WhisperModel
m = WhisperModel("medium", device="cpu", compute_type="int8")
kw = dict(language="vi", word_timestamps=True, condition_on_previous_text=False)
if "--fillers" in sys.argv: kw["initial_prompt"] = "Ờ, à, ừm, ơ... thì là, ờm, mình, à ừ."
segs, _ = m.transcribe(sys.argv[1], **kw)
res = []
for s in segs:
    ws = [(round(w.start, 2), round(w.end, 2), w.word.strip(), round(w.probability, 2)) for w in s.words]
    res.append(ws); print(f"{s.start:6.2f}-{s.end:6.2f} {s.text}", flush=True)
json.dump(res, open(sys.argv[2], "w"), ensure_ascii=False)
