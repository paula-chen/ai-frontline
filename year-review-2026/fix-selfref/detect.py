import subprocess,re,json,io
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw
B=Path("/workspace/aifrontline/year-review-2026/build")
F=Path(__file__).parent

def parse(p):
 def sec(s):
  h,m,x=s.replace(",",".").split(":");return int(h)*3600+int(m)*60+float(x)
 out=[]
 for block in p.read_text().strip().split("\n\n"):
  ls=block.splitlines()
  a,b=ls[1].split(" --> ")
  out.append([sec(a),sec(b),"\n".join(ls[2:])])
 return out

def frame(p,t):
 r=subprocess.check_output(["ffmpeg","-v","error","-ss",f"{t:.4f}","-i",str(p),"-frames:v","1","-f","image2pipe","-vcodec","png","-"])
 return Image.open(io.BytesIO(r)).convert("RGB")

if __name__=="__main__":
 for l,s,e in [("en",126,156),("zh",123,146)]:
  print("=== captions",l)
  for i,c in enumerate(parse(B/f"ep11-{l}-2027.srt"),1):
   if s-5<=c[0]<=e: print(i,c)
  # Detect yellow overlay in portrait at points near its edge.
  p=B/f"ep11-{l}-2027.mp4"
  cmd=["ffmpeg","-v","error","-ss",str(s),"-i",str(p),"-t",str(e-s),"-vf","crop=900:8:60:856","-f","rawvideo","-pix_fmt","rgb24","-"]
  raw=subprocess.check_output(cmd)
  arr=np.frombuffer(raw,np.uint8).reshape(-1,8,900,3).astype(int)
  yel=((arr[:,:,:,0]>190)&(arr[:,:,:,1]>170)&(arr[:,:,:,2]<100)).sum(axis=(1,2))
  on=yel>200
  prev=None
  for i,v in enumerate(on):
   if prev is None or v!=prev:
    print(l,"overlay",bool(v),"at",round(s+i/30,4),"frame",round(s*30)+i,"yellow",int(yel[i]))
    prev=v
  j=json.loads(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration:stream=codec_type,width,height,r_frame_rate,duration,start_time,nb_frames,pix_fmt,color_space,color_range","-of","json",str(B/f"ep11-{l}-raw.mp4")]))
  print("raw",j)

 sheet=Image.new("RGB",(1920,1080))
 items=[
  (f"ep11-{l}-2027-16x9.mp4",s+12),
  (f"long-{l}-parts/part-11.mp4",s+12),
 ]
 for i,(n,t) in enumerate(items):
  sheet.paste(frame(B/n,t).resize((960,540)),(i*960,0))
 raw=frame(B/f"ep11-{l}-raw.mp4",s+12)
 print(l,"raw frame",raw.size)
 sheet.paste(raw.resize((304,540)),(0,540))
 port=frame(B/f"ep11-{l}-2027.mp4",s+(8.5 if l=="en" else 8))
 sheet.paste(port.resize((304,540)),(320,540))
 sheet.save(F/f"compare-{l}.jpg",quality=91)
