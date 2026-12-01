// Encargo 5: vuelve a capturar Hoy a 440 con el lugar.css de ahora (albaricoque y tinta, día y noche), mismo encuadre que armar.js / circulo.js (alto completo).
// Mide la caja de la barra con el arreglo y con data-lugar-pildora=vieja (como estaba en las capturas viejas). Uso: HC_PUERTO=8130 bash ./con-servidor-p.sh node tanda3/anotar-lugar/cuatro.js
const { chromium } = require('playwright'); const path = require('path'); const C = require('./comun'); const O = path.join(__dirname, 'capturas');
const caja = pg => pg.evaluate(() => { const r = document.querySelector('nav.tabs').getBoundingClientRect(); return { y: +r.top.toFixed(1), abajo: +r.bottom.toFixed(1), alto: +r.height.toFixed(1), x: +r.left.toFixed(1), ancho: +r.width.toFixed(1), pagina: document.documentElement.scrollHeight }; });
(async () => { const br = await chromium.launch();
  for (const [nom, o] of [['barra', {}], ['barra-tinta', { circulo: 'tinta' }]]) for (const th of ['light', 'dark']) {
    const [ctx, pg] = await C.abrir(br, 440, 956, th, 'barra', 'normal', o); await C.pestana(pg, 'today');
    const H = await pg.evaluate(() => document.documentElement.scrollHeight); await pg.setViewportSize({ width: 440, height: Math.min(H, 8000) }); await pg.evaluate(() => dispatchEvent(new Event('resize'))); await pg.waitForTimeout(500);
    const ahora = await caja(pg); const f = `${nom}-hoy-440-${th === 'light' ? 'dia' : 'noche'}.png`; await pg.screenshot({ path: path.join(O, f) });
    await pg.evaluate(() => document.documentElement.dataset.lugarPildora = 'vieja'); await pg.waitForTimeout(300); const antes = await caja(pg);
    console.log(f, 'ahora', JSON.stringify(ahora), '· como antes del arreglo', JSON.stringify(antes), pg._err.length ? 'ERRORES ' + JSON.stringify(pg._err) : '');
    await ctx.close(); }
  await br.close(); })();
