import json,re,html
from mixkit_search import *
cats=["server","data-center","hospital","doctor","stock-market","money","office","phone","robot","hacker","electricity","coding","laboratory","neighborhood","law","math","city","technology"]
def fetch(c):
 try:
  b=get(f"https://mixkit.co/free-stock-video/{c}/").decode("utf8","replace")
  out=[]
  for s in re.findall(r'<script[^>]*application/ld\+json[^>]*>(.*?)</script>',b,re.S):
   try: d=json.loads(s)
   except: continue
   for g in d.get("@graph",[]):
    if g.get("@type")=="VideoObject":
     idm=re.search(r"/videos/(\d+)/",g.get("contentUrl",""))
     if not idm:continue
     out.append(dict(id=idm.group(1),category=c,name=g.get("name"),copyright=g.get("copyrightNotice"),license=g.get("license"),url=g["@id"].split("#")[0],content=g.get("contentUrl"),thumb=g.get("thumbnailUrl")))
  return c,out
 except Exception as e:return c,str(e)

with ThreadPoolExecutor(5) as ex: res=list(ex.map(fetch,cats))
all={}
for c,out in res:
 print("==",c)
 if isinstance(out,str):print(out);continue
 for v in out[:12]:
  print(v["id"],v["name"],"|",v["copyright"],"|",v["license"])
  if v["id"] not in all:all[v["id"]]=v
(F/"mixkit-search.json").write_text(json.dumps(all,indent=1))
b=get("https://mixkit.co/license/").decode("utf8","replace")
b=re.sub(r"<(script|style).*?</\1>","",b,flags=re.S)
t=html.unescape(re.sub("<[^>]+>"," ",b))
t=re.sub(r"\s+"," ",t)
(F/"mixkit-license.txt").write_text(t)
print("LICENSE",t[:6500])
