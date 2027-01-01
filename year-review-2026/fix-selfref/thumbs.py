import sys,shutil,json
from pathlib import Path
from PIL import Image,ImageChops
import numpy as np
B=Path("/workspace/aifrontline/year-review-2026/build")
F=Path(__file__).parent
sys.path.insert(0,str(B))
import make_thumbnails as m
backup=F/"backup";backup.mkdir(exist_ok=True)

src=(B/"make_thumbnails.py").read_text()
if not (backup/"make_thumbnails.py").exists(): shutil.copy2(B/"make_thumbnails.py",backup/"make_thumbnails.py")
a=src.index(' small=ImageFont.truetype(BOLD,25,index=2)')
b=src.index(' im=Image.alpha_composite(im,text)',a)
src=src[:a]+src[b:]
src=src.replace('out=B/f"thumbnail-{lang}-{variant}.jpg"','out=B/f"thumbnail-{lang}-{variant}-v2.jpg"')
(B/"make_thumbnails_v2.py").write_text(src)
sys.path.insert(0,str(B))
import make_thumbnails_v2 as v2
for l,lines in [("en",["2026 AI","RECAP"]),("zh",["2026 AI","大回顾"])]:
 p=v2.make(l,1,lines)
 x=np.asarray(Image.open(B/f"thumbnail-{l}-1.jpg").convert("RGB"),dtype=int)
 y=np.asarray(Image.open(p).convert("RGB"),dtype=int)
 diff=np.abs(x-y)
 print(l,p,"outside top diff mean",diff[:645].mean(),"bottom diff max",diff[645:].max())

print("zh words")
d=json.loads((B/".align-cache/5d92c2a8bfd35bfd1e1f-zh-small.json").read_text())
print(" | ".join(f'{w["start"]:.2f}-{w["end"]:.2f}:{w["text"]}' for w in d if 122.5<=w["start"]<=132))
