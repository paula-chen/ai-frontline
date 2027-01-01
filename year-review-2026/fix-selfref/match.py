import subprocess,json,io,re,difflib
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw
from concurrent.futures import ThreadPoolExecutor
B=Path("/workspace/aifrontline/year-review-2026/build")
F=Path(__file__).parent

def audio(p):
 r=subprocess.check_output(["ffmpeg","-v","error","-i",str(p),"-vn","-ac","1","-ar","4000","-f","f32le","-"])
 return np.frombuffer(r,dtype=np.float32)

def clips(l):
 out=[]
 for i in range(1,11):
  names=[p for p in sorted(B.glob(f"short-{l}-{i:02d}-*.mp4")) if not p.name.endswith("-raw.mp4")]
  assert len(names)==1,names
  p=names[0]
  out.append((B/(p.stem+"-raw.mp4"),p,p.with_suffix(".srt")))
 out.append((B/f"ep11-{l}-raw.mp4",B/f"ep11-{l}-2027.mp4",B/f"ep11-{l}-2027.srt"))
 return out

def corr(a,b,lag=0):
 if lag>0: x,y=a[:-lag],b[lag:]
 elif lag<0: x,y=a[-lag:],b[:lag]
 else: x,y=a,b
 n=min(len(x),len(y));x=x[:n];y=y[:n]
 return float(np.dot(x,y)/(np.linalg.norm(x)*np.linalg.norm(y)+1e-9))

def check(item):
 l,i,(raw,final,srt)=item
 a=audio(raw); b=audio(final)
 c0=corr(a,b)
 # segment correlations to catch internal edits
 segs=[]
 n=min(len(a),len(b))
 for k in range(5):
  s,e=k*n//5,(k+1)*n//5
  segs.append(round(corr(a[s:e],b[s:e]),4))
 w=B/f"long-{l}-parts/audio-{i:02d}.wav"
 c=corr(a,audio(w))
 best=None
 if c0<.98:
  best=max((corr(a,b,lag),lag/4000) for lag in range(-800,801,8))
 return dict(name=final.name,corr=round(c0,4),segments=segs,long_audio_corr=round(c,4),best=best,raw_newer_than_final=raw.stat().st_mtime>final.stat().st_mtime)

def frame(p,t=10):
 r=subprocess.check_output(["ffmpeg","-v","error","-ss",str(t),"-i",str(p),"-frames:v","1","-vf","scale=540:960","-f","image2pipe","-vcodec","png","-"])
 return Image.open(io.BytesIO(r)).convert("RGB")

if __name__=="__main__":
 items=[(l,i,c) for l in ["en","zh"] for i,c in enumerate(clips(l),1)]
 with ThreadPoolExecutor(4) as ex:
  res=list(ex.map(check,items))
 (F/"match.json").write_text(json.dumps(res,indent=1))
 for x in res: print(json.dumps(x))
 for l in ["en","zh"]:
  sheet=Image.new("RGB",(6*270,2*500))
  for i,(raw,fin,s) in enumerate(clips(l)):
   im=frame(raw).resize((270,480))
   d=ImageDraw.Draw(im)
   for y in range(0,1920,200):
    yy=y//4
    d.line((0,yy,270,yy),fill=(255,0,0))
    d.text((2,yy),str(y),fill=(255,255,0))
   sheet.paste(im,((i%6)*270,(i//6)*500+20))
   ImageDraw.Draw(sheet).text(((i%6)*270+4,(i//6)*500+3),raw.name,fill="white")
  sheet.save(F/f"grid-{l}.jpg",quality=90)
