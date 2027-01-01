import os, json, subprocess, hashlib, re
from pathlib import Path
B=Path("/workspace/aifrontline/year-review-2026/build")
for l in ["en","zh"]:
 for n in [f"ep11-{l}-2027-16x9.mp4",f"ep11-{l}-2027.mp4",f"long-{l}-parts/part-11.mp4",f"long-{l}-2026-review.mp4",f"long-{l}-parts/part-00.mp4"]:
  p=B/n
  j=json.loads(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration:stream=codec_type,codec_name,width,height,r_frame_rate,duration,start_time,nb_frames,sample_rate,channels,time_base,pix_fmt,profile","-of","json",str(p)]))
  print(n, j["format"]["duration"], j["streams"])
 print((B/f"long-{l}-parts/concat.txt").read_text())
for p in sorted((B/".align-cache").iterdir()):
 t=p.read_text()
 try:
  t2=json.dumps(json.loads(t),ensure_ascii=False)
 except Exception: t2=t
 if any(x in t2 for x in ["Knowing","懂技术","准确预测"]):
  print("CACHE",p,len(t),t2[:250])
