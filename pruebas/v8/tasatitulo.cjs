// spec 6v8.35 (PASE fila 44; Wil 17 nov, tarjeta de 13:42:21Z): el título de la tarea única de la tasa.
// Casos (reloj fijo, miércoles 11 nov 2026; la tarjeta de arriba de 6v8.28 ya salió, queda la tarea):
//   A  una deuda con «No la sé»: título «No has puesto la tasa de una deuda» y la frase de siempre (st_rate_b con su nombre);
//      dos y tres: «No has puesto la tasa de tus deudas» y la frase sin nombre; 440/390/320, día y noche, ES y EN;
//      el título y la frase enteros (sin cortar, dentro de la pantalla), «Recordame la otra semana» debajo; mide cuántos renglones
//   B  lo que no cuenta: una deuda en ₡0 con «No la sé» y otra con el 20 % de la bienvenida (aprAssumed sin aprUnknown):
//      con una deuda de verdad, sigue el título de una; sin ninguna, no hay tarea
//   C  tocar la tarea abre la hoja de la primera deuda sin tasa, en el campo de la tasa; al guardar la real (24), la tarea sigue
//      con la otra y pasa al título de una deuda con su nombre; al guardar la segunda, no hay tarea
//   D  los textos nuevos están en los dos idiomas (paridad)
// Uso (desde pruebas/): NODE_PATH=$(npm root -g) node v8/tasatitulo.cjs · APP= otra index.html · MUTANTE=1 la capa apagada (tiene que fallar)
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
const APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html');
const CHROME = process.env.CHROME || '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome';
const MIE = '2026-11-11T10:00:00-06:00';
const ES = { t1: 'No has puesto la tasa de una deuda', tn: 'No has puesto la tasa de tus deudas',
  bn: 'Usan el máximo legal porque no sabías la tasa. Con la real, tu plan es más exacto.' };
// 6v8.44 (Wil 19 nov 17:57:49Z, «Solo los tres de la tasa»): el inglés nuevo de los tres textos
const EN = { t1: "You haven't entered a rate for one debt", tn: "You haven't entered rates for your debts",
  bn: 'They use the legal maximum because you did not know the rate. With the real ones, your plan is more accurate.' };
const fallas = [], renglones = {}; let casos = 0;
const ok = (c, m) => { casos++; if (!c) fallas.push(m); };

// prep: cuántas deudas en «No la sé» (n), y las que no cuentan (cero: una en ₡0 con «No la sé»; supuesta: el 20 % de la bienvenida)
async function pagina(ctx, lang, tema, n, extra) {
  const pg = await ctx.newPage(); const err = [];
  pg.on('pageerror', e => err.push(String(e.message).slice(0, 160)));
  if (process.env.MUTANTE === '1') await pg.addInitScript(() => { window.__v8TasaTitulo = false; });
  await pg.clock.setFixedTime(new Date(MIE));
  await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof loadDemo === 'function');
  const info = await pg.evaluate(([l, tm, n, extra]) => { loadDemo('base'); S.demo = false; S.onboarded = true; S.toured = true; S.tourStep = null; S.lang = l; S.theme = tm;
    S.tips = { today: 1, debts: 1, savings: 1, progress: 1 }; S.nudge = { k36: '2026-11-11', yp: localISO(paydays().next) };
    S.debts.forEach(x => { x.aprUnknown = false; x.aprAssumed = false; });
    const con = S.debts.filter(d => d.balance > .005);
    if (con.length < Math.max(3, n + (extra ? 2 : 0))) return { faltan: con.length };
    for (let i = 0; i < n; i++) { con[i].aprUnknown = true; con[i].apr = 36.48; }
    if (extra) { const z = con[n]; z.aprUnknown = true; z.apr = 36.48; z.balance = 0; const a = con[n + 1]; a.aprAssumed = true; a.apr = 20; }
    S.tasaUnaVez = { d: '2026-11-10', ok: 1 }; delete S.tasaSemana;
    save(true); if (typeof applyTheme === 'function') applyTheme(); tab = 'today'; render(); scrollTo(0, 0);
    return { nombres: con.slice(0, n).map(d => d.name), ids: con.slice(0, n).map(d => String(d.id)) }; }, [lang, tema, n, !!extra]);
  await pg.waitForTimeout(700);
  return { pg, err, info };
}
const LEER = () => {
  const fila = document.querySelector('#view #stepsCard .step-row[data-step="rate"]');
  const o = { tarea: !!fila && fila.checkVisibility(), lista: stepsList().map(x => x.k), b1: I18N[S.lang].st_rate_b };
  if (!fila) return o;
  // la fila: <button class="step"><span class="n">01</span><span class="c"><strong>título</strong><span>frase</span></span>…
  const st = fila.querySelector('.step') || fila, tit = st.querySelector('.c > strong'), fr = st.querySelector('.c > span'), W = innerWidth, sw = document.documentElement.scrollWidth;
  const caja = e => { if (!e) return null; const r = e.getBoundingClientRect(), lh = parseFloat(getComputedStyle(e).lineHeight) || (parseFloat(getComputedStyle(e).fontSize) * 1.25);
    return { txt: e.textContent.trim(), dentro: r.left >= -0.5 && r.right <= W + 0.5 && sw <= W, corta: e.scrollWidth > e.clientWidth + 1 || e.scrollHeight > e.clientHeight + 1, renglones: Math.round(r.height / lh) }; };
  o.tit = caja(tit); o.fr = caja(fr);
  const b = fila.querySelector('.step-no'); o.boton = b ? { txt: b.textContent.trim(), vis: b.checkVisibility(), debajo: b.getBoundingClientRect().top >= (fr || tit).getBoundingClientRect().bottom - 1 } : null;
  return o;
};
const leer = pg => pg.evaluate(LEER);
const guardarTasa = async (pg, v) => { await pg.fill('#dApr', ''); await pg.type('#dApr', v); await pg.waitForTimeout(200);
  await pg.evaluate(() => { const b = document.querySelector('#sheet.open [data-action="debt-save"]') || [...document.querySelectorAll('#sheet.open button')].find(x => /^(Guardar|Save)$/.test(x.textContent.trim())); b.click(); });
  await pg.waitForTimeout(900);
  await pg.evaluate(() => { if (typeof closeSheet === 'function' && document.querySelector('#sheet.open')) closeSheet(); tab = 'today'; render(); scrollTo(0, 0); }); await pg.waitForTimeout(500); };
const tocarTarea = async pg => { await pg.click('#view #stepsCard .step-row[data-step="rate"] [data-action="edit"]'); await pg.waitForTimeout(900);
  return pg.evaluate(() => { const s = document.querySelector('#sheet.open'), f = document.getElementById('dApr');
    return { hoja: !!s, texto: s ? s.textContent + ' ' + [...s.querySelectorAll('input')].map(i => i.value).join(' ') : '', campo: !!f && f.checkVisibility(), foco: document.activeElement && document.activeElement.id }; }); };

(async () => {
  if (!fs.existsSync(APP)) { console.log('no está ' + APP); process.exit(1); }
  const br = await chromium.launch({ executablePath: CHROME });
  const nuevo = (W, H, tema) => br.newContext({ serviceWorkers: 'block', timezoneId: 'America/Costa_Rica', locale: 'es-CR', viewport: { width: W, height: H }, colorScheme: tema === 'dark' ? 'dark' : 'light' });

  // ---- D: paridad de los textos nuevos
  { const ctx = await nuevo(390, 844, 'light'); const { pg } = await pagina(ctx, 'es', 'light', 1);
    const P = await pg.evaluate(() => ['st_rate_t1', 'st_rate_tn', 'st_rate_bn'].map(k => [k, I18N.es[k], I18N.en[k]]));
    for (const [k, e, n] of P) { const q = k.slice(8); ok(e === ES[q] && n === EN[q], `paridad: ${k} no es el texto aprobado (${e} / ${n})`); }
    await ctx.close(); }

  // ---- A: una, dos y tres deudas, a cada ancho, día y noche, ES y EN
  for (const lang of ['es', 'en']) for (const [W, H] of [[440, 956], [390, 844], [320, 568]]) for (const tema of ['light', 'dark']) for (const n of [1, 2, 3]) {
    const et = `${lang}_${W}_${tema}_${n}`, T = lang === 'es' ? ES : EN, ctx = await nuevo(W, H, tema);
    const { pg, err, info } = await pagina(ctx, lang, tema, n);
    if (info.faltan != null) { ok(false, `${et}: el ejemplo «base» tiene ${info.faltan} deudas con saldo`); await ctx.close(); continue; }
    const L = await leer(pg);
    const fr1 = L.b1.replace('{name}', info.nombres[0]).replace('{rate}', '36.48');
    ok(L.tarea && L.lista.filter(k => k === 'rate').length === 1, `${et}: no hay una sola tarea de la tasa (${L.lista})`);
    ok(L.tit && L.tit.txt === (n === 1 ? T.t1 : T.tn), `${et}: el título no es «${n === 1 ? T.t1 : T.tn}» (${L.tit && L.tit.txt})`);
    ok(L.fr && L.fr.txt === (n === 1 ? fr1 : T.bn), `${et}: la frase no es la que va (${L.fr && L.fr.txt})`);
    ok(L.tit && L.tit.dentro && !L.tit.corta && L.fr && L.fr.dentro && !L.fr.corta, `${et}: el título o la frase se salen o se cortan (${JSON.stringify([L.tit, L.fr])})`);
    ok(L.boton && L.boton.vis && L.boton.debajo, `${et}: «Recordame la otra semana» no está debajo (${JSON.stringify(L.boton)})`);
    if (L.tit) renglones[`${lang}_${W}_${n === 1 ? 'una' : 'varias'}`] = L.tit.renglones;
    ok(err.length === 0, `${et}: errores ${JSON.stringify(err)}`); await ctx.close();
  }

  for (const lang of ['es', 'en']) {
    const T = lang === 'es' ? ES : EN;
    // ---- B: lo que no cuenta
    { const et = `${lang}_no_cuenta`, ctx = await nuevo(390, 844, 'light');
      let { pg, err } = await pagina(ctx, lang, 'light', 1, true); let L = await leer(pg);
      ok(L.tit && L.tit.txt === T.t1, `${et}: con una deuda de verdad, una en ₡0 y una con el 20 %, el título no es el de una (${L.tit && L.tit.txt})`);
      await pg.close(); ({ pg, err } = await pagina(ctx, lang, 'light', 0, true)); L = await leer(pg);
      ok(!L.tarea && !L.lista.includes('rate'), `${et}: sin deudas de verdad en «No la sé» hay tarea (${L.lista})`);
      ok(err.length === 0, `${et}: errores ${JSON.stringify(err)}`); await ctx.close(); }
    // ---- C: tocar, guardar la real, sigue con la otra
    { const et = `${lang}_tocar`, ctx = await nuevo(390, 844, 'light');
      const { pg, err, info } = await pagina(ctx, lang, 'light', 2);
      let h = await tocarTarea(pg);
      ok(h.hoja && h.campo && h.texto.includes(info.nombres[0]) && !h.texto.includes(info.nombres[1]), `${et}: tocar la tarea no abre la hoja de «${info.nombres[0]}» en la tasa (${JSON.stringify({ ...h, texto: h.texto.slice(0, 80) })})`);
      if (h.campo) await guardarTasa(pg, '24');
      let L = await leer(pg); const fr2 = L.b1.replace('{name}', info.nombres[1]).replace('{rate}', '36.48');
      ok(L.tit && L.tit.txt === T.t1 && L.fr && L.fr.txt === fr2, `${et}: al guardar la primera, la tarea no pasa a una deuda con «${info.nombres[1]}» (${JSON.stringify([L.tit && L.tit.txt, L.fr && L.fr.txt])})`);
      const real = await pg.evaluate(id => { const d = S.debts.find(x => String(x.id) === id); return d && [d.aprUnknown, d.apr]; }, info.ids[0]);
      ok(real && real[0] === false && +real[1] === 24, `${et}: la primera no quedó con 24 real (${real})`);
      h = await tocarTarea(pg);
      ok(h.hoja && h.texto.includes(info.nombres[1]), `${et}: con una, tocar no abre «${info.nombres[1]}»`);
      if (h.campo) await guardarTasa(pg, '18');
      L = await leer(pg);
      ok(!L.tarea && !L.lista.includes('rate'), `${et}: con las dos guardadas sigue la tarea (${L.lista})`);
      ok(err.length === 0, `${et}: errores ${JSON.stringify(err)}`); await ctx.close(); }
  }

  await br.close();
  console.log(JSON.stringify({ renglones_del_titulo: renglones }, null, 1));
  console.log(fallas.slice(0, 40).join('\n'));
  console.log(`\n${casos - fallas.length} de ${casos}` + (process.env.MUTANTE ? ` (MUTANTE=${process.env.MUTANTE})` : ''));
  process.exit(fallas.length ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
