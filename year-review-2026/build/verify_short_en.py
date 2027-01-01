#!/usr/bin/env python3
import ast, json, subprocess, struct, sys, re
from pathlib import Path
from PIL import Image, ImageDraw
B = Path(__file__).resolve().parent
slugs = {"06":"jobs","07":"voice-scams","08":"ai-rules","09":"chatbots","10":"ai-agents"}
n = sys.argv[1]
mode = sys.argv[2] if len(sys.argv)>2 else "full"
name = f"short-en-{n}-{slugs[n]}"
script = (B.parent/"series"/f"ep{n}-en.md").read_text().split("\nSCRIPT\n")[1].split("\nDESCRIPTION")[0].strip()
assert (B/f"{name}-script.txt").read_text().strip() == script, "saved script mismatch"
tree = ast.parse((B/f"render_short_en_{n}.py").read_text())
caps = None
for node in ast.walk(tree):
 if isinstance(node, ast.Assign) and any(isinstance(t,ast.Name) and t.id=="CAPTIONS" for t in node.targets):
  caps = ast.literal_eval(node.value)
assert " ".join(c.replace("|"," ") for c in caps) == " ".join(script.splitlines()), "render captions mismatch"
ov = None
for node in ast.walk(tree):
 if isinstance(node,ast.Assign) and any(isinstance(t,ast.Name) and t.id=="overlays" for t in node.targets):
  ov=node.value
labels=[]
for el in ov.elts:
 label=ast.literal_eval(el.elts[0]); labels.append(label.replace("\n"," "))
 for arg in el.elts[1:]:
  if isinstance(arg,ast.Call):
   phrase=ast.literal_eval(arg.args[0]); assert phrase in script,(n,phrase)
expected=(B.parent/"series"/f"ep{n}-en.md").read_text().split("\nOVERLAYS\n")[1].strip().splitlines()
missing=[x for x in expected if x not in labels]
assert not missing,(n,"missing overlays",missing)
assert f'centered(d,"#{int(n)}"' in (B/f"render_short_en_{n}.py").read_text()
if mode=="pre":
 print(n,"precheck ok"); sys.exit(0)
p=B/f"{name}.mp4"
info=json.loads(subprocess.check_output(["ffprobe","-v","error","-show_entries","stream=codec_type,codec_name,width,height,level,pix_fmt,sample_rate,channels","-show_entries","format=duration","-of","json",str(p)]))
v=[s for s in info["streams"] if s["codec_type"]=="video"][0]
a=[s for s in info["streams"] if s["codec_type"]=="audio"][0]
atoms=[]
with open(p,"rb") as f:
 f.seek(0,2); size=f.tell(); pos=0
 while pos+8<=size:
  f.seek(pos); sz,t=struct.unpack(">I4s",f.read(8))
  if sz==1: sz=struct.unpack(">Q",f.read(8))[0]
  elif sz==0: sz=size-pos
  atoms.append(t.decode("ascii","replace"))
  if sz<8: break
  pos+=sz
srt=(B/f"{name}.srt").read_text().strip()
blocks=re.split(r"\n\s*\n",srt)
texts=[" ".join(b.splitlines()[2:]) for b in blocks]
assert " ".join(texts)==" ".join(script.splitlines()), "srt mismatch"
dur=float(info["format"]["duration"])
raw=float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",str(B/f"{name}-raw.mp4")]))
ok=(v["width"],v["height"],v["codec_name"],v["level"],v["pix_fmt"],a["codec_name"])==(1080,1920,"h264",40,"yuv420p","aac") and atoms.index("moov")<atoms.index("mdat") and abs(dur-raw)<0.2
times=[1,dur*.15,dur*.32,dur*.5,dur*.7,dur-2]
sheet=Image.new("RGB",(1080,1280))
for i,t in enumerate(times):
 fp=f"/tmp/en{n}-{i}.jpg"
 subprocess.run(["ffmpeg","-y","-v","error","-ss",f"{t:.2f}","-i",str(p),"-frames:v","1","-vf","scale=360:640",fp],check=True)
 im=Image.open(fp); ImageDraw.Draw(im).text((8,8),f"{t:.1f}s",fill="red",stroke_width=1)
 sheet.paste(im,((i%3)*360,(i//3)*640))
sheet.save(f"/tmp/en{n}-sheet.jpg",quality=90)
print(json.dumps(dict(ok=ok,path=str(p),duration=dur,video=v,audio=a,atoms=atoms,captions="exact match",sheet=f"/tmp/en{n}-sheet.jpg")))
