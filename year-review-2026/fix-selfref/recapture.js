const fs=require('fs');
const {spawn}=require('child_process');
const F=__dirname;
fs.mkdirSync(F+'/screens',{recursive:true});
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
const items=JSON.parse(fs.readFileSync(F+'/recapture-list.json','utf8'));
const port=9338;
const chrome=spawn('google-chrome',['--headless=new','--no-sandbox','--disable-gpu','--disable-dev-shm-usage','--hide-scrollbars','--mute-audio','--no-first-run','--no-default-browser-check', '--remote-debugging-port='+port,'--user-data-dir=/tmp/aif-capture-'+process.pid,'--window-size=1440,1000','about:blank'],{stdio:'ignore'});
let browser;
async function connect(url){
 const ws=new WebSocket(url); await new Promise((res,rej)=>{ws.onopen=res;ws.onerror=rej;});
 let id=0; const pending=new Map();
 ws.onmessage=e=>{const m=JSON.parse(e.data); if(m.id&&pending.has(m.id)){const p=pending.get(m.id);pending.delete(m.id);clearTimeout(p.timer);m.error?p.rej(new Error(m.error.message)):p.res(m.result);}};
 return {send:(method,params={},sessionId)=>new Promise((res,rej)=>{const n=++id;const timer=setTimeout(()=>{pending.delete(n);rej(new Error('timeout '+method));},20000);pending.set(n,{res,rej,timer});ws.send(JSON.stringify({id:n,method,params,...(sessionId?{sessionId}:{})}));}),close:()=>ws.close()};
}
(async()=>{
 try{
 let v;
 for(let i=0;i<50;i++){try{v=await(await fetch('http://127.0.0.1:'+port+'/json/version')).json();break;}catch(e){await sleep(200);}}
 browser=await connect(v.webSocketDebuggerUrl);
 const results=[];let idx=0;
 async function worker(){
 while(idx<items.length){
 const it=items[idx++];let targetId;
 try{
 ({targetId}=await browser.send('Target.createTarget',{url:'about:blank'}));
 const {sessionId:s}=await browser.send('Target.attachToTarget',{targetId,flatten:true});
 const send=(m,p)=>browser.send(m,p,s);
 await send('Page.enable');
 await send('Emulation.setDeviceMetricsOverride',{width:1200,height:1000,deviceScaleFactor:2,mobile:false});
 await send('Network.enable');
 await send('Network.setUserAgentOverride',{userAgent:'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36'});
 try{await send('Page.navigate',{url:it.url});}catch(e){}
 await sleep(6500);
 const ev=async expression=>(await send('Runtime.evaluate',{expression,returnByValue:true,awaitPromise:true})).result.value;
 await sleep(3500);
 const info=await ev(`(()=>{
 const clean=s=>(s||'').replace(/\s+/g,' ').trim();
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
 await sleep(1000);
 const shot=await send('Page.captureScreenshot',{format:'png',captureBeyondViewport:false});
 fs.writeFileSync(F+'/screens/'+it.id+'.png',Buffer.from(shot.data,'base64'));
 const rec={...it,info};
 results.push(rec);
 console.log(JSON.stringify({id:it.id,ep:it.episodes,title:info.title,h1:info.h1,rect:info.rect,url:info.url}));
 }catch(e){console.log(JSON.stringify({id:it.id,error:String(e)}));results.push({...it,error:String(e)});}
 finally{if(targetId)try{await browser.send('Target.closeTarget',{targetId})}catch(e){}}
 }
 }
 await Promise.all([worker(),worker(),worker(),worker()]);
 fs.writeFileSync(F+'/screens/recapture-results.json',JSON.stringify(results.sort((a,b)=>a.id.localeCompare(b.id)),null,1));
 }finally{if(browser)browser.close();chrome.kill('SIGTERM');}
})().catch(e=>{console.error(e);process.exit(1)});
