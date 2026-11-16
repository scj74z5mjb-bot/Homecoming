// Revisor B · B3 y B4 en la consola: okFile con ids repetidos y fechas imposibles; debtRemove con id repetido.
const { chromium } = require('playwright'); const fs=require('fs');
const base = JSON.parse(fs.readFileSync('/mnt/project-files/revision/2026-11-14-v8-adversarial-guiones/B/f/v8_base.json','utf8'));
(async()=>{ const br=await chromium.launch(); const pg=await (await br.newContext({serviceWorkers:'block'})).newPage(); await pg.goto(process.env.URL); await pg.waitForFunction(()=>typeof okFile==='function');
 const r=await pg.evaluate(b=>{ const C=x=>JSON.parse(JSON.stringify(x)); const o={};
  let d=C(b); d.debts[1].id=d.debts[0].id; o.dupIdAceptado=okFile(cleanPays(d));
  for (const f of ['2026-13-45','2026-02-31','0000-00-00','1/2/3','99999-99-99','2026-1-5']) { d=C(b); d.payments[0].date=f; o['fecha '+f]=okFile(cleanPays(d)); }
  d=C(b); d=cleanPays(JSON.parse(JSON.stringify(d).replace('"total":'+b.payments[0].total,'"total":1e999'))); o.total1e999=[okFile(d), d.payments[0].total];
  S=C(b); S.debts[1].id=S.debts[0].id; const id=S.debts[0].id, n0=S.debts.length; S.debts=S.debts.filter(x=>x.id!==id); o.debtRemoveFiltroQuita=n0-S.debts.length; return o; }, base);
 console.log(JSON.stringify(r)); await br.close(); })();
