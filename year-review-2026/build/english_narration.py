import json
from extract import extract, B

def build():
 data=json.loads((B/"english-narration.json").read_text())
 zh=extract()
 vm=json.loads((B/"visual-map.json").read_text())
 out={}; maps={}
 for p in ("1","2"):
  lines=data["p"+p]
  assert len(lines)==len(zh[p]), (p,len(lines),len(zh[p]))
  out[p]=[]
  for s,t in zip(zh[p],lines):
   d=dict(s); d["text"]=t; out[p].append(d)
  maps[p]=json.loads(json.dumps(vm[p]))
  for i,arr in maps[p].items():
   anchors=iter(data["cuesEn"][p].get(i,[]))
   for c in arr:
    if c["index"]:
     a=next(anchors); pos=out[p][int(i)]["text"].index(a); c["index"]=pos
 (B/"segments-en.json").write_text(json.dumps(out,ensure_ascii=False,indent=2))
 return out,maps

if __name__=="__main__":
 out,maps=build()
 stats=json.loads((B/"counts.json").read_text())
 for p in out:
  text="\n\n".join(s["text"] for s in out[p])+"\n"
  (B/f"part{p}-en.txt").write_text(text,encoding="utf-8")
  joined="".join(s["text"] for s in out[p])
  av=sum(len(s["text"].split()) for s in out[p] if s["type"]=="avatar")
  stats[p+"-en"]=dict(words=len(text.split()),characters=len(joined),avatar_share=round(av/len(text.split()),4))
 assert "I've been working in computer technology for over 40 years." in (B/"part1-en.txt").read_text()
 (B/"visual-map-en.json").write_text(json.dumps(maps,ensure_ascii=False,indent=2))
 (B/"counts.json").write_text(json.dumps(stats,ensure_ascii=False,indent=2))
 print(json.dumps(stats,ensure_ascii=False))
