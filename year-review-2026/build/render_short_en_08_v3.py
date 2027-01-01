#!/usr/bin/env python3
import json, tempfile, re, math, difflib
import numpy as np
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps
import assemble as a
import shorts_safe_layout as safe

B=Path(__file__).resolve().parent
src=B/"short-en-08-ai-rules-raw.mp4"
out=B/"short-en-08-ai-rules.mp4"
text=(B/"short-en-08-ai-rules-script.txt").read_text().strip()
CAPTIONS=[
 "Should AI have to tell you it's AI?",
 "The 10 biggest AI|stories of 2026.",
 "Number 8.",
 "On August 2, 2026,|new European Union rules took effect.",
 "You should know if you're talking to an AI,|or seeing something AI made.",
 "Then, in December, four U.S. states|sued nine AI companies,",
 "from America and China.",
 "They accuse them of not keeping|the most advanced AI under control.",
 "These are allegations,|and Anthropic disagrees with them.",
 "And on December 28,|China's draft AI law got its first review.",
 "For now, it's still only a draft.",
 "So will 2027 bring real limits on AI?",
 "More rules are coming.|Can they keep up with AI?",
 "So what does this mean?",
 "One: soon, it may be easier|to spot an AI caller, video, or message",
 "before it fools you or takes your money.",
 "Two: governments are worried|about your safety,",
 "but until the rules catch up,|you're still your own best protection.",
 "Three: check for yourself whether|a voice, a video, or a message is real,",
 "before you trust it or pay.",
 "Four: AI helpers are convenient|for everyday chores.",
 "But think twice before giving any AI|full access to your bank account,",
 "credit cards, or payments.",
 "And be aware of how your AI|handles your personal information.",
 "Next time: look around.",
 "How many people near you|already talk to AI every day?",
]
BOLD="/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
Y=(255,226,20); K=(8,8,12); WHITE=(255,255,255)

def centered(d,s,cx,cy,size,fill,maxw=960,stroke=0):
 while True:
  f=ImageFont.truetype(BOLD,size,index=2)
  b=d.textbbox((0,0),s,font=f,stroke_width=stroke)
  if b[2]-b[0]<=maxw or size<=20: break
  size-=2
 d.text((cx-(b[2]-b[0])/2-b[0],cy-(b[3]-b[1])/2-b[1]),s,font=f,fill=fill,stroke_width=stroke,stroke_fill=K)

with tempfile.TemporaryDirectory(prefix="episode08-en-",dir=str(B)) as td:
 w=Path(td)
 _,dur,silences,ss,se=a.audio_info(src)
 # The full-length base transcription skipped 8-30 seconds.
 # Use accurate Whisper small transcription while retaining that cache separately.
 words=a.transcribe(src,"en","small",w,"short08en")
 aliases={"one":"1","two":"2","three":"3","four":"4","five":"5","six":"6","seven":"7","eight":"8","nine":"9","ten":"10","hundred":"100","thousand":"1000"}
 def tokens(s):
  out=[]
  for m in re.finditer(r"[A-Za-z0-9]+(?:'[A-Za-z]+)?",s):
   word=m.group().lower().replace("'","")
   out.append((aliases.get(word,word),m.start()))
  return out

 # Join Whisper fragments such as "head" "-to" "-head".
 merged=[]
 for word in words:
  if merged and word["text"].startswith("-"):
   merged[-1]=dict(text=merged[-1]["text"]+" "+word["text"].lstrip("-"),start=merged[-1]["start"],end=word["end"])
  else: merged.append(dict(word))
 asr=[]
 asr_times=[]
 for word in merged:
  for tok,_ in tokens(word["text"]):
   asr.append(tok); asr_times.append(word["start"])
 ref=tokens(text)
 refwords=[x[0] for x in ref]
 anchors={}
 for block in difflib.SequenceMatcher(None,refwords,asr,autojunk=False).get_matching_blocks():
  for k in range(block.size):
   anchors[block.a+k]=asr_times[block.b+k]
 ratio=len(anchors)/len(ref)
 print("Whisper word match:",round(ratio,3),"matched:",len(anchors),"/",len(ref),flush=True)
 if ratio<.8: raise SystemExit("Whisper alignment did not match the script.")
 ids=sorted(anchors)
 xi=[-1]+ids+[len(ref)]
 yi=[ss]+[anchors[i] for i in ids]+[se]
 wt=np.interp(range(len(ref)),xi,yi)
 t=[0.0]*len(text)
 last=ss
 byidx={idx:float(wt[j]) for j,(_,idx) in enumerate(ref)}
 for i in range(len(text)):
  if i in byidx: last=byidx[i]
  t[i]=last
 # If Whisper places a word inside a detected pause, move it to the actual speech onset.
 for i in range(len(t)):
  if i in byidx:
   for q0,q1 in silences:
    if q0<=t[i]<q1:
     t[i]=float(q1)
     break
 caps=[]
 chunks=[]
 pos=0
 for display in CAPTIONS:
  display=display.replace("|","\n")
  plain=display.replace("\n"," ")
  x=text.index(plain,pos)
  if text[pos:x].strip(): raise RuntimeError("Caption gap at: "+text[pos:x])
  y=x+len(plain)
  chunks.append((x,y,display))
  pos=y
 if text[pos:].strip(): raise RuntimeError("Missing captions: "+text[pos:])
 chunks=safe.reflow(text,chunks,t)
 for j,(x,y,display) in enumerate(chunks):
  cap_end=t[chunks[j+1][0]] if j+1<len(chunks) else min(dur,se+.2)
  caps.append(dict(start=t[x],end=cap_end,text=display))
 def at(phrase):
  return t[text.index(phrase)]
 overlays=[
  ("SHOULD AI TELL YOU IT'S AI?",2.0,at("On August 2, 2026")),
  ("NEW EU RULES",at("On August 2, 2026"),at("Then, in December")),
  ("4 STATES SUE 9 COMPANIES",at("Then, in December"),at("These are allegations,")),
  ("ALLEGATIONS",at("These are allegations,"),at("And on December 28")),
  ("CHINA: STILL A DRAFT",at("And on December 28"),at("So will 2027")),
  ("1: SPOT AI BEFORE\nIT FOOLS YOU",at("One:"),at("Two:")),
  ("2: YOU'RE YOUR OWN\nBEST PROTECTION",at("Two:"),at("Three:")),
  ("3: CHECK BEFORE\nYOU TRUST OR PAY",at("Three:"),at("Four:")),
  ("4: THINK TWICE BEFORE\nAI TOUCHES YOUR MONEY",at("Four:"),at("Next time:")),
  ("NEXT: WHO'S ALREADY\nTALKING TO AI?",at("Next time:"),dur),
 ]
 for label,st,en in overlays:
  assert 2<=st<en<=dur,(label,st,en)
 a.write_ass(w/"captions.ass",caps,0,dur,vertical=True,lang="en")

 # Preserve the balanced English caption line breaks.
 ass=(w/"captions.ass").read_text().splitlines(keepends=True)
 idx=0
 for i,line in enumerate(ass):
  if line.startswith("Dialogue: 0,"):
   parts=line.split(",",9)
   parts[9]=caps[idx]["text"].replace("\n",r"\N")+"\n"
   ass[i]=",".join(parts)
   idx+=1
 assert idx==len(caps)
 ass=safe.apply_ass(ass)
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
 # Fade the top of the artwork into the dark title area.
 dark=Image.new("RGB",title.size,(5,8,25))
 fade=Image.new("L",title.size,0); fd=ImageDraw.Draw(fade)
 for y in range(820,1020): fd.line((0,y,1080,y),fill=int(255*(1-(y-820)/200)))
 title=Image.composite(dark,title,fade)
 d=ImageDraw.Draw(title)
 d.rectangle((0,0,1080,14),fill=Y)
 centered(d,"2026 AI",500,250,160,WHITE,maxw=860,stroke=5)
 centered(d,"10 BIGGEST STORIES",500,455,140,WHITE,maxw=860,stroke=5)
 d.rounded_rectangle((150,650,850,845),radius=14,fill=Y,outline=K,width=4)
 centered(d,"#8",500,747,150,K,maxw=640)
 title.save(w/"title.png")

 cmd=["ffmpeg","-y","-v","error","-i",src,
      "-loop","1","-framerate","30","-i",w/"title.png",
      "-loop","1","-framerate","30","-i",w/"title.png"]
 cmd=cmd[:11]
 cmd=["ffmpeg","-y","-v","error","-i",src,"-loop","1","-framerate","30","-i",w/"title.png"]
 filt=["[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,fps=30,tpad=stop_mode=clone:stop_duration=1[v0]",
       "[v0][1:v]overlay=0:0:enable='lt(t,2)'[v1]"]
 for j,(label,st,en) in enumerate(overlays):
  card=Image.new("RGBA",(880,200),(0,0,0,0))
  d=ImageDraw.Draw(card)
  d.rounded_rectangle((0,0,879,199),radius=18,fill=Y+(255,),outline=K+(255,),width=6)
  lines=label.split("\n")
  if len(lines)==1:
   centered(d,label,440,100,120,K,maxw=820)
  else:
   for li,line in enumerate(lines):
    centered(d,line,440,56+li*88,84,K,maxw=820)
  p=w/f"overlay-{j}.png"; card.save(p)
  # Append each overlay after the filter options, rebuilding the command below.
  globals().setdefault("_cards",[]).append(p)

 inputs=[]
 for j in range(len(overlays)):
  inputs += ["-loop","1","-framerate","30","-i",w/f"overlay-{j}.png"]
 for j,(label,st,en) in enumerate(overlays):
  filt.append(f"[v{j+1}][{j+2}:v]overlay=60:860:enable='between(t,{st:.3f},{en:.3f})'[v{j+2}]")
 filt.append(f"[v{len(overlays)+1}]ass=filename=captions.ass,format=yuv420p[v]")
 cmd += inputs + ["-filter_complex_threads","2","-filter_complex",";".join(filt),"-map","[v]","-map","0:a:0",
      "-t",f"{dur:.3f}",*a.ENC,"-threads","4","-c:a","aac","-b:a","192k","-ar","48000","-movflags","+faststart",out]
 final_out=Path(cmd[-1])
 cmd[-1]=w/"final.mp4"
 a.run(cmd,cwd=w)
 __import__("shutil").move(str(cmd[-1]),str(final_out))
 out.with_suffix(".srt").write_text("".join(f"{i}\n{a.srt_time(c['start'])} --> {a.srt_time(c['end'])}\n{c['text']}\n\n" for i,c in enumerate(caps,1)))
 print(json.dumps(dict(output=str(out),duration=dur,overlays=overlays),ensure_ascii=False))
