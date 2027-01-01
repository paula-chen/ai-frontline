import json,re,sys
from pathlib import Path
from match import *
B=Path("/workspace/aifrontline/year-review-2026/build")
caches=[]
for p in sorted((B/".align-cache").glob("*.json")):
 d=json.loads(p.read_text())
 if isinstance(d,list) and d and isinstance(d[0],dict):
  caches.append((p.name,"".join(w.get("text","") for w in d),d))
for p in B.glob("*whisper*.json"):
 try:
  d=json.loads(p.read_text())
  if isinstance(d,list): caches.append((p.name,"".join(w.get("text","") for w in d),d))
 except Exception: pass

def norm(s): return "".join(c for c in s.lower() if c.isalnum())
for l in ["en","zh"]:
 for i,(raw,fin,srt) in enumerate(clips(l),1):
  text=" ".join(x for x in srt.read_text().splitlines() if x and not x.isdigit() and "-->" not in x)
  nt=norm(text)
  best=[]
  for name,t,d in caches:
   if f"-{l}" not in name and not (l=="en" and "zh" not in name): continue
   nc=norm(t)
   score=difflib.SequenceMatcher(None,nt[::2],nc[::2],autojunk=False).ratio()
   best.append((score,name,t,d))
  best.sort(key=lambda x:-x[0])
  score,name,t,d=best[0]
  print(l,i,round(score,3),name,"last word",d[-1]["end"])
  if l=="en" and i in [5,8]:
   print("CACHED:",t)
print("--- heygen ---")
