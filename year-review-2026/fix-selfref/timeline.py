import json,re,subprocess,math
from pathlib import Path
from match import clips
from detect import parse
from spec import E
F=Path(__file__).parent
B=F.parent/"build"
FPS=30
CUT={"en":(3812,4030),"zh":(3716,3925)}
CROP={"en":(1080,740,0,92),"zh":(1080,740,0,64)}
ZH=["一","二","三","四","五","六","七","八","九","十"]

def run(cmd,cwd=None):
 r=subprocess.run([str(x) for x in cmd],capture_output=True,text=True,cwd=cwd)
 if r.returncode:raise RuntimeError("Command failed: "+" ".join(map(str,cmd))[:1500]+"\n"+r.stderr[-3000:])
 return r

def duration(p):
 return float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",str(p)]))

def chapters(l):
 lines=(B/f"long-{l}-2026-review.txt").read_text().splitlines()
 out=[]
 for line in lines:
  m=re.match(r"^\d\d:\d\d (.+)$",line)
  if m:out.append(m.group(1))
 assert len(out) in (11,12),out
 out=out[1:] if len(out)==12 else out
 out[-1]="2027: 4 Predictions" if l=="en" else "2027 展望 四个预测"
 return out

def mapping(t,l):
 a,b=[x/FPS for x in CUT[l]]
 if t<=a:return t
 if t>=b:return t-(b-a)
 return a

def caption_data(l,e,srt,total):
 out=[]
 for a,b,t in parse(srt):
  if e==11:
   ca,cb=[x/FPS for x in CUT[l]]
   removed=("Knowing technology" in t or "you can predict the future." in t or "I've been working" in t or "technology for over 40 years." in t or "懂技术" in t or "四十多年" in t)
   if removed:continue
   if a>=cb-.001:
    a-=cb-ca;b-=cb-ca
   elif a<ca:
    b=min(b,ca)
   else:raise ValueError((l,e,a,b,t))
  b=min(b,total)
  if b>a:out.append([a,b,t])
 return out

def clean(s):return re.sub(r"[^\w]","",s.lower(),flags=re.UNICODE)

TOK=r"[A-Za-z0-9]+(?:['’.,%+:-][A-Za-z0-9]+)*%?|[^\s]"

def split_caption(c,l):
 a,b,t=c
 limit=42 if l=="en" else 22
 text=" ".join(t.splitlines()) if l=="en" else "".join(t.splitlines())
 ts=re.findall(TOK,text) if l=="zh" else text.split()
 def join(xs):
  if l=="en":return " ".join(xs)
  # Preserve original spacing within a contiguous token sequence.
  return "".join(xs)
 if l=="zh":
  ts=[x for x in re.findall(r"[A-Za-z0-9]+(?:['’.,%+:-][A-Za-z0-9]+)*%?\s*|\s+|.",text) if x]
 def lines_for(xs):
  whole=join(xs).strip()
  if len(whole)<=limit:return [whole]
  best=None
  for k in range(1,len(xs)):
   x,y=join(xs[:k]).strip(),join(xs[k:]).strip()
   if not x or not y or len(x)>limit or len(y)>limit:continue
   score=abs(len(x)-len(y))
   if l=="zh" and y[0] in "，。；：、？！）》”":score+=100
   if x[-1] in "，。；：、？！,.;:?!":score-=12
   if l=="zh" and y[0].isspace():pass
   if best is None or score<best[0]:best=(score,[x,y])
  return best[1] if best else None

 whole=lines_for(ts)
 if whole:return [[a,b,"\n".join(whole)]]
 pieces=[];cur=[]
 for tok in ts:
  if cur and lines_for(cur+[tok]) is None:
   pieces.append(cur);cur=[tok]
  else:cur.append(tok)
 if cur:pieces.append(cur)
 # Rebalance two pieces.
 if len(pieces)==2:
  best=None
  for k in range(1,len(ts)):
   if lines_for(ts[:k]) and lines_for(ts[k:]):
    diff=abs(len(join(ts[:k]))-len(join(ts[k:])))
    if best is None or diff<best[0]:best=(diff,[ts[:k],ts[k:]])
  if best:pieces=best[1]
 weights=[max(1,len(join(p).strip())) for p in pieces]
 total=sum(weights);out=[];start=a
 for j,p in enumerate(pieces):
  end=b if j==len(pieces)-1 else start+(b-a)*weights[j]/total
  ls=lines_for(p)
  assert ls,(l,p)
  out.append([start,end,"\n".join(ls)])
  start=end
 return out

def build(l):
 stock=json.loads((F/"stock.json").read_text())
 available=json.loads((F/"available-screens.json").read_text()) if (F/"available-screens.json").exists() else {}
 ch=chapters(l)
 result=[]
 for e,(raw,fin,srt) in enumerate(clips(l),1):
  original_frames=round(duration(fin)*FPS)
  a,b=CUT[l]
  frames=original_frames-(b-a) if e==11 else original_frames
  shots=[]
  for row in E[e]["rows"]:
   en,zh,k,d=row
   t=en if l=="en" else zh
   if e==11:
    if a/FPS<=t<b/FPS:continue
    t=mapping(t,l)
   d=dict(d)
   shot=dict(start=round(t*FPS),kind=k,data=d)
   if k=="screen":
    if d["src"] not in available.get("good",[]):
     fallback=available.get("fallback",{}).get(d["src"])
     if fallback:
      shot=dict(start=shot["start"],kind=fallback["kind"],data=dict(fallback["data"]))
     else:raise ValueError("missing screen "+d["src"])
   if shot["kind"]=="stock":
    arr=stock[shot["data"]["cat"]]
    shot["data"]["stock"]=arr[shot["data"]["n"]%len(arr)]
   shots.append(shot)
  shots[0]["start"]=0
  for j,s in enumerate(shots):
   s["end"]=shots[j+1]["start"] if j+1<len(shots) else frames
   if s["end"]<=s["start"]:raise ValueError((l,e,j,s,shots[j+1] if j+1<len(shots) else None))
  # Give short avatar transitions and closing lines enough screen time.
  for j,sht in enumerate(shots):
   if sht["kind"]!="avatar":continue
   length=sht["end"]-sht["start"]
   if j==len(shots)-1:
    target=160 if e<=10 else length
    if length<target and j>0:
     prev=shots[j-1]
     move=min(target-length,max(0,(prev["end"]-prev["start"])-120))
     sht["start"]-=move;prev["end"]=sht["start"]
   elif j>0 and length<90:
    nxt=shots[j+1]
    move=min(90-length,max(0,(nxt["end"]-nxt["start"])-75))
    sht["end"]+=move;nxt["start"]=sht["end"]

  # Remove very short non-avatar shots by extending the preceding visual.
  j=1
  while j<len(shots):
   sht=shots[j]
   if sht["kind"]!="avatar" and sht["end"]-sht["start"]<66:
    if shots[j-1]["kind"]!="avatar":
     shots[j-1]["end"]=sht["end"];shots.pop(j);continue
    elif j+1<len(shots) and shots[j+1]["kind"]!="avatar":
     shots[j+1]["start"]=sht["start"];shots.pop(j);continue
   j+=1
  caps=[]
  for c in caption_data(l,e,srt,frames/FPS):
   caps.extend(split_caption(c,l))
  result.append(__import__('patch_details').correct(dict(lang=l,episode=e,raw=str(raw),final=str(fin),frames=frames,original_frames=original_frames,chapter=ch[e-1],shots=shots,captions=caps,points=E[e]["points_"+l])))
 return result

def stats(data):
 total=sum(e["frames"] for e in data)
 by={}
 maxgap=0
 for e in data:
  gap=0
  for s in e["shots"]:
   n=s["end"]-s["start"]
   by[s["kind"]]=by.get(s["kind"],0)+n
   if s["kind"]=="avatar":gap=0
   else:
    gap+=n;maxgap=max(maxgap,gap)
 return dict(duration=total/FPS,avatar_seconds=by.get("avatar",0)/FPS,avatar_percent=round(100*by.get("avatar",0)/total,2),max_nonavatar_gap=round(maxgap/FPS,2),by_kind={k:round(v/FPS,1) for k,v in by.items()})
