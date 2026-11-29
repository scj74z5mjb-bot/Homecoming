// Copiada tal cual de la sonda de Revisión (revision/2026-11-29-k186-k188/sonda/letra_tarde.cjs, 29 nov); solo cambia APP y MODOS por defecto.
// Revisión · K188 (spec 6v8.105 punto 5) · sonda propia, distinta de pruebas/v8/k182_letra.cjs: aquí la letra «PJS v8» llega TARDE DE VERDAD.
// La app se sirve por una ruta de Playwright (http://hc.test/). Las dos @font-face de «PJS v8» dejan de ser data: y piden /f0.woff2 y /f1.woff2,
// que la ruta entrega a los RETRASO ms (los mismos bytes). Nada de document.fonts se finge: status, ready y loadingdone son los del navegador.
// Modos: ref (la letra sin retraso), tarde (con retraso), sinaviso (con retraso y sin «loadingdone»: el caso de Safari que nombra el spec),
// segunda (sin «loadingdone»; la cara latina llega enseguida, se espera a que ready se cumpla y status sea loaded, y recién ahí el ejemplo trae
// «₡», que pide la otra cara, la que llega tarde: el caso que leyó Revisión 2), segunda2 (igual que segunda, pero CON «loadingdone»).
// K188B_OFF=1 pone window.__k188b=false (apaga el arreglo de la copia).
// En cada caso (ejemplo × ancho × pestaña): abre, pone el ejemplo y la pestaña mientras la letra carga (y comprueba que status = loading),
// espera ESPERA ms SIN tocar nada y lee el tamaño de cada cifra de #view (.big, .num, y todo lo que tenga font-size en línea).
//   muerde: con la letra cargando, algún tamaño difiere del de ref (si no, el caso no mide nada);
//   ok: después de la espera, los tamaños son los de ref.
// Uso: APP=…/index.html MODOS=tarde,sinaviso MUTANTE=1 (window.__v8K182Letra=false) node letra_tarde.cjs. Sale con 1 si algún ok falla.
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html'); const DIR = path.dirname(APP);
const RETRASO = +(process.env.RETRASO || 2500), ESPERA = +(process.env.ESPERA || 4500);
const MODOS = (process.env.MODOS || 'tarde,sinaviso,segunda').split(','), MUT = process.env.MUTANTE === '1';
const EJ = (process.env.EJ || 'base,tight').split(','), ANCHOS = [[390, 844], [320, 568]], TABS = (process.env.TABS || 'today,debts,savings,progress').split(',');
let html = fs.readFileSync(APP, 'utf8'); const fuentes = [];
html = html.replace(/(@font-face\{font-family:'PJS v8';[^}]*?src:url\()data:font\/woff2;base64,([A-Za-z0-9+/=]+)\)/g, (m, a, b64) => { fuentes.push(Buffer.from(b64, 'base64')); return a + '/f' + (fuentes.length - 1) + '.woff2)'; });
if (fuentes.length !== 2) { console.log('esperaba 2 @font-face de PJS v8 y hallé ' + fuentes.length); process.exit(1); }
const LEER = () => [...document.querySelectorAll('#view .big,#view .num,#view [style*="font-size"]')].filter(e => e.getClientRects().length)
  .map(e => [e.id || e.className, e.textContent.replace(/\s+/g, ' ').trim().slice(0, 30), getComputedStyle(e).fontSize, e.scrollWidth > e.clientWidth + 0.5 ? 'SE SALE' : '']);
async function abrir(br, W, H, modo) {
  const ctx = await br.newContext({ viewport: { width: W, height: H }, serviceWorkers: 'block', reducedMotion: 'reduce', locale: 'es-CR', timezoneId: 'America/Costa_Rica' });
  await ctx.route('http://hc.test/**', async r => {
    const u = new URL(r.request().url()).pathname; const m = u.match(/^\/f(\d)\.woff2$/);
    if (m) { if (modo !== 'ref' && !(modo.startsWith('segunda') && m[1] !== '0')) await new Promise(z => setTimeout(z, RETRASO)); return r.fulfill({ status: 200, contentType: 'font/woff2', body: fuentes[+m[1]] }); }
    if (u === '/' || u === '/index.html') return r.fulfill({ status: 200, contentType: 'text/html; charset=utf-8', body: html });
    const f = path.join(DIR, decodeURIComponent(u)); if (fs.existsSync(f) && fs.statSync(f).isFile()) return r.fulfill({ path: f });
    return r.fulfill({ status: 404, body: '' });
  });
  if (modo === 'sinaviso' || modo === 'segunda') await ctx.addInitScript(() => { const F = document.fonts, add = F.addEventListener.bind(F); F.addEventListener = (t, f, o) => (t === 'loadingdone' ? undefined : add(t, f, o)); });
  if (MUT) await ctx.addInitScript(() => { window.__v8K182Letra = false; });
  if (process.env.K188B_OFF === '1') await ctx.addInitScript(() => { window.__k188b = false; });
  const pg = await ctx.newPage(); pg.__err = [];
  pg.on('pageerror', e => pg.__err.push(String(e.message).slice(0, 160)));
  await pg.clock.setFixedTime(new Date('2026-11-29T10:00:00-06:00'));
  await pg.goto('http://hc.test/index.html', { waitUntil: 'domcontentloaded' }); await pg.waitForFunction(() => typeof loadDemo === 'function');
  if (modo.startsWith('segunda')) { await pg.evaluate(() => document.fonts.ready); await pg.waitForFunction(() => document.fonts.status === 'loaded'); pg.__antes = await pg.evaluate(() => document.fonts.status); }
  return { ctx, pg };
}
const poner = (pg, ej, t) => pg.evaluate(([ej, t]) => { loadDemo(ej); S.onboarded = true; S.toured = true; S.tips = { today: 1, debts: 1, money: 1, savings: 1, progress: 1 }; save(true); tab = t; render(); return document.fonts.status; }, [ej, t]);
(async () => {
  const br = await chromium.launch({ executablePath: process.env.CHROME });
  const fallas = []; let casos = 0, muerden = 0, sinCarga = 0;
  for (const ej of EJ) for (const [W, H] of ANCHOS) for (const t of TABS) {
    const R = await abrir(br, W, H, 'ref'); await poner(R.pg, ej, t); await R.pg.waitForTimeout(ESPERA);
    const ref = await R.pg.evaluate(LEER); if (process.env.SHOT) { const el = await R.pg.$('#view .cr-heroe'); await (el || R.pg).screenshot({ path: `${process.env.SHOT}/${ej}-${W}-${t}-ref.png` }); } await R.ctx.close();
    for (const modo of MODOS) {
      const P = await abrir(br, W, H, modo); const st = await poner(P.pg, ej, t); await P.pg.waitForTimeout(150);
      const antes = await P.pg.evaluate(LEER); await P.pg.waitForTimeout(ESPERA);
      const despues = await P.pg.evaluate(LEER); if (process.env.SHOT) { const el = await P.pg.$('#view .cr-heroe'); await P.pg.screenshot({ path: `${process.env.SHOT}/${ej}-${W}-${t}-${modo}-pantalla.png`, clip: { x: 0, y: 0, width: W, height: 330 } }); console.log('MIDE ' + JSON.stringify(await P.pg.evaluate(() => { const e = document.querySelector('#view .cr-heroe .big'); if (!e) return null; const r = e.getBoundingClientRect(), rg = document.createRange(); rg.selectNodeContents(e); const tr = rg.getBoundingClientRect(); const ov = []; for (let p = e; p && p !== document.body; p = p.parentElement) { const c = getComputedStyle(p); if (c.overflowX !== 'visible') ov.push((p.id || p.className) + ':' + c.overflowX); } return { caja: [Math.round(r.left), Math.round(r.right)], texto: [Math.round(tr.left * 10) / 10, Math.round(tr.right * 10) / 10], ancho: innerWidth, scroll: e.scrollWidth, client: e.clientWidth, recorta: ov }; }))); } const st2 = await P.pg.evaluate(() => document.fonts.status); const err = P.pg.__err; await P.ctx.close();
      const muerde = JSON.stringify(antes) !== JSON.stringify(ref), igual = JSON.stringify(despues) === JSON.stringify(ref);
      if (st !== 'loading') sinCarga++; if (muerde) muerden++;
      casos++; if (!igual || err.length || st2 !== 'loaded') fallas.push({ caso: `${ej}@${W}-${t}`, modo, st, st2, err, distintas: despues.filter((x, i) => JSON.stringify(x) !== JSON.stringify(ref[i])).slice(0, 3), ref: ref.filter((x, i) => JSON.stringify(x) !== JSON.stringify(despues[i])).slice(0, 3) });
      console.log(JSON.stringify({ caso: `${ej}@${W}-${t}`, modo, mutante: MUT, cifras: ref.length, cargaba: st, muerde, ok: igual }));
    }
  }
  console.log(JSON.stringify({ casos, ok: casos - fallas.length, muerden, sin_letra_cargando: sinCarga }));
  fallas.slice(0, 6).forEach(f => console.log('FALLA ' + JSON.stringify(f)));
  console.log(`${casos - fallas.length} de ${casos}`);
  await br.close(); process.exit(fallas.length || !muerden || sinCarga ? 1 : 0);
})();
