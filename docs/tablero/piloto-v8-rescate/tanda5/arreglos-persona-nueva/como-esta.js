// «Como está»: reproduce los dos hallazgos por el camino real (bienvenida desde cero, español e inglés) y guarda las capturas c-*.png.
const { chromium } = require('playwright'); const H = require('./h.js'), C = require('./camino.js');
const ES = { lang: 'es', name: 'Dani', debt: 2480000, pay: 74000, sal: 520000, day: 30, hw: 40 };   // tarjeta de ₡680,000 + préstamo de ₡1,800,000
const EN = { lang: 'en', name: 'Jordan', debt: 5632000, pay: 190000, sal: 1428000, day: 1, hw: 40 };
const pos = (pg, sels) => pg.evaluate(ss => Object.fromEntries(ss.map(s => { const e = document.querySelector(s); if (!e) return [s, null]; const r = e.getBoundingClientRect(); return [s, [Math.round(r.top + scrollY), Math.round(r.bottom + scrollY)]]; })), sels);
(async () => {
  await H.servir(); const br = await chromium.launch(); const out = {};
  // ---- (a) español
  { const [ctx, pg] = await H.nuevo(br, 440, 956);
    await C.bienvenida(pg, ES, 'q1-escrito'); await pg.waitForTimeout(400); await pg.screenshot({ path: 'capturas/c-b-es-bienvenida-q1.png' });
    out.esQ1 = await pg.evaluate(() => { const i = document.querySelector('#onbIn'), cs = getComputedStyle(i), l = document.querySelector('label[for=onbIn]'); return { label: l.innerText, h: i.offsetHeight, border: cs.border, radius: cs.borderRadius, bg: cs.backgroundColor, font: cs.font, pad: cs.padding, color: cs.color, parent: i.parentElement.className }; });
    await ctx.close(); }
  { const [ctx, pg] = await H.nuevo(br, 440, 956);
    await C.bienvenida(pg, ES); out.esDebt = await pg.evaluate(() => S.debts.map(d => ({ name: d.name, due: d.due, apr: d.apr, onb: d.onb, min: d.min })));
    await C.saltarRecorrido(pg); await pg.screenshot({ path: 'capturas/c-a-es-hoy.png' });
    out.esHoy = await pg.evaluate(() => document.querySelector('.pila').innerText.replace(/\s+/g, ' '));
    out.esHoyPos = await pos(pg, ['.cr-franja', '.pila', '#hoyCajitas', '#stepsCard']);
    // el recordatorio del calendario: qué día lleva (se lee, no se baja)
    await pg.click('.pila .door'); await pg.waitForTimeout(900); out.esRecordatorio = await pg.evaluate(() => (document.querySelector('#sheet') || {}).innerText.replace(/\s+/g, ' ').slice(0, 300)); await pg.screenshot({ path: 'capturas/c-a-es-recordatorio.png' });
    await pg.evaluate(() => closeSheet(true)); await pg.waitForTimeout(600);
    await pg.click('[data-action="tab"][data-tab="debts"]'); await pg.waitForTimeout(1200); await C.saltarRecorrido(pg);
    await pg.screenshot({ path: 'capturas/c-a-es-deudas.png', fullPage: true });
    out.esDeudas = await pg.evaluate(() => [...document.querySelectorAll('#view *')].filter(e => !e.children.length && /toca pagar|15/.test(e.innerText || '')).map(e => e.innerText.trim().slice(0, 80)));
    out.err1 = pg._err; await ctx.close(); }
  // ---- (a) y (b) inglés
  { const [ctx, pg] = await H.nuevo(br, 440, 956, { locale: 'en-US' });
    out.enArranque = await pg.evaluate(() => S.lang);
    await C.bienvenida(pg, EN, 'q1-escrito'); await pg.waitForTimeout(400); await pg.screenshot({ path: 'capturas/c-b-en-bienvenida-q1.png' });
    out.enQ1 = await pg.evaluate(() => document.querySelector('label[for=onbIn]').innerText);
    await ctx.close(); }
  { const [ctx, pg] = await H.nuevo(br, 440, 956, { locale: 'en-US' });
    await C.bienvenida(pg, EN); await C.saltarRecorrido(pg); await pg.screenshot({ path: 'capturas/c-a-en-hoy.png' });
    out.enHoy = await pg.evaluate(() => document.querySelector('.pila').innerText.replace(/\s+/g, ' '));
    // Armá tu plan por el paso 01
    await pg.click('#stepsCard .step'); await pg.waitForTimeout(1500);
    out.enWiz0 = await pg.evaluate(() => document.querySelector('#view').innerText.replace(/\s+/g, ' ').slice(0, 300));
    await pg.screenshot({ path: 'capturas/x-en-wiz0.png' });
    out.enWizAct = await pg.evaluate(() => [...document.querySelectorAll('#view [data-action]')].filter(b => b.offsetParent).map(b => b.dataset.action + ':' + b.innerText.trim().slice(0, 20)));
    out.err2 = pg._err;
    await ctx.close(); }
  console.log(JSON.stringify(out, null, 1));
  await br.close(); H.cerrar();
})();
