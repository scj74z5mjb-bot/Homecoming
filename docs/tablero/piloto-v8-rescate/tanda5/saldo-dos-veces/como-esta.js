// «Como está»: el ejemplo de Dani en la v8 real. Paga ₡62,000 el 5 de noviembre; el 14 abre la app, anota el préstamo con el saldo de hoy (₡1,800,000) y después toca «Ya pagué».
const { chromium } = require('playwright'); const H = require('./h.js'), C = require('./camino.js');
const DANI = { lang: 'es', name: 'Dani', debt: 1800000, pay: 62000, sal: 520000, day: 30, hw: 40 };
const TRES = [{ t: 'loan', n: 'Préstamo personal', bal: 1800000, unk: true, min: 62000, due: 5 }, { t: 'card', n: 'Tarjeta', bal: 680000, unk: true, min: 34000, due: 20 }, { t: 'cuotas', n: 'Refri', min: 25000, left: 8, due: 10 }];
const dom = (pg, sel) => pg.evaluate(s => { const v = document.querySelector(s); if (!v) return 'NO ' + s; const out = []; const w = (e, dp) => { if (dp > 6) return; for (const c of e.children) { const r = c.getBoundingClientRect(); if (!r.height) continue; out.push(' '.repeat(dp * 2) + c.tagName.toLowerCase() + (c.id ? '#' + c.id : '') + (c.className && typeof c.className === 'string' ? '.' + c.className.trim().split(/\s+/).join('.') : '') + (c.dataset.action ? '[' + c.dataset.action + ']' : '') + ' [' + Math.round(r.top + scrollY) + ',' + Math.round(r.height) + '] ' + (c.children.length ? '' : c.innerText.trim().slice(0, 46))); if (!/^(svg|img)$/i.test(c.tagName)) w(c, dp + 1); } }; w(v, 0); return out.join('\n'); }, sel);
(async () => {
  await H.servir(); const br = await chromium.launch(); const out = {};
  { const [ctx, pg] = await H.nuevo(br, 440, 956);
    await C.bienvenida(pg, DANI); await C.saltarRecorrido(pg);
    await C.plan(pg, [TRES[0]]); await C.irA(pg, 'today');
    out.hoy = await pg.evaluate(() => document.querySelector('.cr-franja').innerText.replace(/\s+/g, ' '));
    await pg.screenshot({ path: 'capturas/c-1-hoy-pendiente.png' });
    await pg.click('.pila .btn.apricot'); await pg.waitForTimeout(1200);
    out.hoja = await pg.evaluate(() => { const s = [...document.querySelectorAll('h3')].filter(x => x.offsetParent && !x.closest('#view'))[0]; const sh = s ? s.parentElement : null; return sh ? sh.innerText.replace(/\s+/g, ' ').slice(0, 400) : null; });
    await pg.screenshot({ path: 'capturas/c-2-ya-pague.png' });
    console.log('HOJA\n' + await pg.evaluate(() => { const s = [...document.querySelectorAll('h3')].filter(x => x.offsetParent && !x.closest('#view'))[0]; return s ? s.parentElement.id + '.' + s.parentElement.className + ' ' + [...s.parentElement.querySelectorAll('[data-action]')].map(b => b.dataset.action + ':' + b.innerText.trim()).join(' | ') : 'no'; }));
    await pg.click('[data-action="pay-confirm"]'); await pg.waitForTimeout(2500);
    out.tras = await pg.evaluate(() => ({ debts: S.debts.map(d => [d.name, d.balance]), pays: S.payments.map(p => ({ total: p.total, interest: p.interest, date: p.date, pre: p.pre })), abierto: [...document.querySelectorAll('h3')].filter(x => x.offsetParent && !x.closest('#view')).map(x => x.innerText) }));
    await pg.screenshot({ path: 'capturas/c-3-tras-pagar.png' });
    await pg.evaluate(() => { if (sheetOpen()) closeSheet(true); }); await pg.waitForTimeout(800);
    await C.irA(pg, 'today'); out.hoyDespues = await pg.evaluate(() => document.querySelector('.cr-franja').innerText.replace(/\s+/g, ' ')); await pg.screenshot({ path: 'capturas/c-4-hoy-despues.png' });
    await C.irA(pg, 'debts'); out.deudasDespues = await pg.evaluate(() => document.querySelector('#view').innerText.replace(/\s+/g, ' ').slice(0, 260)); await pg.screenshot({ path: 'capturas/c-5-deudas-despues.png' });
    out.err = pg._err; await ctx.close(); }
  console.log(JSON.stringify(out, null, 1));
  // estructura del paso 5 con tres deudas y de la hoja «Agregar una deuda» (para la capa)
  { const [ctx, pg] = await H.nuevo(br, 440, 956);
    await C.bienvenida(pg, { ...DANI, debt: 2680000, pay: 121000 }); await C.saltarRecorrido(pg);
    await C.plan(pg, TRES, { hasta: 'paso5', ver: 1 });
    console.log('PASO5\n' + await dom(pg, '#view'));
    await pg.screenshot({ path: 'capturas/x-paso5-tres.png', fullPage: true });
    await pg.click('#view [data-action="wiz-finish"]'); await pg.waitForTimeout(2200); await C.saltarRecorrido(pg);
    await C.irA(pg, 'today'); out.hoyTres = await pg.evaluate(() => document.querySelector('.cr-franja').innerText.replace(/\s+/g, ' ')); await pg.screenshot({ path: 'capturas/c-6-hoy-tres.png' });
    await C.irA(pg, 'debts'); await pg.screenshot({ path: 'capturas/c-7-deudas-tres.png', fullPage: true });
    await pg.click('[data-action="edit"]:not([data-id])').catch(async () => { await pg.evaluate(() => [...document.querySelectorAll('[data-action="edit"]')].find(b => /Agregar/.test(b.innerText)).click()); }); await pg.waitForTimeout(1200);
    console.log('HOJA DEUDA\n' + await pg.evaluate(() => { const i = document.querySelector('#dName'); let s = i; while (s && !/sheet/i.test(s.id + ' ' + s.className)) s = s.parentElement; return s ? s.id + '.' + s.className + '\n' + s.innerHTML.replace(/<svg[\s\S]*?<\/svg>/g, '').replace(/\s+/g, ' ').slice(0, 2600) : 'no'; }));
    await pg.screenshot({ path: 'capturas/x-hoja-deuda.png' });
    out.err2 = pg._err; await ctx.close(); }
  console.log(JSON.stringify(out, null, 1));
  await br.close(); H.cerrar();
})().catch(e => { console.error('FALLA', e); process.exit(1); });
