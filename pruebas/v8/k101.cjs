const { chromium } = require('playwright');
const path = require('path');
const APP = process.env.APP || path.join(__dirname, '../../app/index.html');
const lineas = () => [...document.querySelectorAll('#view small, #sheet small')].filter(sm => {
  const r = sm.getBoundingClientRect(), c = getComputedStyle(sm);
  return r.width && r.height && c.display !== 'none' && c.visibility !== 'hidden' && sm.textContent.includes('·');
}).flatMap(sm => {
  const walker = document.createTreeWalker(sm, NodeFilter.SHOW_TEXT);
  const chars = [];
  while (walker.nextNode()) {
    const n = walker.currentNode;
    let visible = true;
    for (let e = n.parentElement; e && e !== sm; e = e.parentElement) {
      const c = getComputedStyle(e); if (c.display === 'none' || c.visibility === 'hidden') { visible = false; break; }
    }
    if (!visible) continue;
    for (let i = 0; i < n.nodeValue.length; i++) {
      const r = document.createRange(); r.setStart(n, i); r.setEnd(n, i + 1);
      const box = r.getClientRects()[0]; if (box && box.width) chars.push({ top: Math.round(box.top), ch: n.nodeValue[i] });
    }
  }
  const rows = {}; chars.forEach(x => (rows[x.top] = rows[x.top] || []).push(x.ch));
  return Object.values(rows).map(a => a.join('').trim()).filter(Boolean).map(s => ({ pantalla: document.querySelector('#view h1')?.textContent, renglon: s }));
});
const ESTADOS = ['base', 'cards', 'cuotas', 'house', 'small', 'split', 'tight', 'una-Celular', 'una-Refri', 'una-Zapatos', 'una-Lentes', 'plegado'];
const ARMAR = ([e, lang]) => {
  if (e.startsWith('una-')) { loadDemo('cuotas'); const ks = { Celular: 'k2', Refri: 'k3', Zapatos: 'k4', Lentes: 'k5' }; const id = ks[e.slice(4)];
    S.debts = S.debts.filter(d => d.type !== 'cuotas' || d.id === id); S.budget = S.debts.reduce((a, d) => a + d.min, 0) + 30000; }
  else if (e === 'plegado') { loadDemo('cards'); const base = S.debts.filter(d => d.balance > .005); let i = 1;
    while (S.debts.filter(d => d.balance > .005).length < 8) { const o = base[(i - 1) % base.length]; S.debts.push({ ...o, id: 'x' + i, name: 'Préstamo extra ' + i, balance: 90000 + 15000 * i, min: 9000 + 1000 * i }); i++; }
    S.budget = S.debts.reduce((a, d) => a + d.min, 0) + 30000; }
  else loadDemo(e);
  S.theme = 'light'; S.lang = lang; S.toured = true; save(true); applyTheme(); tab = 'debts'; render(); };
const porLugar = {};
const anotar = (lugar, datos, mal) => { const x = porLugar[lugar] = porLugar[lugar] || { pantallas: 0, renglones: 0, colgados: 0 }; x.pantallas++; x.renglones += datos.length; x.colgados += mal.length; };
(async () => {
  const browser = await chromium.launch({ executablePath: process.env.CHROME || undefined });
  let bien = 0, total = 0; const malos = [];
  for (const w of [440, 390, 360, 320]) for (const theme of ['light', 'dark']) for (const lang of ['es', 'en']) {
    const ctx = await browser.newContext({ viewport: { width: w, height: 956 }, serviceWorkers: 'block', reducedMotion: 'reduce' });
    const pg = await ctx.newPage(); await pg.clock.install({time:new Date('2026-11-11T10:00:00-06:00')}); await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof loadDemo === 'function');
    await pg.evaluate(([theme, lang]) => { loadDemo('base'); if(S.debts[1])S.debts[1].name='Préstamo Popular'; S.theme = theme; S.lang = lang; S.toured = true; save(true); applyTheme(); tab = 'debts'; render(); }, [theme, lang]);
    if (process.env.MUTANTE) await pg.addStyleTag({ content: 'small>.pt{display:inline!important}' });
    await pg.waitForTimeout(200);
    for (const pantalla of ['deudas', 'hoy-pagos']) {
      if (pantalla === 'hoy-pagos') {
        await pg.evaluate(() => { closeSheet(true); tab = 'today'; render(); }); await pg.waitForTimeout(80);
        const b = pg.locator('[data-action="month"]').first(); if (await b.count()) await b.click(); else continue;
        await pg.waitForTimeout(100);
      }
      const datos = await pg.evaluate(lineas); const ancho = await pg.evaluate(() => document.documentElement.scrollWidth);
      const mal = datos.filter(x => x.renglon.startsWith('·') || x.renglon.endsWith('·'));
      anotar(pantalla, datos, mal);
      total++; if (!mal.length && ancho <= w) bien++; else malos.push({ w, theme, lang, pantalla, mal: mal.slice(0, 2), ancho });
    }
    await ctx.close();
  }
  // Los estados de la sonda de Revisión agregan «Ver las otras» y «Tus cuotas», sin quitar las 32 mediciones originales
  for (const estado of ESTADOS) for (const w of [440, 390, 360, 320]) for (const lang of ['es', 'en']) {
    const ctx = await browser.newContext({ viewport: { width: w, height: 956 }, serviceWorkers: 'block', reducedMotion: 'reduce' });
    const pg = await ctx.newPage(); await pg.clock.install({ time: new Date('2026-11-11T10:00:00-06:00') }); await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof loadDemo === 'function');
    await pg.evaluate(ARMAR, [estado, lang]); await pg.waitForTimeout(300);
    const mira = async lugar => {
      const datos = await pg.evaluate(lineas); const ancho = await pg.evaluate(() => document.documentElement.scrollWidth);
      const mal = datos.filter(x => x.renglon.startsWith('·') || x.renglon.endsWith('·'));
      anotar(lugar, datos, mal); total++; if (!mal.length && ancho <= w) bien++;
      for (const x of mal.slice(0, 2)) malos.push({ estado, w, lang, pantalla: lugar, mal: [x.renglon], ancho });
    };
    await mira('deudas');
    const otras = pg.locator('#view .rc-ruta .rc-pliegue'); if (await otras.count()) { await otras.first().click(); await pg.waitForTimeout(250); await mira('deudas-ver-las-otras'); }
    await pg.evaluate(() => { closeSheet(true); tab = 'today'; render(); }); await pg.waitForTimeout(100);
    const mes = pg.locator('[data-action="month"]').first(); if (await mes.count()) { await mes.click(); await pg.waitForTimeout(200); await mira('pagos-de-este-mes'); }
    if (await pg.evaluate(() => S.debts.some(d => d.type === 'cuotas'))) { await pg.evaluate(() => { closeSheet(true); shCuotas(); }); await pg.waitForTimeout(200); await mira('tus-cuotas'); }
    await ctx.close();
  }
  await browser.close(); console.log('K101 por lugar: ' + JSON.stringify(porLugar)); console.log(JSON.stringify(malos.slice(0, 12), null, 2)); console.log(`${bien} de ${total} pantallas sin separador colgado ni desborde`);
  process.exitCode = bien === total ? 0 : 1;
})().catch(e => { console.error(e); process.exit(1); });
