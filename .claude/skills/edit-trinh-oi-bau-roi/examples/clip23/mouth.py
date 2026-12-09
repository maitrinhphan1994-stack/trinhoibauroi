import sys,subprocess,numpy as np,json,mediapipe as mp
src,vf,W,H,out=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),sys.argv[5]
p=subprocess.Popen([sys.argv[6],"-v","error","-i",src,"-vf",vf+f",scale={W}:{H},format=rgb24","-f","rawvideo","-"],stdout=subprocess.PIPE)
fm=mp.solutions.face_mesh.FaceMesh(static_image_mode=False,refine_landmarks=True,max_num_faces=1)
res=[]
while True:
    b=p.stdout.read(W*H*3)
    if len(b)<W*H*3: break
    img=np.frombuffer(b,np.uint8).reshape(H,W,3)
    r=fm.process(img)
    if not r.multi_face_landmarks: res.append(None); continue
    L=np.array([[l.x*W,l.y*H] for l in r.multi_face_landmarks[0].landmark])
    d=lambda a,b: float(np.linalg.norm(L[a]-L[b]))
    face=d(10,152)
    res.append(dict(open=d(13,14)/face, outer=d(0,17)/face, width=d(61,291)/face, cx=float(L[13][0]),cy=float(L[13][1])))
json.dump(res,open(out,"w"))
print(out,len(res),sum(r is None for r in res))
