// «Anotar» (W8) · capturas. 9 anchos, día y noche, estados normal · largo · sin-gastos.
// aprobado: Hoy (lo que se ve sin bajar). anotar: Hoy y la hoja «¿Qué querés anotar?» abierta con un toque real.
// Nombres: capturas/<version>-<pantalla>-<ancho>-<dia|noche>-<estado>.png. Sale con 1 si hay errores de consola.
// Uso: HC_PUERTO=8124 bash ./con-servidor-p.sh node tanda2/anotar/armar.js     (SOLO=390 un ancho)
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'); const C = require('./comun');
const O = path.join(__dirname, 'capturas'); fs.mkdirSync(O, { recursive: true }); const SOLO = process.env.SOLO;
(async () => { const br = await chromium.launch(); let n = 0; const err = [];
  for (const th of ['light', 'dark']) for (const [w, h] of C.ANCHOS) for (const st of C.ESTADOS) { if (SOLO && String(w) !== SOLO) continue;
    const tn = th === 'light' ? 'dia' : 'noche';
    for (const v of C.VERSIONES) { const [ctx, pg] = await C.abrir(br, w, h, th, v, st);
      await pg.screenshot({ path: path.join(O, `${v}-hoy-${w}-${tn}-${st}.png`) }); n++;
      if (v === 'anotar') { await C.abrirHoja(pg); await pg.screenshot({ path: path.join(O, `${v}-hoja-${w}-${tn}-${st}.png`) }); n++; }
      if (pg._err.length) err.push(`${v}-${w}-${tn}-${st}: ${JSON.stringify(pg._err)}`); await ctx.close(); } }
  await br.close(); console.log(`${n} capturas en ${O}`); if (err.length) { console.log('ERRORES:\n' + err.join('\n')); process.exit(1); } console.log('0 errores de consola');
})();
