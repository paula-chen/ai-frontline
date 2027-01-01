from mixkit_search import *
import subprocess,shutil,json
free=json.loads((F/"mixkit-free.json").read_text())
sel={
"math":["4619","50111"],
"coding":["1728","41646"],
"research":["49885","1730"],
"hospital":["4745","4766"],
"lab":["4719","4712"],
"data":["50742","41642"],
"power":[],
"city":["49845","4231"],
"money":["18296","5023"],
"stock":["42648"],
"office":["914","918"],
"cyber":["50811","50748"],
"call":["39790","10452"],
"phone":["4915","41174"],
"robot":["2230"],
"law":["307"],
"home":["4965","4761"],
"art":["40310","5197"],
"protest":[]
}
# more searches for missing topics
extra=["circuit","motherboard","computer-hardware","robot","financial","trading","stock","power","wind-turbine","houses","neighborhood","protest","game","technology","industry","factory","shopping","car","home","kitchen","electric","network","ambulance","emergency"]
def search(c):
 try:
  b=get(f"https://mixkit.co/free-stock-video/discover/{urllib.parse.quote(c)}/").decode("utf8","replace")
 except Exception:
  try:b=get(f"https://mixkit.co/free-stock-video/{c}/").decode("utf8","replace")
  except Exception:return c,[]
 out=[]
 for s in re.findall(r"<script[^>]*application/ld.json[^>]*>(.*?)</script>",b,re.S):
  try:d=json.loads(s)
  except:continue
  for g in d.get("@graph",[]):
   if g.get("@type")=="VideoObject" and g.get("copyrightNotice")=="Free":
    m=re.search(r"/videos/([0-9]+)/",g.get("contentUrl",""))
    if m:out.append(dict(id=m.group(1),category=c,name=g.get("name","").strip(),copyright="Free",license=g.get("license"),url=g["@id"].split("#")[0],content=g.get("contentUrl")))
 return c,out
import urllib.parse
with ThreadPoolExecutor(8) as ex:
 results=list(ex.map(search,extra))
new={}
for c,out in results:
 print("==",c,"; ".join(v["id"]+" "+v["name"] for v in out[:15]))
 for v in out:new.setdefault(v["id"],v)
(F/"mixkit-extra.json").write_text(json.dumps(new,indent=1))

(F/"stock").mkdir(exist_ok=True)
def download(args):
 cat,id=args
 v=dict(free.get(id) or new[id])
 dest=F/"stock"/f"mixkit_{id}.mp4"
 local=Path(f"/workspace/aifrontline/book-club/raw/mixkit_{id}.mp4")
 try:
  if not dest.exists():
   got=False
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
  v.setdefault("download",v["content"])
  return v
 except Exception as e:
  print("FAILED",id,e,flush=True)

if __name__=="__main__":
 pass
