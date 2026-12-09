import sys,glob
from faster_whisper import WhisperModel
m = WhisperModel("medium", device="cpu", compute_type="int8")
for f in sorted(glob.glob(sys.argv[1]+"/*.wav")):
    segs,_ = m.transcribe(f, language="vi", word_timestamps=True)
    print(f.split("/")[-1], [(round(w.start,2),round(w.end,2),w.word) for s in segs for w in s.words])
