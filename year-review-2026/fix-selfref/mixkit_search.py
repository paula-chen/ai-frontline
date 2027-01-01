import urllib.request,re,json,html
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
F=Path(__file__).parent
cats=["server","data-center","hospital","doctor","stock-market","money","finance","office","phone","robot","cyber-security","electricity","coding","laboratory","city"]
def get(u):
 req=urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/130.0 Safari/537.36"})
 return urllib.request.urlopen(req,timeout=25).read()
if __name__=="__main__":
 import sys
 u=sys.argv[1] if len(sys.argv)>1 else "https://mixkit.co/free-stock-video/robot/"
 b=get(u).decode("utf8","replace")
 (F/"sample.html").write_text(b)
 print(len(b))
 for m in list(re.finditer(r'<video|assets.mixkit.co/videos/',b))[:3]:
  print(b[max(0,m.start()-1200):m.start()+1600])
