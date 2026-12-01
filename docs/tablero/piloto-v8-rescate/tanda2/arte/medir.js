// Tanda 2 · arte · PRUEBA. Sale con código 1 si algo falla.
// Las 11 hojas que suben desde abajo con dibujo en la 7.114, en los 9 anchos, de día y de noche, como abren (mismos toques en todas las versiones).
//  1. «sin-dibujo» contra la 7.114 (textos-lib.js): la ÚNICA diferencia permitida es el renglón del dibujo de esa hoja (PERMITIDO, uno por hoja y tema,
//     con su porqué en MEDIDAS-arte.md). Además: ese renglón tiene que estar en la 7.114 y NO estar en «sin-dibujo» (si no, la lista es vieja o no es «sin dibujo»).
//  2. «al-lado» contra la 7.114: lista de permitidos vacía.  «aprobada» (gasto del año) contra la 7.114: vacía también.
//  3. «al-lado»: el dibujo se ve, no cruza texto, campos ni botones, queda dentro de la pantalla. Las líneas del título se anotan (no fallan).
//  4. En las versiones de la maqueta: nada fuera, cortado ni encimado (revisar5.js); zonas de toque de 44 × 44; 0 errores de consola.
// Uso: HC_PUERTO=8126 HC_SCRATCH=… bash ./con-servidor-p.sh node tanda2/arte/medir.js
//   FALLA=1 carga falla.css en las versiones de la maqueta · SOLO=<hoja> · ANCHOS=320,440 · TEMAS=dia · N=3 páginas a la vez
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'); const C = require('./comun'); const { T } = C; const revisar = require('../../revisar5.js');
// El renglón del dibujo de cada hoja en la 7.114, de día y de noche (la app elige la imagen por tema, así que la huella cambia). Sacados de la 7.114 con textos-lib.js.
const PERMITIDO = {
  'pago-extra': { dia: 'dibujo: img | 94711-ev4tjv', noche: 'dibujo: img | 99147-nu3h6s' },
  'por-dia': { dia: 'dibujo: img | 90879-ysnned', noche: 'dibujo: img | 96983-1gztgjd' },
  'que-podes-mover': { dia: 'dibujo: img | 94395-1rqju38', noche: 'dibujo: img | 69303-1hrjz78' },
  'queres-ahorrar': { dia: 'dibujo: img | 83887-196bqr0', noche: 'dibujo: img | 87231-4qhn3r' },
  'siguiente-meta': { dia: 'dibujo: img | 83887-196bqr0', noche: 'dibujo: img | 87231-4qhn3r' },
  'camino': { dia: 'dibujo: img | 132315-4wodrm', noche: 'dibujo: img | 132567-15gm8py' },
  'cual-conviene': { dia: 'dibujo: img | 87495-15fvd3r', noche: 'dibujo: img | 91071-1vltkew' },
  'lo-basico': { dia: 'dibujo: img | 90879-ysnned', noche: 'dibujo: img | 96983-1gztgjd' },
  'gasto': { dia: 'dibujo: img | 85007-1u17mc5', noche: 'dibujo: img | 86271-1ll3sei' },
  'gasto-de-cual': { dia: 'dibujo: img | 85007-1u17mc5', noche: 'dibujo: img | 86271-1ll3sei' },
  'gasto-ya-anotaste': { dia: 'dibujo: img | 85007-1u17mc5', noche: 'dibujo: img | 86271-1ll3sei' },
};
const ANCHOS = C.ANCHOS.filter(([w]) => !process.env.ANCHOS || process.env.ANCHOS.split(',').includes(String(w)));
const TEMAS = ['light', 'dark'].filter(t => !process.env.TEMAS || process.env.TEMAS.split(',').includes(C.tn(t)));
const HOJAS = Object.keys(C.HOJAS).filter(h => !process.env.SOLO || process.env.SOLO.split(',').includes(h));
(async () => { const br = await chromium.launch(); const fallas = [], res = {}, t0 = Date.now(); const falla = (k, m) => fallas.push(`${k}: ${m}`);
  const trabajos = [];
  for (const h of HOJAS) for (const [w] of ANCHOS) for (const th of TEMAS) trabajos.push(async () => {
    const k0 = `${h}-${w}-${C.tn(th)}`; const V = {};
    for (const v of C.versiones(h)) { let ctx, pg; try { [ctx, pg] = await C.abrir(br, h, v, w, th); } catch (e) { falla(`${k0} ${v}`, 'no abrió: ' + String(e).slice(0, 160)); if (ctx) await ctx.close(); continue; }
      const m = await pg.evaluate(C.geo, C.importaDe(h)); m.textos = await T.visibles(pg, '#sheet.open'); m.revision = await pg.evaluate(revisar); m.errores = pg._err.slice(); V[v] = m; await ctx.close(); }
    const A = V.app; if (!A) return; const perm = PERMITIDO[h][C.tn(th)]; const r = { app: { alto: A.alto, importa: A.importa, dibujo: A.dibujo, titulo: A.titulo && A.titulo.lineas } };
    if (!A.textos.includes(perm)) falla(k0, `el renglón permitido «${perm}» no está en la 7.114 (lista vieja); la 7.114 trae ${JSON.stringify(A.textos.filter(x => x.startsWith('dibujo')))}`);
    for (const v of C.versiones(h).filter(x => x !== 'app')) { const m = V[v]; if (!m) continue; const k = `${k0} ${v}`;
      const d = T.comparar(A.textos, m.textos, v === 'sin-dibujo' ? [perm] : []);
      if (d.faltan.length || d.sobran.length) falla(k, 'NO IGUAL A LA 7.114: faltan ' + JSON.stringify(d.faltan) + ' sobran ' + JSON.stringify(d.sobran));
      if (v === 'sin-dibujo' && m.textos.includes(perm)) falla(k, 'el dibujo sigue ahí: no es «sin dibujo»');
      if (v === 'sin-dibujo' && m.dibujo) falla(k, 'el .card-art de la hoja se ve ' + JSON.stringify(m.dibujo));
      if (v === 'al-lado' || v === 'aprobada') { if (!m.dibujo) falla(k, 'el dibujo no se ve'); else { if (m.dibujo.left < -0.5 || m.dibujo.right > w + 0.5 || m.dibujo.top < -0.5) falla(k, 'el dibujo sale de la pantalla ' + JSON.stringify(m.dibujo)); if (m.dibujoToca.length) falla(k, 'el dibujo cruza ' + JSON.stringify(m.dibujoToca)); } }
      const x = m.revision; if (x.fuera.length + x.cortado.length + x.encima.length) falla(k, 'revisión ' + JSON.stringify({ fuera: x.fuera, cortado: x.cortado, encima: x.encima }));
      const chicos = m.toques.filter(t => t.w < 43.5 || t.h < 43.5); if (chicos.length) falla(k, 'zonas de toque chicas ' + JSON.stringify(chicos.map(t => `${t.id} ${t.w}×${t.h}`)));
      if (m.errores.length) falla(k, 'errores de consola ' + m.errores.join(' | ').slice(0, 200));
      r[v] = { alto: m.alto, altoTodo: m.altoTodo, importa: m.importa, dibujo: m.dibujo, dibujoToca: m.dibujoToca, titulo: m.titulo && { lineas: m.titulo.lineas, letra: m.titulo.letra }, renglones: [d.antes, d.despues], toquesChicos: chicos.length }; }
    res[k0] = r; console.log(k0.padEnd(30), Object.entries(r).map(([v, x]) => `${v}: alto ${x.alto} importa ${x.importa ? x.importa.desdeArriba : '—'} título ${x.titulo && x.titulo.lineas !== undefined ? x.titulo.lineas : x.titulo}`).join(' · '), `· ${fallas.length} fallas · ${Math.round((Date.now() - t0) / 1000)} s`);
  });
  await C.pool(trabajos, +(process.env.N || 3)); await br.close();
  const sal = path.join(C.B, 'datos', 'medir' + (process.env.FALLA ? '-falla' : '') + (process.env.SUFIJO ? '-' + process.env.SUFIJO : '') + '.json'); fs.writeFileSync(sal, JSON.stringify({ fallas, res }, null, 1));
  const n = Object.keys(res).length, malos = new Set(fallas.map(f => f.split(' ')[0].replace(/:$/, '')));
  if (fallas.length) { console.log(`\nFALLA: ${fallas.length} fallas en ${malos.size} de ${n} casos (hoja × ancho × tema)\n` + fallas.join('\n')); process.exit(1); }
  console.log(`\nPASA: ${n} de ${n} casos (hoja × ancho × tema), cada uno con sus versiones`); })();
