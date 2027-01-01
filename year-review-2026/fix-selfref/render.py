import sys,json,subprocess,os,time,wave,shutil
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor,as_completed
from PIL import Image
from timeline import *
from graphics import *

XF=12
WORK=F/"render"
WORK.mkdir(exist_ok=True)
MID=["-c:v","libx264","-preset","veryfast","-crf","16","-pix_fmt","yuv420p","-r","30","-fps_mode","cfr","-video_track_timescale","15360","-threads","2"]
FINAL=["-c:v","libx264","-preset","veryfast","-crf","20","-profile:v","high","-level:v","4.1","-pix_fmt","yuv420p","-r","30","-fps_mode","cfr","-video_track_timescale","15360","-threads","2"]

def epdir(ep):
 p=WORK/f'{ep["lang"]}-{ep["episode"]:02d}';p.mkdir(exist_ok=True);return p

def ass_time(t):
 cs=max(0,round(t*100))
 h,cs=divmod(cs,360000);m,cs=divmod(cs,60000);s,cs=divmod(cs,100)
 return f"{h}:{m:02d}:{s:02d}.{cs:02d}"

ASS_HEAD="""[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, StyleOverride
"""
ASS_HEAD=ASS_HEAD.replace(", StyleOverride",", Outline, Shadow") # replaced below
ASS_HEAD=ASS_HEAD.split("Format: Name")[0]+"""Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Default,Noto Sans CJK SC,64,&H00FFFFFF,&H00FFFFFF,&H00101010,&H80000000,-1,0,0,0,100,100,0,0,1,3.5,1,2,100,100,42,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""

def write_ass(path,caps,start=0,end=None):
 lines=[ASS_HEAD]
 for a,b,t in caps:
  if end is not None and a>=end:continue
  if b<=start:continue
  aa=max(a,start)-start;bb=(min(b,end) if end is not None else b)-start
  if bb-aa<.01:continue
  t=t.replace("{","(").replace("}",")").replace("\n",r"\N")
  lines.append(f"Dialogue: 0,{ass_time(aa)},{ass_time(bb)},Default,,0,0,0,,{t}\n")
 Path(path).write_text("".join(lines),encoding="utf8")

def prepare_episode(ep):
 l=ep["lang"];p=epdir(ep)
 logo,ch=make_overlays(l,ep["chapter"])
 logo.save(p/"logo.png");ch.save(p/"chapter.png")
 for j,s in enumerate(ep["shots"]):
  if s["kind"] not in ("avatar","stock"):
   render_graphic(l,ep["episode"],s,ep["points"]).save(p/f"g-{j:02d}.png")
  src=s["data"].get("src")
  source_overlay(src).save(p/f"src-{j:02d}.png")
 (p/"timeline.json").write_text(json.dumps(ep,ensure_ascii=False,indent=1))

def render_base(ep,j):
 p=epdir(ep);s=ep["shots"][j];l=ep["lang"]
 n=s["end"]-s["start"]
 extra=XF if j+1<len(ep["shots"]) else 0
 total=n+extra
 out=p/f"base-{j:02d}.mp4"
 k=s["kind"]
 if k=="avatar":
  t=s["start"]/30
  if ep["episode"]==11:
   a,b=CUT[l]
   if s["start"]>=a:t+=(b-a)/30
   assert not (s["start"]<a<s["end"]+extra),(l,ep["episode"],j,s)
  cw,ch,cx,cy=CROP[l]
  # Portrait footage cannot fill 16:9 without an extreme close-up.
  # Keep a head-and-shoulders crop and extend the surrounding background seamlessly.
  fgw=round(cw*1080/ch/2)*2
  left=(1920-fgw)//2;right=1920-fgw-left
  fc=(f"[0:v]fps=30,crop={cw}:{ch}:{cx}:{cy},scale={fgw}:1080:flags=lanczos,unsharp=5:5:0.45:5:5:0,setsar=1,"
      f"pad=1920:1080:{left}:0,fillborders=left={left}:right={right}:mode=mirror,split[av1][av2];"
      f"[av2]gblur=sigma=30:steps=2[avbg];"
      f"[avbg][av1]overlay=0:0[av]")
  # Use a static feathered mask so the extended edges blend into the original scene.
  mask=F/"avatar-mask.png"
  if not mask.exists():
   import numpy as np
   m=np.zeros(1920,dtype=np.float32)
   x=np.arange(fgw)
   feather=np.minimum(1,np.minimum((x+1)/90,(fgw-x)/90))
   m[left:left+fgw]=feather
   Image.fromarray(np.uint8(np.tile(m,(1080,1))*255)).save(mask)
  fc=(f"[0:v]fps=30,crop={cw}:{ch}:{cx}:{cy},scale={fgw}:1080:flags=lanczos,unsharp=5:5:0.45:5:5:0,setsar=1,"
      f"pad=1920:1080:{left}:0,fillborders=left={left}:right={right}:mode=mirror,format=yuv420p,split[av1][av2];"
      f"[av2]gblur=sigma=30:steps=2[avbg];"
      f"[1:v]format=gray[mask];"
      f"[av1][mask]alphamerge[avfg];"
      f"[avbg][avfg]overlay=0:0:shortest=1,setsar=1,tpad=stop_mode=clone:stop_duration=1,format=yuv420p[av]")
  cmd=["ffmpeg","-y","-v","error","-threads","2","-ss",f"{t:.6f}","-i",ep["raw"],
       "-loop","1","-framerate","30","-i",mask,"-filter_complex_threads","2","-filter_complex",fc,
       "-map","[av]","-an","-frames:v",str(total),*MID,out]
 elif k=="stock":
  v=s["data"]["stock"]
  offset=0
  if v["duration"]>total/30+1:offset=min(1.0,v["duration"]-total/30)
  cmd=["ffmpeg","-y","-v","error","-stream_loop","-1","-ss",f"{offset:.3f}","-i",v["path"],"-an",
       "-vf","scale=1920:1080:force_original_aspect_ratio=increase:flags=lanczos,crop=1920:1080,fps=30,setsar=1,format=yuv420p",
       "-frames:v",str(total),*MID,out]
 else:
  amount=.045 if k=="screen" else .022
  # Upscaling before zoompan reduces stepping during slow movement.
  vf=(f"scale=3840:2160:flags=bicubic,zoompan=z='1+{amount}*on/{max(1,total-1)}':"
      f"x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d={total}:s=1920x1080:fps=30,setsar=1,format=yuv420p")
  cmd=["ffmpeg","-y","-v","error","-i",p/f"g-{j:02d}.png","-an","-vf",vf,"-frames:v",str(total),*MID,out]
 run(cmd)
 return out

def render_final_shot(ep,j):
 p=epdir(ep);s=ep["shots"][j]
 n=s["end"]-s["start"];dur=n/30
 start=s["start"]/30;end=s["end"]/30
 cmd=["ffmpeg","-y","-v","error","-threads","2","-i",p/f"base-{j:02d}.mp4"]
 filters=[]
 idx=1
 current="0:v"
 if j>0:
  prev=ep["shots"][j-1];pn=prev["end"]-prev["start"]
  cmd+=["-threads","2","-i",p/f"base-{j-1:02d}.mp4"]
  filters += [
   f"[{idx}:v]trim=start_frame={pn}:end_frame={pn+XF},setpts=PTS-STARTPTS,format=yuva420p,fade=t=out:st=0:d={XF/30:.6f}:alpha=1[prev]",
   f"[0:v]trim=end_frame={n},setpts=PTS-STARTPTS[cur]",
   "[cur][prev]overlay=0:0:eof_action=pass:repeatlast=0[mix]"
  ]
  current="mix";idx+=1
 else:
  filters.append(f"[0:v]trim=end_frame={n},setpts=PTS-STARTPTS[cur]");current="cur"

 if s["data"].get("src"):
  cmd+=["-i",p/f"src-{j:02d}.png"]
  filters.append(f"[{current}][{idx}:v]overlay=0:0:eof_action=repeat[source]")
  current="source";idx+=1

 if s["start"]<90:
  cmd+=["-loop","1","-framerate","30","-i",p/"chapter.png"]
  remain=3-start
  fade_st=max(0,remain-.3)
  filters.append(f"[{idx}:v]trim=duration={min(dur,remain):.6f},setpts=PTS-STARTPTS,format=yuva420p,fade=t=out:st={fade_st:.6f}:d=0.3:alpha=1[chapter]")
  filters.append(f"[{current}][chapter]overlay=0:0:eof_action=pass:repeatlast=0[withchapter]")
  current="withchapter";idx+=1

 cmd+=["-i",p/"logo.png"]
 filters.append(f"[{current}][{idx}:v]overlay=0:0:eof_action=repeat[brand]");idx+=1
 ap=p/f"cap-{j:02d}.ass"
 write_ass(ap,ep["captions"],start,end)
 filters.append(f"[brand]ass=filename='{ap}',format=yuv420p[v]")
 out=p/f"shot-{j:02d}.mp4"
 cmd+=["-filter_complex_threads","1","-filter_complex",";".join(filters),"-map","[v]","-an","-frames:v",str(n),*FINAL,out]
 run(cmd)
 return out

def audio_for(ep):
 import numpy as np
 l=ep["lang"];e=ep["episode"];p=epdir(ep)
 src=B/f"long-{l}-parts"/f"audio-{e:02d}.wav"
 with wave.open(str(src),"rb") as w:
  assert w.getframerate()==48000 and w.getnchannels()==2 and w.getsampwidth()==2
  a=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).reshape(-1,2).copy()
 if e==11:
  a=cut_audio(a,l)
 target=ep["frames"]*1600
 if len(a)<target:a=np.pad(a,((0,target-len(a)),(0,0)))
 else:a=a[:target]
 out=p/"audio.wav"
 with wave.open(str(out),"wb") as w:
  w.setnchannels(2);w.setsampwidth(2);w.setframerate(48000);w.writeframes(a.astype(np.int16).tobytes())
 return out

def cut_audio(a,l):
 import numpy as np
 ca,cb=[x*1600 for x in CUT[l]]
 half=1440 # 30 ms each side; 60 ms total crossfade
 first=a[:ca-half]
 second=a[cb+half:]
 x=a[ca-half:ca+half].astype(np.float64)
 y=a[cb-half:cb+half].astype(np.float64)
 t=np.linspace(0,1,2*half,endpoint=False)[:,None]
 mix=np.rint(x*(1-t)+y*t).astype(np.int16)
 out=np.concatenate([first,mix,second],axis=0)
 assert len(out)==len(a)-(cb-ca)
 return out

def finish_episode(ep):
 p=epdir(ep)
 lst=p/"concat.txt"
 lst.write_text("".join(f"file '{p/f'shot-{j:02d}.mp4'}'\n" for j in range(len(ep["shots"]))))
 audio=audio_for(ep)
 out=p/"episode.mp4"
 run(["ffmpeg","-y","-v","error","-f","concat","-safe","0","-i",lst,"-i",audio,
      "-map","0:v:0","-map","1:a:0","-c:v","copy","-c:a","aac","-b:a","192k","-ar","48000","-ac","2",
      "-t",f'{ep["frames"]/30:.6f}',"-video_track_timescale","15360","-movflags","+faststart",out])
 return out

def parallel(fn,jobs,workers=4):
 errors=[]
 with ThreadPoolExecutor(workers) as ex:
  fs={ex.submit(fn,*job):job for job in jobs}
  count=0
  for f in as_completed(fs):
   try:f.result()
   except Exception as e:
    errors.append(str(e));print("ERROR",str(e),flush=True)
   count+=1
   if count%25==0 or count==len(jobs):print(fn.__name__,count,"/",len(jobs),flush=True)
 if errors:raise RuntimeError(f"{len(errors)} jobs failed")

def main():
 langs=sys.argv[1].split(",") if len(sys.argv)>1 else ["en","zh"]
 only=int(sys.argv[2]) if len(sys.argv)>2 else None
 eps=[]
 for l in langs:
  data=build(l)
  (F/f"timeline-{l}.json").write_text(json.dumps(data,ensure_ascii=False,indent=1))
  eps += [e for e in data if only is None or e["episode"]==only]
 print("Preparing",len(eps),"episodes",flush=True)
 parallel(prepare_episode,[(e,) for e in eps],4)
 jobs=[(e,j) for e in eps for j in range(len(e["shots"]))]
 print("Base renders",len(jobs),flush=True)
 parallel(render_base,jobs,4)
 print("Final shots",flush=True)
 parallel(render_final_shot,jobs,4)
 for e in eps:
  finish_episode(e);print("Episode done",e["lang"],e["episode"],flush=True)
 if only is None:
  for l in langs:
   group=[e for e in eps if e["lang"]==l]
   lst=WORK/f"long-{l}.txt"
   lst.write_text("".join(f"file '{epdir(e)/'episode.mp4'}'\n" for e in group))
   out=B/f"long-{l}-2026-review-v2.mp4"
   __import__("mux_continuous").mux(l)
   print("DONE",out,duration(out),flush=True)

if __name__=="__main__":main()
