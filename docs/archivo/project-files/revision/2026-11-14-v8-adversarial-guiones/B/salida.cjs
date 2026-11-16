// Con lo guardado roto (B2), ¿hay salida? Se busca Ajustes › Borrar todo con toques reales, y el logo.
const L = require('./lib.cjs'); const fs = require('fs'); const W = __dirname; const K = L.KEY;
const B = () => JSON.parse(fs.readFileSync(W + '/f/v8_base.json', 'utf8'));
const casos = { deuda_null: { [K]: (() => { const o = B(); o.debts.push(null); return JSON.stringify(o); })() }, lang_xx: { [K]: (() => { const o = B(); o.lang = 'xx'; return JSON.stringify(o); })() },
  sin_pagos: { [K]: (() => { const o = B(); delete o.payments; return JSON.stringify(o); })() }, wiz_roto: { [K]: JSON.stringify(B()), [K + '.wiz']: '{}' }, null: { [K]: 'null' } };
(async () => { const br = await L.chromium.launch();
  for (const [k, ls] of Object.entries(casos)) { const { ctx, pg, errs } = await L.nuevo(br); await L.abrir(pg);
    await pg.evaluate(ls => { localStorage.clear(); for (const [a, b] of Object.entries(ls)) localStorage.setItem(a, b); }, ls); await L.recargar(pg);
    const vis = await pg.evaluate(() => ({ texto: document.body.innerText.replace(/\s+/g, ' ').trim().slice(0, 100), botones: [...document.querySelectorAll('button,[data-action]')].filter(e => e.checkVisibility()).map(e => e.dataset.action || e.textContent.trim().slice(0, 15)) }));
    let ajustes = 'no hay botón'; const st = pg.locator('[data-action=settings]:visible');
    if (await st.count()) { await st.first().click(); await pg.waitForTimeout(700); ajustes = await pg.evaluate(() => ({ resetVisible: [...document.querySelectorAll('[data-action=reset]')].length, texto: (document.getElementById('view') || document.body).innerText.replace(/\s+/g, ' ').slice(0, 80) })); }
    let logo = 'no'; const lg = pg.locator('[data-action=home]:visible'); if (await lg.count()) { await lg.first().click(); await pg.waitForTimeout(600); logo = await pg.evaluate(() => document.getElementById('view').innerText.replace(/\s+/g, ' ').slice(0, 80)); }
    console.log(k, JSON.stringify({ vis, ajustes, logo, errores: [...new Set(errs)].slice(0, 4) }));
    await ctx.close(); }
  await br.close(); })();
