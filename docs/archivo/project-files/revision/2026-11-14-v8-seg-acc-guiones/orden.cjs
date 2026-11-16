const { chromium } = require('playwright');
(async()=>{const br=await chromium.launch();const pg=await (await br.newContext({viewport:{width:440,height:956},serviceWorkers:'block',reducedMotion:'reduce'})).newPage();
await pg.goto('file:///home/user/Homecoming/app/index.html');await pg.waitForFunction(()=>typeof loadDemo==='function',null,{timeout:30000});
await pg.evaluate(()=>{loadDemo('base');S.toured=true;save(true);render();});await pg.waitForTimeout(900);
for(const tb of ['today','debts','savings','progress']){await pg.evaluate(tb=>document.querySelector('nav [data-tab='+tb+']').click(),tb);await pg.waitForTimeout(700);
const snap=await pg.accessibility?null:null;
const r=await pg.evaluate(()=>{const h=document.querySelector('#view .cr-heroe')||document.querySelector('#view .cr-franja');if(!h)return null;const els=[...h.querySelectorAll('*')].filter(e=>e.children.length===0&&e.textContent.trim()&&!e.closest('[aria-hidden=true]')&&e.checkVisibility());return {dom:els.map(e=>e.textContent.trim().slice(0,22)),vis:[...els].sort((a,b)=>a.getBoundingClientRect().top-b.getBoundingClientRect().top).map(e=>e.textContent.trim().slice(0,22))};});
console.log(tb,JSON.stringify(r));}
await br.close();})();
