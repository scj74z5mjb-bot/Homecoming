// K123 · Hoja Q54, desde spec 6v8.54 puntos 1 y 2.
const { chromium } = require('playwright');
const path = require('path');
const APP = process.env.APP || path.join(__dirname, '../../../app/index.html');
const deuda = (id, name, type, balance, apr, min, due, ins = 0, onb = false) => ({ id, name, type, balance, apr, min, due, ins, onb });
function datos() {
  const vieja = deuda('old', 'Deuda vieja', 'card', 200000, 12, 20000, 1);
  return {
    vieja,
    lista: [vieja,
      deuda('a', 'Tarjeta nueva', 'card', 440000, 36, 46000, 5),
      deuda('b', 'Vence hoy', 'loan', 300000, 18, 30000, 20),
      deuda('c', 'Compra nueva', 'cuotas', 100000, 0, 25000, 10),
      deuda('e', 'Con pago', 'card', 250000, 24, 20000, 7),
      deuda('f', 'Faltan de anotar', 'card', 150000, 20, 10000, 3, 0, true)],
  };
}
function estado(lang, theme, D) {
  return { lang, theme, cur: '₡', onboarded: true, name: '', nameAsked: true, salary: 900000, hours: 173,
    essentials: 300000, payday: 30, budget: 500000, method: 'snowball', planDone: false,
    debts: [D.vieja], fund: { balance: 0, monthly: 0, log: [] }, yearly: [], aguinaldo: 0,
    payments: [{ id: 'pe', debt: 'e', date: '2026-11-08', total: 20000, interest: 0, ins: 0 }],
    toured: true, tips: { today: true, debts: true, money: true, progress: true }, pro: { on: true, g: [], q: { on: false, a: 0 } } };
}
async function terminar(pg, lang, theme) {
  await pg.evaluate(([lang, theme]) => {
    const D = datos(); S = estado(lang, theme, D); save(true); tab = 'debts'; render();
    wiz = { step: 5, edit: null, debts: D.lista, budget: 500000, fund: 0, method: 'snowball', more: 100000,
      base: { debts: [D.vieja], budget: 100000, fund: 0, method: 'snowball' } };
    wizFinish();
  }, [lang, theme]);
  await pg.waitForTimeout(200);
}
(async () => {
  const br = await chromium.launch({ executablePath: process.env.CHROME });
  let bien = 0, total = 0; const malos = [];
  const ok = (c, n, d) => { total++; if (c) bien++; else malos.push({ n, d }); };
  for (const w of [320, 390, 440]) for (const theme of ['light', 'dark']) for (const lang of ['es', 'en']) {
    const ctx = await br.newContext({ viewport: { width: w, height: 844 }, serviceWorkers: 'block', reducedMotion: 'reduce' });
    const pg = await ctx.newPage();
    await pg.clock.setFixedTime(new Date('2026-11-20T10:00:00-06:00'));
    await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof render === 'function');
    await pg.addScriptTag({ content: `window.deuda=${deuda.toString()};window.estado=${estado.toString()};window.datos=${datos.toString()};` });
    await terminar(pg, lang, theme);
    let x = await pg.evaluate(() => ({ sheet: document.getElementById('sheet')?.textContent, open: document.getElementById('sheet')?.classList.contains('open'),
      rows: [...document.querySelectorAll('.q54-fila')].map(e => ({ txt: e.textContent, checked: e.querySelector('input').checked, h: e.getBoundingClientRect().height, r: e.getBoundingClientRect().right })),
      overflow: document.documentElement.scrollWidth > innerWidth, pagos: S.payments.length, plan: S.planDone }));
    const titulo = lang === 'es' ? '¿Ya pagaste alguna de estas este mes?' : 'Did you already pay any of these this month?';
    const lead = lang === 'es' ? 'Tocaba pagarlas antes de hoy. Marcá las que ya pagaste y no te las vuelvo a pedir. El saldo que escribiste no cambia.' : "They were due before today. Check the ones you already paid and I won't ask for them again. The balance you entered stays the same.";
    ok(x.open && x.sheet.includes(titulo), `${w}/${theme}/${lang}: título`, x.sheet);
    ok(x.sheet.includes(lead), `${w}/${theme}/${lang}: frase exacta`, x.sheet);
    ok(x.rows.length === 2 && x.rows[0].txt.includes('Tarjeta nueva') && x.rows[1].txt.includes('Compra nueva'), `${w}/${theme}/${lang}: dos filas ordenadas`, x.rows);
    ok(x.rows.every(r => !r.checked && r.h >= 44 && r.r <= w), `${w}/${theme}/${lang}: casillas y medidas`, x.rows);
    ok(!x.overflow && x.pagos === 1 && x.plan, `${w}/${theme}/${lang}: sin desborde y plan guardado`, x);
    await pg.evaluate(() => closeSheet(true));
    ok(await pg.evaluate(() => S.payments.length === 1), `${w}/${theme}/${lang}: cerrar vale ninguna`);
    await terminar(pg, lang, theme);
    const saldo0 = await pg.evaluate(() => S.debts.find(d => d.id === 'a').balance);
    await pg.locator('[data-q54="a"]').check(); await pg.locator('#q54Save').click(); await pg.waitForTimeout(200);
    x = await pg.evaluate(() => ({ d: S.debts.find(d => d.id === 'a'), p: S.payments[S.payments.length - 1], n: S.payments.length,
      toast: document.getElementById('toast')?.textContent }));
    ok(x.n === 2 && x.d.balance === saldo0 && x.p.antes === 1 && x.p.total === 46000 && x.p.interest === 14155 && x.p.date === '2026-11-05',
      `${w}/${theme}/${lang}: guardar pago sin bajar saldo`, x);
    ok(!x.p.gave && !/horas a casa|hours home/i.test(x.toast || ''), `${w}/${theme}/${lang}: sin logro ni aviso de horas`, x);
    await ctx.close();
  }
  const ctx = await br.newContext({ viewport: { width: 390, height: 844 } }), pg = await ctx.newPage();
  await pg.clock.setFixedTime(new Date('2026-11-20T10:00:00-06:00')); await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof render === 'function');
  await pg.addScriptTag({ content: `window.deuda=${deuda.toString()};window.estado=${estado.toString()};window.datos=${datos.toString()};` });
  await pg.evaluate(() => { const D = datos(), nueva = deuda('z', 'Vence hoy', 'card', 100000, 20, 10000, 20); S = estado('es', 'light', D); save(true); tab = 'debts'; render();
    wiz = { step: 5, debts: [D.vieja, nueva], budget: 100000, fund: 0, method: 'snowball', more: 0, base: { debts: [D.vieja], budget: 100000, fund: 0, method: 'snowball' } }; wizFinish(); });
  await pg.waitForTimeout(100);
  ok(await pg.evaluate(() => !document.getElementById('sheet').classList.contains('open')), 'sin candidatas: no sale la hoja');
  await ctx.close(); await br.close();
  malos.forEach(m => console.log('FALLA', JSON.stringify(m)));
  console.log(`Q54 hoja: ${bien} de ${total} · requisitos, textos, medidas y guardado`); process.exitCode = bien === total ? 0 : 1;
})().catch(e => { console.error(e); process.exit(1); });
