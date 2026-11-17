// spec 6v8.28 (fila 38 d; Wil 16 nov 22:55:46Z, «Una vez arriba y después el paso»): la tarjeta de la tasa supuesta sale UN día en Hoy,
// entre la franja y el bloque de las horas, con «Cambiar» y «Entendido»; con «Entendido» o al día siguiente no vuelve y «Revisá una tasa» va de
// primero en «Tus próximos pasos» hasta que se guarde la tasa. La marca se guarda: se prueba cerrando y abriendo la app (otra página, mismo
// teléfono). Si ese día Hoy ya trae otro aviso, va directo el paso. Con el 20 % de la bienvenida, apr_note_sh y después vuelve la nota pequeña.
// Controles: datos de ejemplo, sin tasa supuesta y con la deuda en ₡0 no sale ni se marca. A 320 × 568 se mide cuánto de la tarjeta se ve sin
// deslizar (info: la página ya dijo que no se ve entera).
// I (Revisión de 8b298021, 17 nov): al terminar la bienvenida de verdad (onbFinish(), la deuda con el 20 %), con el recorrido de Hoy abierto la
// tarjeta no está, y tampoco se marcó el día; al tocar «Saltar» sale. Falla con 8b298021, con MUTANTE=2 (__v8TasaUnaVezPendiente = false) y con MUTANTE=3 (sin pintar Hoy al terminar).
// spec 6v8.33 (Wil 17 nov 05:44:55Z): solo cuenta «No la sé»: el 20 % de la bienvenida ya no saca la tarjeta ni marca el día (I y G; MUTANTE=4 lo
// deja como antes y tiene que fallar). El recorrido ya no frena la tarjeta: I2 abre el recorrido como lo abre onbFinish() (render y startTour) con una
// deuda en «No la sé»: mientras se abre y está abierto no sale; al tocar «Saltar» sale (MUTANTE=2 y 3 fallan). J: S.toured en falso sin recorrido
// abierto: la tarjeta sale (fallaba con 3ef0634d, que esperaba a que el recorrido se terminara).
// Uso (desde pruebas/): NODE_PATH=$(npm root -g) node v8/tasaunavez.cjs · APP= otra index.html · MUTANTE=1 la apaga (tiene que fallar) · SOLO=I (I, I2 y J)
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
const APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html');
const CHROME = process.env.CHROME || '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome';
const KEY = 'homecoming.v7.proto';
const D1 = '2026-11-11T10:00:00-06:00', D2 = '2026-11-12T10:00:00-06:00';
const fallas = []; let casos = 0; const R = {};
const ok = (c, m) => { casos++; if (!c) fallas.push(m); };

// prep: cómo dejar los datos (en la página): 'nsb' (No la sé, base), '20', 'demo', 'sin', 'cero'; aviso: deja el aviso del día 1 (k36) a la vista
async function pagina(ctx, fecha, prep, lang, tema, aviso) {
  const pg = await ctx.newPage(); const err = [];
  pg.on('pageerror', e => err.push(String(e.message).slice(0, 160)));
  if (process.env.MUTANTE === '1') await pg.addInitScript(() => { window.__v8TasaUnaVez = false; });
  if (process.env.MUTANTE === '2') await pg.addInitScript(() => { window.__v8TasaUnaVezPendiente = false; });
  if (process.env.MUTANTE === '3') await pg.addInitScript(() => { window.__v8TasaUnaVezSinRedibujar = true; });
  if (process.env.MUTANTE === '4') await pg.addInitScript(() => { window.__v8TasaSoloNoLaSe = false; });
  await pg.clock.setFixedTime(new Date(fecha));
  await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof loadDemo === 'function');
  if (process.env.MUTANTE === '1') await pg.evaluate(() => { window.__v8TasaUnaVez = false; });
  if (prep) await pg.evaluate(([p, l, tm, av]) => { loadDemo('base'); S.demo = p === 'demo'; S.onboarded = true; S.toured = p !== 'nsb-sin-recorrido'; S.tourStep = null; S.lang = l; S.theme = tm;
    S.tips = { today: 1, debts: 1, savings: 1, progress: 1 }; S.nudge = av ? {} : { k36: '2026-11-11', yp: localISO(paydays().next) };   // sin aviso: el del día 1 y «¿Ya pagaste?» ya contestados (6ak.2, 6bo.2 regla 8)
    const d = S.debts[0];
    if (p === 'nsb' || p === 'nsb-sin-recorrido' || p === 'demo' || p === 'cero') { d.aprUnknown = true; d.apr = 36.48; }
    if (p === '20') { d.aprUnknown = false; d.apr = 20; d.aprAssumed = true; }
    if (p === 'sin') { d.aprUnknown = false; d.apr = 30; d.aprAssumed = false; }
    if (p === 'cero') d.balance = 0;
    S.debts.slice(1).forEach(x => { x.aprUnknown = false; x.aprAssumed = false; });
    save(true); if (typeof applyTheme === 'function') applyTheme(); tab = 'today'; render(); scrollTo(0, 0); }, [prep, lang, tema, !!aviso]);
  else await pg.evaluate(() => { if (tab !== 'today') { tab = 'today'; render(); } scrollTo(0, 0); });
  await pg.waitForTimeout(700);
  return { pg, err };
}
// lo que se lee de Hoy
const LEER = () => {
  const v = document.getElementById('view'), c = v.querySelector('#tasaCard'), caj = v.querySelector('#hoyCajitas'), F = v.querySelector('.cr-franja');
  const nav = document.querySelector('nav.tabs'), nt = nav ? nav.getBoundingClientRect().top : innerHeight;
  const pasos = [...v.querySelectorAll('#stepsCard .step-row')].filter(x => x.checkVisibility()).map(x => x.dataset.step);
  let N = null; try { const m = (JSON.parse(localStorage.getItem('homecoming.v7.proto')) || {}).tasaUnaVez; N = m ? { rate: m.d, rateOk: m.ok } : null; } catch (e) {}   // la marca guardada (6v8.28: S.tasaUnaVez)
  const d = S.debts[0], L = I18N[S.lang];
  const o = { hay: !!c, pasos, lista: stepsList().map(x => x.k), N, nota: !!v.querySelector('#aprNote') && v.querySelector('#aprNote').checkVisibility(),
    notaTxt: v.querySelector('#aprNote') ? v.querySelector('#aprNote').textContent.trim() : null,
    esperaNsb: L.st_rate_b.replace('{name}', d.name).replace('{rate}', d.apr), espera20: L.apr_note_sh.replace('{rate}', d.apr), espNota: L.apr_note.replace('{rate}', d.apr),
    rc: L.r_change, okT: L.sheet_ok, aviso: !!v.querySelector('#k36Card') };
  if (c) { const r = c.getBoundingClientRect(), b = [...c.querySelectorAll('button')];
    o.txt = (c.querySelector('.nudge-q') || {}).textContent; o.btn = b.map(x => x.textContent.trim()); o.vis = c.checkVisibility();
    o.antesDeCaj = !!caj && c.nextElementSibling === caj && r.bottom <= caj.getBoundingClientRect().top + 0.5;
    const yp = [...v.querySelectorAll('.cr-franja button')].find(x => x.textContent.trim() === L.paid_btn); o.debajoFranja = !!yp && r.top >= yp.getBoundingClientRect().bottom - 0.5;   // debajo de «Ya pagué»
    o.ancho = r.left >= -0.5 && r.right <= innerWidth + 0.5 && document.documentElement.scrollWidth <= innerWidth;
    o.btnDentro = b.every(x => { const q = x.getBoundingClientRect(); return q.left >= r.left - 0.5 && q.right <= r.right + 0.5 && q.height >= 43.5; });
    o.visible = Math.max(0, Math.min(r.bottom, nt, innerHeight) - Math.max(r.top, 0)); o.alto = r.height;
    o.botonesSinDeslizar = b.every(x => x.getBoundingClientRect().bottom <= Math.min(nt, innerHeight)); }
  return o;
};
const leer = pg => pg.evaluate(LEER);

(async () => {
  if (!fs.existsSync(APP)) { console.log('no está ' + APP); process.exit(1); }
  const br = await chromium.launch({ executablePath: CHROME });
  const nuevo = (W, H, tema) => br.newContext({ serviceWorkers: 'block', viewport: { width: W, height: H }, colorScheme: tema === 'dark' ? 'dark' : 'light' });

  const SOLO = process.env.SOLO || '';
  // ---- I: por la bienvenida de verdad (la deuda con el 20 %, sin «No la sé»): con el recorrido abierto y al cerrarlo, la tarjeta no sale (6v8.33 regla 4)
  for (const lang of ['es', 'en']) for (const [W, H] of [[390, 844], [320, 568]]) {
    const et = `${lang}_${W}_bienvenida`, ctx = await nuevo(W, H, 'light');
    const { pg, err } = await pagina(ctx, D1, null, lang, 'light');
    // durante onbFinish (y el render de startTour) se anota si la tarjeta llegó a estar en Hoy
    await pg.evaluate(l => { try { localStorage.clear(); } catch (e) {} S.lang = l; window.__vioTarjeta = 0;
      new MutationObserver(() => { if (document.querySelector('#view #tasaCard')) window.__vioTarjeta++; }).observe(document.getElementById('view'), { childList: true, subtree: true });
      Object.assign(onbData, { debt: 2500000, pay: 90000, sal: 650000, name: '', hw: 0, hwSup: false, hwOther: false, day: '15' }); onbFinish(); }, lang);
    await pg.waitForTimeout(1500);
    const A = await pg.evaluate(() => ({ tour: typeof tourI === 'number' && tourI >= 0, tab, vio: window.__vioTarjeta, hay: !!document.querySelector('#view #tasaCard'),
      marca: (JSON.parse(localStorage.getItem('homecoming.v7.proto')) || {}).tasaUnaVez || null, d: S.debts[0] && { apr: S.debts[0].apr, sup: !!S.debts[0].aprAssumed } }));
    ok(A.tour && A.tab === 'today' && A.d && A.d.apr === 20 && A.d.sup, `${et}: control: después de la bienvenida no está el recorrido de Hoy con la deuda al 20 % (${JSON.stringify(A)})`);
    ok(!A.hay && !A.vio, `${et}: con el recorrido de Hoy abierto la tarjeta de la tasa salió (${JSON.stringify(A)})`);
    ok(!A.marca, `${et}: con el recorrido abierto ya se marcó el día de la tarjeta (${JSON.stringify(A.marca)})`);
    await pg.click('#tourSkip'); await pg.waitForTimeout(1200);
    const B = await leer(pg), tb = await pg.evaluate(() => ({ tour: tourI, toured: !!S.toured, tab }));
    ok(tb.tour < 0 && tb.toured && tb.tab === 'today', `${et}: control: «Saltar» no cerró el recorrido (${JSON.stringify(tb)})`);
    ok(!B.hay && !(B.N && B.N.rate) && !B.lista.includes('rate'), `${et}: con el 20 % de la bienvenida (sin «No la sé») salió la tarjeta, se marcó el día o salió el paso (${B.hay}, ${JSON.stringify(B.N)}, ${B.lista})`);
    ok(err.length === 0, `${et}: errores ${JSON.stringify(err)}`); await ctx.close();
  }
  // ---- I2: con una deuda en «No la sé», el recorrido de Hoy se abre como lo abre onbFinish() (render y startTour): no sale mientras se abre ni con él abierto; al «Saltar», sí
  for (const lang of ['es', 'en']) for (const [W, H] of [[390, 844], [320, 568]]) {
    const et = `${lang}_${W}_abre_recorrido`, ctx = await nuevo(W, H, 'light');
    const { pg, err } = await pagina(ctx, D1, 'nsb-sin-recorrido', lang, 'light');
    const A0 = await pg.evaluate(() => ({ hay: !!document.querySelector('#view #tasaCard') }));
    await pg.evaluate(() => { try { closeSheet(true); } catch (e) {} const m = S.tasaUnaVez; delete S.tasaUnaVez; save(true); window.__vioTarjeta = 0; window.__m0 = m || null;
      new MutationObserver(() => { if (document.querySelector('#view #tasaCard')) window.__vioTarjeta++; }).observe(document.getElementById('view'), { childList: true, subtree: true });
      tab = 'today'; save(); render(); if (!S.toured) startTour(); });
    await pg.waitForTimeout(1500);
    const A = await pg.evaluate(() => ({ tour: typeof tourI === 'number' && tourI >= 0, vio: window.__vioTarjeta, hay: !!document.querySelector('#view #tasaCard'), marca: (JSON.parse(localStorage.getItem('homecoming.v7.proto')) || {}).tasaUnaVez || null }));
    ok(A.tour, `${et}: control: el recorrido de Hoy no se abrió (${JSON.stringify(A)})`);
    ok(!A.hay && !A.vio && !A.marca, `${et}: mientras el recorrido se abre o está abierto, la tarjeta salió o se marcó el día (${JSON.stringify(A)})`);
    await pg.click('#tourSkip'); await pg.waitForTimeout(1200);
    const B = await leer(pg);
    ok(B.hay && B.vis && B.txt === B.esperaNsb, `${et}: al cerrar el recorrido no sale la tarjeta (${B.hay}, «${B.txt}»)`);
    ok(B.N && B.N.rate === '2026-11-11', `${et}: al salir la tarjeta no se marcó el día (${JSON.stringify(B.N)})`);
    ok(err.length === 0, `${et}: errores ${JSON.stringify(err)}`); await ctx.close();
  }
  // ---- J: el recorrido de Hoy sin terminar (S.toured en falso, sin paso guardado ni recorrido abierto) ya no esconde la tarjeta (6v8.33 regla 5)
  for (const lang of ['es', 'en']) {
    const et = `${lang}_sin_terminar_recorrido`, ctx = await nuevo(390, 844, 'light');
    const { pg, err } = await pagina(ctx, D1, 'nsb-sin-recorrido', lang, 'light'); await pg.waitForTimeout(500);
    const L = await leer(pg), c = await pg.evaluate(() => ({ toured: !!S.toured, tour: tourI }));
    ok(!c.toured && c.tour < 0, `${et}: control: el estado no es «recorrido sin terminar y cerrado» (${JSON.stringify(c)})`);
    ok(L.hay && L.vis && L.txt === L.esperaNsb && L.N && L.N.rate === '2026-11-11', `${et}: con el recorrido sin terminar no sale la tarjeta (${L.hay}, ${JSON.stringify(L.N)})`);
    ok(err.length === 0, `${et}: errores ${JSON.stringify(err)}`); await ctx.close();
  }
  if (SOLO === 'I') { await br.close(); console.log(`tasaunavez: ${casos - fallas.length} de ${casos}`); fallas.forEach(f => console.log('FALLA ' + f)); process.exit(fallas.length ? 1 : 0); }
  // ---- A: el primer día, a cada ancho, día y noche, ES y EN
  for (const lang of ['es', 'en']) for (const [W, H] of [[440, 956], [390, 844], [320, 568]]) for (const tema of ['light', 'dark']) {
    const et = `${lang}_${W}_${tema}`, ctx = await nuevo(W, H, tema);
    const { pg, err } = await pagina(ctx, D1, 'nsb', lang, tema);
    const L = await leer(pg); R[et] = { visible: L.visible, alto: L.alto, botonesSinDeslizar: L.botonesSinDeslizar };
    ok(L.hay && L.vis, `${et}: no sale la tarjeta el primer día`);
    if (L.hay) {
      ok(L.txt === L.esperaNsb, `${et}: la frase es «${L.txt}», quiero «${L.esperaNsb}»`);
      ok(JSON.stringify(L.btn) === JSON.stringify([L.rc, L.okT]), `${et}: botones ${JSON.stringify(L.btn)}`);
      ok(L.antesDeCaj && L.debajoFranja, `${et}: no va entre la franja y el bloque de las horas`);
      ok(L.ancho && L.btnDentro, `${et}: la tarjeta o sus botones se salen o miden menos de 44`);
    }
    ok(!L.nota, `${et}: sale la nota pequeña el día de la tarjeta`);
    ok(L.pasos[0] !== 'rate' && L.lista.indexOf('agui') < L.lista.indexOf('rate'), `${et}: el primer día el paso ya subió (${L.pasos} / ${L.lista})`);
    ok(L.N && L.N.rate === '2026-11-11' && !L.N.rateOk, `${et}: la marca guardada es ${JSON.stringify(L.N)}`);
    // «Cambiar» abre la hoja de esa deuda en la tasa
    if (L.hay) { await pg.click('#tasaCard button:first-of-type'); await pg.waitForTimeout(700);
      const h = await pg.evaluate(() => ({ abierta: document.getElementById("sheet").classList.contains("open"), foco: (document.activeElement || {}).id, h3: (document.getElementById("dName") || {}).value, nom: S.debts[0].name }));
      ok(h.abierta && h.foco === 'dApr' && (h.h3 || '').includes(h.nom), `${et}: «Cambiar» no abre la hoja en la tasa (${JSON.stringify(h)})`);
      await pg.evaluate(() => closeSheet(true)); await pg.waitForTimeout(400); }
    ok(err.length === 0, `${et}: errores ${JSON.stringify(err)}`);
    await ctx.close();
  }
  for (const lang of ['es', 'en']) {
    // ---- B y C: cerrar y abrir el mismo día; «Entendido»; cerrar y abrir otra vez
    { const et = `${lang}_entendido`, ctx = await nuevo(390, 844, 'light');
      let { pg, err } = await pagina(ctx, D1, 'nsb', lang, 'light'); await pg.close();
      ({ pg } = await pagina(ctx, D1, null, lang, 'light'));
      let L = await leer(pg); ok(L.hay, `${et}: al cerrar y abrir el mismo día la tarjeta no está`);
      if (L.hay) { await pg.click('#tasaOk'); await pg.waitForTimeout(700); }
      L = await leer(pg);
      ok(!L.hay && L.pasos[0] === 'rate', `${et}: con «Entendido» la tarjeta sigue o el paso no subió (${L.hay}, ${L.pasos})`);
      ok(L.N && L.N.rateOk == 1 && L.N.rate === '2026-11-11', `${et}: «Entendido» no se guardó (${JSON.stringify(L.N)})`);
      await pg.close(); ({ pg } = await pagina(ctx, D1, null, lang, 'light')); L = await leer(pg);
      ok(!L.hay && L.pasos[0] === 'rate', `${et}: al cerrar y abrir después de «Entendido» vuelve la tarjeta o el paso no va primero`);
      ok(err.length === 0, `${et}: errores ${JSON.stringify(err)}`); await ctx.close(); }
    // ---- D y E: el día siguiente sin tocar nada; después guardar la tasa
    { const et = `${lang}_dia_siguiente`, ctx = await nuevo(390, 844, 'light');
      let { pg } = await pagina(ctx, D1, 'nsb', lang, 'light'); let L = await leer(pg); ok(L.hay, `${et}: el primer día no sale`); await pg.close();
      const r2 = await pagina(ctx, D2, null, lang, 'light'); pg = r2.pg; L = await leer(pg);
      ok(!L.hay, `${et}: al día siguiente sale la tarjeta otra vez`);
      ok(L.pasos[0] === 'rate' && L.pasos.includes('agui') && L.pasos.length === 2, `${et}: al día siguiente los pasos de Hoy son ${L.pasos}`);
      ok(L.lista[0] === 'rate', `${et}: «Revisá una tasa» no va primero en la lista (${L.lista})`);
      // «Tu pago no cubre los intereses» sigue antes
      const u = await pg.evaluate(() => { const b = S.budget; S.budget = 1; const k = stepsList().map(x => x.k); S.budget = b; return k; });
      ok(u[0] === 'under' && u[1] === 'rate', `${et}: con «no cubre» el orden es ${u}`);
      // guardar 24 en la hoja que abre el paso
      await pg.evaluate(() => { const b = document.querySelector('#stepsCard [data-step="rate"] button'); if (b) b.click(); else shDebt(S.debts[0].id, 'dApr'); }); await pg.waitForTimeout(700);
      await pg.fill('#dApr', '24'); await pg.evaluate(() => { const id = S.debts[0].id; debtSave(id); }); await pg.waitForTimeout(700);
      await pg.evaluate(() => { try { closeSheet(true); } catch (e) {} tab = 'today'; render(); }); await pg.waitForTimeout(500);
      L = await leer(pg);
      ok(!L.hay && !L.lista.includes('rate'), `${et}: guardada la tasa sigue el paso o la tarjeta (${L.lista})`);
      ok(r2.err.length === 0, `${et}: errores ${JSON.stringify(r2.err)}`); await ctx.close(); }
    // ---- F: con otro aviso ese día, directo el paso
    { const et = `${lang}_con_aviso`, ctx = await nuevo(390, 844, 'light');
      const { pg, err } = await pagina(ctx, D1, 'nsb', lang, 'light', true); await pg.waitForTimeout(400); const L = await leer(pg);
      ok(L.aviso, `${et}: control: no está el aviso del día 1`);
      ok(!L.hay, `${et}: con otro aviso sale la tarjeta`);
      ok(L.N && L.N.rate === '2026-11-11' && L.N.rateOk == 1 && L.pasos[0] === 'rate', `${et}: no va directo el paso (${JSON.stringify(L.N)}, ${L.pasos})`);
      ok(err.length === 0, `${et}: errores ${JSON.stringify(err)}`); await ctx.close(); }
    // ---- G: el 20 % de la bienvenida (sin «No la sé»): 6v8.33 regla 4, ni tarjeta ni marca ni paso; la nota pequeña de la base sigue, los dos días
    { const et = `${lang}_20`, ctx = await nuevo(390, 844, 'light');
      let { pg, err } = await pagina(ctx, D1, '20', lang, 'light'); let L = await leer(pg);
      ok(!L.hay && !(L.N && L.N.rate), `${et}: con el 20 % (sin «No la sé») sale la tarjeta o se marca el día (${L.hay}, «${L.txt}», ${JSON.stringify(L.N)})`);
      ok(L.nota && L.notaTxt === L.espNota, `${et}: con el 20 % no está la nota pequeña de la base (${L.notaTxt})`);
      await pg.close(); ({ pg } = await pagina(ctx, D2, null, lang, 'light')); L = await leer(pg);
      ok(!L.hay && L.nota && L.notaTxt === L.espNota, `${et}: al día siguiente no está la nota pequeña o sale la tarjeta (${L.hay}, ${L.notaTxt})`);
      ok(!L.lista.includes('rate'), `${et}: con el 20 % sale el paso`);
      ok(err.length === 0, `${et}: errores ${JSON.stringify(err)}`); await ctx.close(); }
    // ---- H: controles que no salen ni se marcan
    for (const p of ['demo', 'sin', 'cero']) { const et = `${lang}_control_${p}`, ctx = await nuevo(390, 844, 'light');
      const { pg, err } = await pagina(ctx, D1, p, lang, 'light'); const L = await leer(pg);
      ok(!L.hay && !(L.N && L.N.rate), `${et}: sale la tarjeta o se marca (${L.hay}, ${JSON.stringify(L.N)})`);
      ok(err.length === 0, `${et}: errores ${JSON.stringify(err)}`); await ctx.close(); }
  }
  await br.close();
  console.log(JSON.stringify(R, null, 1));
  console.log(`tasaunavez: ${casos - fallas.length} de ${casos}`); fallas.forEach(f => console.log('FALLA ' + f));
  process.exit(fallas.length ? 1 : 0);
})();
