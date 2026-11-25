// Fila 48 (a), horas: «unos {m} meses de trabajo» en Hoy, sin pagos. Compara la app contra la referencia independiente de la referencia
// (rama externo/kimi, 8c601a2d horas_ref.js y 60197466 casos-horas.json; copias en v8/horas48/, iguales byte a byte).
// La referencia se escribió desde la regla votada por Wil (17 nov 14:43:18Z, «deuda ÷ salario, en todos») sin ver el código.
// Quien escribió esta prueba no leyó el código de la app: solo el spec, las pruebas v8 (cómo cargar un estado) y la galería de datos.
//
// Qué mide: en la cajita «Tu deuda, en horas de trabajo» (#hoursCard), si sale la línea de los meses y qué número dice, ES y EN,
// para los 42 casos de la referencia más N entradas al azar (azar(SEMILLA, N) de la referencia). Sin pagos: S.payments = [].
// Y once casos a mano de la Revisión (hallazgos 11 y 13, 18 nov): céntimos en el empate, un pago, saldos de ₡0.004, ₡0.006 o ₡0.01, salario 0 o
// de ₡0.004, sin horas, y saldos que se redondean uno por uno al céntimo.
// Qué NO mide: el número de horas de la cajita, el ancho a 320, el tema, Safari/WebKit.
//
// Uso (desde pruebas/): NODE_PATH=$(npm root -g) node v8/horas48.cjs   (TODAS=1 imprime todas las fallas, no solo 25)
//   APP=otra/index.html · N=200 (al azar; 0 = solo los casos) · SEMILLA=48
//   CONTROL=viejo: compara la app contra la regla de antes (6al.4: round(horas de la cajita ÷ 173)). Sirve para ver que la prueba
//   lee bien la app de hoy: con 8cd91631 tiene que pasar, y con la regla nueva construida tiene que fallar.
//   REF_MUTANTE=umbral|piso|horas: siembra un error en lo esperado (>2 en vez de ≥2; piso en vez de redondeo; divide entre 173 h fijas).
//   Contra una app que cumple la regla, cada mutante tiene que dar diferencias.
// Sale con 1 si hay una sola diferencia o un error de consola. Imprime «X de Y».
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs'), { pathToFileURL } = require('url');
const APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html');
const CHROME = process.env.CHROME || '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome';
const N = parseInt(process.env.N ?? '200', 10), SEMILLA = parseInt(process.env.SEMILLA ?? '48', 10);
const CONTROL = process.env.CONTROL || '', REF_MUTANTE = process.env.REF_MUTANTE || '';
const DIR = path.join(__dirname, 'horas48');

// la regla de antes, del spec 6al.4 (8cd91631, l. 4833): {m} = horas de la cajita ÷ 173, redondeado; misma deuda de la cajita
function viejo(ref, e) {
  if (!(e.salario > 0) || !(ref.deudaCajita > 0)) return { sale: false, m: null };
  const hMes = Math.round(Math.round(e.horasSemana) * 52 / 12);
  const m = Math.round(ref.deudaCajita / (e.salario / hMes) / 173);
  return { sale: m >= 2, m };
}
function mutante(ref, e) {
  const d = ref.deudaCajita, s = e.salario;
  if (!(s > 0) || !(d > 0)) return { sale: false, m: null };
  if (REF_MUTANTE === 'umbral') return { sale: ref.m > 2, m: ref.m };
  if (REF_MUTANTE === 'piso') { const m = Math.floor(d / s); return { sale: m >= 2, m }; }
  if (REF_MUTANTE === 'horas') { const h = Math.round(Math.round(e.horasSemana) * 52 / 12); const m = Math.round(d / (s / h) / 173); return { sale: m >= 2, m }; }
  throw new Error('REF_MUTANTE desconocido: ' + REF_MUTANTE);
}

// la entrada de la referencia → el estado de la app (forma de la galería v8: card / loan / cuotas, balance, apr, min)
function deudasApp(deudas) {
  return deudas.map((d, i) => {
    const cu = d.tipo === 'cuotas';
    const balance = cu ? d.cuota * d.cuotasFaltan : d.saldo;
    return { id: 'h' + i, name: (cu ? 'Cuotas ' : d.tipo === 'tarjeta' ? 'Tarjeta ' : 'Préstamo ') + (i + 1),
      type: cu ? 'cuotas' : d.tipo === 'tarjeta' ? 'card' : 'loan', balance, apr: cu ? 0 : d.tasa,
      min: cu ? d.cuota : Math.max(1000, Math.round(balance * 0.05)), due: 15, ins: 0 };
  });
}

(async () => {
  if (!fs.existsSync(APP)) { console.log('no está ' + APP); process.exit(1); }
  const { lineaMeses, azar } = await import(pathToFileURL(path.join(DIR, 'horas_ref.mjs')).href);
  const casos = JSON.parse(fs.readFileSync(path.join(DIR, 'casos-horas.json'), 'utf8'));
  // primero: los casos de la referencia contra su propia función (su «X de Y»)
  let propios = 0; for (const c of casos) { const o = lineaMeses(c.entrada); if (['deudaCajita', 'm', 'sale', 'es', 'en'].every(k => o[k] === c.esperado[k])) propios++; }
  console.log(`referencia de la referencia contra sus casos: ${propios} de ${casos.length}`);
  if (propios !== casos.length) process.exitCode = 1;

  // los 60 casos de la versión 2 de la referencia (externo/kimi f7fd6aff, referencia/casos-horas-v2.json; copia igual byte a byte). Se comparan contra su propio
  // «esperado», que Revisión comprobó contra el spec 6v8.39 (60 de 60; informe revision/2026-11-18-kimi-tanda2/INFORME.md §2 y §3). No caen en H1, H2 ni H3.
  const casos2 = JSON.parse(fs.readFileSync(path.join(DIR, 'casos-horas-v2.json'), 'utf8'));
  const entradas = casos.map(c => ({ nombre: c.nombre, e: c.entrada })).concat(casos2.map(c => ({ nombre: 'v2_' + c.nombre, e: c.entrada, v2: c.esperado }))).concat(azar(SEMILLA, N).map((e, i) => ({ nombre: `azar_${SEMILLA}_${i}`, e })));
  const br = await chromium.launch({ executablePath: CHROME });
  const fallas = []; let total = 0, iguales = 0, conLinea = 0, borde = 0;
  for (const lang of ['es', 'en']) {
    const ctx = await br.newContext({ serviceWorkers: 'block', viewport: { width: 440, height: 900 } }); const pg = await ctx.newPage();
    const err = []; pg.on('pageerror', e => err.push(String(e.message).slice(0, 160)));
    await pg.clock.setFixedTime(new Date('2026-11-17T10:00:00-06:00'));
    await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof loadDemo === 'function');
    for (const { nombre, e, v2 } of entradas) {
      const ref = v2 ? { deudaCajita: v2.deudaCajita, m: v2.m, sale: v2.sale } : lineaMeses(e);
      const esp = CONTROL === 'viejo' ? viejo(ref, e) : REF_MUTANTE ? mutante(ref, e) : { sale: ref.sale, m: ref.m };
      const hMes = Math.round(Math.round(e.horasSemana) * 52 / 12); // S.hours, spec 6o.3 e
      const leido = await pg.evaluate(([l, sal, h, deb]) => {
        loadDemo('base'); S.onboarded = true; S.toured = true; S.lang = l; S.tips = { today: 1, debts: 1, savings: 1, progress: 1 };
        S.salary = sal; S.hours = h; S.debts = deb; S.payments = []; save(true); tab = 'today'; render();
        const hc = document.querySelector('#view #hoursCard');
        return hc ? hc.textContent.replace(/\s+/g, ' ').trim() : null;
      }, [lang, e.salario, hMes, deudasApp(e.deudas)]);
      total++;
      const et = `${lang} ${nombre} (salario ${e.salario}, ${e.horasSemana} h/sem, cajita ${ref.deudaCajita})`;
      if (leido === null) { fallas.push(`${et}: no encontré la cajita de las horas`); continue; }
      const re = lang === 'es' ? /unos ([\d,.]+) meses de trabajo/ : /about ([\d,.]+) months of work/;
      const mm = leido.match(re), mApp = mm ? parseInt(mm[1].replace(/[,.]/g, ''), 10) : null;
      const menos = lang === 'es' ? / h menos desde que empezaste/.test(leido) : / h down since you started/.test(leido);
      const espTexto = esp.sale ? (lang === 'es' ? `unos ${esp.m} meses de trabajo` : `about ${esp.m} months of work`) : null;
      if (ref.sale) conLinea++;
      if (e.salario > 0 && (2 * ref.deudaCajita) % e.salario === 0 && ((2 * ref.deudaCajita) / e.salario) % 2 === 1) borde++;
      const ok = !menos && (esp.sale ? mApp === esp.m && leido.includes(espTexto) : mm === null);
      if (ok) iguales++;
      else fallas.push(`${et}: espero ${esp.sale ? `«${espTexto}»` : 'sin línea'}; la app dice ${mm ? `«${mm[0]}»` : menos ? '«… h menos…» (¿hay pagos?)' : 'sin línea'} · cajita: «${leido.slice(0, 90)}»`);
    }
    // Revisión, hallazgo 11 (revision/2026-11-17-v8-fila48a-cd1f624d.md) y hallazgo 13 (revision/2026-11-18-v8-fila48a-a3f12d2e.md): casos a mano,
    // con lo esperado escrito desde el spec 6v8.39 («los montos cuentan al céntimo»), no desde una referencia: céntimos en el empate, un pago,
    // un saldo casi en 0, salario 0 o de menos de medio céntimo, sin horas, y saldos que hay que redondear uno por uno (no cortar ni pasar a colones).
    const tc = (bal, apr) => ({ id: 'm0', name: 'Tarjeta 1', type: 'card', balance: bal, apr, min: 1000, due: 15, ins: 0 });
    const MANO = [
      { nombre: 'mano1: ₡450,000.60 ÷ ₡300,000.40 = 1,5 justo → unos 2', sal: 300000.40, deb: [tc(450000.60, 24)], pagos: [], m: 2 },
      { nombre: 'mano2: lo mismo con un pago de ₡2,601 (hora y media: hoursFloor() = 1) → «1 h menos», sin meses', sal: 300000.40, deb: [tc(450000.60, 24)],
        pagos: [{ id: 'k100', debt: 'm0', date: '2026-11-05', total: 2601, interest: 0, ins: 0 }], menos: true },
      { nombre: 'mano3: tarjeta de ₡0.004 al 36 % no es saldo; entran las cuotas: ₡500,000 ÷ ₡200,000 → unos 3', sal: 200000,
        deb: [tc(0.004, 36), { id: 'm1', name: 'Cuotas 2', type: 'cuotas', balance: 500000, apr: 0, min: 50000, due: 15, ins: 0 }], pagos: [], m: 3 },
      { nombre: 'mano3b: con ₡0.01 la tarjeta sí es saldo; las cuotas no entran → sin línea', sal: 200000,
        deb: [tc(0.01, 36), { id: 'm1', name: 'Cuotas 2', type: 'cuotas', balance: 500000, apr: 0, min: 50000, due: 15, ins: 0 }], pagos: [], m: null },
      { nombre: 'mano4: salario 0 con deuda → ninguna línea con meses', sal: 0, deb: [tc(450000, 24)], pagos: [], m: null, nada: true },
      { nombre: 'mano5: ₡150,000.27 ÷ ₡100,000.18 = 1,5 justo → unos 2 (cortar el saldo daría 1)', sal: 100000.18, deb: [tc(150000.27, 24)], pagos: [], m: 2 },
      { nombre: 'mano6: ₡449,999.50 ÷ ₡300,000 → sin línea (en colones enteros daría 2)', sal: 300000, deb: [tc(449999.50, 24)], pagos: [], m: null },
      { nombre: 'mano7: ₡449,999.98 + ₡0.006 + ₡0.006 = ₡450,000.00 al céntimo ÷ ₡300,000 → unos 2 (redondear la suma daría 1)', sal: 300000,
        deb: [tc(449999.98, 24), { ...tc(0.006, 24), id: 'm1', name: 'Tarjeta 2' }, { ...tc(0.006, 24), id: 'm2', name: 'Tarjeta 3' }], pagos: [], m: 2 },
      { nombre: 'mano8: salario ₡0.004 (menos de medio céntimo) con deuda → ninguna línea con meses', sal: 0.004, deb: [tc(450000, 24)], pagos: [], m: null, nada: true },
      { nombre: 'mano9: salario ₡300,000 sin horas (null) → sin línea de meses', sal: 300000, horas: null, deb: [tc(900000, 24)], pagos: [], m: null, nada: true },
      { nombre: 'mano9b: salario ₡300,000 con 0 horas → sin línea de meses', sal: 300000, horas: 0, deb: [tc(900000, 24)], pagos: [], m: null, nada: true },
    ];
    for (const c of MANO) {
      const leido = await pg.evaluate(([l, sal, deb, pagos, horas]) => {
        loadDemo('base'); S.onboarded = true; S.toured = true; S.lang = l; S.tips = { today: 1, debts: 1, savings: 1, progress: 1 };
        S.salary = sal; S.hours = horas; S.debts = deb; S.payments = pagos; save(true); tab = 'today'; render();
        const hc = document.querySelector('#view #hoursCard');
        return hc ? hc.textContent.replace(/\s+/g, ' ').trim() : null;
      }, [lang, c.sal, c.deb, c.pagos, 'horas' in c ? c.horas : 173]);
      total++;
      const et = `${lang} ${c.nombre}`;
      if (leido === null) { fallas.push(`${et}: no encontré la cajita de las horas`); continue; }   // hallazgo 13: sin cajita no es «bien»
      const mm = leido.match(lang === 'es' ? /unos ([\d,.]+) meses de trabajo/ : /about ([\d,.]+) months of work/);
      const menos = lang === 'es' ? / h menos desde que empezaste/.test(leido) : / h down since you started/.test(leido);
      const txt = c.m ? (lang === 'es' ? `unos ${c.m} meses de trabajo` : `about ${c.m} months of work`) : null;
      const ok = c.nada ? !/meses|months/i.test(leido) : c.menos ? menos && !/meses de trabajo|months of work/.test(leido) : c.m ? !menos && leido.includes(txt) : !menos && mm === null;
      if (ok) iguales++; else fallas.push(`${et}: espero ${c.nada ? 'nada con meses' : c.menos ? '«h menos» y sin meses' : txt ? `«${txt}»` : 'sin línea'}; la cajita dice «${leido.slice(0, 110)}»`);
    }
    if (err.length) fallas.push(`${lang}: errores de consola ${JSON.stringify(err.slice(0, 3))}`);
    await ctx.close();
  }
  await br.close();
  const modo = CONTROL === 'viejo' ? 'CONTROL=viejo (regla ÷173)' : REF_MUTANTE ? `REF_MUTANTE=${REF_MUTANTE}` : 'regla nueva (la referencia)';
  console.log(`app ${APP}`);
  console.log(`modo: ${modo} · ${entradas.length} entradas × 2 idiomas · con línea según la referencia: ${conLinea} · justo en k,5: ${borde}`);
  const VER = process.env.TODAS ? fallas.length : 25;   // TODAS=1 imprime todas las fallas
  fallas.slice(0, VER).forEach(f => console.log('  ✗ ' + f)); if (fallas.length > VER) console.log(`  … y ${fallas.length - 25} más`);
  console.log(`${iguales} de ${total} iguales`);
  if (fallas.length) process.exitCode = 1;
})().catch(e => { console.error(e); process.exit(1); });
