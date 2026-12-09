import sys, wave, numpy as np
def vad(f):
    w=wave.open(f); x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(float); sr=w.getframerate()
    hop=int(sr*0.01); n=len(x)//hop
    db=20*np.log10(np.sqrt((x[:n*hop].reshape(n,hop)**2).mean(1))+1e-6)
    return db > np.percentile(db,10)+12
if __name__=="__main__":
    f,a,b=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]); v=vad(f)
    s,e=int(a*100),int(b*100); out=[]; i=s
    while i<e:
        j=i
        while j<e and v[j]==v[i]: j+=1
        out.append(("V" if v[i] else "-")+f"{i/100:.2f}-{j/100:.2f}"); i=j
    print(" ".join(out))
