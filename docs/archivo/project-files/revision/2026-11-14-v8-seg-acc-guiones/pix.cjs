// Contraste medido en píxeles: captura con texto y sin texto (color transparente), a 440×956, DPR 2.
const { chromium } = require('playwright'); const fs=require('fs');
const APP='/home/user/Homecoming/app/index.html', D=__dirname+'/pix/'; const ESTADOS=(process.env.ESTADOS||'base').split(',');
const RECTS=()=>{const out=[];const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;while(n=w.nextNode()){const s=n.textContent.trim();if(!s||s.length<1)continue;const e=n.parentElement;if(!e||e.closest('script,style,svg,[hidden]'))continue;if(!e.checkVisibility({opacityProperty:true,visibilityProperty:true}))continue;
 const r=document.createRange();r.selectNodeContents(n);const rs=[...r.getClientRects()].filter(x=>x.width>2&&x.height>4&&x.bottom>0&&x.top<innerHeight&&x.right>0&&x.left<innerWidth);if(!rs.length)continue;if(e.closest('[inert]'))continue;{const q=rs[0];const top=document.elementFromPoint(Math.min(innerWidth-1,Math.max(0,q.left+q.width/2)),Math.min(innerHeight-1,Math.max(0,q.top+q.height/2)));if(!top||!(e.contains(top)||top.contains(e)||top===e))continue;}
 const cs=getComputedStyle(e);const fs=parseFloat(cs.fontSize),fw=+cs.fontWeight||400;let p=e,sel=[];for(let i=0;i<3&&p&&p!==document.body;i++,p=p.parentElement)sel.unshift(p.tagName.toLowerCase()+(p.id?'#'+p.id:'')+(p.classList[0]?'.'+p.classList[0]:''));
 out.push({t:s.slice(0,40),sel:sel.join('>'),fs,fw,large:fs>=24||(fs>=18.66&&fw>=700),ah:!!e.closest('[aria-hidden=true]'),dis:!!e.closest('button[disabled],[aria-disabled=true]'),r:rs.map(x=>[x.left,x.top,x.width,x.height])});}return out;};
async function cap(pg,etq){const nm=etq.replace(/[^a-z0-9]+/gi,'_').slice(0,80);const rects=await pg.evaluate(RECTS);await pg.screenshot({path:D+nm+'-A.png'});
 await pg.addStyleTag({content:'*,*::before,*::after{color:transparent!important;-webkit-text-fill-color:transparent!important;text-shadow:none!important;caret-color:transparent!important;text-decoration-color:transparent!important}'}).then(h=>pg.evaluate(()=>{document.querySelectorAll('style').forEach(s=>{if(s.textContent.startsWith('*,*::before'))s.id='__sintexto'})}));
 await pg.waitForTimeout(150);await pg.screenshot({path:D+nm+'-B.png'});await pg.evaluate(()=>{const s=document.getElementById('__sintexto');if(s)s.remove();});
 fs.writeFileSync(D+nm+'.json',JSON.stringify({etq,rects}));}
(async()=>{const br=await chromium.launch();
for(const th of ['light','dark'])for(const est of ESTADOS){const ctx=await br.newContext({viewport:{width:440,height:956},deviceScaleFactor:2,serviceWorkers:'block',reducedMotion:'reduce',colorScheme:th,locale:'es-CR'});const pg=await ctx.newPage();
await pg.clock.setFixedTime(new Date('2026-11-11T10:00:00-06:00'));const listo=()=>pg.waitForFunction(()=>typeof loadDemo==='function',null,{timeout:30000});
await pg.goto('file://'+APP);await listo();await pg.evaluate(()=>localStorage.clear());await pg.reload();await listo();await pg.waitForTimeout(1500);
if(est==='base'){await cap(pg,th+' bienvenida');}
await pg.evaluate(([est,th])=>{loadDemo(est);S.toured=true;S.theme=th;save(true);},[est,th]);await pg.reload();await listo();await pg.waitForTimeout(1200);
for(const tb of ['today','debts','savings','progress']){await pg.evaluate(tb=>{document.querySelector('nav [data-tab='+tb+']').click()},tb);await pg.waitForTimeout(800);
 const H=await pg.evaluate(()=>document.documentElement.scrollHeight);for(let y=0,k=0;y<H&&k<5;y+=800,k++){await pg.evaluate(y=>scrollTo(0,y),y);await pg.waitForTimeout(300);await cap(pg,th+' '+est+' '+tb+' '+k);}
 await pg.evaluate(()=>scrollTo(0,0));
 const acts=await pg.evaluate(()=>[...new Set([...document.querySelectorAll('#view [data-action]')].filter(e=>!e.closest('nav')&&e.checkVisibility()).map(e=>e.dataset.action))].filter(a=>!/^(tab|theme|onb-lang)$/.test(a)));
 for(const a of acts){await pg.evaluate(a=>{try{closeSheet(true)}catch(e){};const e=[...document.querySelectorAll('#view [data-action="'+a+'"]')].find(e=>e.checkVisibility());if(e)e.click();},a);await pg.waitForTimeout(800);
  const op=await pg.evaluate(()=>!!document.querySelector('#sheet.open'));if(!op)continue;
  for(let k=0;k<3;k++){await cap(pg,th+' '+est+' '+tb+' hoja '+a+' '+k);const more=await pg.evaluate(()=>{const s=document.querySelector('#sheet.open');const sc=[s,...s.querySelectorAll('*')].find(x=>x.scrollHeight>x.clientHeight+10&&/(auto|scroll)/.test(getComputedStyle(x).overflowY));if(!sc)return false;const y0=sc.scrollTop;sc.scrollTop+=700;return sc.scrollTop>y0;});if(!more)break;await pg.waitForTimeout(300);}
  await pg.evaluate(()=>{try{closeSheet(true)}catch(e){}});await pg.waitForTimeout(500);
  await pg.evaluate(tb=>{let w=false;try{w=!!wiz}catch(e){}if(w||!document.querySelector('nav [data-tab='+tb+']')){location.reload();}},tb).catch(()=>{});await listo().catch(()=>{});await pg.evaluate(tb=>{const n=document.querySelector('nav [data-tab='+tb+']');if(n)n.click();},tb).catch(()=>{});await pg.waitForTimeout(400);}
}
await pg.reload();await listo();await pg.waitForTimeout(1000);await pg.evaluate(()=>{try{closeSheet(true)}catch(e){};const b=document.querySelector('[data-lg-anotar]');if(b)b.click();});await pg.waitForTimeout(800);await cap(pg,th+' '+est+' anotar');
await pg.evaluate(()=>{try{closeSheet(true)}catch(e){};const b=document.querySelector('[data-action=settings]');if(b)b.click();});await pg.waitForTimeout(900);await cap(pg,th+' '+est+' ajustes 0');
await ctx.close();}
await br.close();console.log('listo',fs.readdirSync(D).filter(f=>f.endsWith('.json')).length);})();
