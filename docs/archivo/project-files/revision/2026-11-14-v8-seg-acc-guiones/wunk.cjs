const { chromium } = require('playwright');
(async()=>{const br=await chromium.launch();const pg=await (await br.newContext({viewport:{width:440,height:956},serviceWorkers:'block',reducedMotion:'reduce'})).newPage();
await pg.goto('file:///home/user/Homecoming/app/index.html');await pg.waitForFunction(()=>typeof loadDemo==='function',null,{timeout:30000});
await pg.evaluate(()=>{loadDemo('base');S.toured=true;save(true);render();wizOpen&&wizOpen();});await pg.waitForTimeout(900);
for(let i=0;i<3;i++){const r=await pg.evaluate(()=>{const c=document.querySelector('#wUnk');if(!c)return null;const l=c.closest('label').getBoundingClientRect(),s=document.querySelector('.wz-help summary');const sr=s&&s.getBoundingClientRect();return {label:[Math.round(l.width),Math.round(l.height)],summary:sr?[Math.round(sr.width),Math.round(sr.height),s.textContent.trim()]:null}});if(r){console.log(JSON.stringify(r));break;}
await pg.evaluate(()=>{const b=document.querySelector('#view [data-action=wiz-add],#view [data-action=wiz-next]');if(b)b.click()});await pg.waitForTimeout(800);}
await br.close();})();
