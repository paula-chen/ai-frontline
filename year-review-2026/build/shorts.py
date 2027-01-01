#!/usr/bin/env python3
"""Cut vertical Shorts from an assembled final video.
Usage: python3 shorts.py [--lang zh|en] [final.mp4] [output-directory]
"""
import argparse, json, tempfile
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import assemble as a

B=Path(__file__).resolve().parent

def main():
 ap=argparse.ArgumentParser(description=__doc__)
 ap.add_argument("final",nargs="?")
 ap.add_argument("outdir",nargs="?")
 ap.add_argument("--lang",choices=["zh","en"],default="zh")
 args=ap.parse_args()
 suf="-en" if args.lang=="en" else ""
 final=Path(args.final).resolve() if args.final else B/"final"/f"year-review{suf}.mp4"
 outdir=Path(args.outdir).resolve() if args.outdir else final.parent/f"shorts-{args.lang}"
 outdir.mkdir(parents=True,exist_ok=True)
 tl=json.loads(final.with_suffix(".timeline.json").read_text())
 lang=tl["language"]
 if lang!=args.lang: ap.error(f"The final video is {lang}, not {args.lang}.")
 plan=json.loads((B/"shorts-plan.json").read_text())
 results=[]
 for item in plan:
  selected=None
  p=item["part"]
  for first,last in item["choices"]:
   st=tl["segments"][f"{p}-{first}"]["start"]
   en=tl["segments"][f"{p}-{last}"]["end"]
   if 0<en-st<=59.9:
    selected=(first,last,st,en); break
  if selected is None:
   raise SystemExit(f"No selection for {item['id']} is 60 seconds or shorter. Adjust shorts-plan.json.")
  first,last,st,en=selected
  dst=outdir/f"short-{lang}-{item['id']}.mp4"
  with tempfile.TemporaryDirectory(prefix="short-",dir=str(outdir)) as td:
   work=Path(td)
   pieces=[]
   for s in tl["shots"]:
    x=max(s["start"],st); y=min(s["end"],en)
    if y-x>=0.5/a.FPS: pieces.append((s,x,y))
   title=item[f"title_{lang}"]
   def render(pair):
    j,(s,x,y)=pair
    ass=work/f"{j:03d}.ass"
    # Write captions relative to this piece.
    a.write_ass(ass,tl["captions"],x,y,vertical=True,title=title,lang=lang)
    if s["kind"] in ("avatar","freeze"):
     fg="crop=900:920:220:0,scale=1080:1104,setsar=1"
     oy=410
    else:
     fg="crop=1800:780:60:135,scale=1080:468,setsar=1"
     oy=650
    input_path=final
    input_time=x
    full_vertical=False
    if s.get("portrait") and s["kind"] in ("avatar","freeze"):
     source=Path(tl["reports"][s["part"]]["input"])
     if s["kind"]=="avatar" and source.exists():
      input_path=source
      input_time=s["src"]+(x-s["start"])
      fg="scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1"
     else:
      px,py,pw,ph=s["portrait_rect"]
      fg=f"crop={pw}:{ph}:{px}:{py},scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1"
     oy=0
     full_vertical=True
    count=round((y-x)*a.FPS)
    filt=(f"[0:v]{fg},fps=30,tpad=stop_mode=clone:stop_duration=1[fg];"
          f"color=c=0x16171a:s=1080x1920:r=30[bg];"
          f"[bg][fg]overlay=0:{oy}:shortest=1,ass=filename={ass.name},format=yuv420p[v]")
    # Shortest can end slightly early; pad the final output by cloning.
    filt=filt.replace("[v]","[pre];[pre]tpad=stop_mode=clone:stop_duration=1[v]")
    out=work/f"{j:03d}.mp4"
    a.run(["ffmpeg","-y","-v","error","-threads","2","-ss",f"{input_time:.6f}","-i",input_path,
           "-filter_complex_threads","2","-filter_complex",filt,"-map","[v]",
           "-frames:v",str(count),"-an",*a.ENC,"-threads","2",out],cwd=work)
    return out

   with ThreadPoolExecutor(4) as ex:
    outs=list(ex.map(render,enumerate(pieces)))
   listing=work/"list.txt"
   listing.write_text("".join(f"file '{o.name}'\n" for o in outs))
   a.run(["ffmpeg","-y","-v","error","-f","concat","-safe","0","-i",listing,
          "-ss",f"{st:.6f}","-t",f"{en-st:.6f}","-i",final,
          "-map","0:v:0","-map","1:a:0","-c:v","copy","-c:a","aac","-b:a","192k","-ar","48000",
          "-t",f"{en-st:.6f}","-movflags","+faststart",dst],cwd=work)
  duration=float(a.probe(dst)["format"]["duration"])
  if duration>60: raise RuntimeError(f"{dst} is longer than 60 seconds")
  result=dict(file=str(dst),segments=f"{p}-{first} to {p}-{last}",source_start=round(st,3),source_end=round(en,3),duration=round(duration,3))
  results.append(result)
  print(json.dumps(result,ensure_ascii=False),flush=True)
 (outdir/"shorts.json").write_text(json.dumps(results,ensure_ascii=False,indent=2))

if __name__=="__main__":
 main()
