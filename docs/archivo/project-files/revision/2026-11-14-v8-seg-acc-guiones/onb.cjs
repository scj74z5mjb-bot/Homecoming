const { chromium } = require('playwright'); const fs=require('fs');
const APP='/home/user/Homecoming/app/index.html'; const AXE=fs.readFileSync(__dirname+'/../ax/node_modules/axe-core/axe.min.js','utf8');
const out={axe:{},toque:{},pant:[],err:[]};
async function rev(pg,etq,th){await pg.waitForTimeout(700);const v=await pg.evaluate(async()=>{const r=await axe.run(document,{runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa']},resultTypes:['violations']});return r.violations.map(v=>({id:v.id,impact:v.impact,help:v.help,n:v.nodes.length,nodos:v.nodes.slice(0,5).map(n=>({t:n.target.join(' '),h:n.html.slice(0,140),m:((n.any.concat(n.all)[0]||{}).message||'').slice(0,160)}))}))});
 for(const x of v){const k=th+'|'+x.id;(out.axe[k]=out.axe[k]||{impact:x.impact,help:x.help,donde:[]}).donde.push({etq,n:x.n,nodos:x.nodos});}
 const tq=await pg.evaluate(()=>[...document.querySelectorAll('button,a[href],input:not([type=hidden]),select,textarea,[data-action],[role=button]')].filter(e=>!e.closest('[inert],[aria-hidden=true]')&&e.checkVisibility({opacityProperty:true,visibilityProperty:true})).map(e=>{const r=e.getBoundingClientRect();return {k:e.tagName.toLowerCase()+(e.id?'#'+e.id:'')+(e.dataset.action?'['+e.dataset.action+']':'')+' «'+(e.getAttribute('aria-label')||e.textContent||e.placeholder||'').replace(/\s+/g,' ').trim().slice(0,30)+'»',w:Math.round(r.width),h:Math.round(r.height)}}).filter(x=>x.w>0&&(x.w<44||x.h<44)));
 for(const z of tq){const k=th+'|'+z.k;if(!out.toque[k])out.toque[k]={w:z.w,h:z.h,donde:etq};} out.pant.push(th+' '+etq);}
(async()=>{const br=await chromium.launch();
for(const th of ['light','dark']){const ctx=await br.newContext({viewport:{width:440,height:956},serviceWorkers:'block',reducedMotion:'reduce',colorScheme:th,hasTouch:true,locale:'es-CR'});const pg=await ctx.newPage();pg.on('pageerror',e=>out.err.push(e.message.slice(0,150)));
await pg.clock.setFixedTime(new Date('2026-11-11T10:00:00-06:00'));await pg.addInitScript(AXE);
const listo=()=>pg.waitForFunction(()=>typeof loadDemo==='function',null,{timeout:30000});
await pg.goto('file://'+APP);await listo();await pg.evaluate(()=>localStorage.clear());await pg.goto('about:blank');await pg.goto('file://'+APP);await listo();
await rev(pg,'bienvenida 0',th);
const fill=async()=>pg.evaluate(()=>{document.querySelectorAll('#view input').forEach((i,k)=>{if(i.type==='checkbox'||i.type==='radio')return;if(!i.value){i.value=i.inputMode==='decimal'||i.inputMode==='numeric'||/num|monto|amt/i.test(i.id+i.className)?'500000':'Ana';i.dispatchEvent(new Event('input',{bubbles:true}));}});});
for(let s=1;s<9;s++){await fill();const a=await pg.evaluate(()=>{const b=[...document.querySelectorAll('#view [data-action=onb-next],#view [data-action=onb-skip],#view .btn')].find(b=>b.checkVisibility()&&!b.disabled);if(!b)return null;b.click();return b.dataset.action+' «'+b.textContent.trim().slice(0,25)+'»';});if(!a)break;await pg.waitForTimeout(900);
 const st=await pg.evaluate(()=>{let w='';try{w=wiz?'wiz':''}catch(e){}return w||(document.body.classList.contains('onb-mode')?'onb':'app')});await rev(pg,'bienvenida '+s+' tras '+a+' ('+st+')',th);if(st!=='onb')break;}
// Armá tu plan desde datos de ejemplo
await pg.evaluate(()=>{loadDemo('base');S.toured=true;save(true);render();});await pg.waitForTimeout(600);
const ab=await pg.evaluate(()=>{const b=document.querySelector('[data-action=wiz-open]');if(b){b.click();return true;}try{wizOpen&&wizOpen();return 'fn'}catch(e){return false}});
for(let s=0;s<7;s++){await pg.waitForTimeout(800);const w=await pg.evaluate(()=>{try{return !!wiz}catch(e){return false}});if(!w)break;await rev(pg,'Armá tu plan paso '+s,th);await fill();const a=await pg.evaluate(()=>{const b=[...document.querySelectorAll('#view [data-action=wiz-next],#view [data-action=wiz-finish]')].find(b=>b.checkVisibility());if(!b)return null;b.click();return 1});if(!a)break;}
out.wizAbierto=ab;await ctx.close();}
fs.writeFileSync(__dirname+'/onb.json',JSON.stringify(out,null,1));console.log(out.pant.join('\n'));console.log('axe',Object.keys(out.axe),'toque',Object.keys(out.toque).length,'err',out.err.length, 'wiz', out.wizAbierto);await br.close();})();
