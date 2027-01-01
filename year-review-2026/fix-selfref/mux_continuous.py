import json,wave,os
from timeline import *

def mux(l):
 work=F/"render"
 data=json.loads((F/f"timeline-{l}.json").read_text())
 wav=work/f"long-{l}-audio.wav"
 with wave.open(str(wav),"wb") as out:
  out.setnchannels(2);out.setsampwidth(2);out.setframerate(48000)
  total=0
  for e in data:
   with wave.open(str(work/f'{l}-{e["episode"]:02d}'/"audio.wav"),"rb") as w:
    a=w.readframes(w.getnframes())
    assert len(a)==e["frames"]*1600*4
    out.writeframes(a);total+=len(a)//4
 out=B/f"long-{l}-2026-review-v2.mp4"
 tmp=work/f"long-{l}-remux.mp4"
 # Join only the video streams; encode the original PCM narration once.
 video=work/f"long-{l}-video.mp4"
 run(["ffmpeg","-y","-v","error","-f","concat","-safe","0","-i",work/f"long-{l}.txt","-map","0:v:0","-an","-c:v","copy",video])
 run(["ffmpeg","-y","-v","error","-i",video,"-i",wav,"-map","0:v:0","-map","1:a:0",
      "-c:v","copy","-c:a","aac","-b:a","192k","-ar","48000","-ac","2",
      "-t",f"{total/48000:.6f}","-video_track_timescale","15360","-movflags","+faststart",tmp])
 os.replace(tmp,out)
 wav.unlink();video.unlink()
 print("remuxed",out,duration(out),flush=True)

if __name__=="__main__":
 for l in ["en","zh"]:mux(l)
