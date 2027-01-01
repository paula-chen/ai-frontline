const fs=require('fs');
const {spawn}=require('child_process');
const F=__dirname;
fs.mkdirSync(F+'/screens',{recursive:true});
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
const items=JSON.parse(fs.readFileSync(F+'/source-list.json','utf8'));
const port=9337;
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
 const info=await ev(`(()=>{
 const clean=s=>(s||'').replace(/\\s+/g,' ').trim();
 for(const el of document.querySelectorAll('body *')){
 const st=getComputedStyle(el);
 if((st.position==='fixed'||st.position==='sticky') && !el.querySelector('h1')){
 el.style.setProperty('display','none','important');
 }
 }
 const hs=[...document.querySelectorAll('h1')].filter(h=>{const r=h.getBoundingClientRect();return r.width>100&&r.height>10&&clean(h.innerText).length>3});
 let h=hs[0]||[...document.querySelectorAll('h2')].find(h=>h.getBoundingClientRect().width>100);
 if(!h)return {title:document.title,url:location.href,body:clean(document.body.innerText).slice(0,500)};
 let r=h.getBoundingClientRect();
 window.scrollTo(0,Math.max(0,window.scrollY+r.top-150));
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
 fs.writeFileSync(F+'/screens/results.json',JSON.stringify(results.sort((a,b)=>a.id.localeCompare(b.id)),null,1));
 }finally{if(browser)browser.close();chrome.kill('SIGTERM');}
})().catch(e=>{console.error(e);process.exit(1)});
