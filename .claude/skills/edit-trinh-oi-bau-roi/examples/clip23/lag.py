import json,numpy as np,wave
T="/Users/mira/video-tools/tmp/clip23b/"
d=json.load(open(T+"mwarp.json")); mo=np.array([x["open"] if x else 0 for x in d])
w=wave.open(T+"sample16.wav"); a=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768
env=np.array([np.sqrt(np.mean(a[i:i+533]**2)) for i in range(0,len(a)-533,533)])
env=env[15:15+len(mo)]  # audio from 0.5s
def nz(x): return (x-x.mean())/(x.std()+1e-9)
for c in np.arange(0.5,8.0,0.5):
    i0,i1=max(0,int((c-0.6)*30)),min(len(env),int((c+0.6)*30))
    best=None
    for L in range(-8,9):  # mouth lag in frames (positive = mouth late)
        j0,j1=i0+L,i1+L
        if j0<0 or j1>len(mo): continue
        r=np.corrcoef(env[i0:i1],mo[j0:j1])[0,1]
        if best is None or r>best[0]: best=(r,L)
    print(f"t{c:.1f} lag{best[1]/30:+.2f} r{best[0]:.2f}")
