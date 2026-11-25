// spec 6bz.2, la hoja del color (25 nov, hallazgo M1 de Revisión, K157): con el pago del mes anotado, la tarjeta de muestra de su hoja › «Color»
// dice lo mismo que su fila de Deudas («pagado el …» / «paid on …») y no «toca pagar el {day}». Por los toques: Hoy › «Ya pagué» › «Anotar el pago»,
// Deudas › la fila › «Color». Control: otra deuda sin su pago sigue con «toca pagar el {day}» en las dos. Datos: el estado «base» de la galería
// (reloj fijo 11 nov 2026, la Tarjeta vence el 5). 440 y 320, día y noche, ES y EN. MUTANTE=1: la muestra con due_day como antes (falla).
// Uso, desde pruebas/: CHROME=… NODE_PATH=$(npm root -g) node v8/dcol-pagado.cjs   (APP= otra app; sale con 1 si algo falla)
const fs = require('fs'), os = require('os'), path = require('path'); const { chromium } = require('playwright');
let APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html');
if (process.env.MUTANTE === '1') {
  const a = "<span class=\"dcar-sub\">${d.balance>.005?dueOrPaid(d):t('dh_zero')}</span>", b = "<span class=\"dcar-sub\">${d.balance>.005?(sinDia(d)?'':t('due_day',{day:ordDay(dueThisMonth(d))})):t('dh_zero')}</span>";
  let s = fs.readFileSync(APP, 'utf8'); if (s.split(a).length !== 2) { console.error('el texto del mutante no aparece una sola vez'); process.exit(2); }
  const dir = fs.mkdtempSync(path.join(process.env.HC_SCRATCH || os.tmpdir(), 'dcolp-')), orig = path.dirname(APP);
  for (const f of fs.readdirSync(orig)) if (f !== 'index.html') fs.symlinkSync(path.join(orig, f), path.join(dir, f));
  fs.writeFileSync(path.join(dir, 'index.html'), s.replace(a, b)); APP = path.join(dir, 'index.html'); console.log('MUTANTE 1: la muestra con due_day');
}
process.env.APP = APP;
const C = require('../galeria-v8/comun.cjs');
const base = require('../galeria-v8/datos/base.json').S;
const ANCHOS = [440, 320], TEMAS = ['light', 'dark'], LANGS = ['es', 'en'];
(async () => {
  const br = await chromium.launch({ executablePath: process.env.CHROME });
  let bien = 0, total = 0; const malos = [];
  const ok = (c, n, d) => { total++; if (c) bien++; else malos.push(n + (d !== undefined ? ' · ' + JSON.stringify(d).slice(0, 200) : '')); };
  for (const lang of LANGS) for (const w of ANCHOS) for (const tema of TEMAS) {
    const nm = `${lang} ${w} ${tema}`;
    const S0 = JSON.parse(JSON.stringify(base)); S0.lang = lang;
    const pg = await C.abrir(br, { datos: S0, tema });
    await pg.setViewportSize({ width: w, height: 956 }); await pg.waitForTimeout(300);
    const fila = async nombre => { await pg.click('nav [data-action=tab][data-tab=debts]'); await pg.waitForTimeout(500);
      return pg.evaluate(n => { const r = [...document.querySelectorAll('#view [data-action=dhist]')].find(b => b.checkVisibility() && b.textContent.includes(n)); return r ? r.textContent.replace(/\s+/g, ' ').trim() : null; }, nombre); };
    const muestra = async nombre => {
      const b = await pg.evaluateHandle(n => [...document.querySelectorAll('#view [data-action=dhist]')].find(b => b.checkVisibility() && b.textContent.includes(n)), nombre);
      await b.asElement().click(); await pg.waitForTimeout(500);
      const c = await pg.$('#sheet.open [data-action=dcol]'); if (!c) return null; await c.click(); await pg.waitForTimeout(500);
      const tx = await pg.evaluate(() => { const e = document.querySelector('#sheet.open .dc-prev .dcar-sub'); return e ? e.textContent : null; });
      await pg.evaluate(() => { try { closeSheet(true); } catch (e) {} }); await pg.waitForTimeout(300); return tx;
    };
    const ex = await pg.evaluate(() => ({ pago: t('paid_on', { day: ordDay(today().getDate()) }), toca15: t('due_day', { day: ordDay(15) }), toca5: t('due_day', { day: ordDay(5) }) }));
    // control antes del pago: la Tarjeta (vence el 5) dice «toca pagar el 5» en las dos
    let f = await fila('Tarjeta'), m = await muestra('Tarjeta');
    ok(f && f.includes(ex.toca5) && m === ex.toca5, nm + ': control, sin el pago la fila y la muestra dicen «toca pagar el 5»', { f, m });
    // el pago del mes, por los toques
    await pg.click('nav [data-action=tab][data-tab=today]'); await pg.waitForTimeout(500);
    const pay = await pg.$('#view [data-action=pay]'); ok(!!pay, nm + ': Hoy tiene «Ya pagué»');
    if (pay) { await pay.click(); await pg.waitForTimeout(600); const t0 = await pg.evaluate(() => (document.querySelector('#sheet.open') || {}).innerText || ''); ok(/Tarjeta/.test(t0), nm + ': «Ya pagué» es de la Tarjeta');
      await pg.click('#sheet.open [data-action=pay-confirm]'); await pg.waitForTimeout(900);
      const pa = await pg.$('#sheet.open [data-action=pay-all]'); ok(!pa, nm + ': el pago es entero (no pregunta «¿Pagaste todo?»)'); await pg.evaluate(() => { try { closeSheet(true); } catch (e) {} }); await pg.waitForTimeout(300); }
    f = await fila('Tarjeta'); m = await muestra('Tarjeta');
    ok(f && f.includes(ex.pago) && !f.includes(ex.toca5), nm + ': la fila de Deudas dice «pagado el …»', f);
    ok(m === ex.pago, nm + ': la muestra del color dice lo mismo que la fila', { m, esperado: ex.pago });
    // control: el préstamo (vence el 15) no está pagado
    f = await fila('Préstamo personal'); m = await muestra('Préstamo personal');
    ok(f && f.includes(ex.toca15) && m === ex.toca15, nm + ': control, el préstamo sin pago sigue con «toca pagar el 15»', { f, m });
    ok(pg._err.length === 0, nm + ': sin errores de consola', pg._err);
    await pg.context().close();
  }
  await br.close();
  malos.forEach(x => console.log('FALLA', x));
  console.log(`dcol-pagado: ${bien} de ${total}`); process.exitCode = bien === total ? 0 : 1;
})().catch(e => { console.error(e); process.exit(1); });
