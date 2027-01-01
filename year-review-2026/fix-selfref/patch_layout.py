from pathlib import Path
import json
F=Path(__file__).parent
p=F/"graphics.py";s=p.read_text()
a=s.index("def screenshot(");b=s.index("def render_graphic(")
p.write_text(s[:a]+(F/"new_screenshot.txt").read_text()+s[b:])

p=F/"timeline.py";s=p.read_text()
a=s.index("CROP=");b=s.index("\n",a)
s=s[:a]+'CROP={"en":(1080,740,0,92),"zh":(1080,740,0,64)}'+s[b:]
p.write_text(s)

p=F/"render.py";s=p.read_text()
old='''  cmd=["ffmpeg","-y","-v","error","-ss",f"{t:.6f}","-i",ep["raw"],"-an",
       "-vf",f"fps=30,crop={cw}:{ch}:{cx}:{cy},scale=1920:1080:flags=lanczos,unsharp=5:5:0.45:5:5:0,setsar=1,tpad=stop_mode=clone:stop_duration=1,format=yuv420p",
       "-frames:v",str(total),*MID,out]'''
new='''  # Portrait footage cannot fill 16:9 without an extreme close-up.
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
       "-map","[av]","-an","-frames:v",str(total),*MID,out]'''
assert old in s
s=s.replace(old,new)
s=s.replace("Noto Sans CJK SC,50,","Noto Sans CJK SC,64,")
p.write_text(s)

p=F/"graphics.py";s=p.read_text()
# Place chapter label to the right of the face and above captions? 
# Use the lower-right area, but captions are centered. Put chapter at top-left during opening,
# where there is normally no source label.
s=s.replace("d.rounded_rectangle((64,745,64+tw+64,835)","d.rounded_rectangle((64,32,64+tw+64,122)")
s=s.replace("d.text((96,790),chapter","d.text((96,77),chapter")
p.write_text(s)

p=F/"available-screens.json"
d=json.loads(p.read_text())
if "s14" not in d["good"]:d["good"].append("s14")
d["fallback"].pop("s14",None)
p.write_text(json.dumps(d,ensure_ascii=False,indent=1))
