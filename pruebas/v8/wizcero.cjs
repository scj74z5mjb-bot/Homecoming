// spec 6v8.13 (hallado por la galería de estados, 14 nov): Armá tu plan con todas las deudas en ₡0 llegaba al paso 5 («no hay plan que armar»)
// sin botón para seguir. Ahora lleva «Listo» / «Done» (tour_done), que cierra Armá tu plan con wizFinish y guarda lo anotado.
// Uso (desde pruebas/): NODE_PATH=$(npm root -g) node v8/wizcero.cjs   · APP= otra index.html · MUTANTE=1 apaga el arreglo (tiene que fallar)
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
const APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html');
const CHROME = process.env.CHROME || '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome';
const fallas = []; let casos = 0;
const ok = (c, m) => { casos++; if (!c) fallas.push(m); };
const BOTON = { es: 'Listo', en: 'Done' }, FIN = { es: 'Empezar mi plan', en: 'Start my plan' };

async function abrir(ctx, lang, enCero) {
  const pg = await ctx.newPage(); pg.__err = []; pg.on('pageerror', e => pg.__err.push(String(e.message).slice(0, 160)));
  await pg.clock.setFixedTime(new Date('2026-11-11T10:00:00-06:00'));
  await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof loadDemo === 'function' && typeof wizOpen === 'function');
  if (process.env.MUTANTE === '1') await pg.evaluate(() => { window.__v8WizCero = false; });
  await pg.evaluate(([l, c]) => { loadDemo('base'); S.onboarded = true; S.toured = true; S.lang = l; S.tips = { today: 1, debts: 1, savings: 1, progress: 1 };
    if (c) S.debts.forEach(d => d.balance = 0); save(true); tab = 'today'; render(); wizOpen(); }, [lang, enCero]);
  await pg.waitForTimeout(400);
  return pg;
}
// toca el botón principal hasta el paso 5 (con todo en cero la app salta del 3 al 5)
async function hastaElFinal(pg, fondo) {
  for (let k = 0; k < 8; k++) {
    const st = await pg.evaluate(() => wiz ? wiz.step : -1); if (st >= 5 || st < 0) return st;
    if (st === 3 && fondo) await pg.fill('#wFund', String(fondo));   // un ahorro al mes distinto del que había, para ver que se guarda
    const b = await pg.$('#view [data-action=wiz-next]:visible, #view [data-action=wiz-choose]:visible'); if (!b) return st;
    await b.click(); await pg.waitForTimeout(450);
  }
  return pg.evaluate(() => wiz ? wiz.step : -1);
}
const LEER = () => { const vis = [...document.querySelectorAll('#view [data-action=wiz-finish]')].filter(x => x.checkVisibility());
  const b = vis[0], r = b ? b.getBoundingClientRect() : null;
  return { n: vis.length, txt: b ? b.textContent.trim() : '', dentro: !!r && r.left >= 0 && r.right <= innerWidth + .5 && r.bottom <= innerHeight + .5 && r.height >= 44,
    nada: (document.querySelector('#view .result') || {}).textContent || '' }; };

(async () => {
  if (!fs.existsSync(APP)) { console.log('no está ' + APP); process.exit(1); }
  const br = await chromium.launch({ executablePath: CHROME });
  for (const [w, h] of [[440, 956], [390, 844], [320, 568]]) for (const tema of ['light', 'dark']) for (const lang of ['es', 'en']) {
    const caso = `${w} ${tema} ${lang}`;
    const ctx = await br.newContext({ viewport: { width: w, height: h }, colorScheme: tema, serviceWorkers: 'block', reducedMotion: 'reduce' });
    // 1 · todo en cero: el paso 5 tiene un botón «Listo» a la vista, dentro de la pantalla, de 44 px o más
    const pg = await abrir(ctx, lang, true);
    const st = await hastaElFinal(pg, 12345);
    ok(st === 5, `${caso}: con todo en cero no llegó al paso 5 (quedó en ${st})`);
    const q = await pg.evaluate(LEER);
    ok(/cero|zero/i.test(q.nada), `${caso}: el paso 5 no dice que no hay plan que armar («${q.nada.slice(0, 60)}»)`);
    ok(q.n === 1 && q.txt === BOTON[lang], `${caso}: con todo en cero el paso 5 tiene ${q.n} botones para seguir («${q.txt}»); se esperaba uno, «${BOTON[lang]}»`);
    ok(q.n !== 1 || q.dentro, `${caso}: «${BOTON[lang]}» se sale de la pantalla o mide menos de 44 px`);
    // 2 · tocarlo cierra Armá tu plan y guarda: las tres deudas siguen, en 0; el ahorro al mes que se escribió en el paso 3 (₡12,345) queda guardado
    if (q.n === 1) {
      const fondo = 12345;
      await pg.click('#view [data-action=wiz-finish]'); await pg.waitForTimeout(500);
      const fin = await pg.evaluate(() => ({ abierto: !!wiz, deudas: S.debts.length, cero: S.debts.every(d => !(d.balance > .005)), fund: S.fund && S.fund.monthly, onb: document.body.classList.contains('onb-mode'), tab }));
      ok(!fin.abierto && !fin.onb, `${caso}: «${BOTON[lang]}» no cerró Armá tu plan`);
      ok(fin.deudas === 3 && fin.cero, `${caso}: al cerrar cambiaron las deudas (${fin.deudas}, en cero: ${fin.cero})`);
      ok(+fin.fund === +fondo, `${caso}: el ahorro al mes no quedó como en el paso 3 (${fin.fund} y ${fondo})`);
    }
    // 3 · control: con deudas vivas el paso 5 sigue con un solo botón, «Empezar mi plan», y sin «Listo»
    const pc = await abrir(ctx, lang, false);
    await hastaElFinal(pc);
    const c = await pc.evaluate(LEER);
    ok(c.n === 1 && c.txt === FIN[lang], `${caso} control: con deudas el paso 5 tiene ${c.n} botones («${c.txt}»), se esperaba «${FIN[lang]}»`);
    ok(!pg.__err.length && !pc.__err.length, `${caso}: errores de consola: ${pg.__err.concat(pc.__err).slice(0, 3).join(' | ')}`);
    await ctx.close();
  }
  await br.close();
  console.log(`${casos - fallas.length} de ${casos} · Armá tu plan con todas las deudas en cero tiene «Listo» (spec 6v8.13)`);
  for (const f of fallas.slice(0, 20)) console.log(' ✗ ' + f);
  process.exit(fallas.length ? 1 : 0);
})();
