// K182, spec 6v8.105 punto 5 (riesgo que halló Revisión 2, revision/2026-11-29-k181-k182/INFORME.md): una cifra medida antes de que cargue la
// letra «PJS v8» no se queda con el tamaño de la letra de reemplazo, aunque el navegador no avise la carga (Safari sin «loadingdone»).
// Cómo lo simula en Chromium: antes de la app, document.fonts.status dice «loading», document.fonts.ready no se cumple y «loadingdone» no
// llega nunca; las cifras que encoger() mide van en monospace (la letra de reemplazo, más ancha). Después «llega la letra»: se quita
// monospace, status pasa a «loaded» y ready se cumple, sin «loadingdone».
// En cada caso (base, house, tight × 390 y 320 × las 4 pestañas), contra la misma app abierta sin simular nada:
//   control_muerde (por ejemplo, no por caso): con la letra «cargando», en algún caso del ejemplo alguna cifra tiene otro tamaño
//   (si no, la prueba no mide nada; muchas cifras caben en su tope con las dos letras y no cambian);
//   ok_sola: al llegar la letra, sin tocar nada, los tamaños son los de la app sin simular (6v8.105 punto 5 b);
//   ok_siguiente: después del siguiente cambio de pantalla (__v8runs), también (lo que hacía la app antes de 6v8.105);
//   control_llave: con la letra cargada, las cifras guardan su llave (data-fit-k), o sea que 6v8.105 sigue prendido.
// Uso (desde pruebas/): NODE_PATH=$(npm root -g) node v8/k182_letra.cjs   · APP= otra index.html · MUTANTE=1 (window.__v8K182Letra=false)
// tiene que fallar; la app de c984a977 (antes del arreglo) también. Sale con 1 si algo falla.
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
const APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html');
const CHROME = process.env.CHROME || '/opt/pw-browsers/chromium';
const MUT = process.env.MUTANTE === '1';
const EJ = (process.env.EJ || 'base,house,tight').split(','), ANCHOS = [[390, 844], [320, 568]], TABS = ['today', 'debts', 'savings', 'progress'];
const fallas = []; let casos = 0; const muerden = {};
const ok = (c, m) => { casos++; if (!c) fallas.push(m); };
const CIFRAS = '#view .cr-heroe .big,#view .cr-hoja .card>.big,#view .cr-hoja #planHead>.big,#view .cr-hoja #fundTop>.big,#view .cr-hoja .cajita .num:not(.txt)';
const LEER = sel => [...document.querySelectorAll(sel)].map(e => { const c = getComputedStyle(e); return [e.id || e.className, e.textContent.replace(/\s+/g, ' ').trim(), c.fontSize, c.lineHeight]; });

function simular(cifras) {
  window.__estadoLetra = 'loading'; let cumplir; const pr = new Promise(r => { cumplir = r; });
  const F = document.fonts;
  Object.defineProperty(F, 'status', { get() { return window.__estadoLetra; }, configurable: true });
  Object.defineProperty(F, 'ready', { get() { return pr; }, configurable: true });
  const add = F.addEventListener.bind(F); F.addEventListener = (t, f, o) => (t === 'loadingdone' ? undefined : add(t, f, o));
  const st = document.createElement('style'); st.id = 'reemplazo'; st.textContent = cifras + '{font-family:monospace!important}';
  window.__llegaLetra = () => { st.remove(); window.__estadoLetra = 'loaded'; cumplir(F); };
  // al correr esto todavía no hay <html>: el estilo entra apenas aparece, antes de los scripts de la app
  const poner = () => { if (document.documentElement && !st.isConnected) { document.documentElement.appendChild(st); return true; } return !!st.isConnected; };
  if (!poner()) { const mo = new MutationObserver(() => { if (poner()) mo.disconnect(); }); mo.observe(document, { childList: true, subtree: true }); }
}

async function abrir(br, W, H, sim) {
  const ctx = await br.newContext({ viewport: { width: W, height: H }, serviceWorkers: 'block', reducedMotion: 'reduce', locale: 'es-CR', timezoneId: 'America/Costa_Rica' });
  if (sim) await ctx.addInitScript(simular, CIFRAS);
  if (MUT) await ctx.addInitScript(() => { window.__v8K182Letra = false; });
  const pg = await ctx.newPage(); pg.__err = [];
  pg.on('pageerror', e => pg.__err.push(String(e.message).slice(0, 160)));
  pg.on('console', m => { if (m.type() === 'error' && !/favicon/.test(m.text())) pg.__err.push(m.text().slice(0, 160)); });
  await pg.clock.setFixedTime(new Date('2026-11-29T10:00:00-06:00'));
  await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof loadDemo === 'function');
  return { ctx, pg };
}
const poner = (pg, ej, t) => pg.evaluate(([ej, t]) => { loadDemo(ej); S.onboarded = true; S.toured = true; S.tips = { today: 1, debts: 1, money: 1, savings: 1, progress: 1 }; save(true); tab = t; render(); }, [ej, t]);

(async () => {
  if (!fs.existsSync(APP)) { console.log('no está ' + APP); process.exit(1); }
  const br = await chromium.launch({ executablePath: CHROME });
  for (const ej of EJ) for (const [W, H] of ANCHOS) for (const t of TABS) {
    const k = `${ej}@${W}-${t}`;
    const R = await abrir(br, W, H, false); await poner(R.pg, ej, t); await R.pg.waitForTimeout(500);
    const ref = await R.pg.evaluate(LEER, CIFRAS);
    const llaves = await R.pg.evaluate(sel => [...document.querySelectorAll(sel)].filter(e => e.dataset.fitK).length, CIFRAS);
    const errR = R.pg.__err; await R.ctx.close();
    const P = await abrir(br, W, H, true); await poner(P.pg, ej, t); await P.pg.waitForTimeout(500);
    const cargando = await P.pg.evaluate(LEER, CIFRAS);
    await P.pg.evaluate(() => window.__llegaLetra()); await P.pg.waitForTimeout(500);
    const sola = await P.pg.evaluate(LEER, CIFRAS);
    await P.pg.evaluate(() => (window.__v8runs || []).forEach(f => f())); await P.pg.waitForTimeout(200);
    const siguiente = await P.pg.evaluate(LEER, CIFRAS);
    const errP = P.pg.__err; await P.ctx.close();
    const muerde = JSON.stringify(cargando) !== JSON.stringify(ref);
    muerden[ej] = (muerden[ej] || 0) + (muerde ? 1 : 0);
    ok(JSON.stringify(sola) === JSON.stringify(ref), `${k}: ok_sola: al llegar la letra quedan ${JSON.stringify(sola.filter((x, i) => JSON.stringify(x) !== JSON.stringify(ref[i])).slice(0, 2))} (sin simular: ${JSON.stringify(ref.filter((x, i) => JSON.stringify(x) !== JSON.stringify(sola[i])).slice(0, 2))})`);
    ok(JSON.stringify(siguiente) === JSON.stringify(ref), `${k}: ok_siguiente: después del siguiente cambio quedan ${JSON.stringify(siguiente.filter((x, i) => JSON.stringify(x) !== JSON.stringify(ref[i])).slice(0, 2))}`);
    ok(MUT || llaves > 0, `${k}: control_llave: con la letra cargada ninguna cifra guardó su llave`);
    ok(!errR.length && !errP.length, `${k}: errores de consola: ${errR.concat(errP).join(' | ')}`);
    console.log(JSON.stringify({ caso: k, mutante: MUT, cifras: ref.length, muerde, sola: JSON.stringify(sola) === JSON.stringify(ref), siguiente: JSON.stringify(siguiente) === JSON.stringify(ref), llaves }));
  }
  for (const ej of EJ) ok(muerden[ej] > 0, `${ej}: control_muerde: con la letra cargando ninguna cifra cambia en ningún caso; el ejemplo no mide nada`);
  console.log(JSON.stringify({ muerden }));
  await br.close();
  console.log(`${casos - fallas.length} de ${casos}` + (fallas.length ? '\n' + fallas.join('\n') : ''));
  process.exit(fallas.length ? 1 : 0);
})();
