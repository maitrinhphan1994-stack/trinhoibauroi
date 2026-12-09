import json, numpy as np, sys
sys.path.insert(0,'.')
from islands import vad
# nội dung giữ (giờ nguồn), drop = đoạn bỏ (ngập ngừng/lặp), keep = giữ nguyên (biểu cảm nhìn màn hình)
CFG = json.load(open('cuts.json'))
MINSIL, PRE, POST = 0.30, 0.12, 0.10
segs=[]; gaps=[]
for c in CFG:
    f=c['f']; v=vad(f'audio/{f}.wav').copy()
    # đóng khe <0.18s
    n=len(v); i=0
    while i<n:
        if not v[i]:
            j=i
            while j<n and not v[j]: j+=1
            if j-i<18 and i>0 and j<n: v[i:j]=True
            i=j
        else: i+=1
    for ws in json.load(open(f'tr_{f}.json')):
        for w0,w1,tx,p in ws:
            if p>=0.5: v[int(w0*100):int(min(w1,w0+0.4)*100)]=True
    for d0,d1 in c.get('drop',[]): v[int(d0*100):int(d1*100)]=False
    for k0,k1 in c.get('keep',[]): v[int(k0*100):int(k1*100)]=True
    a,b=int(c['a']*100),int(c['b']*100); m=v[a:b]
    # vùng có tiếng
    reg=[]; i=0
    while i<len(m):
        if m[i]:
            j=i
            while j<len(m) and m[j]: j+=1
            reg.append([(a+i)/100,(a+j)/100]); i=j
        else: i+=1
    reg=[r for r in reg if r[1]-r[0]>=0.06 or any(k0<=r[0]<k1 for k0,k1 in c.get('keep',[]))]
    out=[]
    for s,e in reg:
        s=max(c['a'],s-PRE); e=min(c['b'],e+POST)
        if out and s-out[-1][1] < MINSIL - PRE - POST: out[-1][1]=e
        elif out and s<=out[-1][1]: out[-1][1]=e
        else:
            if out: gaps.append((f,out[-1][1],s))
            out.append([s,e])
    for s,e in out: segs.append({'f':f,'a':round(s,2),'b':round(e,2)})
json.dump(segs,open('segs.json','w'),indent=0)
tot=sum(s['b']-s['a'] for s in segs)
print(len(segs),'đoạn, tổng',round(tot,1),'s nguồn ->',round(tot/1.2,1),'s @1.2x')
for g in gaps:
    if g[2]-g[1]>0.6: print('khe',g[0],round(g[1],2),round(g[2],2),round(g[2]-g[1],2))
