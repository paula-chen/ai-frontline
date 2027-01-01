import sys,json,shutil,tempfile,subprocess
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
from render import *
from detect import parse
sys.path.insert(0,str(B))
import assemble as A

cache={x["lang"]:next(m["cache"] for m in x["matches"] if m["label"]=="raw") for x in json.loads((F/"hashmatch.json").read_text()) if x["episode"]==11}

def make_portrait(l):
 ep=json.loads((F/f"timeline-{l}.json").read_text())[10]
 a,b=CUT[l];dur=ep["frames"]/30
 out=B/f"ep11-{l}-2027-v2.mp4"
 A.transcribe=lambda *args,**kw: json.loads((B/".align-cache"/cache[l]).read_text())
 src=(B/"render_ep11.py").read_text()
 marker=' cmd=["ffmpeg","-y","-v","error","-i",src,"-loop","1","-framerate","30","-i",w/"title.png"]'
 assert marker in src
 src=src[:src.index(marker)]
 src=src.replace('(B/f"{key}-script.txt")','(F0/"backup/build"/f"{key}-script.txt")')
 src=src.replace('(B/f"short-{key}-whisper.json").write_text','(w/f"short-{key}-whisper.json").write_text')
 # Convert the temporary-directory block into captured state returned by a generator.
 src=src.replace('import sys, json','import sys, json',1)
 lines=src.splitlines(keepends=True)
 # Replace with statement by a manually managed context.
 wi=next(i for i,x in enumerate(lines) if x.startswith("with tempfile.TemporaryDirectory"))
 parts=["tmpdir=tempfile.TemporaryDirectory(prefix='portrait-',dir=str(F0))","td=tmpdir.name","w=Path(tmpdir.name)","if True:",""]
 lines[wi]=chr(10).join(parts)
 src="".join(lines)
 ns={"__file__":str(B/"render_ep11.py"),"__name__":"portrait_capture","F0":F}
 sys.argv=["render_ep11.py",f"ep11-{l}"]
 try:
  exec(compile(src,str(B/"render_ep11.py"),"exec"),ns)
  w=ns["w"]
  ca,cb=a/30,b/30
  caps=caption_data(l,11,B/f"ep11-{l}-2027.srt",dur)
  A.write_ass(w/"captions.ass",[dict(start=x,end=y,text=t) for x,y,t in caps],0,dur,vertical=True,lang=l)
  ass=(w/"captions.ass").read_text().splitlines(keepends=True)
  if l=="en":
   idx=0
   for i,line in enumerate(ass):
    if line.startswith("Dialogue: 0,"):
     parts=line.split(",",9)
     parts[9]=caps[idx][2].replace(chr(10),chr(92)+"N")+chr(10)
     ass[i]=",".join(parts);idx+=1
   assert idx==len(caps)
  ass=ns["safe"].apply_ass(ass)
  if l=="zh":ass=[x.replace("Noto Sans CJK SC,58,","Noto Sans CJK SC,64,") for x in ass]
  (w/"captions.ass").write_text("".join(ass))

  audio=audio_for(ep)
  cmd=["ffmpeg","-y","-v","error","-threads","2","-i",str(ns["src"]),"-i",str(audio)]
  filt=[f"[0:v]fps=30,split[p1][p2]",
        f"[p1]trim=start_frame=0:end_frame={a},setpts=PTS-STARTPTS[vpa]",
        f"[p2]trim=start_frame={b},setpts=PTS-STARTPTS[vpb]",
        f"[vpa][vpb]concat=n=2:v=1:a=0,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,tpad=stop_mode=clone:stop_duration=1[v0]"]
  Image=ns["Image"];ImageDraw=ns["ImageDraw"]
  j=0
  for label,st,en in ns["overlays"]:
   st2=mapping(st,l);en2=mapping(en,l)
   if en>=ns["dur"]-.1:en2=dur
   if en2<=st2:continue
   card=Image.new("RGBA",(880,200),(0,0,0,0))
   d=ImageDraw.Draw(card)
   d.rounded_rectangle((0,0,879,199),radius=18,fill=ns["Y"]+(255,),outline=ns["K"]+(255,),width=6)
   ns["centered"](d,label,440,100,120 if l=="en" else 110,ns["K"],maxw=820)
   cp=w/f"new-overlay-{j}.png";card.save(cp)
   cmd += ["-i",str(cp)]
   filt.append(f"[v{j}][{j+2}:v]overlay=60:860:enable='gte(t,{st2:.5f})*lt(t,{en2:.5f})'[v{j+1}]")
   j+=1
  filt.append(f"[v{j}]ass=filename='{w/'captions.ass'}',format=yuv420p[v]")
  cmd += ["-filter_complex_threads","2","-filter_complex",";".join(filt),"-map","[v]","-map","1:a:0","-frames:v",str(ep["frames"]),"-t",f"{dur:.6f}",*FINAL,"-c:a","aac","-b:a","192k","-ar","48000","-movflags","+faststart",str(out)]
  run(cmd)
  write_srt(out.with_suffix(".srt"),caps)
  print("portrait done",out,duration(out),flush=True)
 finally:
  if "tmpdir" in ns:ns["tmpdir"].cleanup()

def srtstamp(t):
 ms=max(0,round(t*1000));s,ms=divmod(ms,1000);m,s=divmod(s,60);h,m=divmod(m,60)
 return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"

def write_srt(path,caps):
 Path(path).write_text("".join(f"{i}{chr(10)}{srtstamp(x)} --> {srtstamp(y)}{chr(10)}{t}{chr(10)}{chr(10)}" for i,(x,y,t) in enumerate(caps,1)),encoding="utf8")

if __name__=="__main__":
 for l in (sys.argv[1:] or ["en","zh"]):make_portrait(l)
