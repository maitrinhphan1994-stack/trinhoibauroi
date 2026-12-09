import sys, wave, numpy as np
f, a, b = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
w = wave.open(f); sr = w.getframerate(); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float)
hop = int(sr*0.02); n = len(x)//hop
db = 20*np.log10(np.sqrt((x[:n*hop].reshape(n,hop)**2).mean(1))+1e-6)
floor = np.percentile(db, 10); thr = floor + 14
s, e = int(a/0.02), int(b/0.02)
v = db[s:e] > thr
out=[]; i=0
while i < len(v):
    j=i
    while j < len(v) and v[j]==v[i]: j+=1
    out.append(("V" if v[i] else "-") + f"{(s+i)*0.02:.2f}-{(s+j)*0.02:.2f}")
    i=j
print(f"floor {floor:.1f}"); print(" ".join(out))
