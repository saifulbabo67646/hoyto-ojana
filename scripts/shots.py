# Shot-change detector robust to whip/blur transitions: colour-histogram + structural distance between frames 0.5 s apart
# (title zone = top 25 % ignored). usage: python shots.py a.mp4 [b.mp4 ...]  (OUTJSON=shots.json)
# Targets: 21-34 framings/min, first4s >= 3. Calibrated against a hand count of a Mayank reel.
import subprocess, sys, json, os, numpy as np
W,H,F=72,128,6
def frames(p):
    pr=subprocess.run(['ffmpeg','-v','error','-i',p,'-vf',f'fps={F},scale={W}:{H}','-pix_fmt','rgb24','-f','rawvideo','-'],capture_output=True)
    a=np.frombuffer(pr.stdout,np.uint8); n=len(a)//(W*H*3); return a[:n*W*H*3].reshape(n,H,W,3)
def hist(f):
    # ignore top 25% (titles)
    g=f[int(H*0.25):].reshape(-1,3)//32
    idx=g[:,0]*64+g[:,1]*8+g[:,2]
    h=np.bincount(idx,minlength=512).astype(np.float32); return h/h.sum()
res={}
for p in sys.argv[1:]:
    fr=frames(p); hs=np.array([hist(f) for f in fr]); n=len(hs)
    lag=3  # 0.5 s
    d=np.array([0.5*np.abs(hs[i]-hs[i-lag]).sum() for i in range(lag,n)])
    # structural diff too (grey thumbnails) to catch same-palette set changes
    g=fr[:,int(H*0.25):].mean(3)
    s=np.array([np.abs(g[i]-g[i-lag]).mean() for i in range(lag,n)])
    score=d+ s/120
    th=0.38
    cuts=[]; last=-99
    for i in range(1,len(score)-1):
        if score[i]>th and score[i]>=score[i-1] and score[i]>=score[i+1] and i-last>=4:
            cuts.append(round((i+lag-1)/F,2)); last=i
    D=n/F
    res[os.path.basename(p)]=dict(dur=round(D,1),shots=len(cuts)+1,shots_per_min=round((len(cuts)+1)/D*60,1),asl=round(D/(len(cuts)+1),2),
        first4s=len([c for c in cuts if c<4]),cuts=cuts)
    r=res[os.path.basename(p)]; print(os.path.basename(p),r['dur'],r['shots'],r['shots_per_min'],r['asl'],'first4s:',r['first4s'],flush=True)
json.dump(res,open(os.environ.get('OUTJSON','shots.json'),'w'),indent=1)
