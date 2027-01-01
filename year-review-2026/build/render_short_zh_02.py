#!/usr/bin/env python3
import json, tempfile
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps
import assemble as a

B=Path(__file__).resolve().parent
src=B/"short-zh-02-ai-builds-ai-raw.mp4"
out=B/"short-zh-02-ai-builds-ai.mp4"
text=(B/"short-zh-02-ai-builds-ai-script.txt").read_text().strip()
BOLD="/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
Y=(255,226,20); K=(8,8,12); WHITE=(255,255,255)

def centered(d,s,cx,cy,size,fill,maxw=960,stroke=0):
 while True:
  f=ImageFont.truetype(BOLD,size,index=2)
  b=d.textbbox((0,0),s,font=f,stroke_width=stroke)
  if b[2]-b[0]<=maxw or size<=20: break
  size-=2
 d.text((cx-(b[2]-b[0])/2-b[0],cy-(b[3]-b[1])/2-b[1]),s,font=f,fill=fill,stroke_width=stroke,stroke_fill=K)

with tempfile.TemporaryDirectory(prefix="episode02-",dir=str(B)) as td:
 w=Path(td)
 _,dur,_,ss,se=a.audio_info(src)
 words=a.transcribe(src,"zh","base",w,"short02")
 times,ratio,used=a.align([dict(text=text)],words,dur,ss,se)
 print("Whisper match:",round(ratio,3),"used:",used,flush=True)
 if not used: raise SystemExit("Whisper alignment did not match the script.")
 t=times[0]
 caps=[]
 chunks=a.caption_chunks(text,"zh")
 for j,(x,y,display) in enumerate(chunks):
  end=t[chunks[j+1][0]] if j+1<len(chunks) else min(dur,se+.2)
  caps.append(dict(start=t[x],end=end,text=display))
 def at(phrase):
  return t[text.index(phrase)]
 overlays=[
  ("1小时 → 10小时？",at("今天它能独立干一小时"),at("OpenAI 更直接")),
  ("全自动？",at("那么问题来了"),at("现在还不是")),
  ("这说明了什么？",at("这说明了什么？"),min(at("第一，")+1.5,at("这说明了什么？")+4.5)),
  ("下一件：AI vs 医生",at("下一件："),dur),
 ]
 for label,st,en in overlays:
  assert 2<=st<en<=dur,(label,st,en)
 a.write_ass(w/"captions.ass",caps,0,dur,vertical=True,lang="zh")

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
 centered(d,"2026年AI",540,250,160,WHITE,stroke=5)
 centered(d,"十大最重要事件",540,455,140,WHITE,stroke=5)
 d.rounded_rectangle((190,650,890,845),radius=14,fill=Y,outline=K,width=4)
 centered(d,"· 第二件",540,747,120,K,maxw=640)
 title.save(w/"title.png")

 cmd=["ffmpeg","-y","-v","error","-i",src,
      "-loop","1","-framerate","30","-i",w/"title.png",
      "-loop","1","-framerate","30","-i",w/"title.png"]
 cmd=cmd[:11]
 cmd=["ffmpeg","-y","-v","error","-i",src,"-loop","1","-framerate","30","-i",w/"title.png"]
 filt=["[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,fps=30,tpad=stop_mode=clone:stop_duration=1[v0]",
       "[v0][1:v]overlay=0:0:enable='lt(t,2)'[v1]"]
 for j,(label,st,en) in enumerate(overlays):
  card=Image.new("RGBA",(960,240),(0,0,0,0))
  d=ImageDraw.Draw(card)
  d.rounded_rectangle((0,0,959,239),radius=18,fill=Y+(255,),outline=K+(255,),width=6)
  centered(d,label,480,120,130,K,maxw=880)
  p=w/f"overlay-{j}.png"; card.save(p)
  # Append each overlay after the filter options, rebuilding the command below.
  globals().setdefault("_cards",[]).append(p)

 inputs=[]
 for j in range(len(overlays)):
  inputs += ["-loop","1","-framerate","30","-i",w/f"overlay-{j}.png"]
 for j,(label,st,en) in enumerate(overlays):
  filt.append(f"[v{j+1}][{j+2}:v]overlay=60:1130:enable='between(t,{st:.3f},{en:.3f})'[v{j+2}]")
 filt.append(f"[v{len(overlays)+1}]ass=filename=captions.ass,format=yuv420p[v]")
 cmd += inputs + ["-filter_complex_threads","2","-filter_complex",";".join(filt),"-map","[v]","-map","0:a:0",
      "-t",f"{dur:.3f}",*a.ENC,"-threads","4","-c:a","aac","-b:a","192k","-ar","48000","-movflags","+faststart",out]
 a.run(cmd,cwd=w)
 out.with_suffix(".srt").write_text("".join(f"{i}\n{a.srt_time(c['start'])} --> {a.srt_time(c['end'])}\n{c['text']}\n\n" for i,c in enumerate(caps,1)))
 print(json.dumps(dict(output=str(out),duration=dur,overlays=overlays),ensure_ascii=False))
