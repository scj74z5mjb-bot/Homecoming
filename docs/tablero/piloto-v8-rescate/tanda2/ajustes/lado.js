// Ajustes agrupado · recortes para «Antes | Vidrio, solo estilo | Vidrio, agrupado», a 440 y 320, de día y de noche, estado normal.
// Cada lado con su propia caja (lado/<nombre>.json, px de CSS: [x, y, ancho, alto]): la pantalla entera, desde arriba (con el logo) hasta 24 px
// debajo de lo último de Ajustes. No hay barras de iPhone (es Chromium). También la segunda pantalla («Más» / «Datos de ejemplo»), alto completo.
// Uso: HC_PUERTO=8127 bash ./con-servidor-p.sh node tanda2/ajustes/lado.js
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'); const C = require('./comun');
const OUT = path.join(__dirname, 'lado'); fs.mkdirSync(OUT, { recursive: true });
const NOM = { app: 'antes', estilo: 'vidrio-solo-estilo', agrupado: 'vidrio-agrupado' };
(async () => { const br = await chromium.launch();
  for (const [w, h] of [[440, 956], [320, 568]]) for (const th of ['light', 'dark']) for (const v of C.VERSIONES) {
    const n = `${NOM[v]}-${w}-${th === 'light' ? 'dia' : 'noche'}`; const [ctx, pg] = await C.abrir(br, w, h, th, v);
    const alto = await C.altoCompleto(pg); await pg.setViewportSize({ width: w, height: Math.max(h, alto) }); await pg.waitForTimeout(600);
    const caja = await pg.evaluate(() => { const s = document.querySelector('#view .set-scr').getBoundingClientRect(); return [0, 0, innerWidth, Math.ceil(s.bottom + 24)]; });
    await pg.screenshot({ path: path.join(OUT, n + '.png'), clip: { x: caja[0], y: caja[1], width: caja[2], height: caja[3] } });
    fs.writeFileSync(path.join(OUT, n + '.json'), JSON.stringify({ caja, nota: 'px de CSS; captura a 2x; la imagen ya está recortada a esta caja' }));
    await pg.setViewportSize({ width: w, height: h }); await pg.waitForTimeout(400); await C.segunda(pg);
    const a2 = await C.altoCompleto(pg, 'sheet'); await pg.setViewportSize({ width: w, height: Math.max(h, a2) }); await pg.waitForTimeout(700);
    const caja2 = await pg.evaluate(() => { const b = document.querySelector('#sheetBody'); const hijos = [...b.children].filter(e => e.getBoundingClientRect().height); const fin = Math.max(...hijos.map(e => e.getBoundingClientRect().bottom)); return [0, 0, innerWidth, Math.ceil(Math.min(innerHeight, fin + 24))]; });
    await pg.screenshot({ path: path.join(OUT, n + '-segunda.png'), clip: { x: caja2[0], y: caja2[1], width: caja2[2], height: caja2[3] } });
    fs.writeFileSync(path.join(OUT, n + '-segunda.json'), JSON.stringify({ caja: caja2, pantalla: v === 'agrupado' ? 'Datos de ejemplo' : 'Más' }));
    console.log(n, caja, caja2, 'errores', pg._err.length); await ctx.close(); }
  await br.close(); })();
