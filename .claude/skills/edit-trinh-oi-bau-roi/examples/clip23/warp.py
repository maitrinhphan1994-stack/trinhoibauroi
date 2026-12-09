import json,numpy as np,sys
T="/Users/mira/video-tools/tmp/clip23b/"
A0=float(sys.argv[1]); A1=float(sys.argv[2]); G0=float(sys.argv[3]); GL=float(sys.argv[4]); SIG=float(sys.argv[5])
path=np.array(json.load(open(T+"path7737.json")))/30.0
ta=path[:,0]+0.45; tv=path[:,1]+0.0
virt=np.where(tv<G0,tv,np.where(tv<G0+GL,G0,tv-GL))
fps=30; grid=np.arange(A0,A1,1/fps)
med=np.array([np.median(virt[np.abs(ta-g)<0.02]) if np.any(np.abs(ta-g)<0.02) else np.nan for g in grid])
ok=~np.isnan(med); med=np.interp(grid,grid[ok],med[ok])
# pad edges linearly then gaussian smooth
k=int(SIG*fps*3); s=SIG*fps; ker=np.exp(-0.5*(np.arange(-k,k+1)/s)**2); ker/=ker.sum()
pad=np.concatenate([2*med[0]-med[1:k+1][::-1], med, 2*med[-1]-med[-k-1:-1][::-1]])
sm=np.convolve(pad,ker,'valid')
sm=np.maximum.accumulate(sm)
sp=np.gradient(sm)*fps
print("speed min %.2f max %.2f"%(sp.min(),sp.max()))
for g,v,s_ in zip(grid[::9],sm[::9],sp[::9]): print(f"a{g:.2f} v{v:.2f} x{s_:.2f}",end=" | ")
json.dump(dict(A0=A0,G0=G0,GL=GL,virt=sm.tolist()),open(T+"warp.json","w"))
