import json,re,glob,csv,os
from pathlib import Path
B=Path("/workspace/aifrontline/year-review-2026/build")
from match import clips
out={}
for l in ["en","zh"]:
 out[l]={}
 for i,(raw,fin,srt) in enumerate(clips(l),1):
  p=fin.with_suffix(".txt")
  ls=[x.strip() for x in p.read_text().splitlines() if "http" in x] if p.exists() else []
  out[l][i]=ls
(Path(__file__).parent/"sources.json").write_text(json.dumps(out,ensure_ascii=False,indent=1))
for i in range(1,12):
 print("==",i)
 for x in out["en"][i]: print(x)
 print("zh urls:",len(out["zh"][i]), "same" if [re.search(r'https?://\S+',x) for x in out["zh"][i]] else "")
