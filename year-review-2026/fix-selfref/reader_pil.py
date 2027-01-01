import json
from graphics import *
pubs={"s05":("Microsoft AI","October 22, 2026"),"s07":("Anthropic","November 20, 2026"),"s14":("The Decoder","December 29, 2026")}
for id,(pub,date) in pubs.items():
 d=json.loads((F/f"extract-{id}.json").read_text())
 im=Image.new("RGB",(1760,700),(250,248,242));dr=ImageDraw.Draw(im)
 dr.text((65,55),pub,font=font(36),fill=(25,25,25),anchor="lm")
 dr.text((1695,55),date,font=font(27),fill=(90,90,90),anchor="rm")
 dr.line((65,95,1695,95),fill=(210,207,198),width=2)
 n,ls=fit(d["head"],1630,250,76,"en",maxlines=3)
 y=125
 for line in ls:
  dr.text((65,y),line,font=font(n),fill=(15,15,15),anchor="lt");y+=n*1.25
 y+=30
 for para in d["paras"]:
  lines=wrap_px(para,32,1630,"en")
  if y+len(lines)*44>675:break
  for line in lines:
   dr.text((65,y),line,font=font(32),fill=(55,55,55),anchor="lt");y+=44
  y+=18
 im.save(F/"screens"/f"reader-{id}.png")
 print(id)

ids=json.loads((F/"available-screens.json").read_text())["good"]
for k in range(0,len(ids),12):
 group=ids[k:k+12]
 sheet=Image.new("RGB",(1920,1080))
 for j,s in enumerate(group):
  im=screenshot(s,"en")
  im.save(F/f"screen-layout-{s}.jpg",quality=90)
  sheet.paste(im.resize((480,270)),((j%4)*480,(j//4)*360+30))
  ImageDraw.Draw(sheet).text(((j%4)*480+5,(j//4)*360+5),s,fill="white")
 sheet.save(F/f"screen-layout-sheet-{k//12+1}.jpg",quality=91)
