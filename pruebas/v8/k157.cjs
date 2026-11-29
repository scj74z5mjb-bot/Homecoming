// Votos de Wil del 29 nov sobre los bajos de K157 (spec 6v8.91 a 6v8.94), por la pantalla, con los datos de la galería (reloj 11 nov 2026):
//  pc   6v8.91 «Payments logged»: la fila pay_count en inglés en «Payment history», la hoja de una deuda y «How far you have come»; el español no cambia
//  mc   6v8.92 «Mostrar ₡0»: en una deuda en ₡0 la fila del pago de «Sus datos» dice ₡0 en los cuatro tipos (tarjeta, préstamo, compra a cuotas, la de la
//       bienvenida); d.min no cambia; con un pago de verdad («Anotar un pago extra» por el saldo entero) también; con saldo otra vez vuelve el mínimo
//  SOLO=pc,mc corre esas secciones. ES y EN, 440 de día y 320 de noche. Sale con 1 si algo falla.
//  MUTANTE=1 devuelve «Payments saved»; MUTANTE=2 apaga 6v8.92 (window.__v8MinCero=false). Cada uno tiene que fallar.
const { chromium } = require('playwright');
const fs = require('fs'), os = require('os'), path = require('path');
const G = path.join(__dirname, '../galeria-v8/'); const C = require(G + 'comun.cjs');
const dat = n => { const d = JSON.parse(fs.readFileSync(G + 'datos/' + n + '.json', 'utf8')); return d.S || d; };
const MUT = { 2: 'window.__v8MinCero=false' };
const MUTSRC = { 1: ['pay_count:"Payments logged"', 'pay_count:"Payments saved"'] };
let APP = C.APP; const M = process.env.MUTANTE, SOLO = (process.env.SOLO || '').split(',').filter(Boolean), corre = k => !SOLO.length || SOLO.includes(k);
if (M && MUTSRC[M]) {
  let src = fs.readFileSync(APP, 'utf8'); const [a, b] = MUTSRC[M];
  if (src.split(a).length !== 2) { console.error('el texto del mutante no aparece una sola vez'); process.exit(2); }
  src = src.replace(a, b);
  const dir = fs.mkdtempSync(path.join(process.env.HC_SCRATCH || os.tmpdir(), 'k157-')), orig = path.dirname(APP);
  for (const f of fs.readdirSync(orig)) if (f !== 'index.html') fs.symlinkSync(path.join(orig, f), path.join(dir, f));
  fs.writeFileSync(path.join(dir, 'index.html'), src); APP = path.join(dir, 'index.html');
}
if (M) console.log('MUTANTE ' + M);
let bien = 0, total = 0; const malos = [];
const ok = (c, n, d) => { total++; if (c) bien++; else malos.push({ n, d }); };
async function abrir(br, datos, lang, tema, ancho) {
  const S0 = JSON.parse(JSON.stringify(datos)); S0.lang = lang;
  const ctx = await br.newContext({ viewport: { width: ancho, height: 900 }, locale: 'es-CR', timezoneId: 'America/Costa_Rica', serviceWorkers: 'block', reducedMotion: 'reduce' });
  await ctx.addInitScript(({ key, val }) => { if (!sessionStorage.getItem('__k157')) { sessionStorage.setItem('__k157', '1'); try { localStorage.clear(); localStorage.setItem(key, val); } catch (e) {} } }, { key: C.KEY, val: JSON.stringify(S0) });
  const pg = await ctx.newPage(); pg._err = [];
  pg.on('pageerror', e => pg._err.push(String(e).slice(0, 200)));
  await pg.clock.setFixedTime(new Date(C.RELOJ));
  await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof render === 'function'); await pg.waitForTimeout(900);
  await pg.evaluate(({ th, mut }) => { if (mut) new Function(mut)(); S.theme = th; applyTheme(); render(true); }, { th: tema, mut: MUT[M] || '' });
  await pg.waitForTimeout(300);
  return pg;
}
const hoja = (pg, js) => pg.evaluate(js => { try { if (typeof closeSheet === 'function') closeSheet(); } catch (e) {} (0, eval)(js); }, js).then(() => pg.waitForTimeout(600))
  .then(() => pg.evaluate(() => { const s = document.querySelector('#sheet.open #sheetBody') || document.querySelector('#view'); return s ? s.innerText : ''; }));
const filaPago = (pg, id) => pg.evaluate(id => { try { if (typeof closeSheet === 'function') closeSheet(); } catch (e) {} shHist(id);
  const d = S.debts.find(x => x.id === id), rot = d.type === 'cuotas' ? t('dv_cuota') : t(isOnbDebt(d) ? 'dv_min_onb' : payKey('dv_min', d));
  const L = ((document.getElementById('dvRows') || {}).innerText || '').split('\n').map(x => x.trim()).filter(Boolean), i = L.indexOf(rot);
  return { rot, val: i >= 0 ? L[i + 1] : null, cero: money(0), minimo: money(minUp(d)), dmin: d.min, saldo: d.balance, filas: L };
}, id);
const COMBOS = [['es', 'light', 440], ['en', 'light', 440], ['es', 'dark', 320], ['en', 'dark', 320]];

(async () => {
  const br = await chromium.launch({ executablePath: process.env.CHROME });
  for (const [lang, tema, ancho] of COMBOS) {
    const nm = `${lang}/${tema}/${ancho}`, T = (es, en) => lang === 'es' ? es : en;
    if (corre('pc')) {
      const pg = await abrir(br, dat('base'), lang, tema, ancho);
      const quiere = T('Pagos anotados', 'Payments logged');
      for (const [donde, js] of [['historial', 'shPays()'], ['hoja de una deuda', 'shHist(S.payments[S.payments.length-1].debt)'], ['cuánto del camino', 'shWay()']]) {
        const tx = await hoja(pg, js);
        ok(tx.split('\n').some(l => l.trim() === quiere), `${nm} pc: «${quiere}» en ${donde}`, tx.slice(0, 300));
        ok(!/Payments saved/.test(tx), `${nm} pc: sin «Payments saved» en ${donde}`, null);
      }
      const toast = await pg.evaluate(() => [I18N.en.pay_toast, I18N.es.pay_count]);
      ok(/^Payment saved\./.test(toast[0]) && toast[1] === 'Pagos anotados', `${nm} pc: control, el aviso en inglés y el español no cambian`, toast);
      ok(pg._err.length === 0, `${nm} pc: sin errores`, pg._err); await pg.context().close();
    }
    if (corre('mc')) {
      const casos = [['terminadas', s => s], ['cuotas', s => { s.debts.filter(d => d.type === 'cuotas').forEach(d => { d.balance = 0; }); return s; }],
        ['faltan-de-anotar', s => { s.debts.forEach(d => { d.balance = 0; }); return s; }]];
      for (const [est, f] of casos) {
        const S0 = f(dat(est)), pg = await abrir(br, S0, lang, tema, ancho);
        const ids = await pg.evaluate(() => S.debts.map(d => d.id));
        for (const id of ids) {
          const r = await filaPago(pg, id), d0 = S0.debts.find(x => x.id === id);
          if (r.saldo > .005) { ok(r.val === r.minimo, `${nm} mc ${est}: control, con saldo la fila dice el mínimo (${r.rot})`, r); continue; }
          ok(r.val === r.cero, `${nm} mc ${est}: en ₡0, «${r.rot}» dice ${r.cero}`, r);
          ok(r.dmin === d0.min, `${nm} mc ${est}: lo guardado (d.min) no cambia`, { antes: d0.min, ahora: r.dmin });
        }
        ok(pg._err.length === 0, `${nm} mc ${est}: sin errores`, pg._err); await pg.context().close();
      }
      { // un pago de verdad: «Anotar un pago extra» por el saldo entero de la tarjeta, «De otro lado»
        const pg = await abrir(br, dat('base'), lang, tema, ancho);
        const d = await pg.evaluate(() => { const d = S.debts.find(x => x.type === 'card'); shExtra(); return { id: d.id, b: d.balance, min: d.min }; }); await pg.waitForTimeout(500);
        const antes = await filaPago(pg, d.id);
        ok(antes.val === antes.minimo && antes.val !== antes.cero, `${nm} mc pago: control, antes del pago la fila dice el mínimo`, antes);
        await pg.evaluate(() => shExtra()); await pg.waitForTimeout(500);
        await pg.selectOption('#xDebt', d.id); await pg.getByText(T('De otro lado', 'From somewhere else'), { exact: true }).click(); await pg.waitForTimeout(300);
        await pg.fill('#xAmt', String(Math.round(d.b))); await pg.waitForTimeout(300); await pg.click('#xBtn'); await pg.waitForTimeout(900);
        const r = await filaPago(pg, d.id);
        ok(r.saldo === 0 && r.val === r.cero, `${nm} mc pago: después del pago, en ₡0, la fila dice ${r.cero}`, r);
        ok(r.dmin === d.min, `${nm} mc pago: d.min sigue ${d.min}`, r.dmin);
        await pg.evaluate(id => { S.debts.find(x => x.id === id).balance = 1000; save(); render(true); }, d.id);
        const v = await filaPago(pg, d.id);
        ok(v.val === v.minimo && v.val !== v.cero, `${nm} mc pago: con saldo otra vez vuelve el mínimo`, v);
        ok(pg._err.length === 0, `${nm} mc pago: sin errores`, pg._err); await pg.context().close();
      }
    }
  }
  await br.close();
  malos.forEach(m => console.log('FALLA', m.n, JSON.stringify(m.d).slice(0, 400)));
  console.log(`${bien} de ${total}${malos.length ? ' · ' + malos.length + ' fallas' : ''}`);
  process.exitCode = bien === total ? 0 : 1;
})();
