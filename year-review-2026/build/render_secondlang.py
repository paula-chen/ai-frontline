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
 "zh-03-er-doctors": dict(lang="zh", card="· 第三件", overlays=[
   ("AI 对决急诊医生", 2.0, "2026 年 AI 十大最重要事件"),
   ("AI 十次对八次", "AI 十次里", "医生呢？"),
   ("医生不到一半", "医生呢？", "AI 赢了"),
   ("AI 赢了！", "AI 赢了", "那以后看病"),
   ("这次试验里，还没有", "这次试验里", "那将来"),
   ("最后拍板的是医生", "但至少现在", "这说明了什么？"),
   ("下一件：数据中心", "下一件：", None)]),
 "zh-04-data-centers": dict(lang="zh", card="· 第四件", overlays=[
   ("别建在我家后院", 2.0, "2026 年 AI 十大最重要事件"),
   ("AI 数据中心", "大型科技公司", "这些大楼"),
   ("大量的电和水", "这些大楼", "于是"),
   ("我的电费会不会涨？", "于是", "很多人说"),
   ("反对创纪录", "2026 年第一季度", "邻居们赢了一些"),
   ("会来到你身边吗？", "这场争论会来到", "这说明了什么？"),
   ("留意你的电费", "第三，留意你的电费", "下一件："),
   ("下一件：史上最大上市", "下一件：", None)]),
 "zh-05-stock-debut": dict(lang="zh", card="· 第五件", overlays=[
   ("史上最大股票上市", 2.0, "2026 年 AI 十大最重要事件"),
   ("Anthropic 上市", "2026 年 11 月", "波士顿环球报"),
   ("和养老钱有关？", "你可能说", "很多养老账户"),
   ("指数基金 = 买很多公司一小部分", "指数基金，就是", "这些基金"),
   ("亚马逊、谷歌 → Anthropic", "这些基金", "AI 股票涨跌"),
   ("不构成投资建议", "第三，这不是买卖建议", "下一件："),
   ("下一件：AI 会抢工作吗？", "下一件：", None)]),
 "zh-06-jobs": dict(lang="zh", card="· 第六件", overlays=[
   ("AI 会抢你的工作吗？", 2.0, "2026 年 AI 十大最重要事件"),
   ("超 14 万人的裁员提到 AI", "今年 1 月到 11 月", "比去年同期"),
   ("比去年多一倍多", "比去年同期", "听起来挺吓人"),
   ("工作在变", "工作在变", "这说明了什么？"),
   ("学会用 AI", "第三，想保住饭碗", "下一件："),
   ("下一件：像亲人的声音", "下一件：", None)]),
 "zh-07-voice-scams": dict(lang="zh", card="· 第七件", overlays=[
   ("声音像亲人？", 2.0, "2026 年 AI 十大最重要事件"),
   ("AI 网络攻击", "2026 年 7 月", "2026 年 8 月"),
   ("约 700 个 AI 程序", "2026 年 8 月", "接着，12 月 29 日"),
   ("Gemini 4 代码被复制", "接着，12 月 29 日", "那以后"),
   ("打原来的号码核实", "第三，挂掉电话", "下一件："),
   ("下一件：AI 该表明身份吗？", "下一件：", None)]),
 "zh-08-ai-rules": dict(lang="zh", card="· 第八件", overlays=[
   ("AI 该表明身份吗？", 2.0, "2026 年 AI 十大最重要事件"),
   ("欧盟透明规定", "2026 年 8 月 2 日", "到了 12 月"),
   ("四个州起诉九家公司", "到了 12 月", "注意，这些只是指控"),
   ("只是指控", "注意，这些只是指控", "另外，12 月 28 日"),
   ("中国：仍是草案", "另外，12 月 28 日", "那 2027 年"),
   ("付款权限，三思", "第四，AI 助手", "下一件："),
   ("下一件：谁在用 AI？", "下一件：", None)]),
 "zh-09-chatbots": dict(lang="zh", card="· 第九件", overlays=[
   ("谁在和 AI 聊天？", 2.0, "2026 年 AI 十大最重要事件"),
   ("约一半美国成年人", "大约一半的人", "2024 年"),
   ("2024 年约三分之一", "2024 年", "还有大约四分之一"),
   ("约四分之一每天用", "还有大约四分之一", "所以，AI 已经"),
   ("答案要检查", "但用 AI", "这说明了什么？"),
   ("下一件：AI 替你干活", "下一件：", None)]),
 "zh-10-ai-agents": dict(lang="zh", card="· 第十件", overlays=[
   ("AI 替你干活", 2.0, "2026 年 AI 十大最重要事件"),
   ("GPT-6 能操作电脑", "OpenAI 说", "今年早些时候"),
   ("OpenClaw 智能体", "这种能自己动手办事的 AI", "那有一天"),
   ("从会说到会做", "但它正在从会说话", "这说明了什么？"),
   ("你来把关", "第三，小事让它做", "下一件："),
   ("下一件：2027 会怎样？", "下一件：", None)]),
 "en-01-riemann": dict(lang="en", card="#1", overlays=[
   ("160+ YEARS UNSOLVED", 2.0, "got two proofs"),
   ("TWO PROOFS, ONE DAY", "got two proofs", "One was done"),
   ("AI + MATHEMATICIAN", "One was done", "The other was done"),
   ("CHECKED BY COMPUTER", "The AI-assisted proof", "But mathematicians"),
   ("STILL BEING UNDERSTOOD", "But mathematicians", "So what does this mean?"),
   ("SUBSCRIBE FOR ALL 10", "Want to see", None)],
  captions=[
   "The 10 biggest AI|stories of 2026.",
   "Number 1.",
   "On November 20 this year,|the Riemann hypothesis,",
   "a problem that had puzzled|mathematicians for more than 160 years,",
   "got two proofs on the same day.",
   "One was done by a mathematician|working together with AI.",
   "The other was done entirely|by humans, on their own.",
   "The AI-assisted proof has already|passed a formal check by a computer.",
   "But mathematicians are still|working hard to understand it.",
   "So what does this mean?",
   "One: AI is no longer just a chat tool.",
   "It's starting to do real scientific research,|side by side with top mathematicians.",
   "Two: a proof can be handed to a computer|and checked step by step.",
   "So right or wrong no longer|depends only on who said it.",
   "Three: human creativity|hasn't been replaced.",
   "The people with the biggest advantage|in the future will be the ones",
   "who know how to use AI.",
   "Want to see all 10 stories?|Subscribe to AI Frontline."]),
 "en-02-ai-builds-ai": dict(lang="en", card="#2", overlays=[
   ("AI BUILDS THE NEXT AI", 2.0, "The 10 biggest"),
   ("AI LEADS MOST R&D WORK", "At Anthropic", "And the speed"),
   ("DOUBLING EVERY 3.5 MONTHS", "The amount of time", "Today, it can"),
   ("1 HOUR → 10 HOURS?", "Today, it can", "OpenAI goes"),
   ("FULLY AUTOMATIC? NOT YET", "So here's the question.", "People still direct"),
   ("WHO'S IN CHARGE?", "Three: the real question", "Next time:"),
   ("NEXT: AI VS. ER DOCTORS", "Next time:", None)],
  captions=[
   "AI is starting to build the next AI!",
   "The 10 biggest AI|stories of 2026.",
   "Number 2.",
   "At Anthropic,|the company behind Claude,",
   "most of the research work|is already led by AI.",
   "And the speed is even more surprising.",
   "The amount of time AI can work|on its own roughly doubles",
   "every three and a half months.",
   "Today, it can work|on its own for an hour.",
   "At this pace, a year from now,|that could be ten hours.",
   "OpenAI goes even further:|before March 2028,",
   'it wants to build its own|"AI researcher."',
   "So here's the question.",
   "Will there be a day when some projects|don't need a human directing them at all?",
   "Fully automatic?",
   "Not yet.",
   "People still direct these AIs,|and people still check their work.",
   "But the places where a person|has to step in",
   "are slowly getting fewer.",
   "So what does this mean?",
   "One: AI isn't just helping people write.",
   "It's already helping people build AI.",
   "Two: the next AI will arrive|faster than you think.",
   "Three: the real question isn't|whether AI will replace people.",
   "It's who's still in charge of it.",
   "Next time: AI looked at ER cases,",
   "and got nearly twice as many|right as the doctors.",
   "Is it really better than doctors?"]),
}

key = sys.argv[1]
cfg = CFG[key]; lang = cfg["lang"]
B = Path(__file__).resolve().parent
src = B/f"short-{key}-raw.mp4"
out = B/f"short-{key}.mp4"
text = (B/f"short-{key}-script.txt").read_text().strip()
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
  chunks=[]; pos=0
  for display in cfg["captions"]:
   display=display.replace("|","\n")
   plain=display.replace("\n"," ")
   x=text.index(plain,pos)
   if text[pos:x].strip(): raise RuntimeError("Caption gap at: "+text[pos:x])
   y=x+len(plain)
   chunks.append((x,y,display))
   pos=y
  if text[pos:].strip(): raise RuntimeError("Missing captions: "+text[pos:])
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
  assert 2<=st<en<=dur+0.01, (label, st, en)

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
       "[v0][1:v]overlay=0:0:enable='lt(t,2)'[v1]"]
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
