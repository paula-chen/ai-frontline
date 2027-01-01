import hashlib,json,re,difflib
from match import *
from detect import parse

def norm(s): return "".join(c for c in s.lower() if c.isalnum())
def check(item):
 l,i,(raw,fin,srt)=item
 matches=[]
 for label,p in [("raw",raw),("final",fin)]:
  h=hashlib.sha256()
  with open(p,"rb") as f:
   for chunk in iter(lambda:f.read(4*1024*1024),b""):h.update(chunk)
  for c in (B/".align-cache").glob(h.hexdigest()[:20]+"*"):
   matches.append((label,c))
 text=" ".join(c[2] for c in parse(srt))
 out=[]
 for label,c in matches:
  d=json.loads(c.read_text()); t="".join(w["text"] for w in d)
  a,b=norm(text),norm(t)
  ratio=difflib.SequenceMatcher(None,a,b,autojunk=False).quick_ratio()
  out.append(dict(label=label,cache=c.name,similarity=round(ratio,3),last=d[-1]["end"]))
 return dict(lang=l,episode=i,matches=out)

if __name__=="__main__":
 items=[(l,i,c) for l in ["en","zh"] for i,c in enumerate(clips(l),1)]
 with ThreadPoolExecutor(2) as ex: res=list(ex.map(check,items))
 (F/"hashmatch.json").write_text(json.dumps(res,indent=1))
 for r in res:print(json.dumps(r))
