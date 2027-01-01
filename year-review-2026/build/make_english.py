#!/usr/bin/env python3
import json, re, pathlib
import make_assets as m
from make_assets import B

def strings():
 out=[]
 def walk(x):
  if isinstance(x,str):
   if re.search(r"[\u3400-\u9fff]",x) and x not in out: out.append(x)
  elif isinstance(x,(list,tuple)):
   for y in x: walk(y)
  elif isinstance(x,dict):
   for y in x.values(): walk(y)
 walk(m.cards)
 return out

def save_translation(path):
 src=strings()
 lines=pathlib.Path(path).read_text().splitlines()
 assert len(src)==len(lines),(len(src),len(lines))
 d={s:l.replace("|","\n") for s,l in zip(src,lines)}
 (B/"cards-en-text.json").write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding="utf-8")

def run():
 d=json.loads((B/"cards-en-text.json").read_text())
 def tr(x):
  if isinstance(x,str): return d.get(x,x)
  if isinstance(x,list): return [tr(y) for y in x]
  if isinstance(x,tuple): return tuple(tr(y) for y in x)
  if isinstance(x,dict): return {k:tr(v) for k,v in x.items()}
  return x
 m.CARD_DIR=B/"cards-en"
 m.CARD_DIR.mkdir(exist_ok=True)
 m.LANG="en"
 trans={ "路透社":"Reuters","欧盟委员会":"European Commission","新华社":"Xinhua","皮尤研究中心":"Pew Research Center","Anthropic，经 MLQ.ai 报道":"Anthropic via MLQ.ai"}
 m.names={k:trans.get(v,v) for k,v in m.names.items()}
 for k,c in m.cards.items():
  m.render(k,tr(c))
 m.LANG="zh"; m.CARD_DIR=B/"cards"

 zh=json.loads((B/"upload.json").read_text())
 desc=zh["description"]
 sources=desc.split("资料来源 / Sources\n",1)[1].split("\n\n",1)[0]
 sources=sources.replace("新华社，经澎湃新闻转载","Xinhua, via The Paper").replace("R&D World","R&D World")
 chapters=desc.split("时间轴 / Chapters\n",1)[1].split("\n\n",1)[0]
 enchap=[]
 for l in chapters.splitlines():
  time,rest=l.split(" ",1)
  enchap.append(time+" "+rest.split(" / ",1)[1])
 title="Over 40 Years in Computer Technology: My Top 10 AI Events of 2026 and What to Expect in 2027"
 endesc=("What happened with AI in 2026, and what will 2027 bring? Welcome to AI Frontline with Paula. "
 "I've been working in computer technology for over 40 years. In this video, I walk through ten major AI events of 2026 in plain language: "
 "new models and agents, a mathematical breakthrough, AI speeding up AI research, healthcare, data centers, jobs, and security. "
 "I also cover Anthropic's initial public offering (about $93.5 billion in total, according to the company) and Google's announcement that code from Gemini 4 models was copied (Google didn't say whether model weights were stolen too). "
 "Then we look at the different predictions Suleyman and other experts are making for 2027, and a few practical ways to prepare."
 "\n\nChapters\n"+"\n".join(enchap)+
 "\n\nSources\n"+sources+
 "\n\nThis video uses an AI avatar and a cloned version of my own voice."
 "\n\nWelcome to 2027!\n#ArtificialIntelligence #AI #2026Recap")
 tags="AI, artificial intelligence, 2026 AI recap, 2026 AI events, 2027 AI predictions, AI news, AI agents, AI research, Riemann hypothesis, OpenAI, Claude, Anthropic, DeepSeek, Gemini, METR, AI year in review 2026, artificial general intelligence, AI Frontline"
 (B/"upload-en.txt").write_text(f"TITLE\n{title}\n\nDESCRIPTION\n{endesc}\n\nTAGS\n{tags}\n",encoding="utf-8")
 (B/"upload-en.json").write_text(json.dumps(dict(title=title,description=endesc,tags=tags),ensure_ascii=False,indent=2),encoding="utf-8")

if __name__=="__main__":
 run()
