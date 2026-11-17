// spec 6v8.33 reglas 2 y 3 (PASE fila 43; Wil 17 nov 05:44:55Z y 06:22:25Z): la tarea «Revisá una tasa» se puede quitar con «Recordame la otra
// semana» (st_rate_no, .step-no) y vuelve el lunes siguiente; vuelve antes si otra deuda pasa a «No la sé»; deja de salir con la tasa real.
// Casos (reloj fijo; el miércoles 11 nov 2026, el lunes siguiente es el 16):
//   A  el botón: debajo de la tarea, su texto en ES y EN, 44 px de alto o más, dentro de la pantalla y sin cortarse a 440/390/320, día y noche;
//      la forma de «No tengo» (misma clase y misma letra)
//   B  tocarlo: la tarea sale, la marca se guarda (día e ids) y sigue fuera al cerrar y abrir la app el mismo día
//   C  el domingo 15 sigue fuera; el lunes 16 vuelve (sin la tarjeta de arriba); se quita otra vez y vuelve el lunes 23
//   D  quitada, otra deuda pasa a «No la sé» la misma semana: la tarea vuelve
//   E  con la tasa real guardada: ni tarea ni botón; controles: «No tengo» de «Gastos del año» sigue igual
// Uso (desde pruebas/): NODE_PATH=$(npm root -g) node v8/tasasemana.cjs · APP= otra index.html
//   MUTANTE=1 la capa apagada · MUTANTE=2 vuelve al día siguiente (no el lunes) · MUTANTE=3 no mira las deudas nuevas. Los tres tienen que fallar.
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
const APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html');
const CHROME = process.env.CHROME || '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome';
const KEY = 'homecoming.v7.proto';
const MIE = '2026-11-11T10:00:00-06:00', DOM = '2026-11-15T21:00:00-06:00', LUN = '2026-11-16T07:00:00-06:00', DOM2 = '2026-11-22T10:00:00-06:00', LUN2 = '2026-11-23T08:00:00-06:00';
const fallas = []; let casos = 0;
const ok = (c, m) => { casos++; if (!c) fallas.push(m); };

async function pagina(ctx, fecha, prep, lang, tema) {
  const pg = await ctx.newPage(); const err = [];
  pg.on('pageerror', e => err.push(String(e.message).slice(0, 160)));
  if (process.env.MUTANTE === '1') await pg.addInitScript(() => { window.__v8TasaSemana = false; });
  if (process.env.MUTANTE === '2') await pg.addInitScript(() => { window.__v8TasaSemanaMal = 'dia'; });
  if (process.env.MUTANTE === '3') await pg.addInitScript(() => { window.__v8TasaSemanaMal = 'nueva'; });
  await pg.clock.setFixedTime(new Date(fecha));
  await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof loadDemo === 'function');
  if (prep) await pg.evaluate(([l, tm]) => { loadDemo('base'); S.demo = false; S.onboarded = true; S.toured = true; S.tourStep = null; S.lang = l; S.theme = tm;
    S.tips = { today: 1, debts: 1, savings: 1, progress: 1 }; S.nudge = { k36: '2026-11-11', yp: localISO(paydays().next) };
    S.debts.forEach(x => { x.aprUnknown = false; x.aprAssumed = false; }); const d = S.debts[0]; d.aprUnknown = true; d.apr = 36.48;
    S.tasaUnaVez = { d: '2026-11-10', ok: 1 };   // la tarjeta de arriba ya salió (6v8.28): queda la tarea
    save(true); if (typeof applyTheme === 'function') applyTheme(); tab = 'today'; render(); scrollTo(0, 0); }, [lang, tema]);
  else await pg.evaluate(() => { if (tab !== 'today') { tab = 'today'; render(); } scrollTo(0, 0); });
  await pg.waitForTimeout(700);
  return { pg, err };
}
const LEER = () => {
  const v = document.getElementById('view'), fila = v.querySelector('#stepsCard .step-row[data-step="rate"]'), b = fila && fila.querySelector('.step-no');
  let m = null; try { m = (JSON.parse(localStorage.getItem('homecoming.v7.proto')) || {}).tasaSemana || null; } catch (e) {}
  const o = { tarea: !!fila && fila.checkVisibility(), tarjeta: !!v.querySelector('#tasaCard'), lista: stepsList().map(x => x.k), marca: m, esp: I18N[S.lang].st_rate_no, ids: S.debts.filter(d => d.aprUnknown && d.balance > .005).map(d => String(d.id)) };
  if (b) { const r = b.getBoundingClientRect(), cs = getComputedStyle(b); o.btn = { txt: b.textContent.trim(), alto: r.height, dentro: r.left >= -0.5 && r.right <= innerWidth + 0.5 && document.documentElement.scrollWidth <= innerWidth,
    corta: b.scrollWidth > b.clientWidth + 1, letra: cs.fontWeight + ' ' + cs.fontSize + ' ' + cs.color, clase: b.className, vis: b.checkVisibility(),
    bajoTarea: r.top >= fila.querySelector('.step').getBoundingClientRect().bottom - 12 }; }
  return o;
};
const leer = pg => pg.evaluate(LEER);
const tocar = async pg => { await pg.click('#view #stepsCard [data-action="tasa-semana"]'); await pg.waitForTimeout(900); };

(async () => {
  if (!fs.existsSync(APP)) { console.log('no está ' + APP); process.exit(1); }
  const br = await chromium.launch({ executablePath: CHROME });
  const nuevo = (W, H, tema) => br.newContext({ serviceWorkers: 'block', timezoneId: 'America/Costa_Rica', locale: 'es-CR', viewport: { width: W, height: H }, colorScheme: tema === 'dark' ? 'dark' : 'light' });
  // la letra de «No tengo» (control de forma): la misma clase en la misma tarjeta
  const noTengo = async pg => pg.evaluate(() => { const L = stepsList(); const keep = S.debts.map(d => d.aprUnknown); S.debts.forEach(d => { d.aprUnknown = false; }); const yr = S.yearly, dm = S.dismissed, ag = [S.aguinaldo, S.aguiYear]; S.yearly = []; S.dismissed = {}; S.aguinaldo = 100000; S.aguiYear = today().getFullYear(); render(true);   /* sin el paso del aguinaldo (nov.) y sin gastos del año: «Gastos del año» de primero, con «No tengo» */
    const b = document.querySelector('#view #stepsCard [data-step="yearly"] .step-no'); const o = b ? { txt: b.textContent.trim(), letra: getComputedStyle(b).fontWeight + ' ' + getComputedStyle(b).fontSize + ' ' + getComputedStyle(b).color } : null;
    S.debts.forEach((d, i) => { d.aprUnknown = keep[i]; }); S.yearly = yr; S.dismissed = dm; S.aguinaldo = ag[0]; S.aguiYear = ag[1]; render(true); return o; });

  // ---- A: el botón a cada ancho, día y noche, ES y EN
  for (const lang of ['es', 'en']) for (const [W, H] of [[440, 956], [390, 844], [320, 568]]) for (const tema of ['light', 'dark']) {
    const et = `${lang}_${W}_${tema}`, ctx = await nuevo(W, H, tema);
    const { pg, err } = await pagina(ctx, MIE, true, lang, tema); const L = await leer(pg);
    ok(L.tarea && !L.tarjeta, `${et}: control: no está la tarea «Revisá una tasa» sola (${L.tarea}, tarjeta ${L.tarjeta}, ${L.lista})`);
    ok(L.btn && L.btn.vis && L.btn.txt === L.esp, `${et}: el botón no está o no dice «${L.esp}» (${JSON.stringify(L.btn)})`);
    if (L.btn) {
      ok(L.btn.alto >= 43.5 && L.btn.dentro && !L.btn.corta && L.btn.bajoTarea, `${et}: el botón mide menos de 44, se sale, se corta o no va debajo de la tarea (${JSON.stringify(L.btn)})`);
      const nt = await noTengo(pg);
      ok(nt && L.btn.clase === 'step-no' && nt.letra === L.btn.letra, `${et}: no tiene la forma de «No tengo» (${JSON.stringify([nt, L.btn.clase, L.btn.letra])})`);
    }
    ok(err.length === 0, `${et}: errores ${JSON.stringify(err)}`); await ctx.close();
  }
  for (const lang of ['es', 'en']) {
    // ---- B y C: quitar, el mismo día, el domingo, el lunes; quitar otra vez, el domingo 22 y el lunes 23
    { const et = `${lang}_semana`, ctx = await nuevo(390, 844, 'light');
      let { pg, err } = await pagina(ctx, MIE, true, lang, 'light'); let L = await leer(pg); const e = [...err];
      if (L.btn) await tocar(pg); L = await leer(pg);
      ok(!L.tarea && !L.lista.includes('rate'), `${et}: al tocar «${L.esp}» la tarea sigue (${L.lista})`);
      ok(L.marca && L.marca.d === '2026-11-11' && JSON.stringify(L.marca.ids) === JSON.stringify(L.ids), `${et}: la marca no se guardó bien (${JSON.stringify(L.marca)})`);
      const pasos = async (fecha, quiere, que) => { await pg.close(); ({ pg, err } = await pagina(ctx, fecha, false, lang, 'light')); e.push(...err); L = await leer(pg);
        ok(quiere ? (L.tarea && !L.tarjeta) : (!L.tarea && !L.lista.includes('rate')), `${et}: ${que} (${L.tarea}, tarjeta ${L.tarjeta}, ${L.lista})`); };
      await pasos(MIE, false, 'al abrir otra vez el mismo día volvió la tarea');
      await pasos(DOM, false, 'el domingo 15 ya volvió la tarea');
      await pasos(LUN, true, 'el lunes 16 no volvió la tarea (o volvió la tarjeta)');
      if (L.btn) await tocar(pg); L = await leer(pg);
      ok(!L.tarea && L.marca && L.marca.d === '2026-11-16', `${et}: el lunes 16 no se pudo quitar otra vez (${JSON.stringify(L.marca)})`);
      await pasos(DOM2, false, 'el domingo 22 ya volvió la tarea');
      await pasos(LUN2, true, 'el lunes 23 no volvió la tarea');
      ok(e.length === 0, `${et}: errores ${JSON.stringify(e)}`); await ctx.close(); }
    // ---- D: quitada, otra deuda pasa a «No la sé» la misma semana
    { const et = `${lang}_deuda_nueva`, ctx = await nuevo(390, 844, 'light');
      const { pg, err } = await pagina(ctx, MIE, true, lang, 'light'); let L = await leer(pg);
      if (L.btn) await tocar(pg); L = await leer(pg);
      ok(!L.tarea, `${et}: control: la tarea no se quitó`);
      await pg.evaluate(() => { const d = S.debts.find(x => !x.aprUnknown && x.balance > .005 && x.type !== 'cuotas'); d.aprUnknown = true; d.apr = 36.48; save(true); tab = 'today'; render(true); }); await pg.waitForTimeout(500);
      L = await leer(pg);
      ok(L.tarea && L.ids.length === 2, `${et}: otra deuda pasó a «No la sé» y la tarea no volvió (${L.tarea}, ${L.ids}, ${L.lista})`);
      ok(err.length === 0, `${et}: errores ${JSON.stringify(err)}`); await ctx.close(); }
    // ---- E: con la tasa real, ni tarea ni botón
    { const et = `${lang}_tasa_real`, ctx = await nuevo(390, 844, 'light');
      const { pg, err } = await pagina(ctx, MIE, true, lang, 'light');
      await pg.evaluate(() => { const d = S.debts[0]; d.aprUnknown = false; d.apr = 24; save(true); render(true); }); await pg.waitForTimeout(400);
      const L = await leer(pg);
      ok(!L.tarea && !L.btn && !L.lista.includes('rate'), `${et}: con la tasa real sigue la tarea o el botón`);
      ok(err.length === 0, `${et}: errores ${JSON.stringify(err)}`); await ctx.close(); }
  }
  await br.close();
  console.log(`tasasemana: ${casos - fallas.length} de ${casos}`); fallas.forEach(f => console.log('FALLA ' + f));
  process.exit(fallas.length ? 1 : 0);
})();
