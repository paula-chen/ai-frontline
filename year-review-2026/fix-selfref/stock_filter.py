import json,re,csv
from pathlib import Path
F=Path(__file__).parent
d=json.loads((F/"stock-existing.json").read_text())
print(next(iter(json.loads(json.dumps(list(d.values())[-1])))) )
out={}
for c in Path("/workspace/aifrontline").rglob("credits*.csv"):
 if "backup" in str(c):continue
 try: rows=list(csv.DictReader(c.open(encoding="utf-8-sig")))
 except: continue
 for row in rows:
  text=" ".join(str(v) for v in row.values())
  if not re.search("mixkit|pexels",text,re.I): continue
  urls=re.findall(r"https?://[^\s,]+",text)
  source=[u for u in urls if re.search(r"(mixkit\.co|pexels\.com)",u) and "/license" not in u]
  if not source:continue
  u=source[0]
  desc=" | ".join(str(v) for k,v in row.items() if k and v and k.lower() in ["description","title","keyword","keywords","tags","content","subject","name","scene"])
  if not desc:
   desc=" | ".join(str(v) for k,v in row.items() if v and "http" not in str(v) and not str(v).endswith(".mp4"))[:150]
  ids=re.findall(r"(\d{2,})",u)
  candidates=[]
  for v in row.values():
   if v and v.endswith(".mp4"):
    for base in [c.parent,c.parent.parent]:
     p=Path(v) if v.startswith("/") else base/v
     if p.is_file():candidates.append(str(p))
  for id in ids:
   for p in [Path(f"/workspace/aifrontline/book-club/raw/mixkit_{id}.mp4"),Path(f"/workspace/aifrontline/book-club/raw/pexels_{id}.mp4")]:
    if p.exists():candidates.insert(0,str(p))
  if not candidates:continue
  lic=" | ".join(str(v) for k,v in row.items() if k and "licen" in k.lower())
  if u not in out or ("/raw/" in candidates[0] and "/raw/" not in out[u]["path"]):
   out[u]=dict(url=u,path=candidates[0],description=desc,license=lic)
(F/"stock-candidates.json").write_text(json.dumps(list(out.values()),ensure_ascii=False,indent=1))
print(len(out))
pat=re.compile(r"server|data|computer|hospital|doctor|nurse|medical|patient|stock|market|money|finance|trading|office|phone|smartphone|robot|cyber|hack|code|coding|developer|programmer|typing|math|blackboard|power|electric|worker|law|court|factory|brain|artificial|laboratory|scientist|teamm|meeting|credit|payment",re.I)
seen=set()
for i,v in enumerate(out.values()):
 if pat.search(v["description"]) and v["description"] not in seen:
  seen.add(v["description"])
  print(i,v["description"][:110],"|",v["path"].replace("/workspace/aifrontline/",""),"|",v["license"][:55])
