const { chromium } = require('playwright');
const APP='/home/user/Homecoming/app/index.html';
(async()=>{const br=await chromium.launch();const ctx=await br.newContext({viewport:{width:440,height:956},serviceWorkers:'block',reducedMotion:'reduce',locale:'es-CR',timezoneId:'America/Costa_Rica'});
const pg=await ctx.newPage();const errs=[];pg.on('pageerror',e=>errs.push(e.message));
await pg.clock.setFixedTime(new Date('2026-11-14T10:00:00-06:00'));
await pg.goto('file://'+APP);await pg.waitForFunction(()=>typeof render==='function');await pg.waitForTimeout(1500);
const dump=async(l)=>{const r=await pg.evaluate(()=>{const v=e=>e.checkVisibility&&e.checkVisibility({opacityProperty:true,visibilityProperty:true})&&e.getBoundingClientRect().width>0;
return {inputs:[...document.querySelectorAll('input,textarea,select')].filter(v).map(e=>e.id+':'+e.type+':'+e.value),btn:[...document.querySelectorAll('button,[data-action]')].filter(v).map(e=>(e.dataset.action||'')+'|'+(e.id||'')+'|'+e.textContent.trim().replace(/\s+/g,' ').slice(0,40))}});console.log('==',l,JSON.stringify(r));};
await dump('inicio');
for(let i=0;i<8;i++){
 const ok=await pg.evaluate(()=>{const b=[...document.querySelectorAll('button')].find(b=>/Empezar|Siguiente|Listo|Seguir|Continuar/.test(b.textContent)&&b.checkVisibility());if(b){b.click();return b.textContent.trim();}return null;});
 console.log('click',ok);await pg.waitForTimeout(900);
 const inp=await pg.$$('input:visible');for(const x of inp){const id=await x.getAttribute('id');try{await x.fill(id==='onbName'?'Ana':id==='onbDay'?'15':'500000');}catch(e){}}
 await dump('paso'+i);
}
console.log(errs);await br.close();})();
