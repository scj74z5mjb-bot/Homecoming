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
for(const th of ['light','dark']){const ctx=await br.newContext({viewport:{width:440,height:956},deviceScaleFactor:2,serviceWorkers:'block',reducedMotion:'reduce',colorScheme:th,locale:'es-CR'});const pg=await ctx.newPage();
await pg.clock.setFixedTime(new Date('2026-11-11T10:00:00-06:00'));const listo=()=>pg.waitForFunction(()=>typeof loadDemo==='function',null,{timeout:30000});
await pg.goto('file://'+APP);await listo();await pg.evaluate(()=>localStorage.clear());await pg.reload();await listo();await pg.waitForTimeout(1500);
const fill=()=>pg.evaluate(()=>{document.querySelectorAll('#view input').forEach(i=>{if(i.type==='checkbox'||i.type==='radio'||i.value)return;i.value=(i.inputMode==='decimal'||i.inputMode==='numeric')?'500000':'Ana';i.dispatchEvent(new Event('input',{bubbles:true}));});});
let prev='';for(let s=1;s<10;s++){await fill();const a=await pg.evaluate(()=>{const b=[...document.querySelectorAll('#view [data-action=onb-next]')].find(b=>b.checkVisibility()&&!b.disabled);if(!b)return null;b.click();return 1;});if(!a)break;await pg.waitForTimeout(1100);
 const sig=await pg.evaluate(()=>document.querySelector('#view').innerText.slice(0,80));if(sig===prev)break;prev=sig;await cap(pg,th+' onb '+s);}
await pg.evaluate(()=>{loadDemo('base');S.toured=true;save(true);render();wizOpen();});await pg.waitForTimeout(1000);
prev='';for(let s=0;s<8;s++){const sig=await pg.evaluate(()=>document.querySelector('#view').innerText.slice(0,80));if(sig===prev)break;prev=sig;await cap(pg,th+' wiz '+s);await fill();const a=await pg.evaluate(()=>{const b=[...document.querySelectorAll('#view [data-action=wiz-next]')].find(b=>b.checkVisibility());if(!b)return null;b.click();return 1});if(!a)break;await pg.waitForTimeout(1000);}
await ctx.close();}
await br.close();console.log('listo');})();
