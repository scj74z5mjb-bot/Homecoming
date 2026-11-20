// Revisión 20 nov (informe de «Sin PRO», H5): v762test y v764 q03 ponen diaOk desde bea5ab5e y 78aef7e5, así que ya nadie medía
// «¿Te pagan el 30?» con las tarjetas de instalar y de copia esperando. La escribió quien construye.
// Regla (spec 6bo.9 punto 3 y 6bo.8 b.3; con 6v8.45 el PRO está prendido para todos): con el día de pago 30 y sin diaOk, Hoy trae
// «¿Te pagan el 30?» (#pd30Card) y la tarjeta de copia (#bkCard) y la de instalar (#instCard, iPhone sin instalar) esperan.
// Qué mide, a 440 y 320, de día y de noche, ES y EN:
//  A · copia: con diaOk sale #bkCard (control: si no sale, la prueba no puede fallar); sin diaOk sale #pd30Card y no #bkCard ni #instCard.
//  B · instalar (userAgent de iPhone, recargando para que nudgeBoot quede prendido): lo mismo con #instCard.
//  C · al tocar «Sí» en #pd30Card se guarda diaOk, se va la pregunta y vuelve la tarjeta que esperaba.
//  D · sin errores en la consola.
// Uso (desde pruebas/): NODE_PATH=$(npm root -g) node v8/pd30espera.cjs · APP= otra index.html
//   MUTANTE=1 corre una copia de la app sin «||pd30On()» en nudgeCard(): tiene que fallar.
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
let APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html');
if (process.env.MUTANTE === '1') {   // una copia de la app sin «||pd30On()» en nudgeCard() (la capa 27 la envuelve: no se puede cambiar en la página)
  const src = fs.readFileSync(APP, 'utf8'), a = 'k36Debts().length /* v7.93 · 6ak.2 · con el aviso del día 1, las otras tarjetas no salen */||pd30On()||';
  if (src.split(a).length !== 2) { console.log('MUTANTE 1: no encuentro el lugar una sola vez'); process.exit(2); }
  const d = fs.mkdtempSync(path.join(require('os').tmpdir(), 'pd30-')); APP = path.join(d, 'index.html');
  fs.writeFileSync(APP, src.replace(a, a.replace('||pd30On()', '')));
}
const CHROME = process.env.CHROME || '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome';
const IPHONE = 'Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Mobile/15E148 Safari/604.1';
const fallas = []; const cuenta = {}; let casos = 0;
const ok = (regla, c, m) => { casos++; cuenta[regla] = cuenta[regla] || [0, 0]; cuenta[regla][1]++; if (c) cuenta[regla][0]++; else fallas.push(regla + ' · ' + m); };
const HOY = new Date('2026-11-20T10:00:00-06:00');

(async () => {
  if (!fs.existsSync(APP)) { console.log('no está ' + APP); process.exit(1); }
  const br = await chromium.launch({ executablePath: CHROME });
  const tarjetas = pg => pg.evaluate(() => {
    const ve = id => { const e = document.getElementById(id); if (!e) return false; const r = e.getBoundingClientRect(); return r.width > 0 && r.height > 0; };
    return { pd30: ve('pd30Card'), bk: ve('bkCard'), inst: ve('instCard'), tab: typeof tab !== 'undefined' ? tab : null };
  });

  for (const lang of ['es', 'en']) for (const W of [440, 320]) for (const tema of ['light', 'dark']) for (const cual of ['bk', 'inst']) for (const dia of [true, false]) {
    const id = `${cual} ${dia ? 'con' : 'sin'} diaOk ${lang} ${W} ${tema}`;
    const ctx = await br.newContext({ serviceWorkers: 'block', viewport: { width: W, height: 900 }, colorScheme: tema, ...(cual === 'inst' ? { userAgent: IPHONE } : {}) });
    const pg = await ctx.newPage(); const err = []; pg.on('pageerror', e => err.push(String(e.message).slice(0, 160)));
    await pg.clock.setFixedTime(HOY);
    await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof loadDemo === 'function' && typeof nudgeCard === 'function');
    // datos propios (no de ejemplo), Hoy sin recorrido, consejos ni tarjeta del nombre; «¿Ya pagaste?» y el aviso del día 1 fuera
    await pg.evaluate(([l, th, cual, dia]) => {
      loadDemo('base'); S.demo = null; S.onboarded = true; S.toured = true; S.swHint = true; S.nameAsked = true; S.lang = l; S.theme = th;
      S.tips = { today: 1, debts: 1, savings: 1, money: 1, progress: 1, pro: 1 }; S.proTour = 2; S.payday = 30;
      if (dia) S.diaOk = true; else delete S.diaOk;
      const hace = n => { const d = new Date(Date.now() - n * 864e5); return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0'); };
      // «¿Ya pagaste?» contestada (como YP_CONTESTADA de v762test) y el aviso del día 1 visto este mes hace 8 días (nudgeGate pide 7)
      S.nudge = { yp: '2028-01-30', k36: hace(8) }; S.bkAt = cual === 'bk' ? hace(40) : hace(1);
      save(true);
    }, [lang, tema, cual, dia]);
    await pg.reload(); await pg.waitForFunction(() => typeof nudgeCard === 'function'); await pg.evaluate(() => { tab = 'today'; render(true); });
    await pg.waitForTimeout(300);
    const r = await tarjetas(pg);
    const espera = cual === 'bk' ? 'bk' : 'inst';
    if (dia) ok('A-B control', r[espera] && !r.pd30, `${id}: con diaOk se esperaba #${espera}Card sin la pregunta (${JSON.stringify(r)})`);
    else {
      ok(cual === 'bk' ? 'A copia espera' : 'B instalar espera', r.pd30 && !r.bk && !r.inst, `${id}: se esperaba solo #pd30Card (${JSON.stringify(r)})`);
      // C · «Sí» guarda diaOk y vuelve la tarjeta
      const b = await pg.$('#pd30Card [data-action="pd30-yes"]');
      if (b) { await b.click(); await pg.waitForTimeout(400); }
      const r2 = await tarjetas(pg), guardado = await pg.evaluate(() => { try { return JSON.parse(localStorage.getItem(KEY)).diaOk; } catch (e) { return 'x'; } });
      ok('C vuelve', !!b && !r2.pd30 && r2[espera] && guardado === true, `${id}: después de «Sí» ${JSON.stringify(r2)} diaOk guardado ${guardado}`);
    }
    ok('D consola', !err.length, id + ': ' + err.join(' | '));
    await ctx.close();
  }
  await br.close();
  const res = Object.fromEntries(Object.entries(cuenta).map(([k, [a, b]]) => [k, `${a} de ${b}`]));
  console.log(JSON.stringify({ total: `${casos - fallas.length} de ${casos}`, reglas: res, fallas: fallas.slice(0, 20), mutante: process.env.MUTANTE || null }, null, 1));
  process.exit(fallas.length ? 1 : 0);
})();
