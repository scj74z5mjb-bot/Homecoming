// spec 6v8.11 a y b: los siete textos en inglés más cortos (Wil, tarjeta 1, 14 nov 08:54:45Z) y el precio del PRO en español con punto (sección M).
// Lee el diccionario y las pantallas: Deudas, Hoy y Tu plata en inglés con el ejemplo; ninguna pantalla en inglés dice el texto viejo.
// Uso (desde pruebas/): NODE_PATH=$(npm root -g) node v8/ingles.cjs   · APP= otra index.html (la 7.114 tiene que fallar)
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
const APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html');
const CHROME = process.env.CHROME || '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome';
const fallas = []; let casos = 0;
const ok = (c, m) => { casos++; if (!c) fallas.push(m); };
const EN = { due_on: 'due the {day}', due_day: 'due the {day}', focus_list: 'This month’s {n} payments', f_salary: 'Money in each month', f_min_card: 'Monthly minimum',
  wz3_h: 'How much do you set aside monthly for emergencies?', pa_q: 'Is that all for {name} this month?', yv_which_prev: 'The last one' };
const ES_IGUAL = { due_on: 'toca pagar el {day}', due_day: 'toca pagar el {day}', focus_list: 'Ver los {n} pagos del mes', f_salary: 'Lo que te llega al mes', f_min_card: 'Pago mínimo al mes',
  wz3_h: '¿Cuánto apartás al mes para tu ahorro de emergencia?', pa_q: '¿Pagaste todo lo de {name} este mes?', yv_which_prev: 'El que pasó' };
const VIEJO = ['due on the', 'payments this month', 'What comes in each month', 'Minimum payment a month', 'Is that everything for', 'The one that passed'];

(async () => {
  if (!fs.existsSync(APP)) { console.log('no está ' + APP); process.exit(1); }
  const br = await chromium.launch({ executablePath: CHROME });
  const ctx = await br.newContext({ viewport: { width: 390, height: 844 }, serviceWorkers: 'block', reducedMotion: 'reduce' });
  const pg = await ctx.newPage(); const err = []; pg.on('pageerror', e => err.push(String(e.message).slice(0, 160)));
  await pg.clock.setFixedTime(new Date('2026-11-11T10:00:00-06:00'));
  await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof loadDemo === 'function');
  const d = await pg.evaluate(() => ({ en: I18N.en, es: I18N.es }));
  for (const k in EN) { ok(d.en[k] === EN[k], `en.${k} = «${d.en[k]}», tenía que ser «${EN[k]}»`); ok(d.es[k] === ES_IGUAL[k], `es.${k} cambió: «${d.es[k]}»`); }
  // spec 6v8.63 (24 nov): el precio del PRO salió del diccionario (no se cobra; Wil 19 nov). Antes: «US$4.99 al mes o…» con punto (6v8.11 b)
  ok(!('pp_off_price' in d.es), `es.pp_off_price sigue: «${d.es.pp_off_price}»`);
  ok(!('pp_off_price' in d.en), `en.pp_off_price sigue: «${d.en.pp_off_price}»`);
  ok(Object.keys(d.es).length === Object.keys(d.en).length, 'la paridad ES/EN cambió');
  // pantallas en inglés
  const vistas = await pg.evaluate(async () => { const espera = ms => new Promise(r => setTimeout(r, ms)), o = {};
    loadDemo('base'); S.toured = true; S.lang = 'en'; save(true);
    for (const tb of ['today', 'debts', 'savings']) { tab = tb; render(); await espera(300); o[tb] = document.getElementById('view').innerText.replace(/\s+/g, ' '); }
    closeSheet(true); shIng(false); await espera(300); o.ing = document.getElementById('sheet').innerText.replace(/\s+/g, ' '); closeSheet(true);
    return o; });
  ok(/due the \d+(st|nd|rd|th)\b/.test(vistas.debts), 'Deudas en inglés no dice «due the Nth»');
  ok(/This month’s \d+ payments/.test(vistas.today), 'Hoy en inglés no dice «This month’s N payments»');
  ok(/Money in each month/.test(vistas.ing), 'la hoja de lo que te llega, en inglés, no dice «Money in each month»');
  for (const v of VIEJO) for (const tb in vistas) ok(!vistas[tb].includes(v), `${tb} en inglés todavía dice «${v}»`);
  ok(!err.length, `errores de consola: ${err.slice(0, 3).join(' | ')}`);
  await br.close();
  console.log(`${casos - fallas.length} de ${casos} · siete textos en inglés, sin el precio (spec 6v8.11 a y 6v8.63)`);
  for (const f of fallas.slice(0, 20)) console.log(' ✗ ' + f);
  process.exit(fallas.length ? 1 : 0);
})();
