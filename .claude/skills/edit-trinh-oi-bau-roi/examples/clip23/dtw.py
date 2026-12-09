import json,numpy as np,wave,sys
T="/Users/mira/video-tools/tmp/clip23b/"
take=sys.argv[1]; v0,v1=float(sys.argv[2]),float(sys.argv[3]); a0,a1=float(sys.argv[4]),float(sys.argv[5])
d=json.load(open(T+f"m{take}.json")); mo=np.array([x["open"] if x else 0 for x in d])
w=wave.open(T+"sample16.wav"); a=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768
env=np.array([np.sqrt(np.mean(a[i:i+533]**2)) for i in range(0,len(a)-533,533)])
env=np.convolve(env,np.ones(3)/3,'same')
def nz(x): x=x-np.percentile(x,5); return np.clip(x/np.percentile(x,95),0,1.2)
A=nz(env)[int(a0*30):int(a1*30)]; V=nz(mo)[int(v0*30):int(v1*30)]
# derivative features too
fa=np.stack([A,np.gradient(A)*3],1); fv=np.stack([V,np.gradient(V)*3],1)
n,m=len(A),len(V); C=((fa[:,None,:]-fv[None,:,:])**2).sum(-1)
D=np.full((n+1,m+1),np.inf); D[0,0]=0; P=np.zeros((n+1,m+1),int)
# steps: (1,1),(1,2),(2,1) -> slope 0.5..2
for i in range(1,n+1):
    for j in range(1,m+1):
        best=D[i-1,j-1]+C[i-1,j-1]*2;p=0
        if j>=2:
            c=D[i-1,j-2]+C[i-1,j-2]+C[i-1,j-1]*2
            if c<best: best,p=c,1
        if i>=2:
            c=D[i-2,j-1]+C[i-2,j-1]+C[i-1,j-1]*2
            if c<best: best,p=c,2
        D[i,j]=best;P[i,j]=p
i,j=n,m;path=[]
while i>0 and j>0:
    path.append((i-1,j-1)); p=P[i,j]
    if p==0: i,j=i-1,j-1
    elif p==1: i,j=i-1,j-2
    else: i,j=i-2,j-1
path=path[::-1]
pa=np.array(path)/30.0
out=[]
for t in np.arange(0,a1-a0,0.25):
    k=np.argmin(abs(pa[:,0]-t)); out.append((round(t+a0,2),round(pa[k,1]+v0,2)))
print(" ".join(f"{x}->{y}" for x,y in out))
json.dump(path,open(T+f"path{take}.json","w"))
