import sys,os,numpy as np
S=os.path.expanduser('~/.claude/skills/edit-trinh-oi-bau-roi/scripts/music.py')
src=open(S).read().split('# ---------- phong cách')[0]
sys.argv=['x','vui','x.wav','14.0','--seed','52']
exec(src)
b=.6;bar=2.4
def shutter():
    n=int(SR*.13);t=np.arange(n)/SR;s=np.zeros(n)
    for t0,g,d in[(0,1,420),(.052,.8,520)]:
        i=int(t0*SR);m=n-i;tt=np.arange(m)/SR
        w=np.random.randn(m);w=np.diff(w,prepend=0)
        s[i:]+=g*(w*.6+np.sin(2*np.pi*2600*tt)*.5+np.sin(2*np.pi*5200*tt)*.3)*np.exp(-tt*d)
    return s
def sparkle(t):
    for j,n in enumerate([84,88,91,96]): put(t+.06*j,glock(n,1.4),.2,.25*(j-1.5)/1.5)
prog=[(48,[60,64,67]),(45,[60,64,69]),(41,[60,65,69]),(43,[59,62,67]),(48,[60,64,67])]
hook=[[76,79,None,84],[81,None,79,76],[77,81,None,84],[79,None,74,71],[76,79,None,84]]
for k in range(5):
    t0=.0+k*bar;bs,ch=prog[k]
    # nua dau: dan nhe cho hoi hop
    for h in range(4):
        put(t0+h*b/2,pluck(ch[h%3]+12,.3,.6),.32,-.2+.13*h)
        put(t0+h*b/2,noise_hit(90,.05),.07,.3)
    put(t0,bass(bs-12,.5),.55)
    # nua sau: tach! vao nhip
    t1=t0+2*b
    put(t1-.015,shutter(),.85);put(t1,kick(),.8);put(t1,clap(),.5,.1);put(t1,noise_hit(9,.7),.2);sparkle(t1)
    for h in range(4):
        tt=t1+h*b/2
        if h%2==0: put(tt,kick(),.6)
        else: put(tt,clap(),.3,.1)
        put(tt,noise_hit(90,.05),.1,.3);put(tt,bass(bs-12,.26),.5)
        put(tt,sum(pluck(n,.34,.7) for n in ch)/2.2,.42,-.2)
        if hook[k][h]: put(tt,glock(hook[k][h],1.2),.34,.15)
final_chord(12.0,[36,48,60,64,67,72]);put(12,glock(84,2.4),.33);put(12,noise_hit(7,1),.12)
n=int(SR*DUR);x=np.stack([L[:n],R[:n]],1);rev=np.zeros_like(x)
for d,g in[(.029,.3),(.043,.26),(.067,.22),(.109,.17),(.157,.13),(.223,.1)]:
    k=int(d*SR);rev[k:,0]+=g*x[:-k,1];rev[k:,1]+=g*x[:-k,0]
x=x+.28*rev;f=int(SR*.8);x[-f:]*=(np.linspace(1,0,f)**1.5)[:,None];x=x/np.max(np.abs(x))*.89
with wave.open('nhac2.wav','wb') as w:
    w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x*32767).astype(np.int16).tobytes())
print('ok')
