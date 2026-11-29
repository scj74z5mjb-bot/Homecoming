// K176 (spec 6v8.14, nota del 29 nov): en la hoja de una deuda nueva, la línea de antes de guardar («Tu pago al mes pasa a {amount}.»,
// #dBudNote) dice lo que se guarda. Con la tasa en blanco se cuenta con capRate(), la tasa que 6v8.14 guarda; antes contaba 0 %, y con un
// mínimo mayor que el saldo decía un mes de intereses menos (Revisión, revision/2026-11-29-k176/: z001 decía $27,865 y se guardaba $28,553).
// Casos fijos (390 × 844):
//   z001_es, z001_en · dólares, pago al mes 0, las dos deudas de z001 (seis.json), tarjeta nueva $27,414.24 con mínimo $82,249.72, tasa en blanco;
//   colones · lo mismo en colones: tarjeta nueva ₡100,000 con mínimo ₡150,000, tasa en blanco;
//   cero (control) · la misma tarjeta con «0» escrito: la línea cuenta 0 % y también dice lo que se guarda (pasa con y sin el arreglo).
// En cada uno: la línea sale, su monto es money(S.budget) después de «Guardar», no sale la pregunta de K165, y la tasa guardada es la esperada.
// Control del campo: #dApr sigue como lo dejó la persona después de cada input de saldo, tasa, mínimo y póliza, y la app no lo escribe
// mientras se llena saldo, mínimo o póliza: el setter de value va envuelto (de revision/2026-11-29-k176-union/sonda/escribe_tasa.cjs)
// y cuenta cada escritura sobre #dApr, también una que se deshace enseguida.
// Uso (desde pruebas/): NODE_PATH=$(npm root -g) node v8/k176_linea.cjs   · APP= otra index.html · MUTANTE=1 (window.__k176=false) tiene que fallar.
// MUTANTE=2 escribe en #dApr y lo vacía en el mismo input del saldo (el valor final no cambia): tiene que fallar por el setter.
// Sale con 1 si algo falla.
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
const APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html');
const CHROME = process.env.CHROME || '/opt/pw-browsers/chromium';
const MUT = process.env.MUTANTE === '1', MUT2 = process.env.MUTANTE === '2';
const fallas = []; let casos = 0;
const ok = (c, m) => { casos++; if (!c) fallas.push(m); };

const Z001 = [{ type: 'card', balance: 0.006, min: 427.55, apr: 33 }, { type: 'loan', balance: 8038.84, min: 448.19, apr: 33 }];
const COL = [{ type: 'card', balance: 500000, min: 25000, apr: 36 }];
const CASOS = [
  { k: 'z001_es', lang: 'es', cur: '$', antes: Z001, nueva: { dBal: '27414.24', dMin: '82249.72', dApr: '' }, tasa: 'cap' },
  { k: 'z001_en', lang: 'en', cur: '$', antes: Z001, nueva: { dBal: '27414.24', dMin: '82249.72', dApr: '' }, tasa: 'cap' },
  { k: 'colones', lang: 'es', cur: '₡', antes: COL, nueva: { dBal: '100000', dMin: '150000', dApr: '' }, tasa: 'cap' },
  { k: 'cero', lang: 'es', cur: '$', antes: Z001, nueva: { dBal: '27414.24', dMin: '82249.72', dApr: '0' }, tasa: 0, control: true },
];

async function pagina(ctx, c) {
  const pg = await ctx.newPage(); pg.__err = [];
  await pg.addInitScript(() => { const d = Object.getOwnPropertyDescriptor(HTMLInputElement.prototype, 'value'); window.__w = []; window.__en = '';
    Object.defineProperty(HTMLInputElement.prototype, 'value', { get() { return d.get.call(this); }, set(v) { if (this.id === 'dApr' && window.__en) window.__w.push([window.__en, String(v)]); return d.set.call(this, v); }, configurable: true }); });
  pg.on('pageerror', e => pg.__err.push(String(e.message).slice(0, 160)));
  pg.on('console', m => { if (m.type() === 'error' && !/favicon/.test(m.text())) pg.__err.push(m.text().slice(0, 160)); });
  await pg.clock.setFixedTime(new Date('2026-11-29T10:00:00-06:00'));
  await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof shDebt === 'function' && typeof debtBudNote === 'function');
  if (MUT) await pg.evaluate(() => { window.__k176 = false; });
  if (MUT2) await pg.evaluate(() => document.addEventListener('input', e => { if (e.target && e.target.id === 'dBal') { const a = document.getElementById('dApr'); if (a) { const v = a.value; a.value = '30'; a.value = v; } } }, true));
  await pg.evaluate(c => {
    loadDemo('base'); S.onboarded = true; S.toured = true; S.tips = { today: 1, debts: 1, savings: 1, progress: 1 }; S.lang = c.lang; S.cur = c.cur;
    S.payments = []; S.budget = 0;
    S.debts = c.antes.map((d, i) => ({ id: 'a' + i, name: 'Deuda ' + (i + 1), type: d.type, balance: d.balance, apr: d.apr, min: d.min, due: 10, ins: 0, b0: d.balance }));
    save(true); tab = 'debts'; render();
  }, c);
  await pg.waitForTimeout(300);
  return pg;
}
const CAMPO = () => { const f = document.getElementById('dApr'); return f ? f.value : null; };

(async () => {
  if (!fs.existsSync(APP)) { console.log('no está ' + APP); process.exit(1); }
  const br = await chromium.launch({ executablePath: CHROME });
  for (const c of CASOS) {
    const ctx = await br.newContext({ viewport: { width: 390, height: 844 }, serviceWorkers: 'block', reducedMotion: 'reduce' });
    const pg = await pagina(ctx, c);
    await pg.evaluate(() => { closeSheet && closeSheet(true); shDebt(); }); await pg.waitForTimeout(350);
    await pg.click('#sheet #dType [data-v=card]'); await pg.waitForTimeout(120);
    await pg.fill('#sheet #dName', 'Nueva');
    const campo = [];
    for (const k of ['dBal', 'dApr', 'dMin']) { await pg.evaluate(k => { window.__en = k === 'dApr' ? '' : k; }, k); await pg.fill('#sheet #' + k, c.nueva[k]); await pg.waitForTimeout(60); campo.push([k, await pg.evaluate(CAMPO)]); }
    await pg.evaluate(() => { window.__en = ''; });
    if (await pg.evaluate(() => !!document.querySelector('#sheet #dDue'))) {
      if (await pg.evaluate(() => document.querySelector('#sheet #dDue').tagName === 'SELECT')) await pg.selectOption('#sheet #dDue', '10'); else await pg.fill('#sheet #dDue', '10');
    }
    await pg.waitForTimeout(150);
    const linea = await pg.evaluate(() => { const e = document.getElementById('dBudNote'); return e && e.style.display !== 'none' ? e.textContent.trim() : ''; });
    // el campo de la tasa: sigue como lo dejó la persona después de cada input (saldo antes de escribir la tasa: vacío; tasa y mínimo: lo escrito)
    const esperadoCampo = c.nueva.dApr;
    ok(campo.every(([k, v]) => v === (k === 'dBal' ? '' : esperadoCampo)), `${c.k}: la tasa cambió en el campo al escribir: ${JSON.stringify(campo)}`);
    // la póliza (préstamo): pasar a préstamo, escribir la póliza, el campo de la tasa sigue igual; volver a tarjeta
    await pg.click('#sheet #dType [data-v=loan]'); await pg.waitForTimeout(120);
    let poliza = null;
    if (await pg.evaluate(() => { const e = document.querySelector('#sheet #dIns'); return !!e && e.offsetParent !== null; })) {
      await pg.evaluate(() => { window.__en = 'dIns'; }); await pg.fill('#sheet #dIns', '10'); await pg.waitForTimeout(60); poliza = await pg.evaluate(CAMPO);
      await pg.fill('#sheet #dIns', ''); await pg.waitForTimeout(60);
    }
    await pg.evaluate(() => { window.__en = ''; });
    const escrituras = await pg.evaluate(() => window.__w);
    ok(escrituras.length === 0, `${c.k}: la app escribió en #dApr mientras se llenaba otro campo: ${JSON.stringify(escrituras)}`);
    ok(poliza === esperadoCampo, `${c.k}: con la póliza el campo de la tasa quedó «${poliza}» (se esperaba «${esperadoCampo}»)`);
    await pg.click('#sheet #dType [data-v=card]'); await pg.waitForTimeout(150);
    const linea2 = await pg.evaluate(() => { const e = document.getElementById('dBudNote'); return e && e.style.display !== 'none' ? e.textContent.trim() : ''; });
    ok(linea2 === linea, `${c.k}: la línea cambió al ir y volver de préstamo: «${linea}» → «${linea2}»`);
    await pg.click('#sheet [data-action=debt-save]'); await pg.waitForTimeout(700);
    const r = await pg.evaluate(() => { const d = S.debts[S.debts.length - 1], co = document.getElementById('confirm');
      return { budget: S.budget, plata: money(S.budget), apr: d.apr, unk: !!d.aprUnknown, cap: capRate(), nombre: d.name,
        pregunta: !!(co && (co.classList.contains('open') || co.offsetParent !== null) && /\S/.test(co.textContent)) }; });
    const plantilla = await pg.evaluate(() => t('sh_debt_budget_up', { amount: '§' }));
    const [pre, post] = plantilla.split('§');
    const monto = linea.startsWith(pre) && linea.endsWith(post) ? linea.slice(pre.length, linea.length - post.length) : null;
    ok(r.nombre === 'Nueva', `${c.k}: no se guardó la deuda nueva (${r.nombre})`);
    ok(!r.pregunta, `${c.k}: salió la pregunta de K165; el caso no mide la línea`);
    ok(monto !== null, `${c.k}: no salió la línea «${plantilla}» («${linea}»)`);
    ok(monto === r.plata, `${c.k}: la línea dice ${monto} y se guardó ${r.plata}`);
    ok(c.tasa === 'cap' ? (r.apr === r.cap && r.unk) : (r.apr === 0 && !r.unk), `${c.k}: la tasa guardada es ${r.apr} (no sabida: ${r.unk})`);
    ok(pg.__err.length === 0, `${c.k}: errores de consola: ${pg.__err.join(' | ')}`);
    console.log(JSON.stringify({ caso: c.k, control: !!c.control, mutante: process.env.MUTANTE || '', linea, monto, guardado: r.plata, apr: r.apr, campo, poliza, escrituras, pregunta: r.pregunta }));
    await ctx.close();
  }
  await br.close();
  console.log(`${casos - fallas.length} de ${casos}` + (fallas.length ? '\n' + fallas.join('\n') : ''));
  process.exit(fallas.length ? 1 : 0);
})();
