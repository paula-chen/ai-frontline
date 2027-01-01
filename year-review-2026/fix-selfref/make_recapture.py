from pathlib import Path
import json
F=Path(__file__).parent
s=(F/"capture.js").read_text()
s=s.replace("const port=9337;","const port=9338;")
s=s.replace("const items=JSON.parse(fs.readFileSync(F+'/source-list.json','utf8'));","const items=JSON.parse(fs.readFileSync(F+'/recapture-list.json','utf8'));")
a=s.index(" const info=await ev(")
b=s.index(" await sleep(1000);",a)
new=r''' await sleep(3500);
 const info=await ev(`(()=>{
 const clean=s=>(s||'').replace(/\\s+/g,' ').trim();
 // Dismiss ordinary consent dialogs without changing the article.
 const buttons=[...document.querySelectorAll('button,[role=button],a')];
 const reject=buttons.find(b=>/^(reject all|reject|decline|decline all|only necessary|necessary only|disagree|不同意|拒绝)$/i.test(clean(b.innerText)));
 if(reject)try{reject.click()}catch(e){}
 for(const el of document.querySelectorAll('body *')){
 const st=getComputedStyle(el);
 if(st.position==='fixed'){
 const r=el.getBoundingClientRect();
 if(r.width>200&&r.height>60&&!el.querySelector('h1')&&r.top>0)el.style.setProperty('display','none','important');
 }
 }
 // Finish entrance animations so animated headlines are visible.
 try{for(const a of document.getAnimations()){try{a.finish()}catch(e){}}}catch(e){}
 const words=clean(document.title).toLowerCase().split(/[^\p{L}\p{N}]+/u).filter(w=>w.length>2);
 let best=null,score=-1;
 for(const el of document.querySelectorAll('h1,h2,h3,[class*=title],[class*=Title],header div')){
 const t=clean(el.innerText),r=el.getBoundingClientRect(),st=getComputedStyle(el);
 if(t.length<5||t.length>400||r.width<100||r.height<10||st.visibility==='hidden'||st.display==='none')continue;
 const low=t.toLowerCase();
 const matches=words.reduce((n,w)=>n+(low.includes(w)?1:0),0);
 let sc=matches*10-Math.abs(t.length-document.title.length)/30;
 if(el.tagName==='H1')sc+=15;
 sc+=parseFloat(st.fontSize)/5;
 if(sc>score){best=el;score=sc;}
 }
 let h=best;
 if(!h)return {title:document.title,url:location.href,body:clean(document.body.innerText).slice(0,500)};
 let r=h.getBoundingClientRect();
 document.documentElement.style.scrollBehavior='auto';
 window.scrollTo(0,Math.max(0,window.scrollY+r.top-100));
 r=h.getBoundingClientRect();
 return {title:document.title,url:location.href,h1:clean(h.innerText),rect:{x:r.x,y:r.y,width:r.width,height:r.height},body:clean(document.body.innerText).slice(0,500)};
 })()`);
'''
# Convert escaped sequences to normal JS source as written in original.
new=new.replace("\\\\","\\")
s=s[:a]+new+s[b:]
s=s.replace("F+'/screens/results.json'","F+'/screens/recapture-results.json'")
(F/"recapture.js").write_text(s)
items=json.loads((F/"source-list.json").read_text())
ids=["s00","s01","s03","s05","s07","s13","s14","s19"]
(F/"recapture-list.json").write_text(json.dumps([x for x in items if x["id"] in ids],indent=1,ensure_ascii=False))
bak=F/"screens-first";bak.mkdir(exist_ok=True)
import shutil
for id in ids:
 p=F/"screens"/f"{id}.png"
 if p.exists():shutil.copy2(p,bak/p.name)
shutil.copy2(F/"screens/results.json",bak/"results.json")
