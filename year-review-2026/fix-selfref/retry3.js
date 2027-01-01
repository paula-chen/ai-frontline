const fs=require('fs');
const {spawn}=require('child_process');
const F=__dirname;
fs.mkdirSync(F+'/screens',{recursive:true});
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
const items=JSON.parse(fs.readFileSync(F+'/retry3-list.json','utf8'));
const port=9339;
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
 await sleep(3000);
 const expr=fs.readFileSync(F+'/pagefix.txt','utf8').replace('CURRENT_ID',JSON.stringify(it.id));
 const info=await ev(expr);
 console.log(it.id,'buttons',JSON.stringify(info && info.buttons));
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
 fs.writeFileSync(F+'/screens/retry3-results.json',JSON.stringify(results.sort((a,b)=>a.id.localeCompare(b.id)),null,1));
 }finally{if(browser)browser.close();chrome.kill('SIGTERM');}
})().catch(e=>{console.error(e);process.exit(1)});
