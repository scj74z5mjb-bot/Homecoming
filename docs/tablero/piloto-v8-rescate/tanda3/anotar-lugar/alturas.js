// Encargo 6: alto de la barra con círculo (albaricoque) y sin círculo en los 9 anchos, y ancho del círculo, en español y en inglés (Hoy, de día, estado normal).
// Uso: HC_PUERTO=8130 bash ./con-servidor-p.sh node tanda3/anotar-lugar/alturas.js   → stdout (guardado en datos/alturas-0830.txt)
const { chromium } = require('playwright'); const C = require('./comun');
(async () => { const br = await chromium.launch(); const T = {};
  for (const [nom, o] of [['con círculo (albaricoque)', {}], ['con círculo (tinta)', { circulo: 'tinta' }], ['sin círculo', { circulo: 'sin' }]]) { const [ctx, pg] = await C.abrir(br, 390, 844, 'light', 'barra', 'normal', o);
    for (const l of ['es', 'en']) { await C.idioma(pg, l);
      for (const [w, h] of C.ANCHOS) { await pg.setViewportSize({ width: w, height: h }); await pg.evaluate(() => render()); await pg.waitForTimeout(400); await C.pestana(pg, 'today');
        const m = await pg.evaluate(() => { const n = document.querySelector('nav.tabs').getBoundingClientRect(), c = document.querySelector('nav .lg-circ').getBoundingClientRect(); return { alto: +n.height.toFixed(1), circ: +c.width.toFixed(1) }; });
        T[`${nom}|${l}|${w}`] = m; } }
    if (pg._err.length) console.log(nom, 'ERRORES', JSON.stringify(pg._err)); await ctx.close(); }
  await br.close();
  for (const nom of ['con círculo (albaricoque)', 'con círculo (tinta)', 'sin círculo']) for (const l of ['es', 'en']) console.log(`${nom} ${l}: ` + C.ANCHOS.map(([w]) => `${w}: barra ${T[`${nom}|${l}|${w}`].alto}, círculo ${T[`${nom}|${l}|${w}`].circ}`).join(' · '));
})();
