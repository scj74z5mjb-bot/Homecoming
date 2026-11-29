// Votos de Wil del 29 nov sobre los bajos de K157 (spec 6v8.91 a 6v8.94), por la pantalla, con los datos de la galería (reloj 11 nov 2026):
//  pc   6v8.91 «Payments logged»: la fila pay_count en inglés en «Payment history», la hoja de una deuda y «How far you have come»; el español no cambia
//  mc   6v8.92 «Mostrar ₡0»: en una deuda en ₡0 la fila del pago de «Sus datos» dice ₡0 en los cuatro tipos (tarjeta, préstamo, compra a cuotas, la de la
//       bienvenida); d.min no cambia; con un pago de verdad («Anotar un pago extra» por el saldo entero) también; con saldo otra vez vuelve el mínimo
//  sd   6v8.93 «Dejar solo «¿Y si…?»»: sin ninguna deuda, «Tu plan» de Deudas sin título, monto, frase ni «Cambiar mi pago»; «¿Y si…?» abre con sus tres
//       preguntas; S.budget igual; el recorrido de Deudas sin el paso «Tu plan»; controles con deudas en ₡0 y con deudas con saldo
//  qc   6v8.94 «Queda en cero»: en ¿Y si…? «Pongo un pago extra», cuatro-deudas y muchas-deudas dicen las frases de la tarjeta 4 en español; el inglés no
//       cambia; las cuatro claves letra por letra y «Quedan pagadas todas tus deudas.» igual
//  SOLO=pc,mc,sd,qc corre esas secciones. ES y EN, 440 de día y 320 de noche. Sale con 1 si algo falla.
//  MUTANTE=1 devuelve «Payments saved»; MUTANTE=2 apaga 6v8.92 (window.__v8MinCero=false); MUTANTE=3 apaga 6v8.93 (window.__v8SinDeudas=false); MUTANTE=4 devuelve «queda pagada» en wi_c_paid1_next. Cada uno tiene que fallar.
const { chromium } = require('playwright');
const fs = require('fs'), os = require('os'), path = require('path');
const G = path.join(__dirname, '../galeria-v8/'); const C = require(G + 'comun.cjs');
const dat = n => { const d = JSON.parse(fs.readFileSync(G + 'datos/' + n + '.json', 'utf8')); return d.S || d; };
const MUT = { 2: 'window.__v8MinCero=false', 3: 'window.__v8SinDeudas=false' };
const MUTSRC = { 1: ['pay_count:"Payments logged"', 'pay_count:"Payments saved"'],
  4: ['wi_c_paid1_next:"<strong>{name}</strong> queda en cero.', 'wi_c_paid1_next:"<strong>{name}</strong> queda pagada.'] };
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
    if (corre('sd')) {
      for (const est of ['sin-datos', 'terminadas', 'base']) {
        const S0 = dat(est), pg = await abrir(br, S0, lang, tema, ancho), sin = !S0.debts.length;
        await pg.evaluate(() => { const n = document.querySelector('nav [data-action=tab][data-tab=debts]'); if (n) n.click(); }); await pg.waitForTimeout(600);
        const c = await pg.evaluate(() => { const c = document.querySelector('#view #planCard'); if (!c) return null; const v = document.querySelector('#view'), w = v.querySelector('[data-action=whatif]'), r = w && w.getBoundingClientRect();
          return { head: !!c.querySelector('#planHead'), orden: !!c.querySelector('#planOrder,#planEnd'), cambiar: [...v.querySelectorAll('[data-action=budget]')].some(e => e.checkVisibility()), ysi: !!w && w.checkVisibility(),
            dentro: !!r && r.left >= 0 && r.right <= innerWidth + .5, txt: c.innerText, budget: S.budget, tips: TIPS.debts().map(x => x.sel) }; });
        if (sin) {
          ok(c && !c.head && !c.orden && !c.cambiar, `${nm} sd ${est}: sin deudas, «Tu plan» sin título, monto, frase ni «Cambiar mi pago»`, c);
          ok(c && c.ysi && c.dentro, `${nm} sd ${est}: queda «¿Y si…?» a la vista y dentro de la pantalla`, c);
          ok(c && c.budget === S0.budget, `${nm} sd ${est}: S.budget no cambia (${S0.budget})`, c && c.budget);
          ok(c && !c.tips.includes('#planHead') && c.tips.length >= 1, `${nm} sd ${est}: el recorrido de Deudas sin el paso «Tu plan»`, c && c.tips);
          await pg.click('#view #planCard [data-action=whatif]'); await pg.waitForTimeout(700);
          const q = await pg.evaluate(() => [...document.querySelectorAll('#sheet.open [data-action=whatif][data-k]')].map(b => b.dataset.k));
          ok(q.length === 3 && !q.includes('extra'), `${nm} sd ${est}: «¿Y si…?» abre con sus tres preguntas`, q);
          await pg.evaluate(() => closeSheet()); await pg.waitForTimeout(400);
          await pg.evaluate(() => startTour('debts')); await pg.waitForTimeout(900);
          const tn = await pg.evaluate(() => ({ n: (document.getElementById('tourN') || {}).textContent, t: (document.getElementById('tourT') || {}).textContent }));
          ok(tn.t === await pg.evaluate(() => t('ct_debts2one_t')), `${nm} sd ${est}: el recorrido empieza en «¿Y si…?»`, tn);
        } else {
          ok(c && c.head && c.cambiar && c.ysi, `${nm} sd ${est}: control, con deudas «Tu plan» sigue entera`, c);
          ok(c && c.tips.includes('#planHead'), `${nm} sd ${est}: control, el recorrido sigue con «Tu plan»`, c && c.tips);
        }
        ok(pg._err.length === 0, `${nm} sd ${est}: sin errores`, pg._err); await pg.context().close();
      }
    }
    if (corre('qc')) {
      const ESP = { 'cuatro-deudas': ['Préstamo de la cooperativa queda en cero. Los otros ₡107,600 van a Préstamo familiar.', /Préstamo de la cooperativa gets paid off\. The other ₡107,600 goes to Préstamo familiar\./],
        'muchas-deudas': ['Quedan en cero Préstamo del celular y Mueblería. Los otros ₡9,836 van a Préstamo de mi hermana.', /Préstamo del celular and Mueblería get paid off\. The other ₡9,836 goes to Préstamo de mi hermana\./] };
      for (const est of Object.keys(ESP)) {
        const pg = await abrir(br, dat(est), lang, tema, ancho);
        await pg.evaluate(() => shWhatIf('extra')); await pg.waitForTimeout(800);
        const tx = await pg.evaluate(() => { const s = document.querySelector('#sheet.open'); return s ? [...s.querySelectorAll('p')].map(e => e.textContent.trim()) : []; });
        if (lang === 'es') ok(tx.includes(ESP[est][0]), `${nm} qc ${est}: dice «${ESP[est][0]}»`, tx.filter(x => /van a|cero|pagad/.test(x)));
        else ok(tx.some(x => ESP[est][1].test(x)), `${nm} qc ${est}: el inglés no cambia`, tx.filter(x => /goes to|paid off/.test(x)));
        ok(!tx.some(x => /queda pagada|Quedan pagadas (?!todas)/.test(x)), `${nm} qc ${est}: sin «queda pagada»`, null);
        ok(pg._err.length === 0, `${nm} qc ${est}: sin errores`, pg._err); await pg.context().close();
      }
      if (lang === 'es' && tema === 'light') {
        const pg = await abrir(br, dat('base'), lang, tema, ancho);
        const D = await pg.evaluate(() => ['wi_paid1', 'wi_paidn', 'wi_c_paid1_next', 'wi_c_paidn_next', 'wi_all'].map(k => [I18N.es[k], I18N.en[k]]));
        const Q = ['<strong>{name}</strong> queda en cero.', 'Quedan en cero <strong>{names}</strong>.', '<strong>{name}</strong> queda en cero. Los otros <strong>{rest}</strong> van a <strong>{next}</strong>.', 'Quedan en cero <strong>{names}</strong>. Los otros <strong>{rest}</strong> van a <strong>{next}</strong>.'];
        const E = ['<strong>{name}</strong> gets paid off.', '<strong>{names}</strong> get paid off.', '<strong>{name}</strong> gets paid off. The other <strong>{rest}</strong> goes to <strong>{next}</strong>.', '<strong>{names}</strong> get paid off. The other <strong>{rest}</strong> goes to <strong>{next}</strong>.'];
        Q.forEach((q, i) => { ok(D[i][0] === q, `qc: la clave ${i + 1} en español, letra por letra`, D[i][0]); ok(D[i][1] === E[i], `qc: la clave ${i + 1} en inglés no cambia`, D[i][1]); });
        ok(/^Quedan pagadas todas tus deudas\./.test(D[4][0]), 'qc: control, «Quedan pagadas todas tus deudas.» se queda', D[4][0]);
        await pg.context().close();
      }
    }
  }
  await br.close();
  malos.forEach(m => console.log('FALLA', m.n, JSON.stringify(m.d).slice(0, 400)));
  console.log(`${bien} de ${total}${malos.length ? ' · ' + malos.length + ' fallas' : ''}`);
  process.exitCode = bien === total ? 0 : 1;
})();
