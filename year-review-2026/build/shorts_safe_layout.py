# YouTube Shorts safe zone for English portrait Shorts:
# all text within x=60..940 and above y=1300.
from pathlib import Path
import re
from PIL import ImageFont

LEFT, RIGHT, CENTER = 60, 940, 500
FONT = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
CAP_FONT = ImageFont.truetype(FONT, 58, index=2)
MAX_CAPTION_WIDTH = 840

def width(s):
 b=CAP_FONT.getbbox(s,stroke_width=4)
 return b[2]-b[0]

def fit(words):
 s=" ".join(words)
 if width(s)<=MAX_CAPTION_WIDTH:
  return s
 best=None
 for i in range(1,len(words)):
  l=" ".join(words[:i]); r=" ".join(words[i:])
  m=max(width(l),width(r))
  if m<=MAX_CAPTION_WIDTH and (best is None or m<best[0]):
   best=(m,l+"\n"+r)
 return best[1] if best else None

def reflow(text, chunks, t):
 out=[]
 for x,y,display in chunks:
  lines=display.split("\n")
  if len(lines)<=2 and all(width(l)<=MAX_CAPTION_WIDTH for l in lines):
   out.append((x,y,display)); continue
  whole=fit(text[x:y].split())
  if whole:
   out.append((x,y,whole)); continue
  # Split into consecutive timed captions, each at most two lines.
  tokens=list(re.finditer(r"\S+",text[x:y]))
  n=len(tokens)
  parts=2
  while True:
   groups=[]; k=0
   for p in range(parts):
    remaining=parts-p
    take=round((n-k)/remaining)
    groups.append(tokens[k:k+take]); k+=take
   fitted=[fit([m.group() for m in g]) if g else None for g in groups]
   if all(fitted): break
   parts+=1
   if parts>n: raise RuntimeError("Cannot fit caption: "+display)
  for p,g in enumerate(groups):
   a=x if p==0 else x+g[0].start()
   b=y if p==len(groups)-1 else x+tokens[sum(len(z) for z in groups[:p+1])].start()
   display2=fitted[p]
   segment=text[a:b]
   if p<len(groups)-1:
    b=a+len(segment.rstrip())
   out.append((a,b,display2))
 return out

def apply_ass(ass):
 style=("Style: Default,Noto Sans CJK SC,58,&H00FFFFFF,&H00FFFFFF,&H00101010,&H80000000,"
        "-1,0,0,0,100,100,0,0,1,3.5,0,8,70,150,1080,1\n")
 assert any(l.startswith("Style: Default,") for l in ass)
 return [style if l.startswith("Style: Default,") else l for l in ass]
