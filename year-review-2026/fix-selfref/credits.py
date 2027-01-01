import json,csv
from timeline import *
from graphics import LABELS

def stamp(t):
 ms=round(t*1000)
 s,ms=divmod(ms,1000);m,s=divmod(s,60)
 return f"{m:02d}:{s:02d}.{ms:03d}"

src={d["id"]:d for d in json.loads((F/"source-list.json").read_text())}
rows=[]
for l in ["en","zh"]:
 data=json.loads((F/f"timeline-{l}.json").read_text())
 offset=0
 for e in data:
  for s in e["shots"]:
   d=s["data"];k=s["kind"]
   if k=="avatar":continue
   row=dict(video=f"long-{l}-2026-review-v2.mp4",episode=e["episode"],start=stamp((offset+s["start"])/30),end=stamp((offset+s["end"])/30),type=k,title="",provider="",url="",license="",notes="")
   if k=="stock":
    v=d["stock"]
    assert v["copyright"]=="Free" and v["license"]=="https://mixkit.co/license/#videoFree",v
    row.update(type="stock footage",title=v["name"],provider="Mixkit",url=v["url"],license=v["license"],notes="Illustrative stock footage; audio muted.")
   elif d.get("src"):
    sid=d["src"]
    row.update(title=LABELS[sid],provider=src[sid]["label"],url=src[sid]["url"],license="Source material; copyright remains with publisher" if k=="screen" else "Original AI Frontline graphic citing source")
    if k=="screen":
     row["type"]="source screenshot"
     if (F/"screens"/f"reader-{sid}.png").exists():
      row["type"]="source excerpt image"
      row["notes"]="Reader-style image made from the actual article text; the original page did not capture cleanly."
    else:row["notes"]="Citation or designed graphic based on this source." if False else ""
   else:
    row.update(title=e["chapter"],provider="AI Frontline",license="Original graphic")
   rows.append(row)
  offset+=e["frames"]
out=B/"credits.csv"
with out.open("w",newline="",encoding="utf-8-sig") as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
print(out,len(rows),"rows")
print("stock shots",sum(r["type"]=="stock footage" for r in rows),"unique",len(set(r["url"] for r in rows if r["type"]=="stock footage")))
print("screen",sum(r["type"]=="source screenshot" for r in rows),"excerpts",sum(r["type"]=="source excerpt image" for r in rows))
