import json,numpy as np,wave,matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
T="/Users/mira/video-tools/tmp/clip23b/"
d=json.load(open(T+"mwarp.json")); mo=np.array([x["open"] if x else np.nan for x in d])
w=wave.open(T+"sample16.wav"); a=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768
env=np.array([np.sqrt(np.mean(a[i:i+533]**2)) for i in range(0,len(a)-533,533)])
t=np.arange(len(env))/30-0.5
fig,ax=plt.subplots(1,1,figsize=(22,5))
ax.plot(t,env/env.max(),label="nhac"); ax.plot(np.arange(len(mo))/30,mo/np.nanmax(mo),label="mieng")
words="Hai 0.62|chị 1.04|em 1.20|mình 1.42|sẽ 1.72|đùm 2.08|bọc 2.30|nhau 2.48|mà 2.64|sống 2.84|Sướng 3.84|khổ 4.16|gì 4.38|chị 5.04|em 5.12|mình 5.30|cũng 5.42|sẽ 5.68|cùng 6.00|nhau 6.20|Em 6.88|chịu 7.04|không 7.32|Hai 8.08|chị 8.20|em 8.38|mình 8.64"
for wd in words.split("|"):
    s,tt=wd.split(); ax.text(float(tt)-0.5,1.05,s,fontsize=10); ax.axvline(float(tt)-0.5,color='gray',alpha=.2)
ax.set_xlim(0,8.5); ax.set_xticks(np.arange(0,8.5,0.25)); ax.grid(alpha=.3); ax.legend()
plt.tight_layout(); plt.savefig(T+"curves2.png",dpi=70)
