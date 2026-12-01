// Capturas de «como está» y de las cuatro propuestas, por el camino real. Imprime las posiciones (px de CSS) para los recortes de imagenes.sh.
// uso: node propuestas.js [a|b|todo]
const { chromium } = require('playwright'); const H = require('./h.js'), C = require('./camino.js');
const ES = { lang: 'es', name: 'Dani', debt: 2480000, pay: 74000, sal: 520000, day: 30, hw: 40 };   // tarjeta ₡680,000 + préstamo ₡1,800,000; le llegan ₡520,000
const EN = { lang: 'en', name: 'Jordan', debt: 5632000, pay: 190000, sal: 1428000, day: 1, hw: 40 };
const cual = process.argv[2] || 'todo', out = {};
const pos = (pg, sels) => pg.evaluate(ss => Object.fromEntries(ss.map(s => { const e = document.querySelector(s); if (!e) return [s, null]; const r = e.getBoundingClientRect(); return [s, [Math.round(r.top + scrollY), Math.round(r.bottom + scrollY)]]; })), sels);
const fuera = pg => pg.evaluate(() => { const W = innerWidth, m = []; document.querySelectorAll('#view *, #sheet *').forEach(e => { if (!e.offsetParent) return; const r = e.getBoundingClientRect(); if (r.width && (r.right > W + 0.5 || r.left < -0.5)) m.push(e.tagName + '.' + String(e.className).slice(0, 30) + ' ' + Math.round(r.left) + '..' + Math.round(r.right)); }); return m.slice(0, 6); });
async function hoy(br, d, w, th, prop, nombre) {
  const [ctx, pg] = await H.nuevo(br, w, 956, { th, locale: d.lang === 'en' ? 'en-US' : 'es-CR' });
  await C.bienvenida(pg, d); await C.saltarRecorrido(pg);
  if (!prop && w === 440 && th !== 'dark' && d.lang === 'es') { await pg.click('#hoursCard'); await pg.waitForTimeout(900); out.huellaHorasHoy = await pg.evaluate(() => [sheetOpen(), [...document.querySelectorAll('h1,h2,h3')].filter(x => x.offsetParent && !x.closest('#view')).map(x => x.innerText.trim()).join(' | ')]); await pg.evaluate(() => closeSheet(true)); await pg.waitForTimeout(600);
    out.ics = await pg.evaluate(() => (remindersICS() || '').split(/\r?\n/).filter(l => /RRULE|SUMMARY/.test(l)).slice(0, 2)); }
  if (prop) await H.capa(pg, prop);
  out[nombre] = { tema: await pg.evaluate(() => (typeof isDark === 'function' ? isDark() : null)), franja: await pg.evaluate(() => document.querySelector('.cr-franja').innerText.replace(/\s+/g, ' ')), pos: await pos(pg, ['.cr-franja', '#hoyCajitas', '#stepsCard']), fuera: await fuera(pg), err: pg._err };
  await pg.screenshot({ path: `capturas/${nombre}.png` });
  if (prop === 'a1' && w === 440 && th !== 'dark' && d.lang === 'es') { // Deudas con la misma regla
    await pg.click('[data-action="tab"][data-tab="debts"]'); await pg.waitForTimeout(1200); await C.saltarRecorrido(pg); await pg.evaluate(() => pnAplica()); await pg.waitForTimeout(300);
    out[nombre].deudasFila = await pg.evaluate(() => (document.querySelector('#view .row-btn') || document.querySelector('#view .dcar-card') || {}).innerText.replace(/\s+/g, ' '));
    await pg.screenshot({ path: `capturas/${nombre.replace('hoy', 'deudas')}.png` });
  }
  if (prop === 'a2' && w === 440 && th !== 'dark' && d.lang === 'es') { // los toques de la propuesta abren lo mismo que hoy
    await pg.click('.pn-horas'); await pg.waitForTimeout(900); const h1 = await pg.evaluate(() => [sheetOpen(), [...document.querySelectorAll('h1,h2,h3')].filter(x => x.offsetParent && !x.closest('#view')).map(x => x.innerText.trim()).join(' | ')]); await pg.evaluate(() => closeSheet(true)); await pg.waitForTimeout(600);
    await pg.click('.pn-a2 .btn'); await pg.waitForTimeout(1200); const h2 = await pg.evaluate(() => document.querySelector('#view').innerText.replace(/\s+/g, ' ').slice(0, 60));
    out[nombre].toques = { horas: h1, plan: h2 };
  }
  await ctx.close();
}
// Armá tu plan, paso 1, en inglés: la tarjeta de EE. UU. que Jordan piensa en dólares
async function wiz(br, w, th, prop, nombre, d = EN) {
  const [ctx, pg] = await H.nuevo(br, w, 956, { th, locale: d.lang === 'en' ? 'en-US' : 'es-CR' });
  if (prop) await H.capa(pg, prop);
  await C.bienvenida(pg, d, 'q1-escrito'); await pg.waitForTimeout(500);
  out[nombre + '-q1'] = { label: await pg.evaluate(() => document.querySelector('label[for=onbIn]').innerText), valor: await pg.inputValue('#onbIn'), pos: await pos(pg, ['.bv-bloque', '[data-action="onb-next"]']), fuera: await fuera(pg) };
  await pg.screenshot({ path: `capturas/${nombre}-bienvenida-q1.png` });
  if (prop === 'b2') { // la puerta: abre la hoja «Moneda» que ya existe
    await pg.click('.pn-puerta'); await pg.waitForTimeout(1000);
    out[nombre + '-hoja'] = { txt: await pg.evaluate(() => { const s = document.querySelector('#sheet'); return s ? s.innerText.replace(/\s+/g, ' ') : null; }), pos: await pos(pg, ['#sheet']) };
    await pg.screenshot({ path: `capturas/${nombre}-bienvenida-moneda.png` });
    await pg.click('[data-action="currency"][data-c="$"]'); await pg.waitForTimeout(800);
    await pg.screenshot({ path: `capturas/${nombre}-bienvenida-moneda-dolar.png` });
    out[nombre + '-dolar'] = { cur: await pg.evaluate(() => S.cur), valor: await pg.inputValue('#onbIn').catch(() => null), hoja: await pg.evaluate(() => !!document.querySelector('#sheet.open, .sheet.open')) };
    await pg.click('[data-action="currency"][data-c="₡"]'); await pg.waitForTimeout(500); await pg.evaluate(() => closeSheet(true)); await pg.waitForTimeout(700);
    await pg.screenshot({ path: `capturas/${nombre}-bienvenida-vuelta.png` });
    out[nombre + '-vuelta'] = { valor: await pg.inputValue('#onbIn').catch(() => null) };
    const v = await pg.inputValue('#onbIn'); if (!v) { await pg.click('#onbIn'); await pg.keyboard.type(String(d.debt)); }
  }
  // seguir la bienvenida desde el paso 1 ya escrito
  await pg.click('[data-action="onb-next"]'); await pg.waitForTimeout(900);
  await pg.click('#onbIn'); await pg.keyboard.type(String(d.pay)); await pg.click('[data-action="onb-next"]'); await pg.waitForTimeout(900);
  await pg.click('#onbIn'); await pg.keyboard.type(String(d.sal)); await pg.click('#onbDay'); await pg.keyboard.type(String(d.day));
  await pg.screenshot({ path: `capturas/${nombre}-bienvenida-q3.png` });
  out[nombre + '-q3'] = { fuera: await fuera(pg), filas: await pg.evaluate(() => [...document.querySelectorAll('.onb-two > div')].map(x => { const i = x.querySelector('input'), r = (i.closest('.pn-amt') || i).getBoundingClientRect(); return [Math.round(r.top), Math.round(r.height)]; })) };
  await pg.click('[data-action="onb-next"]'); await pg.waitForTimeout(900);
  await pg.click('[data-action="onb-hw"][data-h="40"]'); await pg.waitForTimeout(300); await pg.click('[data-action="onb-next"]'); await pg.waitForTimeout(1500);
  await pg.click('#view [data-action="onb-finish"]'); await pg.waitForTimeout(2500); await C.saltarRecorrido(pg);
  await pg.click('#stepsCard .step'); await pg.waitForTimeout(1500);
  await pg.click('[data-action="wiz-next"]'); await pg.waitForTimeout(1200);
  await pg.click('#wName'); await pg.keyboard.type(d.lang === 'en' ? 'Credit card' : 'Tarjeta');
  const T = d.lang === 'en' ? ['3200', '24', '95', '3'] : ['680000', '36', '34000', '20']; // en inglés, lo que Jordan escribe pensando en dólares; en español, la tarjeta de ₡680,000
  await pg.click('#wBal'); await pg.keyboard.type(T[0]);
  await pg.click('#wApr'); await pg.keyboard.type(T[1]);
  await pg.click('#wMin'); await pg.keyboard.type(T[2]);
  await pg.click('#wDue'); await pg.keyboard.type(T[3]);
  await pg.click('#wBal'); await pg.waitForTimeout(400);
  out[nombre + '-campo'] = { valor: await pg.inputValue('#wBal'), label: await pg.evaluate(() => document.querySelector('label[for=wBal]').innerText), pos: await pos(pg, ['#wBalWrap', '#wName', '#wAprWrap', '#wMinH', '.two']), scroll: await pg.evaluate(() => scrollY), fuera: await fuera(pg), filas: await pg.evaluate(() => [...document.querySelectorAll('#view .two > div')].filter(x => x.offsetParent).map(x => { const i = x.querySelector('input'), r = (i.closest('.pn-amt') || i).getBoundingClientRect(); return [i.id, Math.round(r.top), Math.round(r.height)]; })) };
  await pg.screenshot({ path: `capturas/${nombre}-plan-campo.png`, fullPage: true });
  await pg.click('[data-action="wiz-add"]'); await pg.waitForTimeout(1200);
  out[nombre + '-guardado'] = { txt: await pg.evaluate(() => document.querySelector('#view').innerText.replace(/\s+/g, ' ').slice(0, 220)), deuda: await pg.evaluate(() => wiz.debts.map(d => [d.name, d.balance, d.min, d.due])), err: pg._err };
  await pg.evaluate(() => scrollTo(0, 0)); await pg.waitForTimeout(300);
  await pg.screenshot({ path: `capturas/${nombre}-plan-guardado.png` });
  await ctx.close();
}
(async () => {
  await H.servir(); const br = await chromium.launch();
  if (cual === 'a' || cual === 'todo') {
    await hoy(br, ES, 440, 'light', null, 'c-a-es-hoy');
    await hoy(br, EN, 440, 'light', null, 'c-a-en-hoy');
    await hoy(br, ES, 440, 'light', 'a1', 'p-a1-es-hoy');
    await hoy(br, ES, 440, 'light', 'a2', 'p-a2-es-hoy');
  }
  if (cual === 'a-rec' || cual === 'todo') {
    for (const p of ['a1', 'a2']) { await hoy(br, ES, 440, 'dark', p, `p-${p}-es-hoy-noche`); await hoy(br, ES, 320, 'light', p, `p-${p}-es-hoy-320`); await hoy(br, EN, 440, 'light', p, `p-${p}-en-hoy`); }
    await hoy(br, ES, 440, 'dark', null, 'c-a-es-hoy-noche');
  }
  if (cual === 'b' || cual === 'todo') {
    await wiz(br, 440, 'light', null, 'c-b-en');
    await wiz(br, 440, 'light', 'b1', 'p-b1-en');
    await wiz(br, 440, 'light', 'b2', 'p-b2-en');
  }
  if (cual === 'b-rec' || cual === 'todo') {
    for (const p of ['b1', 'b2']) { await wiz(br, 440, 'dark', p, `p-${p}-en-noche`); await wiz(br, 320, 'light', p, `p-${p}-es-320`, ES); await wiz(br, 440, 'light', p, `p-${p}-es`, ES); }
  }
  console.log(JSON.stringify(out, null, 1));
  await br.close(); H.cerrar();
})().catch(e => { console.error('FALLA', e); process.exit(1); });
