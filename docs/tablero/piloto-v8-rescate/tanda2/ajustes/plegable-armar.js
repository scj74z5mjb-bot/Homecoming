// Ajustes plegable · capturas de la forma de entrada (solo «Tus números» abierto) en los 9 anchos, de día y de noche, estado normal; alto de la ventana y alto completo.
// Salida: capturas-plegable/plegable-entrada-<ancho>-<dia|noche>.png (la ventana del teléfono) y …-completo.png (todo el alto). Uso: HC_PUERTO=8127 bash ./con-servidor-p.sh node tanda2/ajustes/plegable-armar.js
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'); const P = require('./plegable-comun'); const C = P.C;
const OUT = path.join(__dirname, 'capturas-plegable'); fs.mkdirSync(OUT, { recursive: true });
(async () => { const br = await chromium.launch(); const filas = [];
  for (const th of ['light', 'dark']) for (const [w, h] of C.ANCHOS) {
    const [ctx, pg] = await P.abrir(br, w, h, th, 'plegable', 'normal'); const n = `${w}-${th === 'light' ? 'dia' : 'noche'}`;
    const r = await pg.evaluate(() => ({ forma: [...document.querySelectorAll('#view .aj-cab')].map(b => b.getAttribute('aria-expanded') === 'true' ? 1 : 0).join(''), fin: Math.round(document.querySelector('#view .set-scr').getBoundingClientRect().bottom + scrollY + 24), sw: document.documentElement.scrollWidth }));
    await pg.screenshot({ path: path.join(OUT, `plegable-entrada-${n}.png`) });
    await pg.screenshot({ path: path.join(OUT, `plegable-entrada-${n}-completo.png`), fullPage: true });
    filas.push({ caso: n, ventana: h, ...r, cabe: r.fin <= h, errores: pg._err }); console.log(n, JSON.stringify(filas[filas.length - 1])); await ctx.close(); }
  fs.writeFileSync(path.join(__dirname, 'datos', 'plegable-armar.json'), JSON.stringify(filas, null, 1)); await br.close();
  const mal = filas.filter(f => f.forma !== '1000' || f.sw > +f.caso.split('-')[0] || f.errores.length); if (mal.length) { console.log('FALLA', JSON.stringify(mal)); process.exit(1); } console.log(`PASA: ${filas.length} de ${filas.length}`); })();
