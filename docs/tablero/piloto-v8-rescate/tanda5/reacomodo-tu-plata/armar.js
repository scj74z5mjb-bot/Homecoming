// armar.js · capturas de alto completo en capturas/ (440, 390, 320; día y noche) y cuadros del movimiento en cuadros/.
// Por tandas, una sola página a la vez:  node armar.js <ancho> <a114|v8|una-cuenta|mes-en-barra>   ·   node armar.js cuadros
// Una captura que ya existe no se repite (si el contenedor se cae, se sigue donde iba). armar.sh corre todas las tandas.
const { chromium } = require('playwright'); const h = require('./h'); const fs = require('fs'), path = require('path');
const C = path.join(__dirname, 'capturas'), Q = path.join(__dirname, 'cuadros'); fs.mkdirSync(C, { recursive: true }); fs.mkdirSync(Q, { recursive: true });
const TEMAS = { light: 'dia', dark: 'noche' };
async function pagina(br, w, cual, prop, quieto) {
  const ctx = await br.newContext({ viewport: { width: w, height: 900 }, deviceScaleFactor: 2, locale: 'es-CR', timezoneId: 'America/Costa_Rica', serviceWorkers: 'block', reducedMotion: quieto ? 'reduce' : 'no-preference' });
  const pg = await ctx.newPage(); pg._err = []; pg.on('pageerror', e => pg._err.push(String(e))); pg.on('console', m => { if (m.type() === 'error') pg._err.push(m.text()); });
  await pg.clock.setFixedTime(new Date('2026-11-11T10:00:00-06:00')); await pg.goto('http://127.0.0.1:' + h.PUERTOS[cual] + '/index.html'); await pg.waitForTimeout(2000);
  await h.estado(pg, 'base', 'light'); await h.capa(pg, prop); return pg;
}
const ya = f => fs.existsSync(f) && fs.statSync(f).size > 0;
async function completa(pg, w, f) { if (ya(f)) return; await pg.evaluate(() => { tab = 'savings'; render(); scrollTo(0, 0); }); await pg.waitForTimeout(500); const H = await pg.evaluate(() => document.documentElement.scrollHeight); await pg.setViewportSize({ width: w, height: H }); await pg.waitForTimeout(250); await pg.screenshot({ path: f, animations: 'disabled' }); await pg.setViewportSize({ width: w, height: 900 }); }
async function hoja(pg, w, abrir, f) { if (ya(f)) return; await pg.evaluate(() => { tab = 'savings'; render(); scrollTo(0, 0); }); await pg.setViewportSize({ width: w, height: 1300 }); await pg.waitForTimeout(300); for (const s of abrir) { await pg.locator(s).first().click(); await pg.waitForTimeout(800); } await pg.screenshot({ path: f, animations: 'disabled' }); await pg.evaluate(() => { if (sheetOpen()) closeSheet(true); }); await pg.waitForTimeout(300); await pg.setViewportSize({ width: w, height: 900 }); }
(async () => {
  await h.servir(); const br = await chromium.launch(); const [a1, a2] = process.argv.slice(2);
  if (a1 === 'cuadros') {
    // la barra crece al entrar a la pestaña, cada 100 ms, a 440 de día (la animación se detiene y se pone en cada tiempo)
    const pg = await pagina(br, 440, 'v8', 'mes-en-barra', false); await h.estado(pg, 'base', 'light');
    await pg.evaluate(() => { tab = 'today'; render(); }); await pg.waitForTimeout(300);
    await pg.evaluate(() => { tab = 'savings'; render(); document.getElementById('payOrder').scrollIntoView({ block: 'center' }); });
    const info = await pg.evaluate(() => { const a = document.querySelector('.reac-mes .reac-tira').getAnimations(); a.forEach(x => x.pause()); return a.map(x => x.effect.getTiming().duration); });
    for (let t = 0; t <= 600; t += 100) { await pg.evaluate(t => document.querySelector('.reac-mes .reac-tira').getAnimations().forEach(x => { x.currentTime = t; }), t); await pg.waitForTimeout(60); await pg.locator('#payOrder').screenshot({ path: `${Q}/barra-crece-${String(t).padStart(3, '0')}ms-440-dia.png` }); }
    await pg.evaluate(() => document.querySelector('.reac-mes .reac-tira').getAnimations().forEach(x => x.finish())); await pg.evaluate(() => render());
    const otra = await pg.evaluate(() => document.querySelector('.reac-mes .reac-tira').getAnimations().length); const e1 = pg._err.slice(); await pg.context().close();
    const pq = await pagina(br, 440, 'v8', 'mes-en-barra', true); await h.estado(pq, 'base', 'light'); await pq.evaluate(() => { tab = 'today'; render(); tab = 'savings'; render(); });
    const quieto = await pq.evaluate(() => document.querySelector('.reac-mes .reac-tira').getAnimations().length);
    console.log('animación: duración', info, '· después de otro render() en Tu plata:', otra, '· con reducir movimiento:', quieto, '· errores:', e1.concat(pq._err));
    await br.close(); h.cerrar(); return;
  }
  const w = +a1, cual = a2, tn = TEMAS; let pg;
  if (cual === 'a114') { pg = await pagina(br, w, 'a114', null, true); for (const [th, t] of Object.entries(tn)) for (const st of ['base', 'pro']) { await h.estado(pg, st, th); await completa(pg, w, `${C}/antes-7114-tuplata-${st}-${w}-${t}.png`); } }
  else if (cual === 'v8') { pg = await pagina(br, w, 'v8', null, true); for (const [th, t] of Object.entries(tn)) { for (const st of ['base', 'pro', 'pro-gastos']) { await h.estado(pg, st, th); await completa(pg, w, `${C}/v8-hoy-tuplata-${st}-${w}-${t}.png`); }
      await h.estado(pg, 'base', th); await hoja(pg, w, ['#payOrder [data-action=ess]'], `${C}/v8-hoy-hoja-basico-base-${w}-${t}.png`); await h.estado(pg, 'base', th); await hoja(pg, w, ['#yrSee'], `${C}/v8-hoy-hoja-anual-${w}-${t}.png`); } }
  else { pg = await pagina(br, w, 'v8', cual, true); for (const [th, t] of Object.entries(tn)) {
      for (const st of h.ESTADOS) { await h.estado(pg, st, th); await completa(pg, w, `${C}/${cual}-tuplata-${st}-${w}-${t}.png`); }
      for (const st of ['base', 'gastos', 'pro', 'pro-gastos', 'pro-largo']) { await h.estado(pg, st, th); await hoja(pg, w, ['#payOrder [data-action=ess]'], `${C}/${cual}-hoja-basico-${st}-${w}-${t}.png`); }
      await h.estado(pg, 'base', th); await hoja(pg, w, ['#payOrder [data-scroll=yearlyCard]'], `${C}/${cual}-hoja-anual-${w}-${t}.png`); } }
  console.log(`tanda ${w} ${cual}: errores ${JSON.stringify(pg._err)}`);
  await br.close(); h.cerrar();
})();
