#!/usr/bin/env python3
import sys, json, tempfile
from pathlib import Path
import assemble as a

B=Path(__file__).resolve().parent
src=B/"short-zh-riemann-raw.mp4"
out=B/"short-zh-riemann.mp4"
paras=[x.strip() for x in (B/"short-zh-riemann-script.txt").read_text().splitlines() if x.strip()]
segs=[dict(text=x) for x in paras]

with tempfile.TemporaryDirectory(prefix="riemann-",dir=str(B)) as td:
 w=Path(td)
 _,dur,sil,ss,se=a.audio_info(src)
 words=a.transcribe(src,"zh","base",w,"short")
 times,ratio,used=a.align(segs,words,dur,ss,se)
 print("Whisper match:",round(ratio,3),"used:",used,flush=True)
 print("Recognized:","".join(x["text"] for x in words),flush=True)
 if not used: raise SystemExit("Whisper alignment did not match the script.")

 caps=[]
 for i,s in enumerate(segs):
  chunks=a.caption_chunks(s["text"],"zh")
  end=times[i+1][0] if i+1<len(segs) else min(dur,se+.2)
  for j,(x,y,t) in enumerate(chunks):
   st=times[i][x]
   en=times[i][chunks[j+1][0]] if j+1<len(chunks) else end
   caps.append(dict(start=st,end=en,text=t))

 def at(i,phrase):
  return times[i][segs[i]["text"].index(phrase)]
 c1=at(1,"在同一天")
 c2=at(1,"已经通过了")
 overlays=[("opening",c1,min(c1+4.5,c2)),("math",c2,min(c2+4.5,times[2][0]))]
 a.write_ass(w/"captions.ass",caps,0,dur,vertical=True,lang="zh")
 y=int(sys.argv[1]) if len(sys.argv)>1 else 1080

 filt=["[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,fps=30,tpad=stop_mode=clone:stop_duration=1[v0]"]
 cmd=["ffmpeg","-y","-v","error","-i",str(src)]
 for j,(key,st,en) in enumerate(overlays):
  cmd += ["-loop","1","-framerate","30","-i",str(B/"cards"/f"{key}.png")]
  filt.append(f"[{j+1}:v]crop=1800:780:60:135,scale=1000:434,setsar=1,pad=1008:442:4:4:color=0xffe223[c{j}]")
  filt.append(f"[v{j}][c{j}]overlay=36:{y}:enable='between(t,{st:.3f},{en:.3f})':shortest=0[v{j+1}]")
 filt.append(f"[v{len(overlays)}]ass=filename=captions.ass,format=yuv420p[v]")
 cmd += ["-filter_complex_threads","2","-filter_complex",";".join(filt),"-map","[v]","-map","0:a:0",
         "-t",f"{dur:.3f}",*a.ENC,"-threads","4","-c:a","aac","-b:a","192k","-ar","48000","-movflags","+faststart",str(out)]
 a.run(cmd,cwd=w)
 out.with_suffix(".srt").write_text("".join(f"{i}\n{a.srt_time(c['start'])} --> {a.srt_time(c['end'])}\n{c['text']}\n\n" for i,c in enumerate(caps,1)))
 print(json.dumps(dict(output=str(out),duration=dur,overlays=overlays),ensure_ascii=False))
