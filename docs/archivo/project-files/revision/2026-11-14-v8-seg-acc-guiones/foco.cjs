const { chromium } = require('playwright'); const fs=require('fs');
const APP='/home/user/Homecoming/app/index.html';
(async()=>{const br=await chromium.launch();const out={};
for(const th of ['light','dark']){const ctx=await br.newContext({viewport:{width:440,height:956},serviceWorkers:'block',reducedMotion:'reduce',colorScheme:th});const pg=await ctx.newPage();
await pg.clock.setFixedTime(new Date('2026-11-11T10:00:00-06:00'));
const listo=()=>pg.waitForFunction(()=>typeof loadDemo==='function',null,{timeout:30000});
await pg.goto('file://'+APP);await listo();await pg.evaluate(th=>{loadDemo('base');S.toured=true;S.theme=th;save(true);},th);await pg.goto('about:blank');await pg.goto('file://'+APP);await listo();await pg.waitForTimeout(900);
for(const tb of ['today','debts','savings','progress']){await pg.evaluate(tb=>{document.querySelector('nav [data-tab='+tb+']').click();scrollTo(0,0);document.activeElement&&document.activeElement.blur();},tb);await pg.waitForTimeout(600);
 const seq=[];for(let i=0;i<40;i++){await pg.keyboard.press('Tab');const f=await pg.evaluate(()=>{const a=document.activeElement;if(!a||a===document.body)return null;const cs=getComputedStyle(a),r=a.getBoundingClientRect();const ind=(cs.outlineStyle!=='none'&&parseFloat(cs.outlineWidth)>0)||cs.boxShadow!=='none';return {k:a.tagName+(a.dataset.action?'['+a.dataset.action+']':'')+' «'+(a.getAttribute('aria-label')||a.textContent||'').replace(/\s+/g,' ').trim().slice(0,28)+'»',ind,ol:cs.outlineStyle+' '+cs.outlineWidth+' '+cs.outlineColor,bs:cs.boxShadow.slice(0,50),y:Math.round(r.top+scrollY),hid:!!a.closest('[aria-hidden=true]')}});if(!f)break;seq.push(f);if(seq.length>2&&f.k===seq[0].k)break;}
 out[th+'|'+tb]=seq;}
// hoja: foco al abrir, Escape, foco al cerrar
await pg.evaluate(()=>{document.querySelector('nav [data-tab=today]').click()});await pg.waitForTimeout(500);
const r=await pg.evaluate(async()=>{const b=document.querySelector('#view [data-action=pay]');b.focus();b.click();await new Promise(r=>setTimeout(r,700));const a1=document.activeElement;const dentro=document.querySelector('#sheet').contains(a1);document.dispatchEvent(new KeyboardEvent('keydown',{key:'Escape',bubbles:true}));await new Promise(r=>setTimeout(r,700));const ab=document.querySelector('#sheet.open');const a2=document.activeElement;return {foco_al_abrir:a1.tagName+'#'+a1.id,dentro,escape_cierra:!ab,foco_al_cerrar:a2.tagName+(a2.dataset&&a2.dataset.action?'['+a2.dataset.action+']':'')+'#'+a2.id,vuelve:a2===b};});
out[th+'|hoja']=r; await ctx.close();}
fs.writeFileSync(__dirname+'/foco.json',JSON.stringify(out,null,1));
for(const [k,v] of Object.entries(out)){if(Array.isArray(v)){const sin=v.filter(x=>!x.ind);let desorden=0;for(let i=1;i<v.length;i++)if(v[i].y<v[i-1].y-40)desorden++;console.log(k,'focos',v.length,'sin indicador',sin.length,'saltos hacia arriba',desorden,sin.slice(0,4).map(x=>x.k+' '+x.ol).join(' | '));}else console.log(k,JSON.stringify(v));}
await br.close();})();
