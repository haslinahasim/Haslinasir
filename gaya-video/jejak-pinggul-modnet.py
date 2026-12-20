import onnxruntime as ort, numpy as np, subprocess, json, sys, cv2
sess=ort.InferenceSession('/root/.easy-edit-model' if False else __import__('os').path.expanduser('~/easy-edit/models/modnet.onnx'))
inp=sess.get_inputs()[0].name
def track(path, ss, dur):
    W,H=288,512
    p=subprocess.Popen(["ffmpeg","-v","error","-ss",str(ss),"-t",str(dur),"-i",path,"-vf","fps=10,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,scale=288:512","-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE)
    out=[]
    while True:
        b=p.stdout.read(W*H*3)
        if len(b)<W*H*3: break
        im=np.frombuffer(b,np.uint8).reshape(H,W,3).astype(np.float32)
        x=((im/255-0.5)/0.5).transpose(2,0,1)[None]
        m=sess.run(None,{inp:x})[0][0,0]
        bw=(m>0.5).astype(np.uint8); n,lab,st,cen=cv2.connectedComponentsWithStats(bw)
        if n<2: out.append(None); continue
        k=1+np.argmax(st[1:,cv2.CC_STAT_AREA]); x0,y0,w,h,a=st[k]
        top=y0*1920/512
        hy=top+490; r=int(hy*512/1920); rows=(lab[max(0,r-8):min(H,r+8)]==k)
        xs=np.where(rows.any(0))[0]
        hx=(xs.mean()*1080/288) if len(xs) else (x0+w/2)*1080/288
        out.append([float(top),float(hy),float(hx)])
    return out
res={"a":track("a.mov",0.3,15.0),"b":track("b.mov",0.2,8.1)}
json.dump(res,open("track.json","w")); print({k:len(v) for k,v in res.items()}); print(res["a"][::10]); print(res["b"][::10])
