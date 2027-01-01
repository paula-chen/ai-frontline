from mixkit_search import *
from html.parser import HTMLParser
class P(HTMLParser):
 def __init__(self):
  super().__init__(); self.out=[];self.skip=0
 def handle_starttag(self,t,a):
  if t in ("script","style"):self.skip+=1
 def handle_endtag(self,t):
  if t in ("script","style"):self.skip=max(0,self.skip-1)
 def handle_data(self,d):
  if not self.skip and d.strip():self.out.append(d.strip())
p=P();p.feed(get("https://mixkit.co/license/").decode())
t=" ".join(p.out)
(F/"mixkit-license.txt").write_text(t)
for key in ["Restricted","restricted","YouTube","Stock Video Free"]:
 for m in list(re.finditer(key,t))[:8]:
  print(key,":",t[max(0,m.start()-150):m.start()+650])
