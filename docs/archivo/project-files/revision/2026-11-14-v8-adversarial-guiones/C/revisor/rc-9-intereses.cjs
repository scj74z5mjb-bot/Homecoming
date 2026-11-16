// Par que el autor no cruzó: Armá tu plan paso 2 («terminás unos N meses antes que pagando solo …», «Con eso terminás …») y paso 4 (intereses)
// contra Progreso › «Tus intereses» (Con tu plan / Solo el mínimo) y Deudas. Ejemplos «base» y «cuotas» y 6 semillas de gen.js del autor (como fuente de datos).
const { abrir, recargar } = require('./rc-lib.cjs'); const fs = require('fs');
const GEN = fs.readFileSync(__dirname + '/arnes/gen.js', 'utf8');
(async () => {
  const { br, pg, errs, listo } = await abrir(); const out = [];
  try {
    const casos = ['base', 'cuotas', ...(process.env.SEMILLAS || '3,8,13,21,34,55').split(',').map(Number)];
    for (const c of casos) {
      await pg.goto('file:///home/user/Homecoming/app/index.html'); await pg.evaluate(() => { try { localStorage.clear(); sessionStorage.clear(); } catch (e) {} }); await pg.goto('about:blank'); await pg.goto('file:///home/user/Homecoming/app/index.html'); await listo();
      if (typeof c === 'string') await pg.evaluate(d => { loadDemo(d); S.toured = true; save(true); }, c); else { await pg.evaluate(GEN); await pg.evaluate(s => window.__gen(s, { lang: 'es' }), c); }
      await recargar(pg, listo);
      await pg.click('nav [data-action=tab][data-tab=debts]'); await pg.waitForTimeout(2200);
      const deu = await pg.evaluate(() => { const p = document.querySelector('#planOrder'); return p ? p.innerText.replace(/\s+/g, ' ') : null; });
      await pg.click('nav [data-action=tab][data-tab=progress]'); await pg.waitForTimeout(2200);
      let ints = null; const ib = pg.locator('#view [data-action=intereses]:visible'); if (await ib.count()) { await ib.first().click(); await pg.waitForTimeout(2200);
        ints = await pg.evaluate(() => ({ cmp: [...document.querySelectorAll('#intCmp .runway')].map(r => r.innerText.replace(/\s+/g, ' ').trim()), ahorras: (document.querySelector('#intSave .big') || {}).innerText }));
        await pg.evaluate(() => { try { closeSheet(true); } catch (e) {} }); await pg.waitForTimeout(600); }
      await pg.click('nav [data-action=tab][data-tab=debts]'); await pg.waitForTimeout(900);
      const w = pg.locator('#view [data-action=wiz-open]:visible'); let p2 = null, p4 = null, p5 = null;
      if (await w.count()) { await w.first().click(); await pg.waitForTimeout(900);
        for (let i = 0; i < 6; i++) { const st = await pg.evaluate(() => wiz && wiz.step); if (st === 2 && !p2) { await pg.waitForTimeout(1500); p2 = await pg.evaluate(() => document.querySelector('#view').innerText.replace(/\s+/g, ' ').slice(0, 900)); }
          if (st >= 4) break; const nx = pg.locator('#view [data-action=wiz-next]:visible'); if (!(await nx.count())) break; await nx.first().click(); await pg.waitForTimeout(800); }
        if ((await pg.evaluate(() => wiz && wiz.step)) === 4) { await pg.waitForTimeout(1500); p4 = await pg.evaluate(() => document.querySelector('#view').innerText.replace(/\s+/g, ' ').slice(0, 900));
          const met = await pg.evaluate(() => S.method); await pg.locator(`#view [data-action=wiz-choose][data-m=${met}]`).first().click(); await pg.waitForTimeout(2200);
          p5 = await pg.evaluate(() => [...document.querySelectorAll('#view .wz-stat')].map(e => e.innerText.replace(/\s+/g, ' ').trim())); } }
      out.push({ caso: c, deudas: deu, tusIntereses: ints, paso2: p2, paso4: p4, paso5: p5 });
    }
    console.log(JSON.stringify({ out, errores: errs }, null, 1));
  } finally { await br.close(); }
})().catch(e => { console.error(e); process.exit(2); });
