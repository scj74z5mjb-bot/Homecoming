// medidas.js · las tablas de MEDIDAS que no son toques: cifras repetidas (cada monto visible, cuántas veces sale), largo (alto de la pantalla y de la hoja),
// bloques y filas sueltas, antes (v8 de hoy) y después (cada propuesta), a 440 y a 320, en cada estado. Guarda datos/medidas.json e imprime las tablas.
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'); const h = require('./h');
const LEER = () => { const v = document.getElementById('view'), hoja = v.querySelector('.cr-hoja') || v; const montos = {};
  const w = document.createTreeWalker(v, NodeFilter.SHOW_TEXT); for (let n = w.nextNode(); n; n = w.nextNode()) { const p = n.parentElement; if (!p || !p.checkVisibility() || p.closest('.reel,.sr')) continue; for (const m of (n.nodeValue.match(/[+−-]?[₡¢][\d,]+/g) || [])) { const k = m.replace(/^[+−-]/, ''); montos[k] = (montos[k] || 0) + 1; } }
  const hijos = [...hoja.children].filter(e => e.checkVisibility() && e.getBoundingClientRect().height > 1 && !e.matches('.how'));
  return { alto: document.documentElement.scrollHeight, altoHoja: Math.round(hoja.getBoundingClientRect().height), bloques: hijos.filter(e => e.matches('.card')).length, filasSueltas: hijos.filter(e => !e.matches('.card')).length,
    filasQueSeTocan: [...hoja.querySelectorAll('button,[data-action]')].filter(e => e.checkVisibility()).length, montos,
    // ¿qué guarda fecha? pagos y movimientos del ahorro, siempre (date); un logro solo si lo trajo un pago o un movimiento anotado en la app (.gave)
    fechas: { pagos: S.payments.length, pagosConFecha: S.payments.filter(p => /^\d{4}-\d{2}-\d{2}/.test(String(p.date))).length, movimientos: fundLog().length, movimientosConFecha: fundLog().filter(x => /^\d{4}-\d{2}-\d{2}/.test(String(x.date))).length,
      logros: (S.earned || []).length, logrosConFecha: (S.earned || []).filter(id => S.payments.some(p => (p.gave || []).includes(id)) || fundLog().some(x => (x.gave || []).includes(id))).length } }; };
(async () => { await h.servir(); const br = await chromium.launch(); const res = {};
  const [c0, p0] = await h.nuevo(br, 440, 956, 'v8'); const CACHE = await h.guardarEstados(p0); await c0.close();
  for (const w of [440, 320]) { res[w] = {};
    for (const k of ['a114', 'v8', 'lo-que-llevas', 'camino-recorrido', 'todo-un-camino']) { res[w][k] = {}; const [ctx, pg] = await h.nuevo(br, w, w <= 320 ? 568 : 956, k === 'a114' ? 'a114' : 'v8'); await h.estado(pg, 'base', 'light'); await h.capa(pg, k === 'a114' || k === 'v8' ? null : k);
      for (const st of h.ESTADOS) { if (k === 'a114' && st !== 'base') continue; if (k === 'a114') await h.estado(pg, 'base', 'light'); else await h.reponer(pg, CACHE[st], 'light'); await pg.waitForTimeout(200); res[w][k][st] = await pg.evaluate(LEER); }
      await ctx.close(); } }
  await br.close(); h.cerrar(); fs.writeFileSync(path.join(__dirname, 'datos', 'medidas.json'), JSON.stringify(res, null, 1));
  const P = ['v8', 'lo-que-llevas', 'camino-recorrido'];
  console.log('### Largo (ejemplo «base»)\n| Ancho | Qué | 7.114 | v8 de hoy | Lo que llevás | El camino recorrido |\n|---|---|---|---|---|---|');
  for (const w of [440, 320]) { const r = res[w]; const f = (q, g) => console.log(`| ${w} | ${q} | ${g(r.a114.base) ?? '—'} | ${P.map(k => g(r[k].base)).join(' | ')} |`);
    f('alto de la pantalla (px)', x => x.alto); f('alto de la hoja, sin la franja (px)', x => x.altoHoja); f('bloques', x => x.bloques); f('filas sueltas', x => x.filasSueltas); f('cosas que se tocan en la hoja', x => x.filasQueSeTocan); }
  console.log('\n### Alto de la pantalla en cada estado (px)\n| Estado | 440 · v8 de hoy | 440 · Lo que llevás | 440 · El camino recorrido | 320 · v8 de hoy | 320 · Lo que llevás | 320 · El camino recorrido |\n|---|---|---|---|---|---|---|');
  for (const st of h.ESTADOS) console.log(`| ${st} | ${[440, 320].map(w => P.map(k => res[w][k][st].alto).join(' | ')).join(' | ')} |`);
  console.log('\n### Cifras repetidas (ejemplo «base», 440; a 320 sale igual si no se dice)\n| Monto | v8 de hoy | Lo que llevás | El camino recorrido |\n|---|---|---|---|');
  const todos = [...new Set(P.flatMap(k => Object.keys(res[440][k].base.montos)))];
  for (const m of todos) { const c = P.map(k => res[440][k].base.montos[m] || 0), c3 = P.map(k => res[320][k].base.montos[m] || 0); console.log(`| ${m} | ${c.join(' | ')} |${JSON.stringify(c) !== JSON.stringify(c3) ? ' a 320: ' + c3.join(' / ') : ''}`); }
  console.log('\n### Qué guarda fecha (v8 de hoy, por estado)\n| Estado | Pagos con fecha | Movimientos del ahorro con fecha | Logros ganados con fecha (los trajo un pago o un movimiento) |\n|---|---|---|---|');
  for (const st of h.ESTADOS) { const f = res[440].v8[st].fechas; console.log(`| ${st} | ${f.pagosConFecha} de ${f.pagos} | ${f.movimientosConFecha} de ${f.movimientos} | ${f.logrosConFecha} de ${f.logros} |`); }
  const rep = k => Object.entries(res[440][k].base.montos).filter(([, n]) => n > 1).map(([m, n]) => `${m} × ${n}`).join(', ') || 'ninguno';
  console.log('\nMontos que salen más de una vez: v8 de hoy: ' + rep('v8') + ' · Lo que llevás: ' + rep('lo-que-llevas') + ' · El camino recorrido: ' + rep('camino-recorrido'));
  process.exit(0); })();
