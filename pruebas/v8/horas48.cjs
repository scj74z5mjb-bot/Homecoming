// Fila 48 (a), horas: «unos {m} meses de trabajo» en Hoy, sin pagos. Compara la app contra la referencia independiente de Kimi
// (rama externo/kimi, 8c601a2d horas_ref.js y 60197466 casos-horas.json; copias en v8/horas48/, iguales byte a byte).
// La referencia se escribió desde la regla votada por Wil (17 nov 14:43:18Z, «deuda ÷ salario, en todos») sin ver el código.
// Quien escribió esta prueba no leyó el código de la app: solo el spec, las pruebas v8 (cómo cargar un estado) y la galería de datos.
//
// Qué mide: en la cajita «Tu deuda, en horas de trabajo» (#hoursCard), si sale la línea de los meses y qué número dice, ES y EN,
// para los 42 casos de Kimi más N entradas al azar (azar(SEMILLA, N) de Kimi). Sin pagos: S.payments = [].
// Qué NO mide: la línea «{n} h menos» (con pagos), el número de horas de la cajita, el ancho a 320, el tema, Safari/WebKit.
//
// Uso (desde pruebas/): NODE_PATH=$(npm root -g) node v8/horas48.cjs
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

// la entrada de Kimi → el estado de la app (forma de la galería v8: card / loan / cuotas, balance, apr, min)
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
  // primero: los casos de Kimi contra su propia función (su «X de Y»)
  let propios = 0; for (const c of casos) { const o = lineaMeses(c.entrada); if (['deudaCajita', 'm', 'sale', 'es', 'en'].every(k => o[k] === c.esperado[k])) propios++; }
  console.log(`referencia de Kimi contra sus casos: ${propios} de ${casos.length}`);
  if (propios !== casos.length) process.exitCode = 1;

  const entradas = casos.map(c => ({ nombre: c.nombre, e: c.entrada })).concat(azar(SEMILLA, N).map((e, i) => ({ nombre: `azar_${SEMILLA}_${i}`, e })));
  const br = await chromium.launch({ executablePath: CHROME });
  const fallas = []; let total = 0, iguales = 0, conLinea = 0, borde = 0;
  for (const lang of ['es', 'en']) {
    const ctx = await br.newContext({ serviceWorkers: 'block', viewport: { width: 440, height: 900 } }); const pg = await ctx.newPage();
    const err = []; pg.on('pageerror', e => err.push(String(e.message).slice(0, 160)));
    await pg.clock.setFixedTime(new Date('2026-11-17T10:00:00-06:00'));
    await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof loadDemo === 'function');
    for (const { nombre, e } of entradas) {
      const ref = lineaMeses(e);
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
    if (err.length) fallas.push(`${lang}: errores de consola ${JSON.stringify(err.slice(0, 3))}`);
    await ctx.close();
  }
  await br.close();
  const modo = CONTROL === 'viejo' ? 'CONTROL=viejo (regla ÷173)' : REF_MUTANTE ? `REF_MUTANTE=${REF_MUTANTE}` : 'regla nueva (Kimi)';
  console.log(`app ${APP}`);
  console.log(`modo: ${modo} · ${entradas.length} entradas × 2 idiomas · con línea según Kimi: ${conLinea} · justo en k,5: ${borde}`);
  fallas.slice(0, 25).forEach(f => console.log('  ✗ ' + f)); if (fallas.length > 25) console.log(`  … y ${fallas.length - 25} más`);
  console.log(`${iguales} de ${total} iguales`);
  if (fallas.length) process.exitCode = 1;
})().catch(e => { console.error(e); process.exit(1); });
