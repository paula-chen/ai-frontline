import json,re,collections
from match import *
from detect import parse

def norm(s): return "".join(c for c in s.lower() if c.isalnum())
caches=[]
for p in list((B/".align-cache").glob("*.json"))+list(B.glob("*whisper*.json")):
 d=json.loads(p.read_text())
 if isinstance(d,list) and d and isinstance(d[0],dict):
  caches.append((p.name,norm("".join(w.get("text","") for w in d)),d))

def grams(s): return collections.Counter(s[i:i+3] for i in range(len(s)-2))
def sim(a,b):
 x,y=grams(a),grams(b)
 return 2*sum((x&y).values())/(sum(x.values())+sum(y.values()) or 1)

results=[]
for l in ["en","zh"]:
 for i,(raw,fin,srt) in enumerate(clips(l),1):
  text=" ".join(c[2] for c in parse(srt))
  nt=norm(text)
  best=max(((sim(nt,t),name,t,d) for name,t,d in caches if f"{l}-" in name or f"-{l}" in name),key=lambda x:x[0])
  score,name,t,d=best
  if l=="en" and i in (5,8):
   checks=["indexfunds","amazonandgoogle"] if i==5 else ["fourth","personalinformation"]
   print("checks",i,{c:(c in t,c in nt) for c in checks})
   if i==8: print("personal info context:",t[t.find("personalinformation")-80:t.find("personalinformation")+30])
  results.append(dict(lang=l,episode=i,similarity=round(score,3),cache=name,last_word=d[-1]["end"]))
  print(results[-1])
(F/"transcripts.json").write_text(json.dumps(results,indent=1))
