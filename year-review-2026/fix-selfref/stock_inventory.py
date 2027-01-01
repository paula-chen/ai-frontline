import csv,json,re
from pathlib import Path
root=Path("/workspace/aifrontline")
seen={}
roots=[]
for c in root.rglob("credits*.csv"):
 try: rows=list(csv.DictReader(c.open(encoding="utf-8-sig")))
 except Exception: continue
 for row in rows:
  text=json.dumps(row,ensure_ascii=False)
  if not re.search(r"mixkit|pexels",text,re.I): continue
  if "premium" in text.lower() and "no premium" not in text.lower(): pass
  paths=[]
  for v in row.values():
   if v and re.search(r"\.(mp4|mov|webm)$",v,re.I):
    for base in [Path("/"),c.parent,c.parent.parent,c.parent/"clips"]:
     p=Path(v) if v.startswith("/") else base/v
     if p.is_file(): paths.append(p)
  ids=re.findall(r"(?:mixkit|pexels)[_-]?(\d+)",text,re.I)
  for id in ids:
   for p in (root/"book-club/raw").glob(f"*{id}.mp4"): paths.append(p)
  if paths:
   p=paths[0]
   key=ids[0] if ids else str(p)
   if key not in seen: seen[key]=dict(path=str(p),credit=row,csv=str(c))
(Path(__file__).parent/"stock-existing.json").write_text(json.dumps(seen,ensure_ascii=False,indent=1))
print(len(seen))
for k,v in seen.items():
 d=v["credit"]
 vals=[str(x) for kk,x in d.items() if x and kk and any(z in kk.lower() for z in ["desc","title","license","keyword","tag","content"])]
 print(k,v["path"].replace("/workspace/aifrontline/","")," | ".join(vals)[:180])
