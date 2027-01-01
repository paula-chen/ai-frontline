import json,re,shutil
from pathlib import Path
from timeline import *

ROOT=B.parent
backup=F/"backup";backup.mkdir(exist_ok=True)
def save(p,s):
 p=Path(p)
 rel=p.relative_to(ROOT)
 dest=backup/rel
 dest.parent.mkdir(parents=True,exist_ok=True)
 if not dest.exists():shutil.copy2(p,dest)
 p.write_text(s,encoding="utf8")

def ts(t):
 t=int(t+1e-6)
 return f"{t//60:02d}:{t%60:02d}"

allch={}
ztitle="2026年AI十大事件：这一年改变了什么，2027年又会怎样？"
assert len(ztitle)<100
for l in ["en","zh"]:
 data=build(l)
 old=(backup/f"build/long-{l}-2026-review.txt") 
 main=B/f"long-{l}-2026-review.txt"
 orig=(old if old.exists() else main).read_text()
 oldchap=[re.match(r"^\d\d:\d\d (.+)$",x).group(1) for x in orig.splitlines() if re.match(r"^\d\d:\d\d (.+)$",x)]
 assert len(oldchap)==12
 t=0;chs=[]
 for e,name in zip(data,oldchap[1:]):
  chs.append([ts(t/30),name,t/30]);t+=e["frames"]
 allch[l]=chs
 chapter_text=chr(10).join(f"{a} {b}" for a,b,_ in chs)

 files=[main,B/f"upload-meta/long-{l}-2026-review.desc.txt",B/f"upload-meta/long-{l}-2026-review.title.txt"]
 for p in files:
  bp=backup/p.relative_to(ROOT)
  s=(bp if bp.exists() else p).read_text()
  if l=="en":
   s=s.replace("At the end, four predictions for 2027, and my own view after more than 40 years in computer technology.","At the end, four predictions for 2027, and what they mean for you.")
  else:
   s=re.sub(r"我在计算机技术领域工作了四十多年：2026 年 AI 十大事件，这一年改变了什么，2027 年又会怎样？",ztitle,s)
   s=s.replace("我在计算机技术领域工作了四十多年。","")
   s=s.replace("最后是 2027 年的四个预测，和我自己的看法。","最后是 2027 年的四个预测，以及它们对你意味着什么。")
  matches=list(re.finditer(r"^\d\d:\d\d .+$",s,re.M))
  if matches:
   s=s[:matches[0].start()]+chapter_text+s[matches[-1].end():]
  s=s.replace(f"thumbnail-{l}-1.jpg",f"thumbnail-{l}-1-v2.jpg")
  assert not re.search(r"40 years|四十多年|40\[+]|Paula",s,re.I),(p,s)
  save(p,s)
  # Separate upload metadata specifically for v2.
  if p==main: vp=B/f"long-{l}-2026-review-v2.txt"
  else:vp=p.with_name(p.name.replace(f"long-{l}-2026-review",f"long-{l}-2026-review-v2"))
  vp.write_text(s,encoding="utf8")
 (B/f"long-{l}-chapters-v2.json").write_text(json.dumps(chs,ensure_ascii=False,indent=1))

 scripts=[
 B/"ep11-en-script.txt",B/"ep11-zh-script.txt",
 ROOT/"series/ep11-en.md",ROOT/"series/ep11-zh.md",
 ROOT/"series/ALL-SCRIPTS-en.md",ROOT/"series/ALL-SCRIPTS-zh.md"]
for p in scripts:
 s=p.read_text()
 for phrase in ["Knowing technology doesn't mean you can predict the future.","I've been working in computer technology for over 40 years.","懂技术，不代表就能准确预测未来。","我在计算机技术领域工作了四十多年。"]:
  s=s.replace(phrase+chr(10),"").replace(phrase,"")
 save(p,s)
 print("fixed",p.relative_to(ROOT))

# Prevent future builds from restoring the personal title cards and overlays.
p=B/"build_long.py";s=p.read_text()
a=s.rfind("    else:",0,s.index("我在计算机技术领域"))
b=s.index('    d.rounded_rectangle((60, 960, 470, 1030)',a)
s=s[:a]+'''    else:
        centered(d, "2026 年 AI 十大事件", 560, 330, 120, WHITE, 1000, stroke=5)
        centered(d, "这一年改变了什么", 560, 480, 100, WHITE, 1000, stroke=5)
        d.rounded_rectangle((110, 650, 1010, 800), radius=18, fill=Y, outline=K, width=5)
        centered(d, "2027 年又会怎样？", 560, 725, 76, K, 850)
''' +s[b:]
s=s.replace('centered(d, "PAULA · 40+ YEARS IN TECH", 265, 995, 34, WHITE, 380)','centered(d, "AI Frontline", 265, 995, 34, WHITE, 380)')
s=s.replace('art = Image.open(B/f"thumbnail-{lang}-1.jpg")','art = Image.open(B/f"thumbnail-{lang}-1-v2.jpg")')
save(p,s)

p=B/"render_ep11.py";s=p.read_text()
lines=s.splitlines(keepends=True)
s="".join(x for x in lines if "PAULA'S VIEW: 40+ YEARS IN TECH" not in x and '("我在计算机技术领域工作了四十多年"' not in x)
save(p,s)

p=B/"make_thumbnails.py";s=p.read_text()
a=s.index(' small=ImageFont.truetype(BOLD,25,index=2)')
b=s.index(' im=Image.alpha_composite(im,text)',a)
save(p,s[:a]+s[b:])

for l in ["en","zh"]:
 print("===",l)
 for a,b,t in allch[l]:print(a,b)
print("zh title length",len(ztitle))
