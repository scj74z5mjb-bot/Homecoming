// Prueba de las dos variantes del camino (orden de las paradas y plegado). Puede fallar: FALLA=1 apaga el orden de «Tu lista» en la capa,
// FALLA=2 cambia cuántas paradas quedan a la vista. Uso: node probar.js   (N=casos al azar, 60 por defecto). Sale con 1 si algo falla.
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'); const C = require('./lib-camino');
const R = path.join(__dirname, '..', 'reacomodo-deudas'); let JS = fs.readFileSync(R + '/reac.js', 'utf8'); const CSS = fs.readFileSync(R + '/reac.css', 'utf8');
const sab = (a, b) => { if (!JS.includes(a)) throw new Error('sabotaje sin ancla'); JS = JS.replace(a, b); };
if (process.env.FALLA === '1') sab("H.dataset.reacOrden==='lista'", 'false');
if (process.env.FALLA === '2') sab('Math.max(k0+2,ultima+2)', 'k0+1');
const N = +process.env.N || 60; const res = {}, plegados = { plan: 0, lista: 0 }; const ok = (k, c, d) => { res[k] = res[k] || { bien: 0, de: 0, fallas: [] }; res[k].de++; if (c) res[k].bien++; else if (res[k].fallas.length < 3) res[k].fallas.push(d); };
(async () => { await C.L.servir(); const br = await chromium.launch(); const [ctx, pg] = await C.L.nuevo(br, 440, 956);
  await pg.addStyleTag({ content: '#toast{display:none!important}' + CSS }); await pg.addScriptTag({ content: JS });
  await C.E.poner(pg, 'base', 'light');
  const esperado = () => pg.evaluate(() => { const ce = S.debts.filter(d => !(d.balance > .005) && d.type !== 'cuotas').map(d => d.id), fin = !!plan().ok;
    return { ce, plan: wiOrder().map(i => S.debts[i].id).filter(id => S.debts.find(d => d.id === id).type !== 'cuotas'), lista: tlData().live.map(x => x.d.id).filter(id => S.debts.find(d => d.id === id).type !== 'cuotas'), va: document.querySelector('#view #planOrder strong') ? moreTo(S.debts, S.budget, S.method).map(i => S.debts[i].id) : [], fin, hayOrden: !!document.querySelector('#view #planOrder') }; });
  const caso = async (k, nombre) => {
    for (const modo of [null, 'lista']) {
      await C.camino(pg, modo, false); const e = await esperado(), p = await C.paradas(pg); if (!e.hayOrden) continue;
      const quiero = [...e.ce, ...(modo ? e.lista : e.plan)].join('|'), hay = p.map(x => x.id).join('|');
      ok(modo ? 'orden como Tu lista' : 'orden del plan (como se votó)', quiero === hay, { nombre, quiero, hay });
      ok('parada resaltada = «Lo de más va a»', p.filter(x => x.va).map(x => x.id).sort().join('|') === e.va.filter(id => p.some(x => x.id === id)).sort().join('|'), { nombre, modo });
    }
    // plegado, con los dos órdenes
    for (const modo of [null, 'lista']) { await C.camino(pg, modo, true); const e = await esperado(); if (!e.hayOrden) continue; const M = modo ? ' (orden de Tu lista)' : ' (orden del plan)';
    const p = await C.paradas(pg), vivas = p.filter(x => !e.ce.includes(x.id)), ult = Math.max(-1, ...vivas.map((x, i) => x.va ? i : -1)), aLaVista = Math.max(3, ult + 3), ocultas = vivas.length - aLaVista;
    const debe = vivas.length > 5 && ocultas >= 2, b = await pg.evaluate(() => { const b = document.querySelector('#view .rc-pliegue'); return b ? { tx: b.querySelector('span').textContent, alto: b.getBoundingClientRect().height, } : null; });
    if (b && debe) plegados[modo || 'plan']++;
    ok('se pliega solo con más de 5 deudas y 2 o más por guardar' + M, !!b === debe, { nombre, vivas: vivas.length, ocultas, hay: !!b });
    if (b && debe) {
      ok('a la vista: hasta la resaltada y dos más (mínimo tres)' + M, vivas.filter(x => x.visible).length === aLaVista && vivas.slice(0, aLaVista).every(x => x.visible), { nombre, vista: vivas.filter(x => x.visible).length, aLaVista });
      ok('el número de la frase = paradas guardadas' + M, b.tx === 'Ver las otras ' + ocultas, { nombre, tx: b.tx, ocultas });
      ok('la fila mide 44 px o más de alto' + M, b.alto >= 44, { nombre, alto: b.alto });
      await pg.evaluate(() => document.querySelector('#view .rc-pliegue').click()); await pg.waitForTimeout(150);
      const p2 = await C.paradas(pg); ok('un toque abre todas y quita la fila' + M, p2.every(x => x.visible) && !(await pg.$('#view .rc-pliegue')), { nombre });
      await pg.evaluate(() => { tab = 'today'; render(); }); await pg.waitForTimeout(100); await pg.evaluate(() => document.querySelector('nav [data-action=tab][data-tab=debts]').click()); await pg.waitForTimeout(500);
      ok('al volver a la pestaña, plegado otra vez' + M, !!(await pg.$('#view .rc-pliegue')), { nombre });
    } else ok('sin plegar, todas a la vista' + M, p.every(x => x.visible), { nombre });
    }
  };
  await C.dosOrdenes(pg, 'light'); await caso(0, 'dos-ordenes');
  { const e = await esperado(); ok('el ejemplo de la página tiene los dos órdenes distintos', e.plan.join('|') !== e.lista.join('|'), e); }
  await C.ochoReal(pg, 'light'); await caso(0, 'ocho-real');
  for (const st of ['base', 'pagada', 'poliza', 'nieve', 'avalancha', 'una']) { await C.E.poner(pg, st, 'light'); await caso(0, st); }
  for (const k of ['base', 'cards', 'small', 'house', 'tight', 'split', 'cuotas']) for (const m of ['snowball', 'avalanche']) {
    await pg.evaluate(([k, m]) => { loadDemo(k); S.method = m; S.toured = true; S.tips = { today: true, debts: true, savings: true, progress: true }; S.swHint = true; save(true); tab = 'today'; render(); }, [k, m]); await caso(0, k + '|' + m);
    // con una deuda ya en ₡0 (pagada entera): va arriba, con la línea llena
    await pg.evaluate(() => { const d = S.debts.find(x => x.type !== 'cuotas' && x.balance > .005); if (d) { d.balance = 0; save(true); tab = 'today'; render(); } }); await caso(0, k + '|' + m + '|una en cero');
  }
  // empate: en el ejemplo «split» con «La más cara primero» dos deudas terminan el mismo mes; «Tu lista» deja ahí el orden del plan (sort estable) y el camino debe dar lo mismo
  await pg.evaluate(() => { loadDemo('split'); S.method = 'avalanche'; S.toured = true; save(true); tab = 'today'; render(); }); await caso(0, 'empate');
  { const e = await pg.evaluate(() => tlData().live.map(x => [x.d.name, x.m])); ok('el caso de empate tiene dos deudas con el mismo mes', new Set(e.map(x => x[1])).size < e.length, e); }
  let distintos = 0;
  for (let k = 0; k < N; k++) {
    await pg.evaluate(k => { let s = 7919 * (k + 1) + 20261114; const rnd = () => (s = (s * 1664525 + 1013904223) >>> 0) / 4294967296, ri = (a, b) => Math.round(a + rnd() * (b - a)); const n = ri(2, 9);
      loadDemo('base'); S.debts = Array.from({ length: n }, (_, i) => { const card = rnd() < .5, bal = ri(1, 80) * 100000, apr = card ? ri(20, 36) : ri(0, 30); return { id: 'z' + (i + 1), name: 'Deuda ' + (i + 1), type: card ? 'card' : 'loan', balance: bal, apr, min: Math.max(10000, Math.round(bal * (card ? .04 : (.015 + rnd() * .04)) / 500) * 500), due: ri(1, 28), ins: 0 }; });
      S.payments = []; S.budget = S.debts.reduce((a, d) => a + d.min, 0) + ri(0, 30) * 10000; S.method = rnd() < .5 ? 'snowball' : 'avalanche'; S.toured = true; fixCols(S); save(true); tab = 'today'; render(); }, k);
    const e = await esperado(); if (e.plan.join('|') !== e.lista.join('|')) distintos++;
    await caso(k, 'azar-' + k);
  }
  const errs = pg._err; await br.close(); C.L.cerrar();
  let mal = 0; for (const k in res) { const r = res[k]; if (r.bien !== r.de) mal++; console.log((r.bien === r.de ? 'OK   ' : 'FALLA') + ' ' + k + ': ' + r.bien + ' de ' + r.de + (r.fallas.length ? ' ' + JSON.stringify(r.fallas).slice(0, 400) : '')); }
  console.log('casos con más de 5 deudas vivas que quedaron plegados: con el orden del plan ' + plegados.plan + ', con el orden de Tu lista ' + plegados.lista);
  console.log('casos al azar con los dos órdenes distintos: ' + distintos + ' de ' + N + ' · errores de consola: ' + errs.length + (errs.length ? ' ' + errs.slice(0, 2).join(' | ') : ''));
  process.exit(mal || errs.length ? 1 : 0); })();
