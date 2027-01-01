import subprocess, io
from pathlib import Path
from PIL import Image,ImageDraw
import numpy as np
B=Path("/workspace/aifrontline/year-review-2026/build")
F=Path(__file__).parent

def frame(p,t):
 r=subprocess.check_output(["ffmpeg","-v","error","-ss",f"{t:.4f}","-i",str(p),"-frames:v","1","-f","image2pipe","-vcodec","png","-"])
 return Image.open(io.BytesIO(r)).convert("RGB")

rows=[
 ("en",[126.95,127.033,127.10,127.133,134.40,134.467,134.50,134.533]),
 ("zh",[123.70,123.90,123.967,124.00,130.80,130.867,130.90,130.933])
]
for l,ts in rows:
 sheet=Image.new("RGB",(4*480,2*300),(0,0,0))
 for i,t in enumerate(ts):
  im=frame(B/f"ep11-{l}-2027-16x9.mp4",t)
  # portrait content is centered
  c=im.crop((650,0,1270,1080)).resize((186,324))
  # use whole frame
  small=im.resize((480,270))
  sheet.paste(small,((i%4)*480,(i//4)*300+25))
  ImageDraw.Draw(sheet).text(((i%4)*480+5,(i//4)*300+5),f"{l} {t}",fill="white")
 sheet.save(F/f"before-{l}.jpg",quality=90)
 t=ts[0]
 ims=[frame(B/n,t) for n in [f"ep11-{l}-2027-16x9.mp4",f"long-{l}-parts/part-11.mp4",f"ep11-{l}-2027.mp4"]]
 print(l,"diff 16x9 vs part",np.abs(np.asarray(ims[0],dtype=float)-np.asarray(ims[1],dtype=float)).mean())
 ims[1].save(F/f"part11-{l}.jpg",quality=90)

def audio(p):
 r=subprocess.check_output(["ffmpeg","-v","error","-ss","120","-i",str(p),"-t","16","-vn","-ac","1","-ar","16000","-f","f32le","-"])
 return np.frombuffer(r,dtype=np.float32)
for l in ["en","zh"]:
 a=audio(B/f"ep11-{l}-2027-16x9.mp4")[1000:-1000]
 b=audio(B/f"long-{l}-parts/part-11.mp4")
 best=[]
 for lag in range(-480,481,16):
  c=np.dot(a[::4],b[1000+lag:1000+lag+len(a):4])
  best.append((float(c),lag))
 print(l,"best lag samples",max(best), "zero", [x for x in best if x[1]==0])
 p=B/f"ep11-{l}-2027-16x9.mp4"
 k=subprocess.check_output(["ffprobe","-v","error","-select_streams","v","-skip_frame","nokey","-read_intervals","100%150","-show_entries","frame=pts_time","-of","csv=p=0",str(p)]).decode().split()
 print(l,"keyframes",k)
