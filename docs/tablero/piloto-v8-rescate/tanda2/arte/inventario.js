// Inventario del arte: cada lugar donde la 7.114 pinta (o trae en el código) un dibujo, corrido en la 7.114 («app») y en la maqueta final («final»),
// a 440 × 956 de día (y de noche para ver la clave). Cuenta los renglones «dibujo:» de textos-lib.js en la zona del lugar y anota clave y tamaño (dib.js).
// Uso: HC_PUERTO=8126 HC_SCRATCH=… bash ./con-servidor-p.sh node tanda2/arte/inventario.js   (TEMAS=dia,noche)
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'); const C = require('./comun'); const dib = require('./dib'); const { L, T } = C;
const { LUG, fin } = require('./lugares');
const TEMAS = (process.env.TEMAS || 'dia').split(',').map(x => x === 'dia' ? 'light' : 'dark');
(async () => { const br = await chromium.launch(); const res = {};
  const trabajos = [];
  for (const th of TEMAS) for (const [k, nombre, camino, datos, paso, zona] of LUG.filter(x => !process.env.SOLO || x[0].startsWith(process.env.SOLO))) for (const modo of ['app', 'final']) trabajos.push(async () => {
    const [ctx, pg] = await L.nuevo(br, 440, 956); let err = null;
    try { if (datos === 'vacio') await L.estado(pg, 'vacio', th); else if (datos !== 'nada') await L.estado(pg, datos, th); else await pg.evaluate(th => { S.theme = th; applyTheme(); }, th);
      await C.maqueta(pg, modo === 'app' ? null : C.cssDe(null, 'final')); await pg.waitForTimeout(1000); if (datos !== 'nada') await fin(pg); await paso(pg); } catch (e) { err = String(e).slice(0, 200); }
    const renglones = ((await T.visibles(pg, zona)) || []).filter(x => x.startsWith('dibujo'));
    const d = (await dib(pg, zona)) || []; const texto = k === 'aviso-logro' ? await pg.evaluate(() => document.getElementById('toast').innerText) : undefined;
    res[`${k}|${modo}|${C.tn(th)}`] = { nombre, camino, datos, zona, modo, tema: C.tn(th), err, renglones, n: renglones.length, dibujos: d, texto, errores: pg._err };
    console.log(k.padEnd(16), modo.padEnd(6), C.tn(th), renglones.length, 'renglones ·', JSON.stringify(d.filter(x => !/bz-|house/.test(x.en)).map(x => x.k + ' ' + x.caja[2] + '×' + x.caja[3])).slice(0, 220), d.some(x => /bz-|house/.test(x.en)) ? `escena ${d.length} piezas` : '', err || '', texto || '');
    if (process.env.FOTOS) await pg.screenshot({ path: path.join(C.B, 'datos', `inv-${k}-${modo}-${C.tn(th)}.png`) });
    await ctx.close(); });
  await C.pool(trabajos, 3); fs.writeFileSync(path.join(C.B, 'datos', 'inventario' + (process.env.SOLO ? '-' + process.env.SOLO : '') + '.json'), JSON.stringify(res, null, 1)); await br.close(); })();
