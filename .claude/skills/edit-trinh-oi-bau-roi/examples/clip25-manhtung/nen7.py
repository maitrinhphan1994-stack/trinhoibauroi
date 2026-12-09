import numpy as np, wave
SR=48000;DUR=94.5;np.random.seed(25)
N=int(SR*(DUR+6));L=np.zeros(N);R=np.zeros(N)
hz=lambda n:440*2**((n-69)/12)
def put(t,s,vol,pan=0):
    i=int(t*SR)
    if i>=N:return
    s=s[:N-i]*vol;L[i:i+len(s)]+=s*np.sqrt((1-pan)/2);R[i:i+len(s)]+=s*np.sqrt((1+pan)/2)
def felt(n,ln=3.2,vel=.5):
    M=int(SR*ln);t=np.arange(M)/SR;f=hz(n);s=np.zeros(M)
    for k,a in enumerate([1,.34,.12,.05,.02],1):
        s+=a*np.sin(2*np.pi*f*k*t+np.random.rand()*6)*np.exp(-t*(.8+.5*k))
    e=np.minimum(t/.018,1);e[-int(SR*.4):]*=np.linspace(1,0,int(SR*.4))
    return s*e*vel
def pad(ns,ln):
    M=int(SR*ln);t=np.arange(M)/SR;s=np.zeros(M)
    for n in ns:
        for d in (-.0012,.0012):
            s+=np.sin(2*np.pi*hz(n)*(1+d)*t+np.random.rand()*6)+.18*np.sin(4*np.pi*hz(n)*(1+d)*t)
    e=np.minimum(t/1.1,1)*np.minimum((ln-t)/1.1,1)
    return s*e*(1+.08*np.sin(2*np.pi*.23*t))/len(ns)
beat=.75;bar=4*beat  # 80 bpm
CH=[(45,[57,60,64,67]),(41,[57,60,64,65]),(48,[55,60,64,67]),(43,[55,59,62,67])]
SC=[69,72,74,76,79]
t=0;b=0;last=2
while t<DUR:
    bs,ch=CH[b%4]
    put(max(t-.5,0),pad([bs+12]+ch[:3],bar+1.4),.11,0)
    put(t,felt(bs,4,.55),.6)
    pat=[(0,0),(1,1),(1.5,2),(2,3),(3,2)] if b%2==0 else [(0,1),(1,2),(2,0),(2.5,3),(3,1)]
    for p,i in pat:
        put(t+p*beat+np.random.uniform(-.012,.012),felt(ch[i],3,.34),.5,-.25+.5*(i/3))
    if b>=2 and b%8 not in (6,7):
        for p in ([0,2.5] if b%2==0 else [1]):
            last=int(np.clip(last+np.random.choice([-1,-1,1,1,2,-2]),0,4))
            put(t+p*beat,felt(SC[last],3.4,.3),.55,.15)
    t+=bar;b+=1
n=int(SR*DUR);x=np.stack([L[:n],R[:n]],1)
rv=np.zeros_like(x)
for d,g in [(.037,.3),(.061,.26),(.097,.22),(.149,.17),(.211,.13),(.307,.1),(.431,.07)]:
    k=int(d*SR);rv[k:,0]+=g*x[:-k,1];rv[k:,1]+=g*x[:-k,0]
x=x+.5*rv
for c in (0,1):
    X=np.fft.rfft(x[:,c]);f=np.fft.rfftfreq(n,1/SR)
    X*=1/np.sqrt(1+(f/2600)**4);X*=1/np.sqrt(1+(70/np.maximum(f,1))**4)
    x[:,c]=np.fft.irfft(X,n)
x=x/np.max(np.abs(x))*.85
np.save('nen7.npy',x.astype('float32'))
w=wave.open('nen7.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x*32767).astype('<i2').tobytes());w.close()
# do ty le theo cach da do clip mau: RMS ca doan voice vs RMS nhac
import subprocess
v=np.frombuffer(subprocess.run([__import__('os').path.expanduser('~/video-tools/bin/ffmpeg'),'-v','error','-i','voice8.wav','-f','f32le','-ac','1','-ar','48000','-'],capture_output=True).stdout,'float32')
db=lambda a:10*np.log10(np.mean(a**2)+1e-14)
vr=db(v[:int(SR*92)]*.7071);mr=db(x.mean(1)[:int(SR*92)])
print('voice',round(vr,1),'nhac',round(mr,1),'gain can',round(vr-17.3-mr,2))
def bands(a):
    S=np.abs(np.fft.rfft(a))**2;f=np.fft.rfftfreq(len(a),1/SR);T=S.sum()
    return [round(10*np.log10(S[(f>=l)&(f<h)].sum()/T),1) for l,h in[(30,120),(120,400),(400,1200),(1200,3000)]]
print('dai tan nhac moi',bands(x.mean(1)[SR*10:SR*40]))
