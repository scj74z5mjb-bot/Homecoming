// Revisor B · R1 de la v7.87: respaldo válido + clave desconocida de 6 M letras. ¿Dice «restaurado» sin guardar?
const { chromium } = require('playwright'); const fs = require('fs'); const KEY='homecoming.v7.proto';
const d = JSON.parse(fs.readFileSync('/mnt/project-files/revision/2026-11-14-v8-adversarial-guiones/B/f/v8_base.json','utf8'));
const f = __dirname + '/files/r1_6M.json'; d.zz = 'x'.repeat(6e6); fs.writeFileSync(f, JSON.stringify(d));
const g = __dirname + '/files/r1_3M.json'; d.zz = 'x'.repeat(2.4e6); fs.writeFileSync(g, JSON.stringify(d));
(async()=>{ const br=await chromium.launch(); for (const file of [f,g]) { const ctx=await br.newContext({serviceWorkers:'block'}); const pg=await ctx.newPage(); const errs=[]; pg.on('pageerror',e=>errs.push(e.message.slice(0,100)));
 await pg.goto(process.env.URL); await pg.waitForFunction(()=>typeof loadDemo==='function'); await pg.evaluate(()=>{loadDemo('cuotas');S.toured=true;save(true);}); await pg.reload(); await pg.waitForFunction(()=>typeof render==='function'); await pg.waitForTimeout(400);
 const a=await pg.evaluate(k=>localStorage.getItem(k).length,KEY); await pg.waitForTimeout(4000); await pg.evaluate(()=>{const t=document.getElementById('toast');t.classList.remove('on');t.textContent='';}); await pg.setInputFiles('#restoreFile',file);
 await pg.waitForFunction(()=>document.querySelector('#confirm.open')||document.querySelector('#toast.on'),null,{timeout:20000}).catch(()=>{});
 const conf=await pg.evaluate(()=>!!document.querySelector('#confirm.open')); if(conf){ await pg.evaluate(()=>{const t=document.getElementById('toast');t.classList.remove('on');t.textContent='';}); await pg.click('#confirmYes'); } await pg.waitForTimeout(3000);
 const r=await pg.evaluate(k=>({toast:document.getElementById('toast').textContent, guardado:(localStorage.getItem(k)||'').length, enPantallaDeudas:S.debts.map(x=>x.name).join('|')}),KEY);
 console.log(file.split('/').pop(), JSON.stringify({antes:a, preguntoRestaurar:conf, ...r, errs})); await ctx.close(); } await br.close(); })();
