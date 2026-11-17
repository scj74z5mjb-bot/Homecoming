// pruebas/v8/llevas41.cjs · spec 6v8.31 (fila 41): Progreso, «Lo que llevás, sin stickers». Copiada de la prueba de la maqueta de Diseño
// (semana-16nov/progreso/maqueta/medir-llevas.js, VARI=sin, 17 nov), contra la app de esta rama (o APP=): cada estado se mide con la capa 61
// apagada (window.__v8Llevas41 = false, «como está») y prendida, en la misma app.
// Uso, desde pruebas/:  NODE_PATH=$(npm root -g) CHROME=… node v8/llevas41.cjs     · sale con 1 si algo falla
// Reglas por pantalla:
//   textos    cada texto visible de «como está» sigue visible, las mismas veces, y no hay ninguno nuevo
//   puertas   los mismos botones (acción y texto), las mismas veces
//   hojas     «Tus logros» e «Historial de pagos» abren la misma hoja que antes
//   bloque    con logros: la tarjeta de logros va de primera, es tarjeta, trae «Historial de pagos» adentro y no queda ninguna fila suelta
//   orden     «Tus intereses», «Tu lista» y «Ahorro de emergencia» siguen en el orden de antes
//   stickers  sin tira de stickers (6w.1 y 6w.8): ninguna cajita ni sticker dentro de la tarjeta
//   peso      las dos filas con la letra de antes (peso 400, mismo tamaño)
//   toques    todo botón visible mide 44 px o más de alto
//   ancho     nada se sale de la pantalla
//   consola   sin errores
// Además mide, sin fallar, cuánto baja «Tu lista» y cuánto crece la pestaña (el costo dicho a Wil: 129 px y 8 px a 440).
// Sabotajes (tienen que fallar): FALLA=pierde|nuevo|orden|ancha|chico|suelta|stk|peso   MUTANTE=1 la capa apagada también en la medida «después».
// ESTADOS=base,pro y ANCHO=440 para una corrida corta.
const { chromium } = require('playwright'); const path = require('path');
const { abrir } = require(path.join(__dirname, 'rec39', 'hm.cjs'));
const F = process.env.FALLA || '', MUT = process.env.MUTANTE === '1';
const ESTADOS = (process.env.ESTADOS || 'base,faltan-de-anotar,terminadas,muchas-deudas,cuatro-deudas,cuotas,dolares,dos-caminos,hipoteca,ingles,no-alcanza,pro,pro-apagado,ahorro-0,fila-mayor,primer-uso,sin-datos').split(',');
const ANCHOS = (process.env.ANCHO || '440,390,320').split(',').map(Number), ALTO = { 440: 956, 390: 844, 320: 568 };
const CSS = { pierde: '#view #paysRow{display:none!important}', ancha: '#view #stkCard{min-width:600px!important}', chico: '#view #paysRow .door{min-height:30px!important;padding:2px 0!important}', peso: '#view #stkCard .door .dl{font-weight:600!important}' };
const JS = { nuevo: "const p=document.createElement('p');p.textContent='Vas muy bien';document.querySelector('#view .cr-hoja').appendChild(p);",
  orden: "const h=document.querySelector('#view .cr-hoja'),s=h.querySelector('#stkCard');if(s)h.appendChild(s);",
  suelta: "const h=document.querySelector('#view .cr-hoja'),r=h.querySelector('#paysRow');if(r)h.appendChild(r);",
  stk: "const s=document.querySelector('#view #stkCard');if(s){const t=document.createElement('span');t.className='rp-tira';t.setAttribute('aria-hidden','true');t.innerHTML='<span class=\"ach-slot on\" style=\"display:inline-block;width:96px;height:68px\"></span>';s.querySelector('.door').appendChild(t);}" };
// abre Progreso como lo abre la persona: desde otra pestaña (como el arnés de la maqueta, p.js)
async function progreso(br, o, apagada) {
  const [ctx, pg] = await abrir(br, o);
  await pg.evaluate(ap => { if (ap) window.__v8Llevas41 = false; tab = 'debts'; render(); tab = 'progress'; render(); scrollTo(0, 0); }, apagada);
  await pg.waitForTimeout(2800); return [ctx, pg];
}
const medir = () => { const N = s => String(s || '').replace(/[  ]/g, ' ').replace(/­/g, '').replace(/\s+/g, ' ').trim(), R = e => e.getBoundingClientRect(), V = e => e.checkVisibility({ checkOpacity: true, checkVisibilityCSS: true }) && R(e).width > 0 && R(e).height > 0;
  const view = document.getElementById('view'), hoja = view.querySelector('.cr-hoja'); if (!hoja || !view.querySelector('#jarHero')) return { sinHoja: true };
  const textos = []; const w = document.createTreeWalker(view, NodeFilter.SHOW_TEXT); for (let n; (n = w.nextNode());) { const s = N(n.textContent); if (s && n.parentElement && V(n.parentElement)) textos.push(s); }
  const bots = [...view.querySelectorAll('button, a')].filter(V);
  const puertas = bots.map(b => (b.dataset.action || '') + ':' + (b.dataset.k || b.dataset.tab || '') + ':' + N(b.textContent));
  const bajos = bots.filter(b => R(b).height < 43.5).map(b => N(b.textContent).slice(0, 30) + ' ' + Math.round(R(b).height));
  const sc = hoja.querySelector('#stkCard'), pr = hoja.querySelector('#paysRow'), hijos = [...hoja.children].filter(V);
  const orden = ['intCard', 'tuLista', 'fundProg'].filter(id => hoja.querySelector('#' + id) && V(hoja.querySelector('#' + id))).sort((a, b) => R(hoja.querySelector('#' + a)).top - R(hoja.querySelector('#' + b)).top);
  const stk = sc ? [...sc.querySelectorAll('.rp-tira, .stk-tira, .ach-slot, .ach-stk, figure, img')].filter(V).length : 0;
  const letra = e => { const d = e && e.querySelector('.door .dl'); if (!d) return null; const cs = getComputedStyle(d); return cs.fontWeight + ' ' + cs.fontSize; };
  const fuera = [...view.querySelectorAll('*')].filter(e => V(e) && (R(e).right > innerWidth + .5 || R(e).left < -.5)).length;
  const tl = hoja.querySelector('#tuLista');
  return { textos, puertas, bajos, primero: hijos[0] ? hijos[0].id : '', esCard: !!(sc && sc.classList.contains('card')), hayStk: !!(sc && V(sc)), hayPays: !!(pr && V(pr)), paysEnStk: !!(sc && pr && sc.contains(pr)),
    sueltas: hijos.filter(e => !e.classList.contains('card')).map(e => e.id || e.className), orden, stk, letra: [letra(sc), letra(pr)], fuera, ancho: document.documentElement.scrollWidth > innerWidth,
    tuLista: tl && V(tl) ? Math.round(R(tl).top + scrollY) : null, alto: document.documentElement.scrollHeight }; };
const hoja = async (pg, sel) => { const hay = await pg.evaluate(s => { const b = document.querySelector(s); if (!b) return false; b.click(); return true; }, sel); if (!hay) return null; await pg.waitForTimeout(650);
  const k = await pg.evaluate(() => { const o = { k: typeof SHCUR !== 'undefined' && SHCUR ? SHCUR.k : '', t: (document.querySelector('#sheet h2, #sheet .sh-title, #sheetBody h2, #sheetBody h3') || {}).textContent || '' }; if (typeof sheetOpen === 'function' && sheetOpen()) closeSheet(true); return o; }); await pg.waitForTimeout(350); return JSON.stringify(k); };
const cuenta = a => { const m = {}; a.forEach(x => m[x] = (m[x] || 0) + 1); return m; };
const dif = (a, b) => { const A = cuenta(a), B = cuenta(b), d = []; for (const k of new Set([...Object.keys(A), ...Object.keys(B)])) if ((A[k] || 0) !== (B[k] || 0)) d.push(`«${k.slice(0, 50)}» ${A[k] || 0}→${B[k] || 0}`); return d; };
(async () => { const br = await chromium.launch(process.env.CHROME ? { executablePath: process.env.CHROME } : {}); const R = {}, fallas = [], costo = []; let n = 0; const saltadas = [], t0 = Date.now();
  const ok = (regla, bien, que) => { R[regla] = R[regla] || [0, 0]; R[regla][1]++; if (bien) R[regla][0]++; else fallas.push(regla + ' · ' + que); };
  console.log('Prueba de Progreso «Lo que llevás, sin stickers» (6v8.31)' + (MUT ? ' · MUTANTE 1' : '') + (F ? ' · FALLA ' + F : ''));
  for (const estado of ESTADOS) for (const w of ANCHOS) {
    const [ca, pa] = await progreso(br, { estado, tema: 'dark', w, h: ALTO[w] }, true); const A = await pa.evaluate(medir);
    if (A.sinHoja) { saltadas.push(estado + '·' + w); await ca.close(); continue; }
    const hA = { album: await hoja(pa, '#view #stkCard .door[data-action=album]'), pays: await hoja(pa, '#view #paysRow .door') }; await ca.close();
    for (const tema of (w === 440 ? ['dark', 'light'] : ['dark'])) { n++; const id = `${estado}·${w}·${tema}`;
      const [cb, pb] = await progreso(br, { estado, tema, w, h: ALTO[w] }, MUT);
      if (CSS[F]) await pb.addStyleTag({ content: CSS[F] }); if (JS[F]) await pb.evaluate(JS[F]); if (F) await pb.waitForTimeout(150);
      const B = await pb.evaluate(medir);
      const dt = dif(A.textos, B.textos); ok('textos', !dt.length, id + ' ' + dt.slice(0, 4).join(' | '));
      const dp = dif(A.puertas, B.puertas); ok('puertas', !dp.length, id + ' ' + dp.slice(0, 4).join(' | '));
      if (A.hayStk) ok('bloque', B.primero === 'stkCard' && B.esCard && (!A.hayPays || B.paysEnStk) && !B.sueltas.length, id + ' ' + JSON.stringify([B.primero, B.esCard, B.paysEnStk, B.sueltas]));
      ok('orden', JSON.stringify(A.orden) === JSON.stringify(B.orden), id + ' ' + A.orden + ' → ' + B.orden);
      if (A.hayStk) ok('stickers', B.stk === 0, id + ' ' + B.stk + ' piezas de stickers en la tarjeta');
      if (A.hayStk) ok('peso', JSON.stringify(A.letra) === JSON.stringify(B.letra) && B.letra.filter(Boolean).every(x => x.startsWith('400 ')), id + ' ' + JSON.stringify([A.letra, B.letra]));
      ok('toques', !B.bajos.length, id + ' ' + B.bajos.slice(0, 3).join(' | '));
      ok('ancho', !B.ancho && !B.fuera, id + ' fuera ' + B.fuera);
      if (!F) { const hB = { album: await hoja(pb, '#view #stkCard .door[data-action=album]'), pays: await hoja(pb, '#view #paysRow .door') }; ok('hojas', hA.album === hB.album && hA.pays === hB.pays && !!hA.album, id + ' ' + JSON.stringify([hA, hB])); }
      ok('consola', !pb._err.length, id + ' ' + (pb._err[0] || ''));
      if (tema === 'dark' && A.tuLista !== null && B.tuLista !== null) costo.push({ id, baja: B.tuLista - A.tuLista, crece: B.alto - A.alto });
      await cb.close(); } }
  await br.close(); let si = 0, tot = 0; for (const k in R) { console.log(k.padEnd(10), R[k][0], 'de', R[k][1]); si += R[k][0]; tot += R[k][1]; }
  console.log('TOTAL', si, 'de', tot, '· pantallas', n, '· estados sin la pestaña armada:', saltadas.join(', ') || 'ninguno', '·', Math.round((Date.now() - t0) / 1000), 's');
  for (const c of costo.filter(c => /·440·/.test(c.id))) console.log(`  costo · ${c.id}: «Tu lista» baja ${c.baja} px; la pestaña crece ${c.crece} px`);
  fallas.slice(0, 14).forEach(f => console.log('  FALLA ' + f.slice(0, 420))); process.exit(si === tot && tot > 0 ? 0 : 1); })().catch(e => { console.log('ERR', String(e && e.stack || e).slice(0, 400)); process.exit(2); });
