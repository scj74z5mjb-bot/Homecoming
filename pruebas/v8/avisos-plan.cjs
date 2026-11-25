// spec 6v8.24 (16 nov; huecos 2 y 3 de la revisión de la referencia externa): dos avisos en Deudas › «Tu plan».
//  · póliza mayor que la cuota, cuando el plan no termina: una línea por préstamo (plan_poliza), con el nombre escapado;
//  · más de 1200 meses (el tope del motor), cuando el pago cubre mínimos, intereses y pólizas: plan_tope_min sin lo de más (la frase de arriba ya
//    dice «Si algún mes podés pagar más…»), plan_tope con lo de más (Wil 20:44:20Z, «Según el caso»).
//  · con solo compras a cuotas, siempre plan_tope_min (Wil 16 nov 21:31:54Z, «Sí, siempre la corta»: lo de más nunca va a una compra a cuotas);
//  · textos de Wil (20:44:20Z y 20:44:23Z), los dos idiomas finales (inglés: 21:31:36Z, «Sí, con installment»): ninguna línea con data-provisional.
// Controles: póliza igual a la cuota, pago que sí termina, 1200 meses justos. Español e inglés. Escrita antes de la capa 30: con la app sin la capa falla.
// Uso (desde pruebas/): NODE_PATH=$(npm root -g) node v8/avisos-plan.cjs   · APP= otra index.html · MUTANTE=1 apaga la capa (tiene que fallar)
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
const APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html');
const CHROME = process.env.CHROME || '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome';
const fallas = []; let casos = 0;
const ok = (c, m) => { casos++; if (!c) fallas.push(m); };
const NOM = 'Préstamo <b>x</b>';
const TXT = {   // spec 6v8.24, letra por letra
  es: { poliza: `En ${NOM}, la póliza (₡5,000) es más que la cuota (₡3,000). La póliza viene dentro de la cuota. Revisá esos dos datos.`,
    tope: 'Con este pago, tu plan tarda más de 100 años. Si pagás más, termina antes.', tope_min: 'Con este pago, tu plan tarda más de 100 años.' },
  en: { poliza: `On ${NOM}, the insurance (₡5,000) is more than the installment (₡3,000). Insurance is included in the installment. Check those two amounts.`,
    tope: 'With this payment, your plan takes more than 100 years. If you pay more, it ends sooner.', tope_min: 'With this payment, your plan takes more than 100 years.' } };
// la frase de arriba sin lo de más (plan_budget_min): con ella, el aviso del tope no repite «si pagás más»
const ARRIBA = { es: 'Si algún mes podés pagar más, vas a terminar antes.', en: 'If some month you can pay more, you will finish sooner.' };
const prest = (balance, apr, min, ins) => [{ id: 'p', name: NOM, type: 'loan', balance, apr, min, ins, due: 5, b0: balance }];
const cuota = (balance, min) => [{ id: 'c', name: NOM, type: 'cuotas', balance, apr: 0, min, ins: 0, due: 5, b0: balance }];
const PROMETE = { es: 'Si pagás más', en: 'If you pay more' };   // la frase larga: con solo compras a cuotas sería falsa
const CASOS = [   // [nombre, deudas, pago, avisos que tienen que salir]
  ['poliza_mayor_no_termina', prest(100000, 24, 3000, 5000), 3000, ['poliza']],
  ['poliza_mayor_pago_5000', prest(100000, 24, 3000, 5000), 5000, ['poliza']],
  ['control_poliza_mayor_pero_termina', prest(100000, 24, 3000, 5000), 10000, []],
  ['control_poliza_igual_a_la_cuota', prest(100000, 24, 3000, 3000), 3000, []],
  ['tope_10000_meses_sin_lo_de_mas', prest(1000000, 0, 100, 0), 100, ['tope_min']],
  ['tope_13334_meses_con_lo_de_mas', prest(2000000, 0, 100, 0), 150, ['tope']],
  ['control_1200_meses_justos', prest(120000, 0, 100, 0), 100, []],
  ['tope_1201_meses_sin_lo_de_mas', prest(120100, 0, 100, 0), 100, ['tope_min']],
  ['tope_1201_meses_con_lo_de_mas', prest(132110, 0, 100, 0), 110, ['tope']],
  ['control_plan_normal', prest(100000, 24, 10000, 0), 10000, []],
  // solo compras a cuotas (Wil 21:31:54Z): ₡100 × 1,300 cuotas; con lo de más o sin él, la corta. La frase de arriba es otra (plan_budget_min_cuo).
  ['cuotas_1300_sin_lo_de_mas', cuota(130000, 100), 100, ['tope_min'], 'cuo'],
  ['cuotas_1300_con_lo_de_mas', cuota(130000, 100), 150, ['tope_min'], 'cuo'],
  ['control_cuotas_1200_justas', cuota(120000, 100), 150, [], 'cuo'] ];

(async () => {
  if (!fs.existsSync(APP)) { console.log('no está ' + APP); process.exit(1); }
  const br = await chromium.launch({ executablePath: CHROME }); const R = {};
  for (const lang of ['es', 'en']) for (const [nombre, debts, budget, quiero, cuo] of CASOS) {
    const ctx = await br.newContext({ serviceWorkers: 'block', viewport: { width: 390, height: 844 } }); const pg = await ctx.newPage();
    const err = []; pg.on('pageerror', e => err.push(String(e.message).slice(0, 160)));
    await pg.clock.setFixedTime(new Date('2026-11-16T10:00:00-06:00'));
    await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof loadDemo === 'function');
    if (process.env.MUTANTE === '1') await pg.evaluate(() => { window.__v8AvisosPlan = false; });
    await pg.evaluate(([l, ds, b]) => { loadDemo('base'); S.onboarded = true; S.toured = true; S.lang = l; S.tips = { today: 1, debts: 1, savings: 1, progress: 1 };
      S.debts = ds; S.budget = b; S.payments = []; save(true); tab = 'debts'; render(); }, [lang, debts, budget]);
    await pg.waitForTimeout(500);
    const L = await pg.evaluate(() => { const h = document.querySelector('#view #planHead');
      const av = h ? [...h.querySelectorAll('[data-prov]')] : [];
      return { hay_tu_plan: !!h, avisos: av.map(e => [e.dataset.prov, e.textContent, e.dataset.provisional === '1', e.checkVisibility()]),
        afuera: [...document.querySelectorAll('#view [data-prov]')].length - av.length, b_creada: h ? h.querySelectorAll('b').length : -1,
        al_final: av.length ? h.lastElementChild === av[av.length - 1] : null, es_ok: plan().ok, arriba: h ? h.textContent : '',
        viejas: ['prov_poliza', 'prov_tope'].filter(k => k in I18N.es || k in I18N.en) }; });
    const et = `${lang}_${nombre}`; R[et] = L;
    ok(L.hay_tu_plan, `${et}: no hay «Tu plan»`);
    const base = quiero.map(k => k.replace('_min', ''));   // tope y tope_min son la misma línea (data-prov="tope") con su frase
    ok(JSON.stringify(L.avisos.map(a => a[0])) === JSON.stringify(base), `${et}: avisos ${JSON.stringify(L.avisos.map(a => a[0]))}, quiero ${JSON.stringify(base)}`);
    L.avisos.forEach(([k, txt, prov, vis], i) => {
      const q = quiero[i] || k;
      ok(txt === TXT[lang][q], `${et}: texto de ${q}: «${txt}», quiero «${TXT[lang][q]}»`);
      ok(prov === false, `${et}: ${k} con data-provisional (los dos idiomas ya son finales)`);
      ok(!(cuo && txt.includes(PROMETE[lang])), `${et}: con solo compras a cuotas el aviso promete «${PROMETE[lang]}»`);
      ok(vis, `${et}: ${k} no se ve`);
    });
    // «Según el caso»: la frase corta solo cuando la de arriba ya dice que pagar más termina antes
    if (quiero.includes('tope_min') && !cuo) ok(L.arriba.includes(ARRIBA[lang]), `${et}: sin lo de más la frase de arriba no dice «${ARRIBA[lang]}»`);
    if (quiero.includes('tope') && !cuo) ok(!L.arriba.includes(ARRIBA[lang]), `${et}: con lo de más la frase de arriba no tenía que decir «${ARRIBA[lang]}»`);
    ok(L.viejas.length === 0, `${et}: siguen las claves provisionales ${L.viejas}`);
    ok(L.afuera === 0, `${et}: avisos fuera de «Tu plan»`); ok(L.b_creada === 0, `${et}: el nombre con HTML creó un <b>`);
    if (quiero.length) ok(L.al_final === true, `${et}: el aviso no va al final de «Tu plan»`);
    if (nombre.startsWith('tope') || nombre.startsWith('cuotas')) ok(L.es_ok === false, `${et}: control: el motor tenía que dar plan que no termina`);
    if (nombre === 'control_1200_meses_justos' || nombre === 'control_cuotas_1200_justas') ok(L.es_ok === true, `${et}: control: con 1200 meses el motor termina`);
    ok(err.length === 0, `${et}: errores de consola ${JSON.stringify(err)}`);
    await ctx.close();
  }
  await br.close();
  console.log(JSON.stringify(R, null, 1));
  console.log(`avisos-plan: ${casos - fallas.length} de ${casos}`); fallas.forEach(f => console.log('FALLA ' + f));
  process.exit(fallas.length ? 1 : 0);
})();
