// Corre MIS casos contra copias de la v7.116 (Homecoming 6d1f6e2d) con MI regla o con mutantes de MI regla.
// No usa código de Kimi. Uso: node correr.cjs <carpeta app> <casos.json> [es,en]
const http=require('http'),fs=require('fs'),path=require('path');const {chromium}=require('playwright');
const [,,APP,CASOS,LANGS='es,en']=process.argv;const casos=JSON.parse(fs.readFileSync(CASOS,'utf8'));
const KEY='homecoming.v7.proto';
function servir(dir){return new Promise(r=>{const s=http.createServer((q,res)=>{let p=decodeURIComponent(q.url.split('?')[0]);if(p==='/')p='/index.html';const f=path.join(dir,p);
  if(!f.startsWith(dir)||!fs.existsSync(f)||fs.statSync(f).isDirectory()){res.writeHead(404);return res.end();}
  const ext=path.extname(f);res.writeHead(200,{'content-type':{'.html':'text/html; charset=utf-8','.js':'text/javascript','.webmanifest':'application/manifest+json','.png':'image/png','.webp':'image/webp'}[ext]||'application/octet-stream'});fs.createReadStream(f).pipe(res);});
  s.listen(0,'127.0.0.1',()=>r([s,`http://127.0.0.1:${s.address().port}`]));});}
function estado(c,lang){return {lang,theme:'light',cur:c.cur,onboarded:true,name:'',nameAsked:true,salary:c.sal,hours:173,essentials:400000,payday:30,budget:60000,method:'snowball',planDone:true,
  debts:[{id:'a',onb:false,name:'Tarjeta Roja',type:'card',balance:400000,apr:36,min:20000,due:5,ins:0}],fund:{balance:0,monthly:0},yearly:[],aguinaldo:0,payments:[],toured:true,diaOk:true,
  tips:{today:true,debts:true,money:true,savings:true,progress:true}};}
const ET={es:['Más al mes','Va al plan','Para vos'],en:['More a month','Goes to the plan','For you']};
(async()=>{const dir=path.resolve(APP);const [srv,base]=await servir(dir);
  const b=await chromium.launch({executablePath:'<chrome>'});
  let ok=0,tot=0;const fallas=[];
  for(const c of casos)for(const lang of LANGS.split(',')){tot++;
    const ctx=await b.newContext({viewport:{width:390,height:844},locale:lang==='en'?'en-US':'es-CR',timezoneId:'America/Costa_Rica',serviceWorkers:'block',reducedMotion:'reduce'});
    const pg=await ctx.newPage();const errs=[];pg.on('pageerror',e=>errs.push(String(e)));pg.on('console',m=>{if(m.type()==='error'&&!/Failed to load resource/.test(m.text()))errs.push(m.text())});
    await pg.clock.install({time:new Date('2026-11-13T10:00:00-06:00')});
    await pg.goto(base+'/manifest.webmanifest');await pg.evaluate(([k,v])=>{localStorage.clear();localStorage.setItem(k,v)},[KEY,JSON.stringify(estado(c,lang))]);
    await pg.goto(base+'/index.html');await pg.waitForFunction(()=>{const v=document.getElementById('view');return v&&v.children.length>0});
    await pg.waitForTimeout(400);await pg.evaluate(()=>{try{const s=document.getElementById('tourSkip');if(s&&s.offsetParent)s.click();}catch(e){}});
    await pg.evaluate(()=>{closeSheet(true);shWhatIf('raise')});await pg.waitForTimeout(500);
    await pg.fill('#wAmt',c.pct);await pg.waitForTimeout(450);
    const txt=(await pg.evaluate(()=>document.getElementById('wRes').innerText)).replace(/\s+/g,' ').trim();
    const rv=await pg.evaluate(()=>window.__rv||null);
    const [e1,e2,e3]=ET[lang];const sym=c.cur==='$'?'\\$':c.cur;
    const g=(e)=>{const m=txt.match(new RegExp(e+' ('+sym+'[0-9,.∞]+)'));return m?m[1]:null;};
    const got=[g(e1),g(e2),g(e3)],want=[c.mas,c.plan,c.vos];
    const bien=got.every((x,i)=>x===want[i])&&errs.length===0;
    if(bien)ok++;else fallas.push({caso:c.nom,lang,want,got,txt,errs,rv});
    await ctx.close();}
  console.log(JSON.stringify({app:path.basename(dir),ok:`${ok} de ${tot}`,fallas},null,1));
  await b.close();srv.close();})();
