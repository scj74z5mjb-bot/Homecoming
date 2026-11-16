const { chromium } = require('playwright');
(async()=>{ const br=await chromium.launch(); try { const pg=await (await br.newContext({viewport:{width:390,height:844},serviceWorkers:'block'})).newPage(); await pg.goto(process.env.URL); await pg.waitForFunction(()=>typeof loadDemo==='function'); await pg.evaluate(()=>{loadDemo('base');S.toured=true;save(true);}); await pg.reload(); await pg.waitForFunction(()=>typeof render==='function'); await pg.waitForTimeout(600);
 await pg.click('nav [data-action=tab][data-tab=debts]'); await pg.waitForTimeout(500);
 console.log(await pg.evaluate(()=>[...document.querySelectorAll('#view [data-action]')].map(e=>e.dataset.action+':'+(e.dataset.id||'')).join(' ')));
} finally { await br.close(); } })();
