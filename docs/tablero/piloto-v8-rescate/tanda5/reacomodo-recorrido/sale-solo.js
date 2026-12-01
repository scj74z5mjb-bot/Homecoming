// sale-solo.js — cuándo sale solo cada recorrido y qué pasa si se cierra a la mitad, medido en la v8 de hoy y en las dos propuestas (440, de día, «reducir movimiento»).
// Escribe datos/sale-solo.json. Sale con 1 si una de las reglas de «por paradas» no se cumple:
//   (1) el viaje sale solo en la persona nueva (como al salir de Armá tu plan) · (2) después de «Listo», entrar a Deudas, Tu plata y Progreso no abre ningún recorrido
//   (3) «Saltar» a la mitad lo da por visto, vuelve a Hoy y tampoco salen después · (4) cerrado con «atrás» a la mitad, queda guardado y sigue en esa parada
//   (5) tocar lo iluminado en Hoy («Ya pagué») y cerrar la hoja: el viaje sigue en la parada 2 · (6) el «?» de Hoy abre el detalle de Hoy, no el viaje
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const H = require('./h'), R = require('./rec');
const abierto = pg => pg.evaluate(() => typeof tourI === 'number' && tourI >= 0 && !document.getElementById('tour').hidden ? { tourTab, i: tourI, n: tourL.length, tab, titulo: document.getElementById('tourT').textContent, modo: window.__recModo ? window.__recModo() : '' } : null);
const hasta = async (pg, n) => { for (let i = 0; i < n; i++) { await R.espera(pg, 2500, true); await pg.click('#tourNext'); await pg.waitForTimeout(200); } };
const fin = async pg => { let k = 0; while (await abierto(pg) && k++ < 12) { await R.espera(pg, 2500, true); await pg.click('#tourNext'); await pg.waitForTimeout(200); } return k; };
const entra = async (pg, tb) => { await pg.click(`#nav [data-action=tab][data-tab=${tb}]`); await pg.waitForTimeout(1900); return abierto(pg); };
const marcas = pg => pg.evaluate(() => ({ toured: S.toured, tips: S.tips, tourStep: S.tourStep || null, tab }));
(async () => {
  await H.servir(); const br = await chromium.launch(); const out = {};
  // BARRA=1: solo «El recorrido en la barra» (datos/sale-solo-en-la-barra.json), con dos reglas más: (7) tocar en la barra el lugar que sigue avanza un paso
  // (y no abre la hoja de «Anotar»); (8) tocar cualquier otro lugar de la barra no cambia ni el paso ni la pestaña.
  // BARRA=1 FALLA=sininterceptar: las mismas pruebas sobre «por paradas» con la barra subida encima de lo oscuro (ahí nadie ataja los toques): (7) y (8) tienen que fallar
  const BARRA = process.env.BARRA === '1', FALLA0 = process.env.FALLA || '';
  for (const prop of BARRA ? ['recorrido-en-la-barra'] : ['', 'recorrido-al-dia', 'recorrido-por-paradas']) {
    const o = out[prop || 'v8-hoy'] = {};
    const carga = BARRA && FALLA0 === 'sininterceptar' ? 'recorrido-por-paradas' : prop, extra = BARRA && FALLA0 === 'sininterceptar' ? '.tabs{z-index:30!important}' : '';
    const pag = async () => { const [ctx, pg] = await H.nuevo(br, 440, 956, { quieto: true, dsf: 1 }); await H.estado(pg, 'nueva', 'light'); await H.capa(pg, carga, extra); return [ctx, pg]; };
    if (BARRA) { const [ctx, pg] = await pag(); // toques en la barra, con el dedo en el centro de cada lugar (un clic de verdad en esas coordenadas)
      await pg.evaluate(() => { tab = 'today'; render(); startTour(); }); await pg.waitForTimeout(700); await R.espera(pg, 2500, true);
      const toca = async i => { const c = await pg.evaluate(i => { const r = document.querySelectorAll('.tabs .tab')[i].getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; }, i); await pg.mouse.click(c[0], c[1]); await pg.waitForTimeout(500); await R.espera(pg, 2500, true); const a = await abierto(pg); return a ? { i: a.i, tab: a.tab, hoja: await pg.evaluate(() => sheetOpen()) } : { cerrado: true, tab: await pg.evaluate(() => tab), hoja: await pg.evaluate(() => sheetOpen()) }; };
      o.barra = { alEmpezar: await abierto(pg) };
      o.barra.tocaDeudas = await toca(1);      // el lugar que sigue: avanza al paso 2 (Deudas)
      o.barra.tocaProgreso = await toca(4);    // otro lugar: nada
      o.barra.tocaHoy = await toca(0);         // uno ya visto: nada
      o.barra.tocaAnotar = await toca(2);      // el que sigue: avanza al paso 3, sin abrir la hoja de «Anotar»
      o.barra.tocaAnotarOtraVez = await toca(2); // el de ahora: nada, y la hoja sigue cerrada
      o.barra.tocaTuPlata = await toca(3);     // el que sigue: paso 4, Tu plata
      await ctx.close(); }
    { const [ctx, pg] = await pag();
      // persona nueva: lo que hace la app al terminar Armá tu plan (tab='today'; render(); if(!S.toured) startTour())
      await pg.evaluate(() => { tab = 'today'; save(); render(); if (!S.toured) startTour(); }); await pg.waitForTimeout(700);
      o.alSalirDeArmaTuPlan = await abierto(pg); o.toquesDelPrimero = await fin(pg); await pg.waitForTimeout(600); o.despuesDeListo = await marcas(pg);
      o.alEntrar = {}; let toques = o.toquesDelPrimero, pest = 0;
      for (const tb of ['debts', 'savings', 'progress']) { const a = await entra(pg, tb); pest++; o.alEntrar[tb] = a ? { sale: true, pasos: a.n, titulo: a.titulo } : { sale: false }; if (a) toques += await fin(pg); await pg.waitForTimeout(500); }
      o.toquesParaVerloTodo = { siguienteOListo: toques, cambiosDePestanaAMano: prop === 'recorrido-por-paradas' || prop === 'recorrido-en-la-barra' ? 0 : pest };
      o.segundaVez = {}; for (const tb of ['debts', 'savings', 'progress']) { const a = await entra(pg, tb); o.segundaVez[tb] = !!a; if (a) await fin(pg); }
      await ctx.close(); }
    { const [ctx, pg] = await pag(); // «Saltar» a la mitad (en el paso 3)
      await pg.evaluate(() => { tab = 'today'; render(); startTour(); }); await pg.waitForTimeout(600); await hasta(pg, 2); await R.espera(pg, 2500, true); o.saltarEn = await abierto(pg);
      await pg.click('#tourSkip'); await pg.waitForTimeout(800); o.despuesDeSaltar = await marcas(pg);
      o.despuesDeSaltarAlEntrar = {}; for (const tb of ['debts', 'savings', 'progress']) { const a = await entra(pg, tb); o.despuesDeSaltarAlEntrar[tb] = !!a; if (a) await fin(pg); }
      await ctx.close(); }
    { const [ctx, pg] = await pag(); // «atrás» a la mitad (en el paso 2) y volver a abrir la app
      await pg.evaluate(() => { tab = 'today'; render(); startTour(); }); await pg.waitForTimeout(600); await hasta(pg, 1); await R.espera(pg, 2500, true); o.atrasEn = await abierto(pg);
      await pg.evaluate(() => history.back()); await pg.waitForTimeout(900); o.despuesDeAtras = { ...(await marcas(pg)), abierto: !!(await abierto(pg)) };
      // lo que hace la app al abrir (línea 5741 de idx-v8-leer.html): si no está visto y hay un paso guardado de Hoy, lo retoma
      await pg.evaluate(() => { if (!onb() && !wiz && !S.toured && S.tourStep && S.tourStep.t === 'today') startTour('today'); }); await pg.waitForTimeout(900); o.alVolverAAbrir = await abierto(pg);
      await ctx.close(); }
    { const [ctx, pg] = await pag(); // tocar lo iluminado: «Ya pagué» en Hoy, cerrar la hoja
      await pg.evaluate(() => { tab = 'today'; render(); startTour(); }); await pg.waitForTimeout(600);
      for (let i = 0; i < 4; i++) { const a = await abierto(pg); if (a && /pagu|paid/i.test(a.titulo)) break; await hasta(pg, 1); }
      await R.espera(pg, 2500, true); o.tocaIluminadoEn = await abierto(pg);
      await pg.click('#view .focus-card [data-action=pay]'); await pg.waitForTimeout(900); o.hojaAbierta = await pg.evaluate(() => sheetOpen());
      await pg.evaluate(() => closeSheet(true)); await pg.waitForTimeout(1600); o.alCerrarLaHoja = await abierto(pg);
      await ctx.close(); }
    { const [ctx, pg] = await pag(); // el «?» de Hoy, con el recorrido ya visto
      await pg.evaluate(() => { S.toured = true; S.tips = { debts: true, money: true, progress: true }; save(true); tab = 'today'; render(); }); await pg.waitForTimeout(300);
      await pg.click('.door.how[data-action=tour][data-tt]'); await pg.waitForTimeout(700); o.ayudaDeHoy = await abierto(pg);
      await ctx.close(); }
  }
  await br.close(); H.cerrar();
  // FALLA=otra: las reglas de «por paradas» se le aplican a «al día» (donde los de pestaña sí salen solos): tienen que fallar
  const FALLA = process.env.FALLA || '';
  const SUF = BARRA ? '-en-la-barra' : '';
  if (!FALLA) fs.writeFileSync(path.join(__dirname, 'datos', 'sale-solo' + SUF + '.json'), JSON.stringify(out, null, 1));
  const p = out[BARRA ? 'recorrido-en-la-barra' : FALLA === 'otra' ? 'recorrido-al-dia' : 'recorrido-por-paradas'], reglas = {
    'sale-solo-en-la-persona-nueva': !!p.alSalirDeArmaTuPlan && p.alSalirDeArmaTuPlan.modo === 'viaje',
    'despues-de-listo-no-salen-los-de-pestana': Object.values(p.alEntrar).every(x => !x.sale) && p.despuesDeListo.toured === true && p.despuesDeListo.tab === 'today',
    'saltar-a-la-mitad': p.despuesDeSaltar.toured === true && p.despuesDeSaltar.tab === 'today' && Object.values(p.despuesDeSaltarAlEntrar).every(x => !x),
    'atras-a-la-mitad-guarda-y-retoma': !p.despuesDeAtras.abierto && !p.despuesDeAtras.toured && !!p.despuesDeAtras.tourStep && !!p.alVolverAAbrir && p.alVolverAAbrir.i === p.atrasEn.i && p.alVolverAAbrir.tab === p.atrasEn.tab,
    'tocar-ya-pague-y-seguir': p.hojaAbierta && !!p.alCerrarLaHoja && p.alCerrarLaHoja.i === 1 && p.alCerrarLaHoja.tab === 'debts',
    'el-signo-abre-el-detalle': !!p.ayudaDeHoy && p.ayudaDeHoy.modo === 'detalle' && p.ayudaDeHoy.n === 5 };
  if (BARRA) { const b = p.barra, es = (x, i, tb) => !!x && x.i === i && x.tab === tb && !x.hoja;
    reglas['tocar-el-lugar-que-sigue-avanza'] = !!b.alEmpezar && b.alEmpezar.i === 0 && es(b.tocaDeudas, 1, 'debts') && es(b.tocaAnotar, 2, 'debts') && es(b.tocaTuPlata, 3, 'savings');
    reglas['tocar-otro-lugar-no-hace-nada'] = es(b.tocaProgreso, 1, 'debts') && es(b.tocaHoy, 1, 'debts') && es(b.tocaAnotarOtraVez, 2, 'debts');
    console.log('barra', JSON.stringify(b)); }
  for (const k of Object.keys(out)) console.log(k, JSON.stringify({ sale: out[k].alSalirDeArmaTuPlan && out[k].alSalirDeArmaTuPlan.n, alEntrar: out[k].alEntrar, toques: out[k].toquesParaVerloTodo, saltar: out[k].despuesDeSaltar, saltarEntrar: out[k].despuesDeSaltarAlEntrar, atras: out[k].despuesDeAtras, vuelve: out[k].alVolverAAbrir, hoja: out[k].alCerrarLaHoja, ayuda: out[k].ayudaDeHoy }));
  let mal = 0; for (const [k, v] of Object.entries(reglas)) { console.log((v ? '✓ ' : '✗ ') + k); if (!v) mal++; }
  console.log(`comportamiento ${Object.keys(reglas).length - mal} de ${Object.keys(reglas).length}`);
  fs.writeFileSync(path.join(__dirname, 'datos', 'sale-solo-reglas' + (FALLA ? '-falla-' + FALLA : '') + SUF + '.json'), JSON.stringify(reglas, null, 1));
  process.exit(mal ? 1 : 0);
})();
