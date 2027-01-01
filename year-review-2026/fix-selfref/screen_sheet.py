import json,sys
from pathlib import Path
from PIL import Image,ImageDraw
F=Path(__file__).parent
paths=sorted((F/"screens").glob("s??.png")) if len(sys.argv)<2 else sorted((F/"screens").glob(sys.argv[1]))
for k in range(0,len(paths),12):
 group=paths[k:k+12]
 sheet=Image.new("RGB",(1600,3*355),(30,30,30))
 for i,p in enumerate(group):
  im=Image.open(p).convert("RGB")
  im.thumbnail((400,333))
  x=(i%4)*400;y=(i//4)*355
  sheet.paste(im,(x,y+22))
  ImageDraw.Draw(sheet).text((x+5,y+4),p.name,fill="white")
 sheet.save(F/f"screen-sheet-{k//12+1}.jpg",quality=88)
 print(F/f"screen-sheet-{k//12+1}.jpg")
