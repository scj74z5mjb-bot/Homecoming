// Ver fallar el detector de XSS: con esc() roto (devuelve el texto tal cual) tiene que contar ejecuciones.
const { chromium } = require('playwright');
(async()=>{const br=await chromium.launch();const pg=await (await br.newContext({viewport:{width:440,height:956},serviceWorkers:'block',reducedMotion:'reduce'})).newPage();
await pg.addInitScript(()=>{window.__x=0;});
await pg.goto('file:///home/user/Homecoming/app/index.html');await pg.waitForFunction(()=>typeof loadDemo==='function',null,{timeout:30000});
const r=await pg.evaluate(async(mut)=>{loadDemo('base');S.toured=true;S.debts.forEach((d,i)=>d.name='<img src=x onerror=__x++>'+i);save(true);if(mut)esc=x=>String(x);tab='today';render();await new Promise(r=>setTimeout(r,500));document.querySelector('nav [data-tab=debts]').click();await new Promise(r=>setTimeout(r,800));return {x:window.__x,iny:document.querySelectorAll('img[src="x"]').length};},process.env.MUT==='1');
console.log(process.env.MUT==='1'?'mutante':'normal',JSON.stringify(r));process.exit(process.env.MUT==='1'?(r.x>0?0:1):(r.x===0?0:1));})();
