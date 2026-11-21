// ¿Cuándo «Terminás antes» cambiaría si simulate usara lo que se muestra en «Va al plan» y no amt/2?
// Usa el simulate de la app que se le pase (aquí, la v8 con la tanda 4) y MI regla. Uso: node mitad_todo.cjs <app> <N> <semilla>
const http=require('http'),fs=require('fs'),path=require('path');const {chromium}=require('playwright');
const [,,APP,N='3000',SEM='7']=process.argv;const KEY='homecoming.v7.proto';
function servir(dir){return new Promise(r=>{const s=http.createServer((q,res)=>{let p=decodeURIComponent(q.url.split('?')[0]);if(p==='/')p='/index.html';const f=path.join(dir,p);
  if(!f.startsWith(dir)||!fs.existsSync(f)||fs.statSync(f).isDirectory()){res.writeHead(404);return res.end();}res.writeHead(200,{'content-type':p.endsWith('.html')?'text/html; charset=utf-8':p.endsWith('.webmanifest')?'application/manifest+json':'application/octet-stream'});fs.createReadStream(f).pipe(res);});
  s.listen(0,'127.0.0.1',()=>r([s,`http://127.0.0.1:${s.address().port}`]));});}
(async()=>{const dir=path.resolve(APP);const [srv,base]=await servir(dir);
 const b=await chromium.launch({executablePath:process.env.CHROME /* <chrome> */});
 const ctx=await b.newContext({serviceWorkers:'block'});const pg=await ctx.newPage();
 await pg.clock.install({time:new Date('2026-11-13T10:00:00-06:00')});
 const est={lang:'es',theme:'light',cur:'$',onboarded:true,name:'',nameAsked:true,salary:50,hours:173,essentials:10,payday:30,budget:10,method:'snowball',planDone:true,
  debts:[{id:'a',onb:false,name:'Tarjeta',type:'card',balance:1000,apr:0,min:10,due:5,ins:0}],fund:{balance:0,monthly:0},yearly:[],aguinaldo:0,payments:[],toured:true,diaOk:true,tips:{today:true,debts:true,money:true,savings:true,progress:true}};
 await pg.goto(base+'/manifest.webmanifest');await pg.evaluate(([k,v])=>{localStorage.clear();localStorage.setItem(k,v)},[KEY,JSON.stringify(est)]);
 await pg.goto(base+'/index.html');await pg.waitForFunction(()=>{const v=document.getElementById('view');return v&&v.children.length>0});await pg.waitForTimeout(400);
 // 1) el ejemplo a mano: $50 de salario, 1 %
 await pg.evaluate(()=>{try{const s=document.getElementById('tourSkip');if(s&&s.offsetParent)s.click();}catch(e){};closeSheet(true);shWhatIf('raise')});await pg.waitForTimeout(400);
 await pg.fill('#wAmt','1');await pg.waitForTimeout(450);
 const ej=(await pg.evaluate(()=>document.getElementById('wRes').innerText)).replace(/\s+/g,' ').trim();
 const ejSim=await pg.evaluate(()=>({P:plan().months,half:simulate(S.debts,S.budget+0.25,S.method).months,plan0:simulate(S.debts,S.budget+0,S.method).months}));
 console.log(JSON.stringify({ejemplo:'$50 de salario, 1 %, deuda $1,000 al 0 %, pago $10',pantalla:ej,meses:ejSim}));
 // 2) al azar
 const r=await pg.evaluate(([N,SEM])=>{let x=SEM>>>0;const rnd=()=>{x^=x<<13;x>>>=0;x^=x>>>17;x^=x<<5;x>>>=0;return x/4294967296;};
  const out={total:0,sinPlan:0,distinto:0,ej:[],planCeroConMeses:0,porCur:{'₡':[0,0],'$':[0,0]}};
  for(let i=0;i<N;i++){const cur=rnd()<.5?'₡':'$';const k=cur==='$'?1/500:1;
   const sal=Math.round((cur==='$'?20+rnd()*5000:10000+rnd()*3000000)*100)/100;
   const pct=rnd()<.5?1+Math.floor(rnd()*30):Math.round((1+rnd()*99)*1000)/1000;
   const nd=1+Math.floor(rnd()*3);const ds=[];let mins=0;
   for(let j=0;j<nd;j++){const bal=Math.round((20000+rnd()*3000000)*k*100)/100,min=Math.max(1,Math.round(bal*(0.01+rnd()*0.05)*100)/100);mins+=min;
     ds.push({id:'d'+j,onb:false,name:'D'+j,type:'card',balance:bal,apr:Math.round(rnd()*36*100)/100,min,due:1+Math.floor(rnd()*28),ins:0});}
   S.cur=cur;S.salary=sal;S.debts=ds;S.budget=Math.round((mins+rnd()*mins*0.5)*100)/100;S.method=rnd()<.5?'snowball':'avalanche';
   const amt=sal*pct/100,half=amt/2,D=Math.round(amt)||0,pl=(D-D%2)/2;
   const P=plan();if(!P.ok){out.sinPlan++;continue;}out.total++;out.porCur[cur][0]++;
   const R1=simulate(S.debts,S.budget+half,S.method),R2=simulate(S.debts,S.budget+pl,S.method);
   const n1=R1.ok?Math.max(0,P.months-R1.months):null,n2=R2.ok?Math.max(0,P.months-R2.months):null;
   if(pl===0&&n1>0)out.planCeroConMeses++;
   if(n1!==n2){out.distinto++;out[n1>n2?"appPrometeMas":"appPrometeMenos"]=(out[n1>n2?"appPrometeMas":"appPrometeMenos"]||0)+1;out.porCur[cur][1]++;if(out.ej.length<60)out.ej.push({cur,sal,pct,amt,mostrado:D,plan:pl,half,meses_con_half:n1,meses_con_plan:n2,P:P.months});}}
  return out;},[+N,+SEM]);
 console.log(JSON.stringify(r,null,1));await b.close();srv.close();})();
