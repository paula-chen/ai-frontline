import os, json, subprocess, hashlib, re
from pathlib import Path
B=Path("/workspace/aifrontline/year-review-2026/build")
files=[]
for l in ["en","zh"]:
 for n in [f"ep11-{l}-2027-16x9.mp4",f"ep11-{l}-2027.mp4",f"ep11-{l}-raw.mp4",f"long-{l}-parts/part-11.mp4",f"long-{l}-2026-review.mp4",f"long-{l}-parts/part-00.mp4"]:
  p=B/n
  j=json.loads(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration:format_tags:stream=codec_type,codec_name,width,height,r_frame_rate,duration,start_time,nb_frames,sample_rate,channels,time_base,pix_fmt,profile","-of","json",str(p)]))
  print(n, json.dumps(j,ensure_ascii=False))
 print("chapters", (B/f"long-{l}-chapters.json").read_text().replace("\n"," "))
 print((B/f"long-{l}-parts/concat.txt").read_text())
for p in sorted((B/".align-cache").iterdir()):
 t=p.read_text()
 if any(x in t for x in ["Knowing","forty","四十","懂技术","准确预测"]):
  print("CACHE",p,len(t),t[:300].replace("\n"," "))
