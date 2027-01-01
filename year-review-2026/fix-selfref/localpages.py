import json,re,html,subprocess
from pathlib import Path
from html.parser import HTMLParser
F=Path(__file__).parent
items={x["id"]:x for x in json.loads((F/"source-list.json").read_text())}

class P(HTMLParser):
 def __init__(self):
  super().__init__();self.stack=[];self.skip=0;self.items=[];self.cur=None;self.meta={}
 def handle_starttag(self,t,a):
  a=dict(a)
  if t in ("script","style","noscript","svg"):self.skip+=1
  if t=="meta":
   k=a.get("property") or a.get("name")
   if k:self.meta[k]=a.get("content","")
  if not self.skip and t in ("h1","h2","p","time"):
   if self.cur:self.flush()
   self.cur=[t,[]]
 def handle_endtag(self,t):
  if t in ("script","style","noscript","svg"):self.skip=max(0,self.skip-1)
  if self.cur and t==self.cur[0]:self.flush()
 def handle_data(self,d):
  if not self.skip and self.cur:self.cur[1].append(d)
 def flush(self):
  t,ds=self.cur;self.cur=None
  text=re.sub(r"\s+"," ","".join(ds)).strip()
  if text:self.items.append((t,text))

titles={
"s05":"Building Medical Superintelligence",
"s07":"Anthropic announces closing of initial public offering",
"s14":"Alphabet calls the Gemini code theft",
"s22":"OpenAI releasing major upgrade"}
from urllib.parse import urlparse
results=[]
for id,target in titles.items():
 p=P();p.feed((F/f"html-{id}.html").read_text(errors="replace"))
 print("===",id,p.meta.get("og:title"),p.meta.get("og:site_name"))
 idx=next((i for i,(t,x) in enumerate(p.items) if x.startswith(target)),None)
 if idx is None:
  idx=next((i for i,(t,x) in enumerate(p.items) if target.lower() in x.lower()),None)
 if idx is None:
  print("not found",p.items[:15]);continue
 head=p.items[idx][1]
 paras=[]
 for t,x in p.items[idx+1:]:
  if t=="p" and len(x)>70 and x not in paras:paras.append(x)
  if len(paras)>=3:break
 print(head)
 for x in paras:print(x[:300])
 (F/f"extract-{id}.json").write_text(json.dumps(dict(head=head,paras=paras,meta=p.meta),ensure_ascii=False,indent=1))
