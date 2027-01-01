import json, subprocess, re
from pathlib import Path
import numpy as np
B=Path("/workspace/aifrontline/year-review-2026/build")
for p in sorted((B/".align-cache").iterdir()):
 d=json.loads(p.read_text())
 t=json.dumps(d,ensure_ascii=False)
 if not isinstance(d,list): 
  print("other",p.name,str(d)[:150]); continue
 txt="".join(str(w.get("text","")) for w in d if isinstance(w,dict))
 if any(x in txt for x in ["Knowing","懂得","懂技术","Marcus","马库斯"]):
  print("=== ",p.name)
  for w in d:
   lo,hi=(121,140) if "-en-" in p.name else (119,134)
   if lo<=w["start"]<=hi: print(f'{w["start"]:.2f}-{w["end"]:.2f} {w["text"]}',end=" | ")
  print()

def audio(p,start,dur):
 r=subprocess.check_output(["ffmpeg","-v","error","-ss",str(start),"-i",str(p),"-t",str(dur),"-vn","-ac","1","-ar","16000","-f","f32le","-"])
 return np.frombuffer(r,dtype=np.float32)

for l,windows in {"en":[(126.2,127.8),(133.7,135.2)],"zh":[(123.1,124.6),(130.1,131.6)]}.items():
 base=audio(B/f"ep11-{l}-2027-16x9.mp4",120,16)
 for n in [f"ep11-{l}-2027.mp4",f"long-{l}-parts/part-11.mp4"]:
  a=audio(B/n,120,16); k=min(len(a),len(base))
  print(n,"corr",np.corrcoef(a[:k],base[:k])[0,1])
 for s,e in windows:
  print("=== energy",l,s,e)
  vals=[]
  for t in np.arange(s,e,0.05):
   x=base[int((t-120)*16000):int((t-120+.05)*16000)]
   db=20*np.log10(np.sqrt(np.mean(x*x))+1e-9)
   vals.append(f"{t:.2f}:{db:.0f}")
  print(" ".join(vals))
