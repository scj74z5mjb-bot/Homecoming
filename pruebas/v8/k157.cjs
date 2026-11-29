// Votos de Wil del 29 nov sobre los bajos de K157 (spec 6v8.91 a 6v8.94), por la pantalla, con los datos de la galería (reloj 11 nov 2026):
//  pc   6v8.91 «Payments logged»: la fila pay_count en inglés en «Payment history», la hoja de una deuda y «How far you have come»; el español no cambia
//  SOLO=pc corre una sección. ES y EN, 440 de día y 320 de noche. Sale con 1 si algo falla.
//  MUTANTE=1 devuelve «Payments saved» y tiene que fallar.
const { chromium } = require('playwright');
const fs = require('fs'), os = require('os'), path = require('path');
const G = path.join(__dirname, '../galeria-v8/'); const C = require(G + 'comun.cjs');
const dat = n => { const d = JSON.parse(fs.readFileSync(G + 'datos/' + n + '.json', 'utf8')); return d.S || d; };
const MUT = {};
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
  }
  await br.close();
  malos.forEach(m => console.log('FALLA', m.n, JSON.stringify(m.d).slice(0, 400)));
  console.log(`${bien} de ${total}${malos.length ? ' · ' + malos.length + ' fallas' : ''}`);
  process.exitCode = bien === total ? 0 : 1;
})();
