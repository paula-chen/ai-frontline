import json,subprocess,io
from pathlib import Path
from PIL import Image,ImageDraw
from concurrent.futures import ThreadPoolExecutor
F=Path(__file__).parent
d=json.loads((F/"stock.json").read_text())
vs=[v for a in d.values() for v in a]
def th(v):
 b=subprocess.check_output(["ffmpeg","-v","error","-ss",str(min(2,v["duration"]/2)),"-i",v["path"],"-frames:v","1","-vf","scale=320:180","-f","image2pipe","-vcodec","png","-"])
 return Image.open(io.BytesIO(b)).convert("RGB")
with ThreadPoolExecutor(6) as ex: ims=list(ex.map(th,vs))
for k in range(0,len(vs),20):
 s=Image.new("RGB",(1600,800))
 for i in range(k,min(k+20,len(vs))):
  j=i-k;x=j%5*320;y=j//5*200
  s.paste(ims[i],(x,y+20))
  ImageDraw.Draw(s).text((x+4,y+3),vs[i]["cat"]+" "+vs[i]["id"],fill="white")
 s.save(F/f"stock-sheet-{k//20+1}.jpg",quality=88)
print(len(vs))
