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
      total++; if (!mal.length && ancho <= w) bien++; else malos.push({ w, theme, lang, pantalla, mal: mal.slice(0, 2), ancho });
    }
    await ctx.close();
  }
  await browser.close(); console.log(JSON.stringify(malos.slice(0, 12), null, 2)); console.log(`${bien} de ${total} pantallas sin separador colgado ni desborde`);
  process.exitCode = bien === total ? 0 : 1;
})().catch(e => { console.error(e); process.exit(1); });
