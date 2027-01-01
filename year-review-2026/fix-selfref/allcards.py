from timeline import *
from graphics import *
from concurrent.futures import ThreadPoolExecutor

data={l:build(l) for l in ["en","zh"]}
for l in ["en","zh"]:
 items=[]
 for e in data[l]:
  for j,s in enumerate(e["shots"]):
   if s["kind"] not in ("avatar","stock"):
    items.append((e,j,s))
 def one(x):
  e,j,s=x
  return render_graphic(l,e["episode"],s,e["points"]).resize((384,216))
 # only selected sample for English and Chinese to save time
 chosen=[x for i,x in enumerate(items) if x[2]["kind"] in ("timeline","bar","points") and x[0]["episode"] in (1,5,8,10)] 
 if l=="zh":
  chosen += [x for x in items if x[2]["kind"] in ("compare","card","number")][::8]
 for k in range(0,len(chosen),20):
  group=chosen[k:k+20]
  sheet=Image.new("RGB",(1920,5*240),(20,20,20))
  for z,x in enumerate(group):
   im=one(x);e,j,s=x
   sheet.paste(im,((z%5)*384,(z//5)*240+24))
   ImageDraw.Draw(sheet).text(((z%5)*384+4,(z//5)*240+4),f'{l} {e["episode"]}.{j} {s["kind"]}',fill="white")
  sheet.save(F/f"cards-{l}-{k//20+1}.jpg",quality=90)
 print(l,len(chosen))
 # caption checks
 for e in data[l]:
  prev=-1
  for a,b,t in e["captions"]:
   ls=t.split("\n")
   assert len(ls)<=2,(l,t)
   assert all(len(x)<=(42 if l=="en" else 22) for x in ls),(l,t)
   assert a>=prev-.01,(l,e["episode"],a,prev)
   prev=a
   assert not re.search(r"40 years|四十多年|Paula",t,re.I),t
 print("captions ok",l)
