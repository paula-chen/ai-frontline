#!/usr/bin/env python3
"""Assemble the year-review video.
Usage: python3 assemble.py [--lang zh|en] [part1.mp4 part2.mp4 [output.mp4]]
"""
import argparse, bisect, difflib, hashlib, json, math, os, re, subprocess, sys, tempfile, wave
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor

B=Path(__file__).resolve().parent
FPS=30
SR=48000
SPF=SR//FPS
ENC=["-c:v","libx264","-preset","veryfast","-crf","20","-profile:v","high","-level:v","4.0",
     "-pix_fmt","yuv420p","-r","30","-fps_mode","cfr","-video_track_timescale","15360"]

def run(cmd,cwd=None):
 r=subprocess.run([str(c) for c in cmd],capture_output=True,text=True,cwd=cwd)
 if r.returncode:
  raise RuntimeError("Command failed: "+" ".join(map(str,cmd))[:1000]+"\n"+r.stderr[-2500:])
 return r

def fr(t): return int(round(t*FPS))

def transcription_worker(src,dst,lang,model_name):
 import numpy as np
 from faster_whisper import WhisperModel
 a=np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-i",src,"-vn","-f","f32le","-ac","1","-ar","16000","-"]),dtype=np.float32)
 m=WhisperModel(model_name,device="cpu",compute_type="int8",cpu_threads=6,local_files_only=True)
 prompt="以下是普通话的简体中文内容。黎曼猜想、Anthropic、DeepSeek、OpenAI。" if lang=="zh" else "This is a video about AI, Anthropic, DeepSeek, OpenAI, and the Riemann hypothesis."
 segs,_=m.transcribe(a,language=lang,word_timestamps=True,beam_size=1,initial_prompt=prompt,condition_on_previous_text=False,vad_filter=False)
 words=[dict(text=w.word,start=float(w.start),end=float(w.end)) for s in segs for w in (s.words or [])]
 Path(dst).write_text(json.dumps(words,ensure_ascii=False))

if __name__=="__main__" and len(sys.argv)>1 and sys.argv[1]=="--transcribe":
 transcription_worker(*sys.argv[2:7]); sys.exit(0)

import numpy as np

def probe(p):
 return json.loads(run(["ffprobe","-v","error","-show_streams","-show_format","-of","json",p]).stdout)

def transcribe(src,lang,model,work,p):
 h=hashlib.sha256()
 with open(src,"rb") as f:
  for chunk in iter(lambda:f.read(1024*1024),b""): h.update(chunk)
 cache=B/".align-cache"; cache.mkdir(exist_ok=True)
 dest=cache/f"{h.hexdigest()[:20]}-{lang}-{model}.json"
 if dest.exists(): return json.loads(dest.read_text())
 candidates=[os.environ.get("WHISPER_PYTHON",""),"/workspace/yt-codes/.venv/bin/python","/workspace/ai-genesis/kokoro-venv/bin/python",sys.executable]
 errors=[]
 for py in dict.fromkeys(x for x in candidates if x and Path(x).exists()):
  tmp=Path(work)/f"whisper-{p}.json"
  try:
   run([py,Path(__file__).resolve(),"--transcribe",src,tmp,lang,model])
   data=json.loads(tmp.read_text())
   dest.write_text(json.dumps(data,ensure_ascii=False))
   return data
  except Exception as e:
   errors.append(str(e)[-500:])
 raise RuntimeError("Whisper unavailable: "+" | ".join(errors))

def norm(c):
 c=c.lower()
 return c if c.isalnum() else ""

def weight(c):
 if c.isspace(): return 0.0
 if ord(c)<128:
  return 0.15 if not c.isalnum() else 0.38
 return 0.2 if c in "，。；：、？！……“”（）" else 1.0

def audio_info(path):
 raw=subprocess.check_output(["ffmpeg","-v","error","-i",str(path),"-vn","-f","s16le","-ac","2","-ar",str(SR),"-"])
 a=np.frombuffer(raw,dtype=np.int16).reshape(-1,2)
 if len(a)==0: raise ValueError(f"No audio in {path}")
 mono=a.astype(np.float32).mean(axis=1)/32768
 hop=960
 n=len(mono)//hop
 if n:
  rms=np.sqrt(np.mean(mono[:n*hop].reshape(n,hop)**2,axis=1)+1e-12)
 else: rms=np.zeros(1)
 db=20*np.log10(rms+1e-9)
 threshold=max(-48.0,min(-30.0,float(np.percentile(db,90))-25))
 quiet=db<threshold
 sil=[]; start=None
 for i,q in enumerate(list(quiet)+[False]):
  if q and start is None: start=i
  elif not q and start is not None:
   if (i-start)*0.02>=0.14: sil.append((start*0.02,i*0.02))
   start=None
 dur=len(a)/SR
 speech_start=sil[0][1] if sil and sil[0][0]==0 else 0.0
 speech_end=sil[-1][0] if sil and sil[-1][1]>=dur-0.06 else dur
 return a,dur,sil,speech_start,speech_end

def align(segs,words,dur,speech_start,speech_end):
 """Return a list, per segment, of arrays mapping each character index to a source time."""
 text="".join(s["text"] for s in segs)
 ref=[]; refidx=[]
 for i,c in enumerate(text):
  n=norm(c)
  if n: ref.append(n); refidx.append(i)
 asr=[]; times=[]; ends=[]
 for w in words or []:
  cs=[norm(c) for c in w["text"] if norm(c)]
  for j,c in enumerate(cs):
   asr.append(c)
   times.append(w["start"]+(w["end"]-w["start"])*j/len(cs))
   ends.append(w["start"]+(w["end"]-w["start"])*(j+1)/len(cs))
 anchors=[]; matched=0
 if asr:
  sm=difflib.SequenceMatcher(None,ref,asr,autojunk=False)
  for block in sm.get_matching_blocks():
   if block.size<2: continue
   matched+=block.size
   for k in range(block.size):
    anchors.append((refidx[block.a+k],times[block.b+k]))
 ratio=matched/max(1,len(ref))
 use=ratio>=0.30
 # Cumulative speaking weights make English and Chinese timing comparable.
 weights=np.array([weight(c) for c in text]+[0.0])
 cum=np.concatenate([[0.0],np.cumsum(weights[:-1])])
 if use:
  pts=[(0,speech_start)]
  for i,t in anchors:
   t=min(max(float(t),0),dur)
   if i>pts[-1][0] and t>=pts[-1][1]:
    pts.append((i,t))
  pts.append((len(text),max(speech_end,pts[-1][1])))
 else:
  pts=[(0,speech_start),(len(text),speech_end)]
 alltimes=np.interp(cum,[cum[i] if i<len(cum) else 0 for i,_ in pts],[t for _,t in pts])
 # Fix endpoint interpolation exactly.
 if use:
  xs=[]; ys=[]
  for i,t in pts:
   x=float(cum[i]) if i<len(text) else float(cum[-1]+weights[-1] if len(text) else 0)
   if i==len(text): x=float(np.sum(weights))
   if xs and x<=xs[-1]:
    continue
   xs.append(x); ys.append(t)
  alltimes=np.interp(cum,xs,ys)
 else:
  alltimes=speech_start+(speech_end-speech_start)*cum/max(1e-9,float(np.sum(weights)))
 result=[]; off=0
 for si,s in enumerate(segs):
  n=len(s["text"])
  arr=list(map(float,alltimes[off:off+n]))
  if si+1<len(segs): arr.append(float(alltimes[off+n]))
  else: arr.append(float(speech_end))
  result.append(arr); off+=n
 return result,ratio,use

def caption_chunks(s,lang):
 text=s
 chunks=[]
 if lang=="zh":
  clauses=re.findall(r".+?(?:……+|[，。；：？！]|$)",text)
  cur=[]
  def flush():
   nonlocal cur
   if cur:
    chunks.append((cur[0][0],cur[-1][1]))
    cur=[]
  pos=0
  for cl in clauses:
   if not cl: continue
   a=pos; b=pos+len(cl); pos=b
   length=sum((0.5 if ord(c)<128 else 1) for c in cl)
   if cur:
    prev=text[cur[0][0]:cur[-1][1]]
    plen=sum((0.5 if ord(c)<128 else 1) for c in prev)
    if plen+length>24 or prev.endswith(("。","？","！")):
     flush()
   if length>26:
    toks=list(re.finditer(r"[A-Za-z0-9][A-Za-z0-9.,%+\-]*|\s+|.",cl))
    st=a; count=0
    for tk in toks:
     tl=sum((0.5 if ord(c)<128 else 1) for c in tk.group())
     if count+tl>24 and a+tk.start()>st:
      chunks.append((st,a+tk.start())); st=a+tk.start(); count=0
     count+=tl
    if st<b: cur=[(st,b)]
   else:
    cur.append((a,b))
  flush()
 else:
  # Keep the 40-years statement intact as its own caption.
  masked=text.replace("U.S. ","U_S_ ")
  sentences=[m for m in re.finditer(r".+?(?:[.!?](?=\s|$)|……+|$)",masked) if m.group()]
  for m in sentences:
   ws=list(re.finditer(r"\S+",m.group()))
   if not ws: continue
   total=len(m.group().strip())
   n=max(1,math.ceil(total/78))
   # Balance words across the minimum number of caption chunks.
   target=total/n
   st=ws[0].start(); 
   for j,w in enumerate(ws):
    last=j==len(ws)-1
    nextend=None if last else ws[j+1].end()
    consumed=w.end()-st
    if last:
     chunks.append((m.start()+st,m.start()+w.end()))
    elif (nextend-st>86) or (consumed>=target and n>1 and not (consumed<target-8)):
     # Prefer a nearby comma when it doesn't make the caption too long.
     chunks.append((m.start()+st,m.start()+w.end()))
     st=ws[j+1].start()
 out=[]
 for a,b in chunks:
  raw=text[a:b]
  display=raw.strip()
  if lang=="zh":
   display=display.rstrip("，。；：")
  else:
   display=display.replace("……"," ")
   display=re.sub(r"\s+"," ",display).strip()
   display=wrap_en(display,43)
  if display: out.append((a,b,display))
 return out

def wrap_en(s,width):
 if len(s)<=width: return s
 ws=s.split()
 best=None
 for i in range(1,len(ws)):
  a=" ".join(ws[:i]); b=" ".join(ws[i:])
  score=max(len(a),len(b))
  if best is None or score<best[0]: best=(score,a,b)
 return best[1]+"\n"+best[2]

ASS_HEAD="""[Script Info]
ScriptType: v4.00+
PlayResX: {w}
PlayResY: {h}
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Default,Noto Sans CJK SC,{size},&H00FFFFFF,&H00FFFFFF,&H00101010,&H80000000,-1,0,0,0,100,100,0,0,1,3.5,0,2,{ml},{ml},{mv},1
Style: Title,Noto Sans CJK SC,76,&H0023E2FF,&H0023E2FF,&H00101010,&H80000000,-1,0,0,0,100,100,0,0,1,4,0,8,60,60,190,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""

def ass_time(t):
 cs=max(0,int(round(t*100)))
 h,cs=divmod(cs,360000); m,cs=divmod(cs,6000); s,cs=divmod(cs,100)
 return f"{h}:{m:02d}:{s:02d}.{cs:02d}"

def srt_time(t):
 ms=max(0,int(round(t*1000)))
 h,ms=divmod(ms,3600000); m,ms=divmod(ms,60000); s,ms=divmod(ms,1000)
 return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"

def write_ass(path,caps,start,end,vertical=False,title=None,lang="zh"):
 if vertical:
  size=64 if lang=="zh" else 58
  head=ASS_HEAD.format(w=1080,h=1920,size=size,ml=70,mv=300)
 else:
  head=ASS_HEAD.format(w=1920,h=1080,size=50 if lang=="zh" else 46,ml=100,mv=35)
 lines=[head]
 if title:
  lines.append(f"Dialogue: 1,{ass_time(0)},{ass_time(end-start)},Title,,0,0,0,,{title}\n")
 for c in caps:
  a=max(c["start"],start); b=min(c["end"],end)
  if b-a<0.015: continue
  t=c["text"]
  if vertical and lang=="zh":
   chars=list(t)
   if sum(0.5 if ord(ch)<128 else 1 for ch in chars)>14:
    toks=re.findall(r"[A-Za-z0-9][A-Za-z0-9.,%+\-]*|\s+|.",t)
    def width(z): return sum(.5 if ord(ch)<128 else 1 for ch in z)
    best=None
    punct=None
    for k in range(1,len(toks)):
     if toks[k] in "，。；：、？！": continue
     aa="".join(toks[:k]).strip(); bb="".join(toks[k:]).strip()
     score=max(width(aa),width(bb))
     if best is None or score<best[0]: best=(score,k)
     if aa and aa[-1] in "，。；：、？！" and score<=15:
      if punct is None or score<punct[0]: punct=(score,k)
    if punct: split=punct[1]
    elif best: split=best[1]
    t="".join(toks[:split]).strip()+"\n"+"".join(toks[split:]).strip()
  elif vertical:
   t=wrap_vertical(t.replace("\n"," "))
  t=t.replace("{","(").replace("}",")").replace("\n",r"\N")
  lines.append(f"Dialogue: 0,{ass_time(a-start)},{ass_time(b-start)},Default,,0,0,0,,{t}\n")
 Path(path).write_text("".join(lines),encoding="utf-8")

def wrap_vertical(t):
 lines=[]; cur=""
 for w in t.split():
  if cur and len(cur)+1+len(w)>29:
   lines.append(cur); cur=w
  else: cur=(cur+" "+w).strip()
 if cur: lines.append(cur)
 return "\n".join(lines)

def portrait_dimensions(path):
    v=next(x for x in probe(path)["streams"] if x["codec_type"]=="video")
    w,h=int(v["width"]),int(v["height"])
    rotation=0
    for sd in v.get("side_data_list",[]):
        if "rotation" in sd: rotation=int(float(sd["rotation"]))
    if abs(rotation)%180==90: w,h=h,w
    return (w,h) if h>w else None

def avatar_background(path,lang,width):
    from PIL import Image,ImageDraw,ImageFont
    bold="/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
    def f(n): return ImageFont.truetype(bold,n,index=2)
    im=Image.new("RGB",(1920,1080),(22,23,26)); d=ImageDraw.Draw(im)
    yellow=(255,226,35); white=(246,244,238); muted=(190,190,186)
    d.rectangle((0,0,1920,12),fill=yellow)
    d.text((110,62),"AI FRONTLINE",font=f(30),fill=white)
    x=1920-100-width
    d.line((110,125,x-90,125),fill=(70,71,75),width=2)
    lines=["2026 AI","十大事件"] if lang=="zh" else ["2026 AI","YEAR IN REVIEW"]
    d.text((110,235),lines[0],font=f(150),fill=yellow)
    n=150
    while d.textlength(lines[1],font=f(n))>x-220: n-=2
    d.text((110,435),lines[1],font=f(n),fill=white)
    sub="2027，AI 将走向何方？" if lang=="zh" else "Where is AI headed in 2027?"
    d.text((110,650),sub,font=f(54),fill=muted)
    d.rectangle((x-6,0,x-1,1080),fill=yellow)
    im.save(path)
    return x

def left_avatar_captions(path,lang):
    lines=Path(path).read_text(encoding="utf-8").splitlines()
    out=[]
    for l in lines:
        if l.startswith("Dialogue:"):
            parts=l.split(",",9)
            t=parts[9]
            N="\\N"
            if lang=="zh":
                plain=t.replace(N,"")
                size=lambda z:sum(.5 if ord(c)<128 else 1 for c in z)
                if size(plain)>20:
                    toks=re.findall(r"[A-Za-z0-9][A-Za-z0-9.,%+\-]*|\s+|.",plain)
                    best=None
                    for k in range(1,len(toks)):
                        if toks[k] in "，。；：、？！": continue
                        aa="".join(toks[:k]).strip(); bb="".join(toks[k:]).strip()
                        score=max(size(aa),size(bb))
                        if best is None or score<best[0]: best=(score,aa,bb)
                    if best: t=best[1]+N+best[2]
            else:
                t=N.join(wrap_en(t.replace(N," "),36).splitlines())
            parts[5]="110"; parts[6]="780"; parts[7]="65"
            parts[9]=t
            l=",".join(parts)
        out.append(l)
    Path(path).write_text("\n".join(out)+"\n",encoding="utf-8")

def clock(t):
 t=int(t); return f"{t//60}:{t%60:02d}"

def main():
 ap=argparse.ArgumentParser(description=__doc__)
 ap.add_argument("inputs",nargs="*")
 ap.add_argument("--lang",choices=["zh","en"],default="zh")
 ap.add_argument("--alignment",choices=["whisper","plain"],default="whisper")
 ap.add_argument("--model",choices=["base","small"],default="base")
 ap.add_argument("--jobs",type=int,default=4)
 args=ap.parse_args()
 lang=args.lang; suf="-en" if lang=="en" else ""
 inp=args.inputs
 part_paths=[Path(inp[0]).resolve() if len(inp)>0 else B/f"part1{suf}.mp4",
             Path(inp[1]).resolve() if len(inp)>1 else B/f"part2{suf}.mp4"]
 if len(inp)==1: ap.error("Provide both part 1 and part 2 videos.")
 out=Path(inp[2]).resolve() if len(inp)>2 else B/"final"/f"year-review{suf}.mp4"
 for p in part_paths:
  if not p.exists(): ap.error(f"Missing input: {p}")
  kinds={s["codec_type"] for s in probe(p)["streams"]}
  if not {"audio","video"}<=kinds: ap.error(f"Input needs audio and video: {p}")
 out.parent.mkdir(parents=True,exist_ok=True)
 segs=json.loads((B/f"segments{suf}.json").read_text())
 vmap=json.loads((B/f"visual-map{suf}.json").read_text())
 carddir=B/("cards-en" if lang=="en" else "cards")
 for p in ("1","2"):
  expected="\n\n".join(s["text"] for s in segs[p])+"\n"
  if (B/f"part{p}{suf}.txt").read_text()!=expected:
   raise SystemExit(f"part{p}{suf}.txt differs from the prepared segments. Regenerate the prepared assets before rendering.")

 with tempfile.TemporaryDirectory(prefix="assemble-",dir=str(out.parent)) as td:
  work=Path(td)
  timeline_audio=[]
  cursor=0
  segment_times={}
  shots=[]
  caps=[]
  reports={}
  audio_parts=[]

  def add_shot(a,b,kind,value=None,p=None,src=0):
   a=int(a); b=int(b)
   if b<=a: return
   shots.append(dict(f0=a,f1=b,kind=kind,value=value,part=p,src=src))

  for pi,p in enumerate(("1","2")):
   path=part_paths[pi]
   print(f"Loading part {p}: {path}",flush=True)
   audio,dur,sil,ss,se=audio_info(path)
   ps=segs[p]
   words=[]
   warning=None
   if args.alignment=="whisper":
    try:
     print(f"Transcribing part {p} with Whisper {args.model}...",flush=True)
     words=transcribe(path,lang,args.model,work,p)
    except Exception as e:
     warning=str(e); print("WARNING:",warning,flush=True)
   times,ratio,used=align(ps,words,dur,ss,se)
   method=f"whisper-{args.model}" if used else "plain"
   if args.alignment=="whisper" and not used and not warning:
    warning=f"Whisper matched only {ratio:.0%} of the narration; used plain timing."
   if warning: print("WARNING:",warning,flush=True)

   total_src_f=max(1,fr(dur))
   # Determine boundaries between spoken segments.
   bounds=[0.0]; existing=[0.0]
   for i in range(1,len(ps)):
    t=times[i][0]
    near=[z for z in sil if z[1]>=t-0.65 and z[0]<=t+0.65]
    if used and near:
     z=min(near,key=lambda z:0 if z[0]<=t<=z[1] else min(abs(z[0]-t),abs(z[1]-t)))
     cut=(z[0]+z[1])/2
     gap=z[1]-z[0]
    else:
     cut=t; gap=0.0
    cut=max(bounds[-1]+1/FPS,min(cut,dur-1/FPS))
    bounds.append(cut); existing.append(gap)

   insertions=[] # source frame, added frames, index of following segment
   for i in range(1,len(ps)):
    if ps[i-1]["pause"]>=0.65:
     add=max(0.0,0.7-existing[i])
     af=fr(add)
     if af>0: insertions.append((fr(bounds[i]),af,i))

   base=cursor
   def mapf(t,after=True):
    f=min(total_src_f,max(0,fr(t)))
    extra=0
    for at,af,_ in insertions:
     if at<f or (after and at==f): extra+=af
    return base+f+extra

   # Build audio with exact frame-based slices.
   padded=np.zeros((total_src_f*SPF,2),dtype=np.int16)
   n=min(len(audio),len(padded)); padded[:n]=audio[:n]
   prev=0
   for at,af,_ in insertions:
    audio_parts.append(padded[prev*SPF:at*SPF])
    audio_parts.append(np.zeros((af*SPF,2),dtype=np.int16))
    prev=at
   audio_parts.append(padded[prev*SPF:])

   for i,s in enumerate(ps):
    begin=0.0 if i==0 else bounds[i]
    end=total_src_f/FPS if i+1==len(ps) else bounds[i+1]

    def ct(idx):
     t=times[i][min(idx,len(times[i])-1)]
     return min(end,max(begin,t))

    cues=[]
    for c in vmap[p].get(str(i),[]):
     cues.append((begin if c["index"]==0 else ct(c["index"]),c["card"]))
    if s["type"]=="avatar":
     local=[(begin,"avatar",None)]+[(t,"card",k) for t,k in cues]
    else:
     if not cues: raise ValueError(f"No visual for part {p} segment {i}")
     local=[(t,"card",k) for t,k in cues]

    # Keep event title cards brief.
    if len(local)>1 and local[0][2] and local[0][2].startswith("event") and local[1][0]-local[0][0]>2.8:
     local[1]=(local[0][0]+2.8,local[1][1],local[1][2])

    for j,(t,kind,k) in enumerate(local):
     e=local[j+1][0] if j+1<len(local) else end
     fa,fe=fr(t),fr(e)
     if fe<=fa: continue
     # Split at inserted pauses; the segment's own beginning occurs after its preceding insertion.
     points=sorted(set([fa,fe]+[at for at,_,_ in insertions if fa<at<fe]))
     for x,y in zip(points,points[1:]):
      ox=mapf(x/FPS,after=True)
      # Use exact frame mapping.
      extra=sum(af for at,af,_ in insertions if at<=x)
      ox=base+x+extra
      oy=ox+(y-x)
      if kind=="avatar": add_shot(ox,oy,"avatar",None,p,x/FPS)
      else: add_shot(ox,oy,"card",k,p,0)
      for at,af,idx in insertions:
       if at==y and y<total_src_f:
        if kind=="avatar":
         add_shot(oy,oy+af,"freeze",None,p,max(0,(y-1)/FPS))
        else:
         add_shot(oy,oy+af,"card",k,p,0)

    sb=mapf(begin,after=True); sf=mapf(end,after=(i+1==len(ps)))
    if i+1<len(ps):
     # End of this segment includes any pause appended after it.
     fe=fr(end)
     sf=base+fe+sum(af for at,af,idx in insertions if at<fe)
     # The following segment includes no preceding pause; assign pause to previous segment.
     sf=base+fe+sum(af for at,af,idx in insertions if at<=fe)
    segment_times[f"{p}-{i}"]=dict(start=sb/FPS,end=sf/FPS,type=s["type"],chapter=s["chapter"],text=s["text"])

    chunks=caption_chunks(s["text"],lang)
    for j,(a,b,display) in enumerate(chunks):
     ca=ct(a)
     if j+1<len(chunks): cb=ct(chunks[j+1][0])
     else:
      cb=end
      if i+1==len(ps): cb=min(end,max(se,ca+0.2))
     # Avoid extending a caption across a long silent tail.
     if cb>ca:
      caps.append(dict(start=mapf(ca,True)/FPS,end=mapf(cb,cb<end or i+1==len(ps))/FPS,text=display))

   cursor=base+total_src_f+sum(af for _,af,_ in insertions)
   reports[p]=dict(input=str(path),duration=round(dur,3),alignment=method,match=round(ratio,3),
                   inserted_event_pause_seconds=round(sum(af for _,af,_ in insertions)/FPS,3),warning=warning)

   if p=="1":
    # Inspect the beginning of part 2 so the total gap between speech is about 1.5 seconds.
    _,_,_,next_ss,_dummy=audio_info(part_paths[1])
    trailing=max(0,dur-se)
    gap=max(0.0,1.5-trailing-next_ss)
    # Keep a visible Part 2 card for at least a short moment if the renders already contain long silence.
    gf=fr(gap)
    if gf:
     add_shot(cursor,cursor+gf,"card","part2")
     audio_parts.append(np.zeros((gf*SPF,2),dtype=np.int16))
    reports["between_parts"]=dict(added_seconds=round(gf/FPS,3),total_silence_seconds=round(trailing+next_ss+gf/FPS,3))
    cursor+=gf

  endf=90
  add_shot(cursor,cursor+endf,"card","end")
  audio_parts.append(np.zeros((endf*SPF,2),dtype=np.int16))
  cursor+=endf
  total=cursor/FPS
  shots.sort(key=lambda x:x["f0"])

  # Verify continuity.
  pos=0
  for sh in shots:
   if sh["f0"]!=pos: raise RuntimeError(f"Timeline discontinuity at frame {pos}: {sh}")
   pos=sh["f1"]
  if pos!=cursor: raise RuntimeError("Timeline length mismatch")

  def avatar_frames(): return sum(s["f1"]-s["f0"] for s in shots if s["kind"] in ("avatar","freeze"))
  if avatar_frames()/cursor>0.20:
   # The script allows the end of the second opinion to switch to a prediction summary.
   candidates=[s for s in shots if s["kind"] in ("avatar","freeze") and s["part"]=="2"]
   op=[segment_times["2-11"]["start"],segment_times["2-12"]["end"]]
   for s in reversed(candidates):
    if s["f0"]/FPS>=op[0]-0.01 and s["f1"]/FPS<=op[1]+0.01:
     s.update(kind="card",value="pred_recap")
     if avatar_frames()/cursor<=0.20: break
  if avatar_frames()/cursor>0.20:
   # Last safeguard: replace the longest remaining avatar shots, keeping the opening avatar.
   for s in sorted(shots,key=lambda x:x["f1"]-x["f0"],reverse=True):
    if s["kind"] in ("avatar","freeze") and s["f0"]!=0:
     s.update(kind="card",value="pred_recap")
     if avatar_frames()/cursor<=0.20: break

  # Merge adjacent identical card shots.
  merged=[]
  for s in shots:
   if merged and s["kind"]=="card" and merged[-1]["kind"]=="card" and merged[-1]["value"]==s["value"]:
    merged[-1]["f1"]=s["f1"]
   else: merged.append(dict(s))
  shots=merged
  for s in shots:
   s["start"]=s["f0"]/FPS; s["end"]=s["f1"]/FPS

  # Normalize caption overlaps.
  clean=[]
  for c in caps:
   if clean and c["start"]<clean[-1]["end"]:
    clean[-1]["end"]=c["start"]
   if c["end"]>c["start"]+0.01: clean.append(c)
  caps=[c for c in clean if c["end"]>c["start"]]

  full_audio=np.concatenate(audio_parts,axis=0)
  if len(full_audio)!=cursor*SPF: raise RuntimeError("Audio length mismatch")
  with wave.open(str(work/"audio.wav"),"wb") as w:
   w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(full_audio.tobytes())
  del full_audio,audio_parts

  portrait_layout={}
  for pi,pp in enumerate(part_paths):
   dims=portrait_dimensions(pp)
   if dims:
    aw=int(round(1080*dims[0]/dims[1]/2))*2
    bg=work/f"avatar-background-{pi+1}.png"
    ax=avatar_background(bg,lang,aw)
    portrait_layout[str(pi+1)]=dict(width=aw,x=ax,background=str(bg))
  for sh in shots:
   if sh["kind"] in ("avatar","freeze") and sh["part"] in portrait_layout:
    sh["portrait"]=True
    sh["portrait_rect"]=[portrait_layout[sh["part"]]["x"],0,portrait_layout[sh["part"]]["width"],1080]

  def render(item):
   j,s=item
   dst=work/f"shot-{j:04d}.mp4"
   ass=work/f"shot-{j:04d}.ass"
   write_ass(ass,caps,s["start"],s["end"],lang=lang)
   count=s["f1"]-s["f0"]
   cmd=["ffmpeg","-y","-v","error","-threads","2"]
   if s["kind"]=="card":
    image=carddir/f"{s['value']}.png"
   elif s["kind"]=="freeze":
    image=work/f"freeze-{j:04d}.png"
    run(["ffmpeg","-y","-v","error","-ss",f"{s['src']:.3f}","-i",part_paths[int(s['part'])-1],"-frames:v","1",image])
    if not image.exists():
     raise RuntimeError("Could not extract freeze frame")
   if s["kind"] in ("card","freeze"):
    cmd += ["-loop","1","-framerate","30","-i",image]
   else:
    cmd += ["-ss",f"{s['src']:.3f}","-i",part_paths[int(s['part'])-1]]
   vf=f"scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2,setsar=1,fps=30,tpad=stop_mode=clone:stop_duration=2,ass=filename={ass.name},format=yuv420p"
   if s.get("portrait"):
    lay=portrait_layout[s["part"]]
    left_avatar_captions(ass,lang)
    cmd += ["-loop","1","-framerate","30","-i",lay["background"]]
    filt=(f"[0:v]scale={lay['width']}:1080,setsar=1,fps=30,tpad=stop_mode=clone:stop_duration=2[av];"
          f"[1:v][av]overlay={lay['x']}:0:shortest=1,ass=filename={ass.name},format=yuv420p[v]")
    cmd += ["-filter_complex_threads","2","-filter_complex",filt,"-map","[v]","-frames:v",str(count),"-an",*ENC,"-threads","2",dst]
   else:
    cmd += ["-vf",vf,"-frames:v",str(count),"-an",*ENC,"-threads","2",dst]
   run(cmd,cwd=work)
   return dst

  print(f"Rendering {len(shots)} shots, {total:.2f} seconds...",flush=True)
  with ThreadPoolExecutor(max(1,args.jobs)) as ex:
   rendered=list(ex.map(render,enumerate(shots)))
  listing=work/"list.txt"
  listing.write_text("".join(f"file '{p.name}'\n" for p in rendered))
  run(["ffmpeg","-y","-v","error","-f","concat","-safe","0","-i",listing,"-i",work/"audio.wav",
       "-map","0:v:0","-map","1:a:0","-c:v","copy","-c:a","aac","-b:a","192k","-ar","48000","-ac","2",
       "-t",f"{total:.6f}","-movflags","+faststart",out],cwd=work)

  srt=out.with_suffix(".srt")
  srt.write_text("".join(f"{i}\n{srt_time(c['start'])} --> {srt_time(c['end'])}\n{c['text']}\n\n" for i,c in enumerate(caps,1)),encoding="utf-8")
  timeline=dict(language=lang,video=str(out),duration=total,avatar_share=avatar_frames()/cursor,
                reports=reports,segments=segment_times,shots=shots,captions=caps)
  out.with_suffix(".timeline.json").write_text(json.dumps(timeline,ensure_ascii=False,indent=2),encoding="utf-8")

  up=json.loads((B/f"upload{suf}.json").read_text())
  keys=["1-0","1-3","1-14","2-0","2-2","2-13","2-17"]
  desc=up["description"]
  it=iter(keys)
  def replace(m):
   try: k=next(it)
   except StopIteration: return m.group(0)
   t=0 if k=="1-0" else segment_times[k]["start"]
   return clock(t)+m.group(2)
  desc=re.sub(r"(?m)^(\d+:\d{2})( .+)$",replace,desc)
  (out.parent/f"upload-actual{suf}.txt").write_text(f"TITLE\n{up['title']}\n\nDESCRIPTION\n{desc}\n\nTAGS\n{up['tags']}\n",encoding="utf-8")
  print(json.dumps(dict(output=str(out),duration=round(total,3),avatar_share=round(avatar_frames()/cursor,4),alignment=reports),ensure_ascii=False,indent=2),flush=True)

if __name__=="__main__":
 main()
