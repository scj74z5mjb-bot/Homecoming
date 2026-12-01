// tablas.js · las tablas de MEDIDAS que salen de la pantalla: cifras repetidas, largo (bloques y alto), y la comprobación de los puntos del encargo.
// Uso (desde /home/user): node tablas.js  → datos/tablas.md y datos/tablas.json
const { chromium } = require('playwright'); const h = require('./h'); const fs = require('fs'), path = require('path');
const CUALES = [['v8 de hoy', null, false], ['Lo de hoy primero', 'hoy-ordenado', false], ['El mes en el camino', 'mes-en-el-camino', false], ['Variante: todas las paradas', 'mes-en-el-camino', false, true], ['Variante: todas, plegado', 'mes-en-el-camino', true, true], ['Todo el mes en un camino', 'camino-desde-arriba', false]];
const ESTADOS = ['base', 'uno-pagado', 'todos-pagados', 'cuotas', 'siete', 'quincena', 'una-deuda', 'sin-deudas'];
const LEER = () => { const v = document.getElementById('view'), N = s => String(s || '').replace(/[  ]/g, ' ').replace(/\s+/g, ' ').trim();
  const txt = []; const w = document.createTreeWalker(v, NodeFilter.SHOW_TEXT); for (let n = w.nextNode(); n; n = w.nextNode()) { const p = n.parentElement; if (!N(n.nodeValue) || !p.checkVisibility() || p.closest('[aria-hidden="true"]')) continue; txt.push(N(n.nodeValue)); }
  const montos = {}; txt.join(' | ').replace(/₡[\d,]+/g, m => { montos[m] = (montos[m] || 0) + 1; return m; });
  const hoja = [...document.querySelectorAll('#view .cr-hoja > *')].filter(e => e.checkVisibility() && e.getBoundingClientRect().height > 0);
  const forma = e => e.matches('.cr-accesos') ? 'acceso redondo' : e.matches('#hoyCajitas') ? 'bloque de filas' : e.matches('#rcMes') ? 'camino' : e.matches('#stepsCard') ? 'lista numerada' : e.matches('#dayTip') ? 'consejo' : e.matches('.nudge') ? 'aviso con botones' : 'tarjeta de texto';
  const tap = [...v.querySelectorAll('button, [data-action]')].filter(e => e.checkVisibility() && e.getBoundingClientRect().width > 0).length;
  return { alto: document.documentElement.scrollHeight, bloques: hoja.length, formas: [...new Set(hoja.map(forma))], lista: hoja.map(e => (e.id || e.className.split(' ')[0]) + ' ' + Math.round(e.getBoundingClientRect().height)), montos, toques: tap, finBloque1: Math.round(hoja.length ? hoja[0].getBoundingClientRect().bottom + scrollY : 0) }; };
(async () => {
  await h.servir(); const br = await chromium.launch(); const R = {};
  for (const w of [440, 320]) for (const [nom, prop, pl, td] of CUALES) { const alto = w === 320 ? 568 : 956; const [ctx, pg] = await h.nuevo(br, w, alto, 'v8', { reducedMotion: 'reduce' }); await h.estado(pg, 'base', 'light', { memo: true }); await h.capa(pg, prop, { plegar: pl, todas: td });
    for (const st of ESTADOS) { if (pl && st !== 'siete') continue; await h.estado(pg, st, 'light', { memo: true }); await pg.waitForTimeout(200); R[`${nom}|${st}|${w}`] = await pg.evaluate(LEER); }
    if (!prop && w === 440) { // punto 2 del encargo: ¿«Hasta tu día de pago» es el número grande de Tu plata?
      await h.estado(pg, 'base', 'light', { memo: true }); const hoy = await pg.evaluate(() => document.querySelector('#untilCard .num').textContent.trim());
      await pg.evaluate(() => { tab = 'savings'; render(); }); await pg.waitForTimeout(400); const tp = await pg.evaluate(() => ({ rotulo: (document.querySelector('#view .cr-franja .eyebrow') || {}).textContent, num: (document.querySelector('#view .cr-franja .big') || {}).textContent, left: money(leftNow()) }));
      R.punto2 = { hoy, tuPlata: tp }; }
    await ctx.close(); }
  await br.close(); h.cerrar();
  const L = []; const fila = a => L.push('| ' + a.join(' | ') + ' |');
  L.push('### Cifras repetidas (cuántas veces sale cada monto en Hoy, a 440, de día)', ''); fila(['Estado', 'Monto', 'v8 de hoy', 'Lo de hoy primero', 'El mes en el camino', 'Variante: todas las paradas']); fila(['---', '---', '---', '---', '---', '---']);
  for (const st of ESTADOS) { const m = new Set(); CUALES.slice(0, 4).forEach(([n]) => Object.keys(R[`${n}|${st}|440`].montos).forEach(x => m.add(x))); for (const x of m) fila([st, x, ...CUALES.slice(0, 4).map(([n]) => R[`${n}|${st}|440`].montos[x] || 0)]); }
  L.push('', 'Con 7 pagos, plegado (a 440): ' + Object.entries(R['Variante: todas, plegado|siete|440'].montos).map(([k, v]) => `${k} × ${v}`).join(' · '), '');
  L.push('### Largo (bloques debajo de la franja, formas distintas, alto de la página en px y botones a la vista)', ''); fila(['Estado', 'Ancho', 'Versión', 'Bloques', 'Formas distintas', 'Alto', 'Cambio', 'Botones']); fila(['---', '---', '---', '---', '---', '---', '---', '---']);
  for (const st of ESTADOS) for (const w of [440, 320]) for (const [n, , pl] of CUALES) { const r = R[`${n}|${st}|${w}`]; if (!r) continue; const b = R[`v8 de hoy|${st}|${w}`]; fila([st, w, n, r.bloques, r.formas.length + ' (' + r.formas.join(', ') + ')', r.alto, n === 'v8 de hoy' ? '' : (r.alto - b.alto > 0 ? '+' : '') + (r.alto - b.alto), r.toques]); }
  L.push('', '### Punto 2 del encargo', '', `En Hoy, «Hasta tu día de pago» dice ${R.punto2.hoy}. En Tu plata, la franja dice «${R.punto2.tuPlata.rotulo}» ${R.punto2.tuPlata.num}; leftNow() da ${R.punto2.tuPlata.left}.`);
  fs.mkdirSync(path.join(__dirname, 'datos'), { recursive: true }); fs.writeFileSync(path.join(__dirname, 'datos', 'tablas.md'), L.join('\n') + '\n'); fs.writeFileSync(path.join(__dirname, 'datos', 'tablas.json'), JSON.stringify(R, null, 1));
  console.log(L.join('\n')); process.exit(0);
})();
