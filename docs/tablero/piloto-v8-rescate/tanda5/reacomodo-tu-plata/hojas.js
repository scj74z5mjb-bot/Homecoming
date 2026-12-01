// hojas.js · las hojas que la capa arma o completa: «Lo básico» (con y sin PRO) y «Gastos del año». Sale con 1 si algo falla.
// 9 anchos × día y noche × estados (base, gastos, pro, pro-gastos, pro-largo) × 2 propuestas; una página a la vez. Uso: node hojas.js [ancho]
const { chromium } = require('playwright'); const h = require('./h'); const fs = require('fs');
const { pegados } = require('/mnt/project-files/diseno/v8-piloto/espacio-lib.js');
const ANCHOS = process.argv[2] ? [+process.argv[2]] : [320, 360, 375, 390, 393, 402, 414, 430, 440];
const cuenta = {}, fallas = []; const ok = (r, b, q) => { cuenta[r] = cuenta[r] || { si: 0, total: 0 }; cuenta[r].total++; if (b) cuenta[r].si++; else fallas.push(r + ' · ' + q); };
(async () => {
  await h.servir(); const br = await chromium.launch();
  for (const w of ANCHOS) for (const prop of ['una-cuenta', 'mes-en-barra']) {
    const ctx = await br.newContext({ viewport: { width: w, height: 1300 }, deviceScaleFactor: 1, locale: 'es-CR', timezoneId: 'America/Costa_Rica', serviceWorkers: 'block', reducedMotion: 'reduce' });
    const pg = await ctx.newPage(); pg._err = []; pg.on('pageerror', e => pg._err.push(String(e))); pg.on('console', m => { if (m.type() === 'error') pg._err.push(m.text()); });
    await pg.clock.setFixedTime(new Date('2026-11-11T10:00:00-06:00')); await pg.goto('http://127.0.0.1:8141/index.html'); await pg.waitForTimeout(2000);
    await h.estado(pg, 'base', 'light'); await h.capa(pg, prop);
    for (const th of ['light', 'dark']) for (const [st, abre, nom] of [['base', '#payOrder [data-action=ess]', 'basico'], ['gastos', '#payOrder [data-action=ess]', 'basico'], ['pro', '#payOrder [data-action=ess]', 'basico'], ['pro-gastos', '#payOrder [data-action=ess]', 'basico'], ['pro-largo', '#payOrder [data-action=ess]', 'basico'], ['base', '#payOrder [data-scroll=yearlyCard]', 'anual']]) {
      const id = `${prop}·${nom}·${st}·${th}·${w}`;
      await h.estado(pg, st, th); await pg.evaluate(() => { tab = 'savings'; render(); scrollTo(0, 0); }); await pg.waitForTimeout(200);
      await pg.locator(abre).first().click(); await pg.waitForTimeout(700);
      await pg.evaluate(() => { const f = document.activeElement; if (f && f.blur) f.blur(); });
      // lo que la capa agrega o arma: filas clonadas, barra por grupo, cajita y «+ Agregar»
      const sel = '#sheetBody .reac-rows, #sheetBody .reac-mes, #sheetBody .reac-yr, #sheetBody .reac-yr-add';
      const r = await pg.evaluate(sel => { const W = innerWidth, o = { fuera: [], toque: [] }; const sh = document.getElementById('sheet');
        for (const e of document.querySelectorAll(sel)) { for (const x of [e, ...e.querySelectorAll('*')]) { if (!x.checkVisibility()) continue; const q = x.getBoundingClientRect(); if (q.width < 1) continue; if (q.right > W + 0.5 || q.left < -0.5) o.fuera.push((x.className || x.tagName) + ' ' + q.left.toFixed(0) + '→' + q.right.toFixed(0)); if ((x.matches('button,[data-reac-src]')) && (q.width < 43.5 || q.height < 43.5)) o.toque.push((x.className || x.tagName) + ' ' + q.width.toFixed(1) + '×' + q.height.toFixed(1)); } }
        return o; }, sel);
      ok('hojas-fuera', !r.fuera.length, id + ' ' + r.fuera.slice(0, 3).join(' | '));
      ok('hojas-toques-44', !r.toque.length, id + ' ' + r.toque.slice(0, 4).join(' | '));
      // espacio: toda la hoja (arriba y deslizada hasta abajo); permitido exacto: segmentos de la barra a 2 px
      let pares = [];
      for (const pos of ['arriba', 'abajo']) { if (pos === 'abajo') { await pg.evaluate(() => { const s = document.getElementById('sheet'); s.scrollTop = s.scrollHeight; }); await pg.waitForTimeout(150); }
        const e = await pg.evaluate(pegados, { raiz: '#sheet.open', min: 8 }); pares.push(...e.pares.filter(p => !(/reac-seg/.test(p.a) && /reac-seg/.test(p.b) && p.clase === 'pegado' && Math.abs(p.px - 2) < 0.6)).map(p => `${pos}: ${p.clase} ${p.a} / ${p.b} ${p.px}px`)); }
      ok('hojas-espacio-8px', !pares.length, id + ' ' + [...new Set(pares)].slice(0, 4).join(' | '));
      await pg.evaluate(() => closeSheet(true)); await pg.waitForTimeout(250);
    }
    ok('hojas-consola', !pg._err.length, `${prop}·${w} ` + pg._err.join(' | ')); await ctx.close();
  }
  await br.close(); h.cerrar();
  for (const [k, v] of Object.entries(cuenta)) console.log(`${k.padEnd(20)} ${v.si} de ${v.total}`);
  const pr = {}; fallas.forEach(f => { const r = f.split(' · ')[0]; (pr[r] = pr[r] || []).push(f); }); for (const [r, l] of Object.entries(pr)) { console.log(`-- ${r}: ${l.length}`); l.slice(0, 8).forEach(x => console.log('  ' + x.slice(0, 330))); }
  fs.writeFileSync(__dirname + '/datos/hojas' + (process.argv[2] ? '-' + process.argv[2] : '') + '.json', JSON.stringify({ cuenta, fallas }, null, 1));
  process.exit(fallas.length ? 1 : 0);
})();
