// Hilo de diseño, 13 nov: capturas de EJEMPLO de Ajustes agrupado con grupos que se abren y se cierran. Solo captura; no es prueba.
// Uso: HC_PUERTO=8127 SALIDA=<carpeta> bash ./con-servidor-p.sh node tanda2/ajustes/plegable-captura.js
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'); const C = require('./comun');
const ESTADOS = { cerrados: [], numeros: ['num'], app: ['app'], abiertos: ['num', 'app', 'datos', 'ayuda'] };
(async () => { const br = await chromium.launch();
  for (const [w, h] of [[440, 956], [320, 568]]) for (const th of ['light', 'dark']) for (const [nom, ab] of Object.entries(ESTADOS)) {
    if (th === 'dark' && nom !== 'numeros') continue; if (w === 320 && nom !== 'numeros' && nom !== 'cerrados') continue;
    const [ctx, pg] = await C.abrir(br, w, h, th, 'agrupado', 'normal');
    await pg.addStyleTag({ content: fs.readFileSync(path.join(__dirname, 'plegable.css'), 'utf8') });
    await pg.evaluate(a => { window.AJ_ABIERTOS = a; }, ab);
    await pg.addScriptTag({ content: fs.readFileSync(path.join(__dirname, 'plegable.js'), 'utf8') }); await pg.waitForTimeout(500);
    const r = await pg.evaluate(() => { const u = [...document.querySelectorAll('#view .set-scr *')].filter(e => e.getBoundingClientRect().height > 0); const fin = Math.max(...u.map(e => e.getBoundingClientRect().bottom)) + scrollY;
      return { fin: Math.round(fin), cab: [...document.querySelectorAll('#view .aj-cab')].map(b => [b.textContent, b.getAttribute('aria-expanded'), Math.round(b.getBoundingClientRect().height)]), sw: document.documentElement.scrollWidth }; });
    const alto = Math.max(h, r.fin + 24); await pg.setViewportSize({ width: w, height: alto }); await pg.waitForTimeout(500);
    await pg.screenshot({ path: path.join(process.env.SALIDA, `plegable-${nom}-${w}-${th === 'light' ? 'dia' : 'noche'}.png`) });
    console.log(nom, w, th, 'fin', r.fin, 'alto', alto, JSON.stringify(r.cab), 'sw', r.sw, 'err', JSON.stringify(pg._err)); await ctx.close(); }
  await br.close(); })();
