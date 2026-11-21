// Cruce: casos.json de la referencia de H9 en dólares contra una app (pantalla de ¿Y si…? › «Me entra más» y simulate en la página).
// Uso: node cruce.cjs <app> <casos.json> <esperado|regla_vieja>
const http=require('http'),fs=require('fs'),path=require('path');const {chromium}=require('playwright');
const [,,APP,CASOS,CUAL='esperado']=process.argv;const KEY='homecoming.v7.proto';const dir=path.resolve(APP);
const C=JSON.parse(fs.readFileSync(CASOS,'utf8'));
const lista=[...C.dolares.map(c=>['dolares',c]),...C.spec_ejemplos.map(c=>['spec',c]),...C.controles_colones.map(c=>['colones',c]),...(C.sin_respuesta_del_spec||[]).map(c=>['sin_respuesta',c])];
const esc=s=>s.replace(/[.*+?^${}()|[\]\\]/g,'\\$&');
function patron(e){ if(e.resultado!=='cajitas') return null;
  const por=k=>e.cajitas.find(x=>x.clave===k);const toks=[];
  for(const k of [e.v8.grande,...e.v8.filas]){const c=por(k);toks.push(esc(c.rotulo));toks.push(c.texto==null?`${c.valor} [A-Za-z]+`:esc(c.texto));}
  for(const k of e.v8.abajo){if(k==='wi_same')toks.push(esc(e.wi_same.texto));else toks.push('??'+k);}
  return new RegExp('^'+toks.join('\\s*')+'$');}
const srv=http.createServer((q,res)=>{let p=decodeURIComponent(q.url.split('?')[0]);if(p==='/')p='/index.html';const f=path.join(dir,p);
  if(!f.startsWith(dir)||!fs.existsSync(f)||fs.statSync(f).isDirectory()){res.writeHead(404);return res.end();}
  res.writeHead(200,{'content-type':p.endsWith('.html')?'text/html; charset=utf-8':p.endsWith('.webmanifest')?'application/manifest+json':'application/octet-stream'});fs.createReadStream(f).pipe(res);});
srv.listen(0,'127.0.0.1',async()=>{const base=`http://127.0.0.1:${srv.address().port}`;
 const b=await chromium.launch({executablePath:process.env.CHROME});const out={app:APP.replace(/.*\/t4\//,'<sp>/'),cual:CUAL,total:0,bien:0,meses_bien:0,fallas:[],sin_comparar:[]};
 for(const [grupo,c] of lista){for(const L of ['es','en']){
  const e=c[CUAL]&&c[CUAL][L];if(!e){out.sin_comparar.push(c.nombre+'/'+L+': no hay '+CUAL);continue;}
  const en=c.entrada;const est={lang:L,theme:'light',cur:en.cur,onboarded:true,name:'',nameAsked:true,salary:en.salary,hours:173,essentials:600,payday:30,budget:en.budget,method:en.method,planDone:true,
    debts:en.debts.map(d=>({onb:false,...d})),fund:{balance:0,monthly:0},yearly:[],aguinaldo:0,payments:[],toured:true,diaOk:true,tips:{today:true,debts:true,money:true,savings:true,progress:true}};
  const ctx=await b.newContext({serviceWorkers:'block',viewport:{width:440,height:956}});const pg=await ctx.newPage();const errs=[];pg.on('pageerror',x=>errs.push(String(x)));
  await pg.clock.install({time:new Date(en.hoy+'T10:00:00-06:00')});
  await pg.goto(base+'/manifest.webmanifest');await pg.evaluate(([k,v])=>{localStorage.clear();localStorage.setItem(k,v)},[KEY,JSON.stringify(est)]);
  await pg.goto(base+'/index.html');await pg.waitForFunction(()=>{const v=document.getElementById('view');return v&&v.children.length>0});await pg.waitForTimeout(300);
  await pg.evaluate(()=>{try{const s=document.getElementById('tourSkip');if(s&&s.offsetParent)s.click();}catch(x){};closeSheet(true);shWhatIf('raise')});await pg.waitForTimeout(300);
  await pg.fill('#wAmt',en.pct);await pg.waitForTimeout(600);
  const txt=(await pg.evaluate(()=>document.getElementById('wRes').innerText)).replace(/\s+/g,' ').trim();
  const sim=await pg.evaluate(p=>{const P=simulate(S.debts,S.budget,S.method),R=simulate(S.debts,S.budget+p,S.method);return {P:P.ok?P.months:null,R:R.ok?R.months:null};},e.sumado_al_pago);
  out.total++;const re=patron(e);let ok;
  if(re) ok=re.test(txt); else ok=(e.mensaje&&e.mensaje.texto)?txt===e.mensaje.texto.replace(/\s+/g,' ').trim():null;
  const mok=e.sumado_al_pago==null?true:(sim.P===e.meses_plan_hoy&&sim.R===e.meses_con_aumento); if(mok)out.meses_bien++;
  if(ok===true&&!errs.length)out.bien++;else if(ok===null)out.sin_comparar.push(c.nombre+'/'+L+': '+e.resultado+' sin texto · pantalla: '+txt.slice(0,160));else out.fallas.push({grupo,caso:c.nombre,L,pantalla:txt.slice(0,240),esperado:re?String(re).slice(0,240):e.resultado,errs});
  if(!mok)out.fallas.push({grupo,caso:c.nombre,L,meses_app:sim,meses_ref:[e.meses_plan_hoy,e.meses_con_aumento]});
  await ctx.close();}}
 console.log(JSON.stringify(out,null,1));await b.close();srv.close();});
