// Tanda 2 · arte · capturas. Uso: HC_PUERTO=8126 HC_SCRATCH=… bash ./con-servidor-p.sh node tanda2/arte/armar.js   (PARTE=hojas|lugares, SOLO=<hoja>)
// 1. Cada una de las 11 hojas a 440 × 956 y 320 × 568, de día y de noche, mismo estado en cada versión:
//    app (7.114) · sin-dibujo (final) · al-lado (final + hc-dibujo-al-lado.css); en las 3 del gasto del año: app · aprobada (final) · sin-dibujo (final + arte-sin-dibujo.css).
//    → capturas/hojas/<hoja>-<ancho>-<tema>-<versión>.png y la caja de la hoja en datos/armar.json (lado.js recorta de ahí).
// 2. Cada lugar donde el dibujo se queda, en app y final, a 440 de día y de noche → capturas/lugares/<lugar>-<tema>-<versión>.png.
//    En la tarjeta «Armá tu plan» y la taza, además «final-con-dibujo» (final + arte-se-queda.css): la final de hoy los esconde (ver MEDIDAS-arte.md).
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'); const C = require('./comun'); const { L } = C; const { LUG, fin } = require('./lugares');
const OUT = path.join(C.B, 'capturas'); const PARTE = process.env.PARTE || 'todo';
const SE_QUEDA = ['tarjeta-arma', 'taza', 'album', 'sticker', 'aviso-logro', 'tab-progreso', 'bienvenida', 'reloj', 'puerta', 'arma-paso0', 'ajustes'];
(async () => { const br = await chromium.launch(); const datos = {}; const arch = path.join(C.B, 'datos', 'armar.json'); const trabajos = [];
  if (PARTE !== 'lugares') { fs.mkdirSync(path.join(OUT, 'hojas'), { recursive: true });
    for (const h of Object.keys(C.HOJAS).filter(h => !process.env.SOLO || h === process.env.SOLO)) for (const [w, alto] of [[440, 956], [320, 568]]) for (const th of ['light', 'dark']) for (const v of C.versiones(h)) trabajos.push(async () => {
      const k = `${h}-${w}-${C.tn(th)}-${v}`; let ctx, pg; try { [ctx, pg] = await C.abrir(br, h, v, w, th, alto); } catch (e) { console.log('NO ABRIÓ', k, String(e).slice(0, 160)); datos[k] = { err: String(e).slice(0, 200) }; if (ctx) await ctx.close(); return; }
      await pg.waitForTimeout(400); const g = await pg.evaluate(C.geo, C.importaDe(h)); await pg.screenshot({ path: path.join(OUT, 'hojas', k + '.png') });
      datos[k] = { hoja: g.hoja, pantalla: g.pantalla, dibujo: g.dibujo, titulo: g.titulo, importa: g.importa, alto: g.alto, errores: pg._err }; console.log(k, 'hoja', JSON.stringify(g.hoja), 'dibujo', JSON.stringify(g.dibujo && [g.dibujo.left, g.dibujo.top, g.dibujo.w, g.dibujo.h])); await ctx.close(); }); }
  if (PARTE !== 'hojas') { fs.mkdirSync(path.join(OUT, 'lugares'), { recursive: true });
    for (const [k, nombre, camino, dat, paso] of LUG.filter(x => SE_QUEDA.includes(x[0]))) for (const th of ['light', 'dark']) for (const v of ['app', 'final'].concat(['tarjeta-arma', 'taza'].includes(k) ? ['final-con-dibujo'] : [])) trabajos.push(async () => {
      const [ctx, pg] = await L.nuevo(br, 440, 956); let err = null;
      try { if (dat === 'vacio') await L.estado(pg, 'vacio', th); else if (dat !== 'nada') await L.estado(pg, dat, th); else await pg.evaluate(th => { S.theme = th; applyTheme(); }, th);
        await C.maqueta(pg, v === 'app' ? null : C.cssDe(null, 'final').concat(v === 'final-con-dibujo' ? [path.join(C.B, 'arte-se-queda.css')] : [])); await pg.waitForTimeout(1000); if (dat !== 'nada') await fin(pg); await paso(pg); } catch (e) { err = String(e).slice(0, 200); }
      await pg.waitForTimeout(300); const f = `${k}-440-${C.tn(th)}-${v}`; await pg.screenshot({ path: path.join(OUT, 'lugares', f + '.png') }); datos['lugar ' + f] = { nombre, camino, err, errores: pg._err }; console.log('lugar', f, err || ''); await ctx.close(); }); }
  await C.pool(trabajos, +(process.env.N || 2));
  let viejo = {}; try { viejo = JSON.parse(fs.readFileSync(arch, 'utf8')); } catch (e) {} fs.writeFileSync(arch, JSON.stringify(Object.assign(viejo, datos), null, 1)); await br.close(); })();
