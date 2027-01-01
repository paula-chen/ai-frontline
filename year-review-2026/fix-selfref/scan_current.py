import json,re
from pathlib import Path
F=Path(__file__).parent;R=F.parent;B=R/"build"
en=re.compile(r"\b(I|I'm|I’ve|I've|my|me|mine|myself|Paula)\b",re.I)
zh=re.compile("我|Paula|宝拉|保拉")
for l in ["en","zh"]:
 data=json.loads((F/f"timeline-{l}.json").read_text())
 print("====",l)
 for e in data:
  hits=[c[2].replace(chr(10)," ") for c in e["captions"] if (en if l=="en" else zh).search(c[2])]
  if hits:print(e["episode"]," || ".join(hits))
