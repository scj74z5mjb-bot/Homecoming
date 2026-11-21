// H9, duda del dólar: la misma pantalla de «Me entra más» con la app de la unión y con una copia donde simulate usa «Va al plan».
// Uso: node foto.cjs <app_hoy> <app_prueba> <carpeta_salida>
const http=require('http'),fs=require('fs'),path=require('path');const {chromium}=require('playwright');
const [,,HOY,PRUEBA,OUT]=process.argv;const KEY='homecoming.v7.proto';
function servir(dir){return new Promise(r=>{const s=http.createServer((q,res)=>{let p=decodeURIComponent(q.url.split('?')[0]);if(p==='/')p='/index.html';const f=path.join(dir,p);
  if(!f.startsWith(dir)||!fs.existsSync(f)||fs.statSync(f).isDirectory()){res.writeHead(404);return res.end();}res.writeHead(200,{'content-type':p.endsWith('.html')?'text/html; charset=utf-8':p.endsWith('.webmanifest')?'application/manifest+json':'application/octet-stream'});fs.createReadStream(f).pipe(res);});
  s.listen(0,'127.0.0.1',()=>r([s,`http://127.0.0.1:${s.address().port}`]));});}
const est=bal=>({lang:'es',theme:'light',cur:'$',onboarded:true,name:'',nameAsked:true,salary:1700,hours:173,essentials:600,payday:30,budget:150,method:'snowball',planDone:true,
  debts:[{id:'a',onb:false,name:'Tarjeta',type:'card',balance:bal,apr:24,min:90,due:5,ins:0}],fund:{balance:0,monthly:0},yearly:[],aguinaldo:0,payments:[],toured:true,diaOk:true,tips:{today:true,debts:true,money:true,savings:true,progress:true}});
async function abrir(b,dir,bal){const [srv,base]=await servir(path.resolve(dir));
  const ctx=await b.newContext({serviceWorkers:'block',viewport:{width:440,height:956},deviceScaleFactor:2});const pg=await ctx.newPage();
  const errs=[];pg.on('pageerror',e=>errs.push(String(e)));
  await pg.clock.install({time:new Date('2026-11-13T10:00:00-06:00')});
  await pg.goto(base+'/manifest.webmanifest');await pg.evaluate(([k,v])=>{localStorage.clear();localStorage.setItem(k,v)},[KEY,JSON.stringify(est(bal))]);
  await pg.goto(base+'/index.html');await pg.waitForFunction(()=>{const v=document.getElementById('view');return v&&v.children.length>0});await pg.waitForTimeout(500);
  return {pg,srv,ctx,errs};}
(async()=>{const b=await chromium.launch({executablePath:process.env.CHROME});
 // 1) buscar un saldo donde las dos cuentas dan meses distintos (con la app de hoy)
 let {pg,srv,ctx}=await abrir(b,HOY,3000);
 const hallado=await pg.evaluate(()=>{const amt=S.salary*1/100,half=amt/2,D=Math.round(amt),pl=Math.floor(D/2);const res=[];
   for(let bal=2000;bal<=5000;bal+=1){const ds=[{...S.debts[0],balance:bal}];const P=simulate(ds,S.budget,S.method),R1=simulate(ds,S.budget+half,S.method),R2=simulate(ds,S.budget+pl,S.method);
     if(!P.ok||!R1.ok||!R2.ok)continue;const n1=Math.max(0,P.months-R1.months),n2=Math.max(0,P.months-R2.months);if(n1!==n2)res.push({bal,P:P.months,n1,n2});}
   return {amt,half,D,pl,res:res.slice(0,5),cuantos:res.length,de:3001};});
 console.log(JSON.stringify(hallado));await ctx.close();srv.close();
 const bal=hallado.res.find(r=>r.n2===0)||hallado.res[0];
 const out={bal:bal.bal,pantallas:{}};
 for(const [nom,dir] of [['hoy',HOY],['prueba',PRUEBA]]){({pg,srv,ctx}=await abrir(b,dir,bal.bal));const o=await abrir(b,dir,bal.bal);await ctx.close();srv.close();pg=o.pg;
   await pg.evaluate(()=>{try{const s=document.getElementById('tourSkip');if(s&&s.offsetParent)s.click();}catch(e){};closeSheet(true);shWhatIf('raise')});await pg.waitForTimeout(500);
   await pg.fill('#wAmt','1');await pg.waitForTimeout(900);
   out.pantallas[nom]={texto:(await pg.evaluate(()=>document.getElementById('wRes').innerText)).replace(/\s+/g,' ').trim(),errores:o.errs};
   await pg.screenshot({path:path.join(OUT,nom+'.png')});await o.ctx.close();o.srv.close();}
 console.log(JSON.stringify(out));await b.close();})();
