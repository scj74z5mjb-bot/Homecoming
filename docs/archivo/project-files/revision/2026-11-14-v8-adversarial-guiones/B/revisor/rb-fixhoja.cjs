// Revisor B · ¿el arreglo mínimo de B1 (storage → load(); render(true)) rompe algo con una hoja abierta en la otra pestaña?
const { chromium } = require('playwright'); const KEY='homecoming.v7.proto';
const init = () => addEventListener('storage', e => { if (e.key === 'homecoming.v7.proto' || e.key === null) { try { load(); render(true); window.__runs=(window.__runs||0)+1; } catch (err) { window.__err = String(err); } } });
(async()=>{ const br=await chromium.launch(); try { const ctx=await br.newContext({viewport:{width:390,height:844},serviceWorkers:'block',reducedMotion:'reduce'}); if(process.env.FIX==='1') await ctx.addInitScript(init);
 const errs=[]; const mk=async n=>{const p=await ctx.newPage(); p.on('pageerror',e=>errs.push(n+' '+e.message.slice(0,120))); await p.clock.setFixedTime(new Date('2026-11-14T10:00:00-06:00')); return p;};
 const A=await mk('A'); await A.goto(process.env.URL); await A.waitForFunction(()=>typeof loadDemo==='function'); await A.evaluate(()=>{loadDemo('base');S.toured=true;save(true);}); await A.reload(); await A.waitForFunction(()=>typeof render==='function'); await A.waitForTimeout(600);
 const B=await mk('B'); await B.goto(process.env.URL); await B.waitForFunction(()=>typeof render==='function'); await B.waitForTimeout(600);
 await B.click('nav [data-action=tab][data-tab=debts]'); await B.waitForTimeout(400); await B.click('#view [data-action=edit][data-id=""]'); await B.waitForTimeout(600);
 await B.fill('#dName','Nueva en B'); await B.fill('#dBal','300000'); if (await B.$('#dApr')) await B.fill('#dApr','24'); await B.fill('#dMin','20000'); if (await B.$('#dDue')) await B.fill('#dDue','10'); 
 await A.bringToFront(); await A.click('#view .pila [data-action=pay] >> nth=0'); await A.waitForTimeout(600); await A.click('#sheet.open [data-action=pay-confirm]'); await A.waitForTimeout(1000);
 await B.bringToFront(); await B.waitForTimeout(400);
 const o={ hojaSigueAbiertaEnB: await B.evaluate(()=>!!document.querySelector('#sheet.open')), textoEnCampo: await B.evaluate(()=>{const e=document.getElementById('dName');return e?e.value:null;}) };
 if (o.hojaSigueAbiertaEnB) { await B.click('#sheet.open [data-action=debt-save]').catch(e=>o.saveErr=String(e).slice(0,80)); await B.waitForTimeout(900); }
 o.final=await A.evaluate(k=>{const j=JSON.parse(localStorage.getItem(k));return {pagos:j.payments.length,deudas:j.debts.map(d=>d.name)};},KEY);
 o.runs=await B.evaluate(()=>window.__runs||0); o.err=await B.evaluate(()=>window.__err||''); o.errores=errs; console.log(JSON.stringify(o)); } finally { await br.close(); } })();
