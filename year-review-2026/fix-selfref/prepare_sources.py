import json,re
from pathlib import Path
F=Path(__file__).parent
B=F.parent/"build"
d=json.loads((F/"sources.json").read_text())
long=(B/"long-en-2026-review.txt").read_text()
items=[]; urls={}
for ep,ls in d["en"].items():
 for line in ls:
  for m in re.finditer(r"https?://\S+",line):
   u=m.group(0)
   label=line[:m.start()].strip().rstrip(":")
   if ep=="3":
    label="Microsoft AI · Oct 22, 2026"
   if u not in urls:
    urls[u]=len(items)
    items.append(dict(id=f"s{len(items):02d}",url=u,label=label,episodes=[int(ep)]))
   elif int(ep) not in items[urls[u]]["episodes"]:
    items[urls[u]]["episodes"].append(int(ep))
(F/"source-list.json").write_text(json.dumps(items,ensure_ascii=False,indent=1))
print(len(items))
