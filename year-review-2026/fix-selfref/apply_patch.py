import json,copy,shutil,subprocess
from concurrent.futures import ThreadPoolExecutor
from patch_details import correct
from render import *

# Persist corrections for future full rebuilds.
p=F/"timeline.py"
s=p.read_text()
marker="  result.append(dict(lang=l,episode=e"
if marker in s:
 lines=s.splitlines(keepends=True)
 for i,line in enumerate(lines):
  if line.startswith(marker):
   lines[i]=line.replace("result.append(","result.append(__import__('patch_details').correct(").rstrip(chr(10))[:-1]+"))"+chr(10)
 s="".join(lines)
 compile(s,str(p),"exec")
 p.write_text(s)

changed={}
for l in ["en","zh"]:
 path=F/f"timeline-{l}.json"
 data=json.loads(path.read_text())
 for idx,old in enumerate(data):
  new=correct(copy.deepcopy(old))
  if new==old:continue
  d=epdir(old)
  archive=F/"render-before-patch"/d.name
  archive.mkdir(parents=True,exist_ok=True)
  # Move all previous indexed assets aside.
  for q in list(d.glob("*")):
   if q.is_file() and q.name.split("-")[0] in ("base","shot","g","src","cap"):
    shutil.move(str(q),str(archive/q.name))
  prepare_episode(new)
  basejobs=[];finaljobs=[]
  mappingold=[]
  for j,nshot in enumerate(new["shots"]):
   match=next((i for i,o in enumerate(old["shots"]) if o==nshot),None)
   mappingold.append(match)
   if match is not None:
    for prefix in ("base-","g-","src-"):
     for q in archive.glob(f"{prefix}{match:02d}.*"):
      shutil.copy2(q,d/(f"{prefix}{j:02d}"+q.suffix))
   else:basejobs.append((new,j))
  base={j for _,j in basejobs}
  for j,nshot in enumerate(new["shots"]):
   m=mappingold[j]
   prevok=j==0 or (mappingold[j-1] is not None and m is not None and mappingold[j-1]==m-1)
   st=nshot["start"]/30;en=nshot["end"]/30
   def caps(ep):return [c for c in ep["captions"] if c[0]<en and c[1]>st]
   if m is not None and j not in base and prevok and caps(old)==caps(new):
    shutil.copy2(archive/f"shot-{m:02d}.mp4",d/f"shot-{j:02d}.mp4")
    q=archive/f"cap-{m:02d}.ass"
    if q.exists():shutil.copy2(q,d/f"cap-{j:02d}.ass")
   else:finaljobs.append(j)
  print("Patching",l,new["episode"],"base",sorted(base),"final",finaljobs,flush=True)
  parallel(render_base,basejobs,4)
  parallel(render_final_shot,[(new,j) for j in finaljobs],4)
  finish_episode(new)
  data[idx]=new
  changed.setdefault(l,[]).append(new["episode"])
 path.write_text(json.dumps(data,ensure_ascii=False,indent=1))
 print(l,stats(data),flush=True)

for l in changed:
 lst=WORK/f"long-{l}.txt"
 out=B/f"long-{l}-2026-review-v2.mp4"
 __import__("mux_continuous").mux(l)
 print("DONE",out,duration(out),flush=True)
