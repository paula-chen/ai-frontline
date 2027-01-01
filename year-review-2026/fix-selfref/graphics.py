import json,re,math,functools
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont,ImageOps,ImageFilter,ImageEnhance
from urllib.parse import urlparse

F=Path(__file__).parent
B=F.parent/"build"
BOLD="/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
Y=(255,226,20); K=(8,8,12); WHITE=(255,255,255); NAVY=(7,13,34)
W,H=1920,1080

LABELS={
"s00":"Nature · 2026-11-20",
"s01":"Science · 2026-11",
"s02":"Anthropic / MLQ.ai · 2026-12-21",
"s03":"METR · 2026-11-20",
"s04":"OpenAI · 2026-09-06",
"s05":"Microsoft AI · 2026-10-22",
"s06":"Reuters / Khaleej Times · 2026-12-29",
"s07":"Anthropic · 2026-11-20",
"s08":"The Boston Globe · 2026-11-19",
"s09":"R&D World · 2026-12-30",
"s10":"Challenger / CFO Dive · 2026-12-03",
"s11":"Reuters / Biloxi Sun Herald · 2026-12-30",
"s12":"OpenAI · 2026-08-26",
"s13":"METR · 2026-08-26",
"s14":"The Decoder · 2026-12-29",
"s15":"The Independent · 2026-12-11",
"s16":"European Commission · 2026-08-02",
"s17":"BBC News · 2026-12-16",
"s18":"Xinhua / The Paper · 2026-12-28",
"s19":"Pew Research Center · 2026-06-17",
"s20":"DeepSeek · 2026-04-24",
"s21":"The Verge · 2026-06-09",
"s22":"9to5Mac · 2026-09-04",
"s23":"Decrypt · 2026-12-22",
"s24":"The Boston Globe · 2026-12-29",
}

@functools.lru_cache(None)
def font(n): return ImageFont.truetype(BOLD,int(n),index=2)

@functools.lru_cache(None)
def background(year="2026"):
 im=Image.open(B/"thumbnail-backgrounds"/f"{year}.jpg").convert("RGB")
 im=ImageOps.fit(im,(W,H),method=Image.Resampling.LANCZOS)
 im=im.filter(ImageFilter.GaussianBlur(22))
 im=ImageEnhance.Brightness(im).enhance(.30)
 im=Image.blend(im,Image.new("RGB",(W,H),NAVY),.35)
 d=ImageDraw.Draw(im)
 d.rectangle((0,0,W,12),fill=Y)
 return im

def tokens(s,l):
 if l=="en":return re.findall(r"\S+\s*",s)
 return re.findall(r"[A-Za-z0-9][A-Za-z0-9.,%+–-]*\s*|\s+|.",s)

def wrap_px(s,n,maxw,l):
 s=s.strip()
 if not s:return []
 f=font(n)
 out=[]
 for para in s.split("\n"):
  cur=""
  for t in tokens(para,l):
   if cur and f.getlength((cur+t).strip())>maxw:
    if l=="zh" and t.strip() and t.strip()[0] in "，。；：、？！）》”":
     cur+=t;continue
    out.append(cur.strip());cur=t.lstrip()
   else:cur+=t
  if cur.strip():out.append(cur.strip())
 return out

def fit(s,maxw,maxh,start,l,minsize=28,maxlines=4):
 for n in range(start,minsize-1,-2):
  ls=wrap_px(s,n,maxw,l)
  if len(ls)<=maxlines and len(ls)*n*1.28<=maxh and all(font(n).getlength(x)<=maxw for x in ls):
   # Balance two-line text to avoid a short orphan.
   if len(ls)==2 and "\n" not in s:
    ts=tokens(s,l);best=None
    for k in range(1,len(ts)):
     a="".join(ts[:k]).strip();b="".join(ts[k:]).strip()
     if not a or not b:continue
     if b[0] in "，。；：、？！":continue
     score=max(font(n).getlength(a),font(n).getlength(b))
     if a[-1] in "，。；：、？！,.;:?!":score-=n*1.5
     if best is None or score<best[0]:best=(score,[a,b])
    if best and max(font(n).getlength(x) for x in best[1])<=maxw:ls=best[1]
   return n,ls
 return minsize,wrap_px(s,minsize,maxw,l)

def block(im,s,cx,cy,maxw,maxh,start,l,fill=WHITE,minsize=28,maxlines=4,align="center",stroke=0):
 if not s:return
 n,ls=fit(s,maxw,maxh,start,l,minsize,maxlines)
 d=ImageDraw.Draw(im);f=font(n);lh=n*1.28
 y=cy-(len(ls)-1)*lh/2
 for line in ls:
  if align=="left":
   d.text((cx,y),line,font=f,fill=fill,anchor="lm",stroke_width=stroke,stroke_fill=K)
  else:
   d.text((cx,y),line,font=f,fill=fill,anchor="mm",stroke_width=stroke,stroke_fill=K)
  y+=lh

def badge(im,text,x,y,size=28,fg=WHITE,bg=(5,9,24,210),outline=None,padx=22,pady=12,right=False):
 f=font(size)
 tw=f.getlength(text)
 w=int(tw+2*padx);h=int(size+2*pady+6)
 if right:x=x-w
 layer=Image.new("RGBA",im.size,(0,0,0,0))
 d=ImageDraw.Draw(layer)
 d.rounded_rectangle((x,y,x+w,y+h),radius=10,fill=bg,outline=outline,width=2 if outline else 1)
 d.text((x+padx,y+h/2),text,font=f,fill=fg,anchor="lm")
 return Image.alpha_composite(im.convert("RGBA"),layer)

def load_screens():
 out={}
 for name in ["screens/results.json","screens/recapture-results.json","screens/retry3-results.json"]:
  p=F/name
  if p.exists():
   for d in json.loads(p.read_text()):
    if not d.get("error"):out[d["id"]]=d
 return out

def screenshot(src,l):
 info=load_screens()[src]
 reader=F/"screens"/f"reader-{src}.png"
 if reader.exists():
  crop=Image.open(reader).convert("RGB")
 else:
  i=info["info"];r=i["rect"]
  im=Image.open(F/"screens"/f"{src}.png").convert("RGB")
  sx=im.width/1200;sy=im.height/1000
  x,y,w,h=r["x"],r["y"],r["width"],r["height"]

  # Manually checked crops in CSS pixels: left, top, width, height.
  manual={
   "s00":(0,50,750,365),
   "s02":(190,0,970,330),
   "s03":(0,35,1200,520),
   "s04":(190,70,840,300),
   "s08":(0,90,810,365),
   "s09":(0,60,815,400),
   "s10":(30,90,790,390),
   "s12":(110,70,980,310),
   "s13":(0,40,1200,520),
   "s15":(85,85,1025,430),
   "s16":(0,75,1200,520),
   "s17":(175,95,850,420),
   "s18":(110,100,790,380),
   "s19":(0,80,680,350),
   "s20":(295,45,760,340),
   "s21":(35,145,885,111),
   "s22":(0,110,900,260),
   "s23":(220,85,760,390),
   "s24":(0,190,810,350),
  }
  if src in manual:
   left,top,cw,ch=manual[src]
  else:
   cw=min(1200,max(w+80,760));left=max(0,min(1200-cw,x-30));top=max(0,y-40);ch=min(1000-top,max(h+120,cw*.43))
  crop=im.crop((int(left*sx),int(top*sy),int((left+cw)*sx),int((top+ch)*sy)))

 canvas=background("2027" if src in ("s09","s11","s24") else "2026").copy()
 bar=46
 maxw,maxh=1760,700
 scale=min(maxw/crop.width,maxh/crop.height)
 nw,nh=int(round(crop.width*scale)),int(round(crop.height*scale))
 scaled=crop.resize((nw,nh),Image.Resampling.LANCZOS)

 # Short headline crops still fill the width: place them inside a wide reader panel
 # whose surrounding color matches the source page, without cutting off text.
 panelw=1760
 panelh=max(nh,520)
 if nw<1500:
  edge=crop.convert("RGB").getpixel((min(crop.width-1,8),min(crop.height-1,8)))
  panel=Image.new("RGB",(panelw,panelh),edge)
  panel.paste(scaled,((panelw-nw)//2,(panelh-nh)//2))
  # Prefer enlarging? Keep full headline readable and use a consistent panel.
 else:
  panelw=nw;panelh=nh;panel=scaled

 px=(W-panelw)//2
 total=panelh+bar
 py=105+(785-total)//2
 d=ImageDraw.Draw(canvas)
 d.rounded_rectangle((px-6,py-6,px+panelw+6,py+total+6),radius=16,fill=Y)
 d.rectangle((px,py,px+panelw,py+bar),fill=(232,235,242))
 for j,c in enumerate([(235,95,90),(240,190,70),(100,190,115)]):
  d.ellipse((px+20+j*28,py+15,px+36+j*28,py+31),fill=c)
 d.text((px+120,py+bar/2),urlparse(info["url"]).netloc,font=font(24),fill=(30,35,50),anchor="lm")
 canvas.paste(panel,(px,py+bar))
 return canvas

def render_graphic(l,e,shot,points):
 z=0 if l=="en" else 1
 k=shot["kind"];d=shot["data"]
 im=background("2027" if e==11 else "2026").copy()
 dr=ImageDraw.Draw(im)
 if k=="screen":
  return screenshot(d["src"],l)
 if k=="card":
  dr.rounded_rectangle((150,230,300,244),radius=6,fill=Y)
  block(im,d["head"][z],960,410 if d["sub"][z] else 470,1600,330,124,l,WHITE,maxlines=3)
  if d["sub"][z]:
   n,ls=fit(d["sub"][z],1460,190,70,l,maxlines=2)
   bh=int(len(ls)*n*1.28+60)
   cy=680
   dr.rounded_rectangle((180,cy-bh//2,1740,cy+bh//2),radius=18,fill=Y,outline=K,width=4)
   block(im,d["sub"][z],960,cy,1460,190,70,l,K,maxlines=2)
 elif k=="number":
  block(im,d["head"][z],960,390,1640,380,230,l,Y,maxlines=2,stroke=3)
  block(im,d["sub"][z],960,665,1540,220,70,l,WHITE,maxlines=3)
 elif k=="compare":
  block(im,d["head"][z],960,190,1640,130,76,l,WHITE,maxlines=2)
  for j,item in enumerate(d["items"]):
   x=100+j*885
   dr.rounded_rectangle((x,290,x+835,840),radius=24,fill=(14,25,55) if j==0 else (20,34,70),outline=Y if j==0 else (220,225,235),width=4)
   dr.rounded_rectangle((x+60,350,x+190,364),radius=6,fill=Y if j==0 else WHITE)
   block(im,item[z],x+417,565,700,400,100 if len(item[z])<24 else 76,l,Y if j==0 else WHITE,maxlines=4)
 elif k=="timeline":
  block(im,d["head"][z],960,200,1640,140,82,l,WHITE,maxlines=2)
  items=d["timeline"];n=len(items)
  gap=1740-180
  xs=[960] if n==1 else [180+110+j*(1560-220)/(n-1) for j in range(n)]
  dr.line((xs[0],440,xs[-1],440),fill=Y,width=10)
  colw=min(500,int(1560/n)-20)
  for j,item in enumerate(items):
   x=xs[j]
   dr.ellipse((x-42,398,x+42,482),fill=Y,outline=K,width=5)
   dr.text((x,440),str(j+1),font=font(44),fill=K,anchor="mm")
   if len(item)==2:
    dr.rounded_rectangle((x-colw/2,540,x+colw/2,760),radius=18,fill=(14,25,55),outline=(180,190,215),width=2)
    block(im,item[z],x,650,colw-40,180,64,l,WHITE,maxlines=3)
   else:
    block(im,item[z],x,320,colw,100,70,l,Y,maxlines=1)
    block(im,item[2+z],x,620,colw,240,68,l,WHITE,maxlines=3)
 elif k=="points":
  title="What this means for you" if l=="en" else "这对你意味着什么"
  block(im,title,120,155,1650,110,76,l,Y,maxlines=1,align="left")
  count=len(points)
  top=225
  avail=650
  gap=16
  rh=(avail-gap*(count-1))/count
  for j,p in enumerate(points):
   y=top+j*(rh+gap)
   if j<shot["data"]["n"]:
    active=j==shot["data"]["n"]-1
    dr.rounded_rectangle((120,y,1800,y+rh),radius=18,fill=Y if active else (17,30,62),outline=K if active else (65,80,115),width=3)
    cy=y+rh/2
    rr=min(48,rh*.34)
    dr.ellipse((165+rr-rr,cy-rr,165+2*rr,cy+rr),fill=K if active else (45,60,95))
    dr.text((165+rr,cy),str(j+1),font=font(48),fill=Y if active else WHITE,anchor="mm")
    block(im,p,290,cy,1450,rh-16,66 if count==3 else 58,l,K if active else WHITE,maxlines=2,align="left")
   else:
    dr.rounded_rectangle((120,y,1800,y+rh),radius=18,outline=(45,57,88),width=2)
 elif k=="bar":
  block(im,"Americans who have used an AI chatbot" if l=="en" else "用过 AI 聊天机器人的美国成年人",960,190,1640,130,80,l,WHITE,maxlines=1)
  base=770
  dr.line((300,base,1620,base),fill=WHITE,width=4)
  for cx,val,label,year,col in [
   (680,1/3,"~1/3" if l=="en" else "约 1/3","2024",(225,230,240)),
   (1240,.5,"~1/2" if l=="en" else "约 1/2","2026",Y)]:
   top=base-val*800
   dr.rounded_rectangle((cx-180,top,cx+180,base),radius=12,fill=col)
   dr.text((cx,top-48),label,font=font(76),fill=col,anchor="mm")
   dr.text((cx,base+48),year,font=font(48),fill=WHITE,anchor="mm")
 return im

def make_overlays(l,chapter):
 logo=Image.new("RGBA",(W,H),(0,0,0,0))
 logo=badge(logo,"AI Frontline",W-48,32,size=27,fg=Y+(255,),bg=(5,9,24,205),outline=(255,226,20,190),right=True)
 ch=Image.new("RGBA",(W,H),(0,0,0,0))
 d=ImageDraw.Draw(ch)
 n=48
 while font(n).getlength(chapter)>1500:n-=2
 tw=int(font(n).getlength(chapter))
 d.rounded_rectangle((64,32,64+tw+64,122),radius=14,fill=Y+(255,),outline=K+(255,),width=4)
 d.text((96,77),chapter,font=font(n),fill=K,anchor="lm")
 return logo,ch

def source_overlay(src):
 im=Image.new("RGBA",(W,H),(0,0,0,0))
 if src:im=badge(im,LABELS[src],48,32,size=29,fg=WHITE+(255,),bg=(5,9,24,220))
 return im
