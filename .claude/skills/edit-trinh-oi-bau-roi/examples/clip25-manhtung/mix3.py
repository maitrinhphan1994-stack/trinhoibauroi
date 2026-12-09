import numpy as np,wave,sys
SR=48000;B=float(sys.argv[1])
w=wave.open('nhac3.wav');x=np.frombuffer(w.readframes(w.getnframes()),'<i2').reshape(-1,2).astype(float)/32767
n=int(SR*.13);s=np.zeros(n);np.random.seed(1)
for t0,g,d in[(0,1,420),(.052,.8,520)]:
    i=int(t0*SR);m=n-i;tt=np.arange(m)/SR;q=np.diff(np.random.randn(m),prepend=0)
    s[i:]+=g*(q*.6+np.sin(2*np.pi*2600*tt)*.5+np.sin(2*np.pi*5200*tt)*.3)*np.exp(-tt*d)
i=int((B-.015)*SR);x[i:i+n]+=(s*.7)[:,None]
x=x/np.max(np.abs(x))*.89
o=wave.open('nhac3s.wav','wb');o.setnchannels(2);o.setsampwidth(2);o.setframerate(SR);o.writeframes((x*32767).astype('<i2').tobytes());o.close()
