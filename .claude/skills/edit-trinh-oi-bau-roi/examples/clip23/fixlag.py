import json,numpy as np
T="/Users/mira/video-tools/tmp/clip23b/"
w=json.load(open(T+"warp_v1.json")); v=np.array(w["virt"]); t=np.arange(len(v))/30
pts=[(0,0.07),(1.0,0.13),(1.5,0.13),(2.0,0.10),(2.5,0.05),(3.0,0.07),(4.5,0.07),(5.0,0.04),(5.5,0.12),(6.0,0.07),(6.5,0.02),(7.0,-0.10),(7.5,0.0),(8.5,0.0)]
lag=np.interp(t,[p[0] for p in pts],[p[1] for p in pts])
ker=np.exp(-0.5*(np.arange(-15,16)/6)**2); ker/=ker.sum(); lag=np.convolve(np.pad(lag,15,mode='edge'),ker,'valid')
nv=np.interp(t+lag,t,v,right=v[-1]+(t[-1]+lag[-1]-t[-1])); nv=np.maximum.accumulate(nv)
sp=np.gradient(nv)*30; print("speed %.2f-%.2f"%(sp.min(),sp.max()))
w["virt"]=nv.tolist(); json.dump(w,open(T+"warp.json","w"))
