#!/usr/bin/env python3
# Second-language Shorts post-processing. Usage: render_secondlang.py <key>
# zh: method of render_short_zh_02.py (zh caption logic), Whisper small.
# en: pipeline of render_short_en_06.py (manual captions, Whisper small word alignment).
# Both: YouTube Shorts safe-zone layout from shorts_safe_layout.py (overlay y=860, captions top at y=1080).
import sys, json, tempfile, re, difflib
import numpy as np
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps
import assemble as a
import shorts_safe_layout as safe

CFG = {
 "ep11-en": dict(lang="en", card="", overlays=[
   ("2027: WHAT'S NEXT?", 0.0, "On December 30, 2026"),
   ("PREDICTIONS, NOT FACTS", "Everything you're about to hear", "Prediction one"),
   ("1: 100,000+ HUMANOID ROBOTS", "Prediction one", "Prediction two"),
   ("2: AI DOES OFFICE WORK", "Prediction two", "Prediction three"),
   ("3: AI OUT OF CONTROL?", "Prediction three", "Prediction four"),
   ("4: MEDICAL BREAKTHROUGHS", "Prediction four", "So who's right?"),
   ("CHECK THE ANSWER", "One: start using AI", "Two:"),
   ("KEEP PAYMENTS IN YOUR HANDS", "Two:", "Three:"),
   ("CALL BACK ON THE NUMBER YOU KNOW", "Three:", "Predictions are just predictions"),
   ("HAPPY NEW YEAR 2027!", "Welcome to 2027", None)]),
 "ep11-zh": dict(lang="zh", card="", overlays=[
   ("2027 会怎样？", 0.0, "2026 年 12 月 30 日"),
   ("预测，不是事实", "下面这些", "第一个预测"),
   ("一：人形机器人超十万台", "第一个预测", "第二个预测"),
   ("二：AI 做办公室的活", "第二个预测", "第三个预测"),
   ("三：AI 失控警告", "第三个预测", "第四个预测"),
   ("四：医疗重大突破", "第四个预测", "那到底谁说得对"),
   ("检查它的答案", "第一，从小事开始", "第二，"),
   ("付款，自己确认", "第二，", "第三，"),
   ("用原来的号码打回去", "第三，", "预测归预测"),
   ("欢迎来到 2027 年！", "欢迎来到 2027 年", None)]),
}

key = sys.argv[1]
cfg = CFG[key]; lang = cfg["lang"]
B = Path(__file__).resolve().parent
src = B/f"{key}-raw.mp4"
out = B/f"{key}-2027.mp4"
text = (B/f"{key}-script.txt").read_text().strip()
BOLD = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
Y=(255,226,20); K=(8,8,12); WHITE=(255,255,255)

def centered(d,s,cx,cy,size,fill,maxw=960,stroke=0):
 while True:
  f=ImageFont.truetype(BOLD,size,index=2)
  b=d.textbbox((0,0),s,font=f,stroke_width=stroke)
  if b[2]-b[0]<=maxw or size<=20: break
  size-=2
 d.text((cx-(b[2]-b[0])/2-b[0],cy-(b[3]-b[1])/2-b[1]),s,font=f,fill=fill,stroke_width=stroke,stroke_fill=K)

with tempfile.TemporaryDirectory(prefix=f"secondlang-{key}-", dir=str(B)) as td:
 w = Path(td)
 _, dur, silences, ss, se = a.audio_info(src)
 if lang == "zh":
  words = a.transcribe(src, "zh", "small", w, key)
  times, ratio, used = a.align([dict(text=text)], words, dur, ss, se)
  print("Whisper match:", round(ratio,3), "used:", used, flush=True)
  if not used: raise SystemExit("Whisper alignment did not match the script.")
  t = times[0]
  chunks = a.caption_chunks(text, "zh")
 else:
  words = a.transcribe(src, "en", "small", w, key)
  (B/f"short-{key}-whisper.json").write_text(json.dumps(words, ensure_ascii=False))
  aliases={"one":"1","two":"2","three":"3","four":"4","five":"5","six":"6","seven":"7","eight":"8","nine":"9","ten":"10","hundred":"100","thousand":"1000"}
  def tokens(s):
   out=[]
   for m in re.finditer(r"[A-Za-z0-9]+(?:'[A-Za-z]+)?", s):
    word=m.group().lower().replace("'","")
    out.append((aliases.get(word,word), m.start()))
   return out
  merged=[]
  for word in words:
   if merged and word["text"].startswith("-"):
    merged[-1]=dict(text=merged[-1]["text"]+" "+word["text"].lstrip("-"), start=merged[-1]["start"], end=word["end"])
   else: merged.append(dict(word))
  asr=[]; asr_times=[]
  for word in merged:
   for tok,_ in tokens(word["text"]):
    asr.append(tok); asr_times.append(word["start"])
  ref = tokens(text)
  refwords=[x[0] for x in ref]
  anchors={}
  for block in difflib.SequenceMatcher(None, refwords, asr, autojunk=False).get_matching_blocks():
   for k in range(block.size):
    anchors[block.a+k]=asr_times[block.b+k]
  ratio=len(anchors)/len(ref)
  print("Whisper word match:", round(ratio,3), "matched:", len(anchors), "/", len(ref), flush=True)
  if ratio<.8: raise SystemExit("Whisper alignment did not match the script.")
  ids=sorted(anchors)
  xi=[-1]+ids+[len(ref)]
  yi=[ss]+[anchors[i] for i in ids]+[se]
  wt=np.interp(range(len(ref)), xi, yi)
  t=[0.0]*len(text)
  last=ss
  byidx={idx: float(wt[j]) for j,(_,idx) in enumerate(ref)}
  for i in range(len(text)):
   if i in byidx: last=byidx[i]
   t[i]=last
  for i in range(len(t)):
   if i in byidx:
    for q0,q1 in silences:
     if q0<=t[i]<q1:
      t[i]=float(q1); break
  chunks=a.caption_chunks(text, "en")
  chunks=safe.reflow(text, chunks, t)

 caps=[]
 for j,(x,y,display) in enumerate(chunks):
  end = t[chunks[j+1][0]] if j+1<len(chunks) else min(dur, se+.2)
  caps.append(dict(start=t[x], end=end, text=display))

 def at(p):
  if isinstance(p,(int,float)): return float(p)
  return t[text.index(p)]
 overlays=[]
 for label, s0, e0 in cfg["overlays"]:
  st = at(s0); en = dur if e0 is None else at(e0)
  overlays.append((label, st, en))
 for label, st, en in overlays:
  assert 0<=st<en<=dur+0.01, (label, st, en)

 a.write_ass(w/"captions.ass", caps, 0, dur, vertical=True, lang=lang)
 ass=(w/"captions.ass").read_text().splitlines(keepends=True)
 if lang=="en":
  idx=0
  for i,line in enumerate(ass):
   if line.startswith("Dialogue: 0,"):
    parts=line.split(",",9)
    parts[9]=caps[idx]["text"].replace("\n", r"\N")+"\n"
    ass[i]=",".join(parts)
    idx+=1
  assert idx==len(caps)
 ass = safe.apply_ass(ass)
 if lang=="zh":
  # safe style uses English size 58; keep the Chinese caption size 64 used by zh01/zh02.
  ass = [l.replace("Noto Sans CJK SC,58,", "Noto Sans CJK SC,64,", 1) if l.startswith("Style: Default,") else l for l in ass]
 (w/"captions.ass").write_text("".join(ass))

 # Portrait title card using the 2026 thumbnail artwork.
 bg=Image.open(B/"thumbnail-backgrounds"/"2026.jpg").convert("RGB")
 bw,bh=bg.size
 art=bg.crop((int(bw*.43),0,int(bw*.99),bh))
 art=ImageOps.fit(art,(1080,1100),method=Image.Resampling.LANCZOS,centering=(.55,.5))
 title=Image.new("RGB",(1080,1920),(5,8,25))
 mask=Image.new("L",art.size,255)
 md=ImageDraw.Draw(mask)
 for x in range(art.width):
  edge=min(x,art.width-1-x)
  if edge<90: md.line((x,0,x,art.height),fill=int(255*edge/90))
 title.paste(art,(0,820),mask)
 dark=Image.new("RGB",title.size,(5,8,25))
 fade=Image.new("L",title.size,0); fd=ImageDraw.Draw(fade)
 for y in range(820,1020): fd.line((0,y,1080,y),fill=int(255*(1-(y-820)/200)))
 title=Image.composite(dark,title,fade)
 d=ImageDraw.Draw(title)
 d.rectangle((0,0,1080,14),fill=Y)
 if lang=="zh":
  centered(d,"2026年AI",540,250,160,WHITE,stroke=5)
  centered(d,"十大最重要事件",540,455,140,WHITE,stroke=5)
  d.rounded_rectangle((190,650,890,845),radius=14,fill=Y,outline=K,width=4)
  centered(d,cfg["card"],540,747,120,K,maxw=640)
 else:
  centered(d,"2026 AI",500,250,160,WHITE,maxw=860,stroke=5)
  centered(d,"10 BIGGEST STORIES",500,455,140,WHITE,maxw=860,stroke=5)
  d.rounded_rectangle((150,650,850,845),radius=14,fill=Y,outline=K,width=4)
  centered(d,cfg["card"],500,747,150,K,maxw=640)
 title.save(w/"title.png")

 cmd=["ffmpeg","-y","-v","error","-i",src,"-loop","1","-framerate","30","-i",w/"title.png"]
 filt=["[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,fps=30,tpad=stop_mode=clone:stop_duration=1[v0]",
       "[v0][1:v]overlay=0:0:enable='0'[v1]"]
 for j,(label,st,en) in enumerate(overlays):
  card=Image.new("RGBA",(880,200),(0,0,0,0))
  d=ImageDraw.Draw(card)
  d.rounded_rectangle((0,0,879,199),radius=18,fill=Y+(255,),outline=K+(255,),width=6)
  lines=label.split("\n")
  if len(lines)==1:
   centered(d,label,440,100,120 if lang=="en" else 110,K,maxw=820)
  else:
   for li,line in enumerate(lines):
    centered(d,line,440,56+li*88,84,K,maxw=820)
  card.save(w/f"overlay-{j}.png")
 inputs=[]
 for j in range(len(overlays)):
  inputs += ["-loop","1","-framerate","30","-i",w/f"overlay-{j}.png"]
 for j,(label,st,en) in enumerate(overlays):
  filt.append(f"[v{j+1}][{j+2}:v]overlay=60:860:enable='between(t,{st:.3f},{en:.3f})'[v{j+2}]")
 filt.append(f"[v{len(overlays)+1}]ass=filename=captions.ass,format=yuv420p[v]")
 cmd += inputs + ["-filter_complex_threads","2","-filter_complex",";".join(filt),"-map","[v]","-map","0:a:0",
      "-t",f"{dur:.3f}",*a.ENC,"-threads","4","-c:a","aac","-b:a","192k","-ar","48000","-movflags","+faststart", str(w/"final.mp4")]
 a.run(cmd, cwd=w)
 import shutil
 shutil.move(str(w/"final.mp4"), str(out))
 out.with_suffix(".srt").write_text("".join(f"{i}\n{a.srt_time(c['start'])} --> {a.srt_time(c['end'])}\n{c['text']}\n\n" for i,c in enumerate(caps,1)))
 print(json.dumps(dict(output=str(out), duration=dur, match=round(ratio,3), overlays=[(l, round(s,2), round(e,2)) for l,s,e in overlays], captions=[c["text"] for c in caps]), ensure_ascii=False))
