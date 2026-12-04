# Measure cut rate, motion, audio density for a list of videos (Python 3.10+, numpy, ffmpeg on PATH).
# usage: python analyze.py a.mp4 [b.mp4 ...]   (OUTJSON=metrics.json to choose the output file)
# Targets vs Meanwhile Mayank's recent reels: motion_mean 6.5-8.5, still_frame_frac <= 0.06, still_1s_windows 0.
import subprocess, sys, json, re, os, numpy as np
FF = 'ffmpeg'

def dur(p):
    o = subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p],capture_output=True,text=True).stdout
    return float(o.strip())

def scenes(p, th=0.3):
    o = subprocess.run([FF,'-hide_banner','-i',p,'-vf',f"select='gt(scene,{th})',showinfo",'-an','-f','null','-'],capture_output=True,text=True,encoding='utf-8',errors='ignore').stderr
    return [float(x) for x in re.findall(r'pts_time:([\d.]+)', o)]

def motion(p):
    # small grey frames at 10 fps -> mean abs diff per frame pair
    W,H=90,160
    pr = subprocess.run([FF,'-v','error','-i',p,'-vf',f'fps=10,scale={W}:{H},format=gray','-f','rawvideo','-'],capture_output=True)
    a = np.frombuffer(pr.stdout,np.uint8)
    n = len(a)//(W*H); a=a[:n*W*H].reshape(n,H,W).astype(np.float32)
    d = np.abs(np.diff(a,axis=0)).mean(axis=(1,2))
    return d

def audio(p):
    pr = subprocess.run([FF,'-v','error','-i',p,'-ac','1','-ar','8000','-f','s16le','-'],capture_output=True)
    x = np.frombuffer(pr.stdout,np.int16).astype(np.float32)/32768
    if len(x)==0: return {}
    hop=400  # 50 ms
    n=len(x)//hop; e=np.sqrt((x[:n*hop].reshape(n,hop)**2).mean(1)+1e-12)
    db=20*np.log10(e)
    # onsets: rise > 6 dB vs 150ms prior min
    on=0; last=-10
    for i in range(3,n):
        if db[i]-db[i-3:i].min()>6 and db[i]>-35 and i-last>4: on+=1; last=i
    # high-frequency share (sfx/whoosh proxy) via simple diff energy
    hf = np.sqrt((np.diff(x)**2).mean())/ (np.sqrt((x**2).mean())+1e-9)
    silent = float((db<-40).mean())
    return dict(onsets_per_s=on/(len(x)/8000), loud_std_db=float(db[db>-60].std()), silent_frac=silent, hf_ratio=float(hf))

def main(paths):
  out={}
  for p in paths:
      D=dur(p); sc=scenes(p,0.3); sc2=scenes(p,0.15)
      m=motion(p)
      still=(m<0.6).mean()
      # windows of 1s with tiny motion
      w=[m[i:i+10].mean() for i in range(0,len(m)-10,10)]
      stillwin=float(np.mean([x<0.8 for x in w])) if w else 0
      cuts=[t for t in sc if t>0.2]
      asl = D/(len(cuts)+1)
      first3=[t for t in sc2 if t<3]
      out[os.path.basename(p)]=dict(dur=round(D,1),cuts_03=len(cuts),cuts_per_min=round(len(cuts)/D*60,1),avg_shot_s=round(asl,2),
          changes_015=len(sc2), changes_015_per_min=round(len(sc2)/D*60,1), hook_changes_first3s=len(first3),
          motion_mean=round(float(m.mean()),2), motion_median=round(float(np.median(m)),2), still_frame_frac=round(float(still),3), still_1s_windows=round(stillwin,3),
          cut_times=[round(t,2) for t in cuts], **{k:round(v,3) for k,v in audio(p).items()})
      print(os.path.basename(p), json.dumps({k:v for k,v in out[os.path.basename(p)].items() if k!='cut_times'}), flush=True)
  json.dump(out, open(os.environ.get('OUTJSON','metrics.json'),'w'), indent=1)
  return out

if __name__ == '__main__':
  main(sys.argv[1:])
