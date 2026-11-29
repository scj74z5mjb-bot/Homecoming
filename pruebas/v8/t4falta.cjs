// spec 6v8.89 (t4, K149): el paso 1 del recorrido de Tu plata dice «Lo que te falta» cuando la franja dice «No alcanza por».
// Por la pantalla: abre Tu plata, lee la franja, arranca el recorrido y lee el título y el cuerpo de la tarjeta (#tourT, #tourB) y el contador.
// Casos: no-alcanza y fila-mayor (sin el PRO), pro con lo básico subido hasta no alcanzar (con el PRO), y controles: base (alcanza),
// pro (alcanza), sin lo básico con los mínimos encima del salario (la franja no dice «No alcanza por»). Los pasos 2 en adelante y cuántos hay
// son los mismos que con la capa apagada (window.__v8T4Falta = false) en la misma app. ES y EN, 440 de día y 320 de noche.
// Datos de pruebas/galeria-v8/datos, reloj 11 nov 2026. Sale con 1 si algo falla.
// MUTANTE=1 apaga la capa; MUTANTE=2 quita «lo básico anotado» de la condición; MUTANTE=3 cambia el texto del cuerpo en inglés. Los tres fallan.
const { chromium } = require('playwright');
const fs = require('fs'), os = require('os'), path = require('path');
const G = path.join(__dirname, '../galeria-v8/'); const C = require(G + 'comun.cjs');
const dat = n => { const d = JSON.parse(fs.readFileSync(G + 'datos/' + n + '.json', 'utf8')); return d.S || d; };
const MUT = { 1: 'window.__v8T4Falta=false' };
const MUTSRC = { 2: ['falta = S.essentials > 0 && leftNow() < 0;', 'falta = leftNow() < 0;'], 3: ["'More goes out than comes in.'", "'More goes out than what comes in.'"] };
let APP = C.APP; const M = process.env.MUTANTE;
if (M && MUTSRC[M]) {
  let src = fs.readFileSync(APP, 'utf8'); const [a, b] = MUTSRC[M];
  if (src.split(a).length !== 2) { console.error('el texto del mutante no aparece una sola vez'); process.exit(2); }
  src = src.replace(a, b);
  const dir = fs.mkdtempSync(path.join(process.env.HC_SCRATCH || os.tmpdir(), 't4falta-')), orig = path.dirname(APP);
  for (const f of fs.readdirSync(orig)) if (f !== 'index.html') fs.symlinkSync(path.join(orig, f), path.join(dir, f));
  fs.writeFileSync(path.join(dir, 'index.html'), src); APP = path.join(dir, 'index.html');
}
if (M) console.log('MUTANTE ' + M);
let bien = 0, total = 0; const malos = [];
const ok = (c, n, d) => { total++; if (c) bien++; else malos.push({ n, d }); };
const ES = { t: 'Lo que te falta', b: 'Es lo que sale de más: lo que te llega no alcanza.' }, EN = { t: "What you're short", b: 'More goes out than comes in.' };

async function abrir(br, datos, lang, tema, ancho) {
  const S0 = JSON.parse(JSON.stringify(datos)); S0.lang = lang;
  const ctx = await br.newContext({ viewport: { width: ancho, height: 900 }, locale: 'es-CR', timezoneId: 'America/Costa_Rica', serviceWorkers: 'block', reducedMotion: 'reduce' });
  await ctx.addInitScript(({ key, val }) => { if (!sessionStorage.getItem('__t4')) { sessionStorage.setItem('__t4', '1'); try { localStorage.clear(); localStorage.setItem(key, val); } catch (e) {} } }, { key: C.KEY, val: JSON.stringify(S0) });
  const pg = await ctx.newPage(); pg._err = [];
  pg.on('pageerror', e => pg._err.push(String(e).slice(0, 200)));
  await pg.clock.setFixedTime(new Date(C.RELOJ));
  await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof render === 'function'); await pg.waitForTimeout(900);
  await pg.evaluate(({ th, mut }) => { if (mut) new Function(mut)(); S.theme = th; applyTheme(); tab = 'savings'; render(true); scrollTo(0, 0); }, { th: tema, mut: MUT[M] || '' });
  await pg.waitForTimeout(500);
  return pg;
}
const pasos = pg => pg.evaluate(() => TIPS.savings().map(x => x && [x.sel, x.t, x.b].join('|')));
const pasosSin = pg => pg.evaluate(() => { const v = window.__v8T4Falta; window.__v8T4Falta = false; try { return TIPS.savings().map(x => x && [x.sel, x.t, x.b].join('|')); } finally { window.__v8T4Falta = v; } });

(async () => {
  const br = await chromium.launch({ executablePath: process.env.CHROME });
  const proFalta = (() => { const s = dat('pro'); s.essentials = (s.salary || 0) * 2 + 100000; return s; })();
  const sinBasico = (() => { const s = dat('no-alcanza'); s.essentials = 0; s.salary = 1000; return s; })();
  const casos = [['no-alcanza', dat('no-alcanza'), true], ['fila-mayor', dat('fila-mayor'), true], ['pro con lo básico encima', proFalta, true],
    ['base', dat('base'), false], ['pro', dat('pro'), false], ['sin lo básico', sinBasico, false]];
  for (const [lang, tema, ancho] of [['es', 'light', 440], ['en', 'light', 440], ['es', 'dark', 320], ['en', 'dark', 320]]) {
    const X = lang === 'es' ? ES : EN;
    for (const [nom, datos, falta] of casos) {
      const nm = `${lang}/${tema}/${ancho} ${nom}`;
      const pg = await abrir(br, datos, lang, tema, ancho);
      const fr = await pg.evaluate(() => { const e = document.querySelector('#view #moneyCard .eyebrow'); return e ? e.textContent.trim() : null; });
      const noAlc = fr === await pg.evaluate(() => t('mn_short'));
      ok(noAlc === falta, nm + `: la franja ${falta ? 'dice' : 'no dice'} «No alcanza por» (lo que el caso pide)`, fr);
      const con = await pasos(pg), sin = await pasosSin(pg);
      ok(con.length === sin.length && con.slice(1).join('\n') === sin.slice(1).join('\n'), nm + ': los pasos 2 en adelante y cuántos hay, iguales que sin la capa', { con, sin });
      await pg.evaluate(() => startTour('savings')); await pg.waitForTimeout(900);
      const c = await pg.evaluate(() => ({ t: (document.getElementById('tourT') || {}).textContent, b: (document.getElementById('tourB') || {}).textContent, n: (document.getElementById('tourN') || {}).textContent }));
      const t1 = await pg.evaluate(() => t('ct_mn1_t'));
      if (falta) {
        ok(c.t === X.t, nm + ': el título es «' + X.t + '»', c);
        ok(c.b === X.b, nm + ': el cuerpo es el votado', c);
      } else {
        ok(c.t === t1 && c.t !== X.t, nm + ': control, el título sigue «' + t1 + '»', c);
        ok(c.b && c.b !== X.b, nm + ': control, el cuerpo de siempre', c);
      }
      ok(c.n && c.n.trim().endsWith(String(sin.length)), nm + ': el contador dice de ' + sin.length, c.n);
      const desborde = await pg.evaluate(() => { const r = document.getElementById('tour').getBoundingClientRect(); return r.left < 0 || r.right > innerWidth + 0.5; });
      ok(!desborde, nm + ': la tarjeta cabe en la pantalla', null);
      ok(pg._err.length === 0, nm + ': sin errores', pg._err);
      await pg.context().close();
    }
  }
  await br.close();
  malos.forEach(m => console.log('FALLA', m.n, JSON.stringify(m.d).slice(0, 300)));
  console.log(`${bien} de ${total}${malos.length ? ' · ' + malos.length + ' fallas' : ''}`);
  process.exitCode = bien === total ? 0 : 1;
})();
