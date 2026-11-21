const http=require('http'),fs=require('fs'),path=require('path');const {chromium}=require('playwright');
const APP=path.resolve(process.argv[2]);const KEY='homecoming.v7.proto';
const s=http.createServer((q,res)=>{let p=decodeURIComponent(q.url.split('?')[0]);if(p==='/')p='/index.html';const f=path.join(APP,p);if(!fs.existsSync(f)||fs.statSync(f).isDirectory()){res.writeHead(404);return res.end();}res.writeHead(200,{'content-type':p.endsWith('.html')?'text/html; charset=utf-8':p.endsWith('.webmanifest')?'application/manifest+json':'application/octet-stream'});fs.createReadStream(f).pipe(res);});
s.listen(0,'127.0.0.1',async()=>{const base=`http://127.0.0.1:${s.address().port}`;
const b=await chromium.launch({executablePath:process.env.CHROME});const ctx=await b.newContext({serviceWorkers:'block'});const pg=await ctx.newPage();
await pg.clock.install({time:new Date('2026-11-13T10:00:00-06:00')});
const est={lang:'es',theme:'light',cur:'$',onboarded:true,name:'',nameAsked:true,salary:1000,hours:173,essentials:10,payday:30,budget:100,method:'snowball',planDone:true,debts:[{id:'a',onb:false,name:'T',type:'card',balance:1000,apr:0,min:10,due:5,ins:0}],fund:{balance:0,monthly:0},yearly:[],aguinaldo:0,payments:[],toured:true,diaOk:true,tips:{today:true,debts:true,money:true,savings:true,progress:true}};
await pg.goto(base+'/manifest.webmanifest');await pg.evaluate(([k,v])=>{localStorage.clear();localStorage.setItem(k,v)},[KEY,JSON.stringify(est)]);
await pg.goto(base+'/index.html');await pg.waitForFunction(()=>{const v=document.getElementById('view');return v&&v.children.length>0});
const r=await pg.evaluate(()=>{let x=99;const rnd=()=>{x^=x<<13;x>>>=0;x^=x>>>17;x^=x<<5;x>>>=0;return x/4294967296;};const out={n:0,big:[],dist:{}};
 for(let i=0;i<6000;i++){S.cur='$';const sal=Math.round((700+rnd()*2300)*100)/100;const pct=1+Math.floor(rnd()*10);
  const nd=1+Math.floor(rnd()*3);const ds=[];let mins=0;for(let j=0;j<nd;j++){const bal=Math.round((200+rnd()*8000)*100)/100,min=Math.max(1,Math.round(bal*(0.01+rnd()*0.05)*100)/100);mins+=min;ds.push({id:'d'+j,onb:false,name:'D'+j,type:rnd()<.5?'card':'loan',balance:bal,apr:Math.round(rnd()*36*100)/100,min,due:1+Math.floor(rnd()*28),ins:0});}
  S.salary=sal;S.debts=ds;S.budget=Math.round((mins+rnd()*mins*0.3)*100)/100;S.method=rnd()<.5?'snowball':'avalanche';
  const amt=sal*pct/100,half=amt/2,D=Math.round(amt),pl=Math.floor(D/2);const P=plan();if(!P.ok)continue;out.n++;
  const R1=simulate(S.debts,S.budget+half,S.method),R2=simulate(S.debts,S.budget+pl,S.method);if(!R1.ok||!R2.ok)continue;
  const d=Math.max(0,P.months-R1.months)-Math.max(0,P.months-R2.months);if(d){out.dist[d]=(out.dist[d]||0)+1;if(Math.abs(d)>1&&out.big.length<5)out.big.push({sal,pct,ds,b:S.budget,d});}}
 return out;});console.log(JSON.stringify(r));await b.close();s.close();});
