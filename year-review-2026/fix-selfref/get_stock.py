import json,sys,subprocess,shutil
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from mixkit_search import get,F
free=json.loads((F/"mixkit-free.json").read_text())
free.update(json.loads((F/"mixkit-extra.json").read_text()))
sel={
"math":["4619","50111"],
"coding":["1728","41646"],
"research":["49885","1730"],
"hospital":["4745","4766"],
"lab":["4719","4712"],
"data":["50742","41642"],
"power":["4320","4319"],
"city":["49845","4231"],
"money":["18296","5023"],
"stock":["42648","4170"],
"office":["914","918"],
"cyber":["50811","50748"],
"call":["39790","10452"],
"phone":["4915","41174"],
"factory":["2230"],
"law":["307"],
"home":["4761","3110"],
"art":["40310","5197"],
"task":["308","4813"]
}
if len(sys.argv)>1:
 sel=json.loads(sys.argv[1])
(F/"stock").mkdir(exist_ok=True)
def download(args):
 cat,id=args
 v=dict(free[id])
 assert v["copyright"]=="Free"
 dest=F/"stock"/f"mixkit_{id}.mp4"
 local=Path(f"/workspace/aifrontline/book-club/raw/mixkit_{id}.mp4")
 try:
  got=dest.exists()
  if not got:
   for q in ["1080","720"]:
    u=f"https://assets.mixkit.co/videos/{id}/{id}-{q}.mp4"
    try:
     data=get(u)
     if len(data)>10000:
      dest.write_bytes(data);v["download"]=u;got=True;break
    except Exception:pass
  if not got:
   if local.exists():shutil.copy2(local,dest);v["download"]=v["content"]
   else:raise RuntimeError("download failed")
  p=json.loads(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration:stream=codec_type,width,height","-of","json",str(dest)]))
  vs=next(s for s in p["streams"] if s["codec_type"]=="video")
  v.update(path=str(dest),duration=float(p["format"]["duration"]),width=vs["width"],height=vs["height"],cat=cat)
  v.setdefault("download",f"https://assets.mixkit.co/videos/{id}/{id}-{1080 if vs['width']>=1920 else 720}.mp4")
  return v
 except Exception as e:
  print("FAILED",id,e,flush=True)

args=[(c,id) for c,ids in sel.items() for id in ids]
with ThreadPoolExecutor(5) as ex:res=[v for v in ex.map(download,args) if v]
out=F/"stock.json"
prev=json.loads(out.read_text()) if out.exists() and len(sys.argv)>1 else {}
for c,ids in sel.items():prev[c]=[v for v in res if v["cat"]==c]
out.write_text(json.dumps(prev,indent=1))
for v in res:print(v["cat"],v["id"],v["name"],v["duration"],v["width"],v["height"])
