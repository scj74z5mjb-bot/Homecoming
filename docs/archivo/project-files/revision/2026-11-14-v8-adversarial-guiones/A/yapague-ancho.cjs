// «Ya pagué» (ejemplo base): ¿la hoja es más ancha que su caja? ¿se puede correr de lado? ¿qué elemento se sale?
const L = require('./lib.cjs');
(async () => { const br = await L.chromium.launch(); const out = [];
  for (const w of [320, 390, 440]) { const pg = await L.abrir(br, { w, h: { 320: 568, 390: 844, 440: 956 }[w], touch: true }); const snap = await L.sembrar(pg, 'base');
    for (const abrirDetalles of [false, true]) {
      await L.restaurar(pg, snap); await L.irTab(pg, 'today');
      await pg.evaluate(() => [...document.querySelectorAll('#view .pila [data-action=pay]')].find(e => e.checkVisibility()).click()); await pg.waitForTimeout(700);
      if (abrirDetalles) { await pg.evaluate(() => { const s = document.querySelector('#sheet details summary'); if (s) s.click(); }); await pg.waitForTimeout(500); }
      const r = await pg.evaluate(() => { const b = document.querySelector('#sheet.open #sheetBody') || document.querySelector('#sheet.open'); const cs = getComputedStyle(b);
        const br = b.getBoundingClientRect(); const fuera = [...b.querySelectorAll('*')].filter(e => { const r = e.getBoundingClientRect(); return r.width > 0 && e.checkVisibility() && r.right > br.right + 0.5; })
          .map(e => e.tagName + (e.id ? '#' + e.id : '') + '.' + String(e.className).split(' ')[0] + ' der=' + Math.round(e.getBoundingClientRect().right) + ' caja=' + Math.round(br.right));
        b.scrollLeft = 50; const sl = b.scrollLeft; b.scrollLeft = 0;
        return { sw: b.scrollWidth, cw: b.clientWidth, overflowX: cs.overflowX, seCorre: sl, fuera: fuera.slice(0, 6), detalles: !!document.querySelector('#sheet details[open]') }; });
      out.push({ w, abrirDetalles, ...r });
    }
    await pg._ctx.close(); }
  for (const o of out) console.log(JSON.stringify(o)); await br.close(); })();
