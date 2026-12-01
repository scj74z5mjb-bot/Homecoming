// Capturas de las dos propuestas (y de «como está» al agregar una deuda), por el camino real. Imprime posiciones (px de CSS) para los recortes de imagenes.sh.
// uso: node propuestas.js [todo|a|b|c|d|g|h]
const { chromium } = require('playwright'); const H = require('./h.js'), C = require('./camino.js');
const cual = process.argv[2] || 'todo', out = {};
const P = l => l === 'en'
  ? { per: { lang: 'en', name: 'Dani', debt: 2680000, pay: 121000, sal: 520000, day: 30, hw: 40 }, pr: { t: 'loan', n: 'Personal loan', bal: 1800000, unk: true, min: 62000, due: 5 }, ta: { t: 'card', n: 'Credit card', bal: 680000, unk: true, min: 34000, due: 20 }, re: { t: 'cuotas', n: 'Fridge', min: 25000, left: 8, due: 10 } }
  : { per: { lang: 'es', name: 'Dani', debt: 2680000, pay: 121000, sal: 520000, day: 30, hw: 40 }, pr: { t: 'loan', n: 'Préstamo personal', bal: 1800000, unk: true, min: 62000, due: 5 }, ta: { t: 'card', n: 'Tarjeta', bal: 680000, unk: true, min: 34000, due: 20 }, re: { t: 'cuotas', n: 'Refri', min: 25000, left: 8, due: 10 } };
const pos = (pg, sels) => pg.evaluate(ss => Object.fromEntries(ss.map(s => { const e = document.querySelector(s); if (!e || !e.offsetParent) return [s, null]; const r = e.getBoundingClientRect(); return [s, [Math.round(r.top + scrollY), Math.round(r.bottom + scrollY)]]; })), sels);
const fuera = pg => pg.evaluate(() => { const W = innerWidth, m = []; document.querySelectorAll('#view *, #sheetBody *').forEach(e => { if (!e.offsetParent) return; const r = e.getBoundingClientRect(); if (r.width && (r.right > W + 0.5 || r.left < -0.5)) m.push(e.tagName + '.' + String(e.className).slice(0, 30) + ' ' + Math.round(r.left) + '..' + Math.round(r.right)); }); return m.slice(0, 5); });
const suelta = pg => pg.evaluate(() => { if (document.activeElement) document.activeElement.blur(); });
const vista = pg => pg.evaluate(() => document.querySelector('#view').innerText.replace(/\s+/g, ' ').slice(0, 420));
const hoja = pg => pg.evaluate(() => { const b = document.getElementById('sheetBody'); return b && sheetOpen() ? b.innerText.replace(/\s+/g, ' ').slice(0, 420) : null; });
async function abre(br, w, th, l) { const [ctx, pg] = await H.nuevo(br, w, 956, { th, locale: l === 'en' ? 'en-US' : 'es-CR' }); await C.bienvenida(pg, P(l).per); await C.saltarRecorrido(pg); return [ctx, pg]; }
// después: Hoy, la hoja «Pagos de este mes» y Deudas
async function despues(pg, n) {
  await C.irA(pg, 'today'); out[n + '-hoy'] = await pg.evaluate(() => document.querySelector('.cr-franja').innerText.replace(/\s+/g, ' ')); await pg.screenshot({ path: `capturas/${n}-hoy.png` });
  if (await pg.evaluate(() => monthPayments().length > 1 && !!document.querySelector('#view [data-action="month"]'))) { await pg.click('#view [data-action="month"]'); await pg.waitForTimeout(1100); out[n + '-mes'] = await hoja(pg); out[n + '-mes-pos'] = await pos(pg, ['#sheetBody']); await pg.screenshot({ path: `capturas/${n}-mes.png` }); await pg.evaluate(() => closeSheet(true)); await pg.waitForTimeout(700); }
  await C.irA(pg, 'debts'); out[n + '-deudas'] = await vista(pg); out[n + '-deudas-pos'] = await pos(pg, ['#totalCard', '#planCard', '#splitCard']); await pg.screenshot({ path: `capturas/${n}-deudas.png` });
  // la tarjeta «Cuánto va a cada deuda este mes», a la vista
  if (await pg.evaluate(() => { const c = document.getElementById('splitCard'); if (!c) return false; scrollTo(0, c.getBoundingClientRect().top + scrollY - 96); return true; })) { await pg.waitForTimeout(500); out[n + '-reparto-pos'] = await pg.evaluate(() => { const r = document.getElementById('splitCard').getBoundingClientRect(); return [Math.round(r.top), Math.round(r.bottom)]; }); await pg.screenshot({ path: `capturas/${n}-reparto.png` }); await pg.evaluate(() => scrollTo(0, 0)); }
  out[n + '-saldos'] = await pg.evaluate(() => S.debts.map(d => [d.name, d.balance]));
}
// agregar la compra a cuotas desde Deudas, con la hoja «Nueva deuda»
async function agregar(pg, d, n, marcar) {
  await C.irA(pg, 'debts');
  await pg.evaluate(() => [...document.querySelectorAll('[data-action="edit"]')].find(b => !b.dataset.id).click()); await pg.waitForTimeout(1200);
  await pg.click('#dName'); await pg.keyboard.type(d.n); await pg.click('[data-action="dtype"][data-v="cuotas"]'); await pg.waitForTimeout(300);
  await pg.click('#dMin'); await pg.keyboard.type(String(d.min)); await pg.click('#dLeft'); await pg.keyboard.type(String(d.left)); await pg.fill('#dDue', String(d.due)); await pg.waitForTimeout(400);
  if (marcar && await pg.isVisible('#sdYa')) { await pg.click('#sdYa'); await pg.waitForTimeout(300); }
  await suelta(pg); out[n + '-hoja-llena'] = await hoja(pg); out[n + '-hoja-llena-pos'] = await pos(pg, ['#sheetBody', '#sdYaWrap']); out[n + '-hoja-llena-fuera'] = await fuera(pg); await pg.screenshot({ path: `capturas/${n}-hoja-llena.png` });
  await pg.click('[data-action="debt-save"]'); await pg.waitForTimeout(2200);
}
(async () => {
  await H.servir(); const br = await chromium.launch();
  // A · como está: plan con préstamo y tarjeta; después agrega la refri desde Deudas. Nadie pregunta.
  if (cual === 'a' || cual === 'todo') { const [ctx, pg] = await abre(br, 440, 'light', 'es'); const p = P('es');
    await C.plan(pg, [p.pr, p.ta]); await agregar(pg, p.re, 'c-ag'); await despues(pg, 'c-ag'); out.errA = pg._err; await ctx.close(); }
  // B · ordenada, tres deudas en Armá tu plan: el paso de la pregunta; marca el préstamo y la refri
  const pasoO = async (pg, n, p, marca) => { await suelta(pg); out[n + '-paso'] = await vista(pg); out[n + '-paso-pos'] = await pos(pg, ['.sd-paso h1', '.sd-paso .wz-rows', '.sd-sig']); out[n + '-paso-fuera'] = await fuera(pg);
    out[n + '-toques'] = await pg.evaluate(() => [...document.querySelectorAll('.sd-fila')].map(l => Math.round(l.getBoundingClientRect().height)));
    for (const x of marca) await pg.click(`.sd-fila[data-n="${x}"]`); await pg.waitForTimeout(300); await suelta(pg); await pg.mouse.move(5, 5); await pg.screenshot({ path: `capturas/${n}-paso.png` }); };
  if (cual === 'b' || cual === 'todo') { const [ctx, pg] = await abre(br, 440, 'light', 'es'); const p = P('es'); await H.capa(pg, 'o');
    await C.plan(pg, [p.pr, p.ta, p.re], { paso5: async pg => { await pasoO(pg, 'o-es', p, [p.pr.n, p.re.n]); await pg.click('.sd-sig'); await pg.waitForTimeout(1200); out['o-es-paso5'] = await vista(pg); await pg.screenshot({ path: 'capturas/o-es-paso5.png' }); } });
    await despues(pg, 'o-es'); out.errB = pg._err; await ctx.close(); }
  // C · ordenada, al guardar una deuda nueva en Deudas: la hoja de dos botones. En español y en inglés.
  for (const l of ['es', 'en']) if (cual === 'c' || cual === 'todo') { const [ctx, pg] = await abre(br, 440, 'light', l); const p = P(l); await H.capa(pg, 'o');
    await C.plan(pg, [p.pr, p.ta], { paso5: async pg => { await pasoO(pg, 'o2-' + l, p, [p.pr.n]); await pg.click('.sd-sig'); await pg.waitForTimeout(1200); } });
    await agregar(pg, p.re, 'o2-' + l); out['o2-' + l + '-pregunta'] = await hoja(pg); out['o2-' + l + '-pregunta-pos'] = await pos(pg, ['#sheetBody', '#sdSi', '#sdNo']); out['o2-' + l + '-pregunta-fuera'] = await fuera(pg); await pg.screenshot({ path: `capturas/o2-${l}-pregunta.png` });
    await pg.click('#sdSi'); await pg.waitForTimeout(1500); await despues(pg, 'o2-' + l); out['errC' + l] = pg._err; await ctx.close(); }
  // D · ordenada: de noche a 440 y de día a 320 (el paso con tres deudas y la hoja)
  for (const [w, th, n] of [[440, 'dark', 'o-noche'], [320, 'light', 'o-320']]) if (cual === 'd' || cual === 'todo') { const [ctx, pg] = await abre(br, w, th, 'es'); const p = P('es'); await H.capa(pg, 'o');
    await C.plan(pg, [p.pr, p.ta], { paso5: async pg => { await pasoO(pg, n + '2', p, [p.pr.n]); await pg.click('.sd-sig'); await pg.waitForTimeout(1200); } });
    await agregar(pg, p.re, n); out[n + '-pregunta-fuera'] = await fuera(pg); out[n + '-pregunta-pos'] = await pos(pg, ['#sheetBody']); await pg.screenshot({ path: `capturas/${n}-pregunta.png` }); await pg.click('#sdSi'); await pg.waitForTimeout(1500); await despues(pg, n); await ctx.close(); }
  for (const [w, th, n] of [[440, 'dark', 'o-noche'], [320, 'light', 'o-320'], [440, 'light', 'o-en']]) if (cual === 'd' || cual === 'todo') { const l = n === 'o-en' ? 'en' : 'es'; const [ctx, pg] = await abre(br, w, th, l); const p = P(l); await H.capa(pg, 'o');
    await C.plan(pg, [p.pr, p.ta, p.re], { hasta: 'paso5', paso5: async pg => { await pasoO(pg, n, p, [p.pr.n, p.re.n]); } }); await ctx.close(); }
  // G · arriesgada: la casilla junto al día. Tres deudas: préstamo (día 5, ya pasó), tarjeta (día 20, no sale) y compra a cuotas (día 10)
  const formR = n => async (pg, i, d) => { await pg.waitForTimeout(300); const sale = await pg.isVisible('#sdYa'); if (sale) { await pg.click('#sdYa'); await pg.waitForTimeout(300); } await suelta(pg);
    out[`${n}-form-${i}`] = { sale, casilla: sale ? await pg.evaluate(() => document.getElementById('sdYaWrap').innerText.replace(/\s+/g, ' ')) : null, cuo: await pg.evaluate(() => { const r = document.getElementById('wCuoR'); return r && r.offsetParent ? r.innerText : null; }), faltanL: await pg.evaluate(() => { const l = document.getElementById('wLeftL'); return l && l.offsetParent ? l.innerText : null; }), pos: await pos(pg, ['#wName', '#wType', '.two', '#sdYaWrap', '#wMinH', '#wCuoR', '[data-action="wiz-add"]']), fuera: await fuera(pg) };
    await pg.screenshot({ path: `capturas/${n}-form-${i}.png`, fullPage: true }); };
  if (cual === 'g' || cual === 'todo') { const [ctx, pg] = await abre(br, 440, 'light', 'es'); const p = P('es'); await H.capa(pg, 'r');
    await C.plan(pg, [p.pr, p.ta, p.re], { antes: formR('r-es') }); await despues(pg, 'r-es');
    // y en la hoja «Nueva deuda» de Deudas
    out.errG = pg._err; await ctx.close(); }
  for (const [w, th, l, n] of [[440, 'dark', 'es', 'r-noche'], [320, 'light', 'es', 'r-320'], [440, 'light', 'en', 'r-en']]) if (cual === 'h' || cual === 'todo') { const [ctx, pg] = await abre(br, w, th, l); const p = P(l); await H.capa(pg, 'r');
    await C.plan(pg, [p.pr, p.ta], { antes: formR(n) }); await agregar(pg, p.re, n, true); await despues(pg, n); await ctx.close(); }
  console.log(JSON.stringify(out, null, 1));
  await br.close(); H.cerrar();
})().catch(e => { console.log(JSON.stringify(out, null, 1)); console.error('FALLA', e); process.exit(1); });
