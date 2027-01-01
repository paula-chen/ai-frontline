import json,subprocess,re,sys,shutil
import numpy as np
from render import *
from detect import frame
from portrait import write_srt

def audio(p,start=None,dur=None,sr=8000):
 cmd=["ffmpeg","-v","error"]
 if start is not None:cmd+=["-ss",f"{start:.6f}"]
 cmd+=["-i",str(p)]
 if dur is not None:cmd+=["-t",f"{dur:.6f}"]
 cmd+=["-vn","-ac","1","-ar",str(sr),"-f","f32le","-"]
 return np.frombuffer(subprocess.check_output(cmd),dtype=np.float32)

def corr(a,b):
 n=min(len(a),len(b))
 a=a[:n];b=b[:n]
 return float(np.dot(a,b)/(np.linalg.norm(a)*np.linalg.norm(b)+1e-12))

results={}
for l in ["en","zh"]:
 data=json.loads((F/f"timeline-{l}.json").read_text())
 out=B/f"long-{l}-2026-review-v2.mp4"
 probe=json.loads(subprocess.check_output(["ffprobe","-v","error","-show_streams","-show_format","-of","json",str(out)]))
 offset=0;caps=[];sync=[]
 for e in data:
  for a,b,t in e["captions"]:
   caps.append([a+offset/30,b+offset/30,t])
  offset+=e["frames"]
 write_srt(B/f"long-{l}-2026-review-v2.srt",caps)
 # Compare audio at the beginning of every episode and around the cut.
 offset=0;samples=[]
 for e in data:
  start=offset/30
  d=e["frames"]/30
  samples.append((start+1,start+1,min(3,d-1),e["episode"]))
  if e["episode"]==11:
   c=CUT[l][0]/30
   samples.append((start+c-10,start+c-10,20,11))
   cut=start+c
  offset+=e["frames"]
 for t,_,d,i in samples:
  e=data[i-1]
  localstart=sum(x["frames"] for x in data[:i-1])/30
  x=audio(out,t,d)
  y=audio(epdir(e)/"audio.wav",t-localstart,d)
  sync.append(round(corr(x,y),4))
 violations=[]
 for i,(a,b,t) in enumerate(caps):
  ls=t.splitlines()
  if len(ls)>2 or any(len(x)>(42 if l=="en" else 22) for x in ls):violations.append(("length",a,t))
  if i and a<caps[i-1][1]-.01:violations.append(("overlap",a,t))
  if re.search("Paula|四十多年|40 years|forty years",t,re.I):violations.append(("personal",a,t))
 # Previews
 selected={}
 offset=0
 for e in data:
  for j,s in enumerate(e["shots"]):
   k=s["kind"]
   if k in ("avatar","number","screen","stock") and k not in selected:
    length=(s["end"]-s["start"])/30
    available=[(max(a,s["start"]/30),min(b,s["end"]/30)) for a,b,t in e["captions"] if min(b,s["end"]/30)-max(a,s["start"]/30)>.7]
    valid=[(max(a,s["start"]/30+.6),min(b,s["end"]/30-.2)) for a,b in available]
    valid=[x for x in valid if x[1]-x[0]>.4]
    preferred=(l=="en" and e["episode"]>=3) or (l=="zh" and e["episode"]>=3)
    clean=k!="screen" or not (F/"screens"/f'reader-{s["data"].get("src")}.png').exists()
    if length>=2.2 and valid and preferred and clean:
     a,b=valid[0]
     selected[k]=offset/30+(a+b)/2
  offset+=e["frames"]
 previews=[]
 for i,k in enumerate(["avatar","number","screen","stock"],1):
  t=selected[k];p=B/f"preview-long-{l}-{i}.jpg"
  frame(out,t).save(p,quality=93)
  previews.append(dict(path=str(p),kind=k,time=t))
 frames=[]
 for delta in [-9,-2,-.2,.2,2,9]:
  frames.append(frame(out,cut+delta).resize((960,540)))
 sheet=Image.new("RGB",(1920,1620))
 for i,im in enumerate(frames):sheet.paste(im,((i%2)*960,(i//2)*540))
 sheet.save(F/f"verify-cut-{l}.jpg",quality=90)
 clip=F/f"verify-{l}-cut.wav"
 run(["ffmpeg","-y","-v","error","-ss",f"{cut-10:.6f}","-i",out,"-t","20","-vn","-ac","1","-ar","16000",clip])
 results[l]=dict(path=str(out),duration=float(probe["format"]["duration"]),expected=offset/30,
  streams=[{k:s.get(k) for k in ["codec_type","codec_name","width","height","r_frame_rate","duration","start_time","nb_frames"]} for s in probe["streams"]],
  cut=cut,sync=sync,caption_violations=violations,stats=stats(data),previews=previews)
 shutil.copy2(epdir(data[10])/"episode.mp4",B/f"ep11-{l}-2027-16x9-v2.mp4")
 print(l,json.dumps(results[l],ensure_ascii=False),flush=True)
(F/"verification.json").write_text(json.dumps(results,ensure_ascii=False,indent=2))
