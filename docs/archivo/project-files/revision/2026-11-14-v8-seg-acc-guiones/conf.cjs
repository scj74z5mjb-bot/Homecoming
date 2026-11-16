const { chromium } = require('playwright');
(async()=>{const br=await chromium.launch();for(const th of ['light','dark']){const pg=await (await br.newContext({viewport:{width:440,height:956},deviceScaleFactor:2,serviceWorkers:'block',reducedMotion:'reduce',colorScheme:th})).newPage();
await pg.goto('file:///home/user/Homecoming/app/index.html');await pg.waitForFunction(()=>typeof loadDemo==='function',null,{timeout:30000});
await pg.evaluate(th=>{loadDemo('base');S.toured=true;S.theme=th;save(true);applyTheme();render();ask('¿Quitar esta deuda?','Quitar',true);},th);await pg.waitForTimeout(900);
const r=await pg.evaluate(()=>{const y=document.querySelector('#confirmYes'),n=document.querySelector('#confirmNo'),c=e=>{const s=getComputedStyle(e);return s.color+' on '+s.backgroundColor+' '+Math.round(e.getBoundingClientRect().height)+'px'};return [c(y),c(n),y.className]});
console.log(th,JSON.stringify(r));await pg.screenshot({path:__dirname+'/conf-'+th+'.png'});}
await br.close();})();
