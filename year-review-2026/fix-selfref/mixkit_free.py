from mixkit_search import *
cats=["server","robot","hospital","doctor","nurse","medicine","medical","stock-market","finance","business","hack","computer","technology","artificial-intelligence","electricity","factory","call","phone","city","neighborhood","houses","law","court","coding","office","money","laboratory","math","people","student"]
jobs=[(c,p) for c in cats for p in [1,2]]
def fetch(job):
 c,p=job
 u=f"https://mixkit.co/free-stock-video/{c}/"+(f"?page={p}" if p>1 else "")
 try:
  b=get(u).decode("utf8","replace")
  out=[]
  for s in re.findall(r"<script[^>]*application/ld.json[^>]*>(.*?)</script>",b,re.S):
   try:d=json.loads(s)
   except:continue
   for g in d.get("@graph",[]):
    if g.get("@type")=="VideoObject" and g.get("copyrightNotice")=="Free":
     idm=re.search(r"/videos/([0-9]+)/",g.get("contentUrl",""))
     if idm:out.append(dict(id=idm.group(1),category=c,name=g.get("name","").strip(),copyright=g.get("copyrightNotice"),license=g.get("license"),url=g["@id"].split("#")[0],content=g.get("contentUrl")))
  return out
 except Exception:return []
all={}
with ThreadPoolExecutor(8) as ex:
 for out in ex.map(fetch,jobs):
  for v in out:all.setdefault(v["id"],v)

existing=json.loads((F/"stock-candidates.json").read_text())
urls={}
for v in existing:
 if "Mixkit Stock Video Free License" in v["license"]:
  m=re.search(r"/free-stock-video/[^/]+-([0-9]+)/?$",v["url"])
  if m and m.group(1) not in all:urls[m.group(1)]=v

def individual(item):
 id,v=item
 try:
  b=get(v["url"]).decode("utf8","replace")
  for s in re.findall(r"<script[^>]*application/ld.json[^>]*>(.*?)</script>",b,re.S):
   try:d=json.loads(s)
   except:continue
   gs=d.get("@graph",[d]) if isinstance(d,dict) else d
   for g in gs:
    if isinstance(g,dict) and g.get("@type")=="VideoObject" and g.get("copyrightNotice")=="Free":
     return dict(id=id,category="existing",name=g.get("name","").strip(),copyright="Free",license=g.get("license"),url=v["url"],content=g.get("contentUrl"))
 except Exception:pass
 return None

with ThreadPoolExecutor(8) as ex:
 for v in ex.map(individual,urls.items()):
  if v:all.setdefault(v["id"],v)
(F/"mixkit-free.json").write_text(json.dumps(all,indent=1))
print(len(all))
for v in all.values():print(v["id"],v["category"],v["name"])
