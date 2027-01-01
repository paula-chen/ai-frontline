#!/usr/bin/env python3
"""Create face-free thumbnails from the saved generated backgrounds."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageFilter

B=Path(__file__).resolve().parent
BOLD="/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
ANTON="/usr/share/fonts/truetype/sand-box/google/Anton/Anton-Regular.ttf"
W,H=1280,720
YELLOW=(255,226,20)
BLACK=(8,8,12)

def ft(lang,n):
 return ImageFont.truetype(BOLD,n,index=2) if lang=="zh" else ImageFont.truetype(ANTON,n)

def make(lang,variant,lines):
 year="2026" if variant==1 else "2027"
 im=ImageOps.fit(Image.open(B/"thumbnail-backgrounds"/f"{year}.jpg").convert("RGB"),(W,H),method=Image.Resampling.LANCZOS).convert("RGBA")

 # Darken only the left side to keep the headline readable.
 shade=Image.new("RGBA",(W,H),(0,0,0,0))
 sd=ImageDraw.Draw(shade)
 for x in range(W):
  alpha=int(110*max(0,1-x/720))
  sd.line((x,0,x,H),fill=(0,0,0,alpha))
 im=Image.alpha_composite(im,shade)

 text=Image.new("RGBA",(W,H),(0,0,0,0))
 td=ImageDraw.Draw(text)
 centers=[205,445]
 for i,s in enumerate(lines):
  n=350 if lang=="en" else 260
  maxw=565
  while True:
   f=ft(lang,n)
   box=td.textbbox((0,0),s,font=f,stroke_width=5)
   if box[2]-box[0]<=maxw and box[3]-box[1]<=215: break
   n-=2
  tw=box[2]-box[0]; th=box[3]-box[1]
  x=42+(maxw-tw)/2-box[0]
  y=centers[i]-th/2-box[1]
  bb=td.textbbox((x,y),s,font=f)
  if i==1:
   td.rounded_rectangle((22,bb[1]-24,620,bb[3]+28),radius=12,fill=YELLOW,outline=BLACK,width=4)
   td.text((x,y),s,font=f,fill=BLACK)
  else:
   td.text((x+7,y+9),s,font=f,fill=BLACK,stroke_width=7,stroke_fill=BLACK)
   td.text((x,y),s,font=f,fill=(255,255,255) if variant==1 else YELLOW,stroke_width=5,stroke_fill=BLACK)

 im=Image.alpha_composite(im,text).convert("RGB")
 out=B/f"thumbnail-{lang}-{variant}-v2.jpg"
 im.save(out,quality=94)
 return out

if __name__=="__main__":
 outs=[
 make("zh",1,["2026 AI","大回顾"]),
 make("zh",2,["2027","会怎样？"]),
 make("en",1,["2026 AI","RECAP"]),
 make("en",2,["2027","PREDICTIONS"])]
 Image.open(outs[0]).save(B/"thumbnail.jpg",quality=94)
 sheet=Image.new("RGB",(1280,720))
 for i,p in enumerate(outs):
  sheet.paste(Image.open(p).resize((640,360),Image.Resampling.LANCZOS),((i%2)*640,(i//2)*360))
 sheet.save(B/"thumbnails-preview.jpg",quality=92)
 print("\n".join(map(str,outs)))
