// spec 6v8.57 (P141, WCAG 2.2.2) · la franja de dibujos de la bienvenida se mueve 5 s y queda quieta. Sale con 1 si algo falla.
// Teléfono nuevo, 440 y 320, día y noche, español. Mide, con el reloj de la página:
//  a. a 1 s y a 4,2 s la franja se mueve (las cajas de los dibujos cambian en 300 ms);
//  b. desde 5,2 s nada se mueve: dos lecturas a 1 s de distancia, y otra a los 8 s, iguales (±0,5 px); toda animación sin fin del cielo en pausa;
//  c. «Empezar» con la franja quieta: los dibujos salen (data-salida) y a los 900 ms está la pantalla del nombre;
//  d. Atrás arma la franja otra vez: se mueve a 1 s y queda quieta a 5,2 s;
//  e. con «Reducir movimiento» la franja sigue sin animación (como hoy); f. sin errores de consola.
// Uso (desde pruebas/): node v8/franja5.cjs   (APP=ruta; ANCHOS=440; MUTANTE=1 apaga la capa → tiene que fallar)
const { chromium } = require('playwright'); const path = require('path');
const APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html');
const ALTO = { 320: 568, 390: 844, 440: 956 };
const ANCHOS = (process.env.ANCHOS || '440,320').split(',').map(Number);
const MUT = process.env.MUTANTE === '1';
const CAJAS = () => [...document.querySelectorAll('#view .fl-cielo .fl-obj')].slice(0, 12).map(o => { const r = o.getBoundingClientRect(); return [r.left, r.top]; });
const dif = (a, b) => a.length && a.length === b.length ? Math.max(...a.map((p, i) => Math.max(Math.abs(p[0] - b[i][0]), Math.abs(p[1] - b[i][1])))) : NaN;
(async () => { const br = await chromium.launch({ executablePath: process.env.CHROME || undefined }); const fallas = []; let comprob = 0;
  const ok = (c, m) => { comprob++; if (!c) fallas.push(m); };
  const nueva = async (w, th, reduce) => { const ctx = await br.newContext({ viewport: { width: w, height: ALTO[w] }, serviceWorkers: 'block', reducedMotion: reduce ? 'reduce' : 'no-preference' }); const pg = await ctx.newPage(); pg.__err = [];
    pg.on('pageerror', e => pg.__err.push(String(e.message).slice(0, 150))); pg.on('console', m => { if (m.type() === 'error' && !/favicon/.test(m.text())) pg.__err.push(m.text().slice(0, 150)); });
    if (MUT) await pg.addInitScript(() => { window.__v8Franja5 = false; });
    await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof render === 'function', null, { timeout: 20000 });
    await pg.evaluate(th => { S.theme = th; applyTheme(); render(); }, th); return [ctx, pg]; };
  // espera hasta que la franja de ahora lleve «ms» desde que nació (el reloj de la página, desde la primera animación sin fin vista)
  const hasta = async (pg, t0, ms) => { const ahora = await pg.evaluate(() => performance.now()); if (t0 + ms > ahora) await pg.waitForTimeout(t0 + ms - ahora); };
  const nace = pg => pg.evaluate(() => new Promise(res => { const mira = () => { const c = document.querySelector('#view .fl-cielo'); if (c && c.getAnimations({ subtree: true }).length) return res(performance.now()); requestAnimationFrame(mira); }; mira(); }));
  const mueve = async pg => { const a = await pg.evaluate(CAJAS); await pg.waitForTimeout(300); const b = await pg.evaluate(CAJAS); return dif(a, b); };
  const tramo = async (pg, k, t0) => {
    await hasta(pg, t0, 1000); let d = await mueve(pg); ok(d > 0.5, `${k}: a 1 s la franja no se mueve (${d})`);
    await hasta(pg, t0, 4200); d = await mueve(pg); ok(d > 0.5, `${k}: a 4,2 s la franja no se mueve (${d})`);
    await hasta(pg, t0, 5200); const a = await pg.evaluate(CAJAS); await pg.waitForTimeout(1000); const b = await pg.evaluate(CAJAS);
    d = dif(a, b); ok(d <= 0.5, `${k}: de 5,2 s a 6,2 s se movió ${d.toFixed ? d.toFixed(2) : d} px`);
    await hasta(pg, t0, 8000); const c = await pg.evaluate(CAJAS); d = dif(a, c); ok(d <= 0.5, `${k}: a los 8 s se movió ${d.toFixed ? d.toFixed(2) : d} px desde 5,2 s`);
    const vivas = await pg.evaluate(() => document.querySelector('#view .fl-cielo').getAnimations({ subtree: true }).filter(x => x.effect.getTiming().iterations === Infinity && x.playState !== 'paused').length);
    ok(vivas === 0, `${k}: ${vivas} animaciones sin fin siguen corriendo a los 8 s`); };
  for (const w of ANCHOS) for (const th of ['light', 'dark']) { const k = `${w} ${th}`; const [ctx, pg] = await nueva(w, th); try {
      const t0 = await nace(pg); await tramo(pg, k, t0);
      // c. «Empezar» con la franja quieta
      await pg.click('#view [data-action=onb-next]'); await pg.waitForTimeout(150);
      const sal = await pg.evaluate(() => document.querySelectorAll('#view .fl-obj[data-salida]').length); ok(sal > 0, `${k}: con la franja quieta, «Empezar» no saca los dibujos`);
      await pg.waitForTimeout(900); ok(await pg.evaluate(() => onbStep) === 1, `${k}: «Empezar» no llega a la pantalla del nombre`);
      // d. Atrás: franja nueva, otros 5 s
      await pg.goBack().catch(() => {}); const t1 = await nace(pg); ok(await pg.evaluate(() => onbStep) === 0, `${k}: atrás no vuelve a la bienvenida`);
      await tramo(pg, k + ' (atrás)', t1);
      ok(!pg.__err.length, `${k}: errores de consola ${pg.__err.join(' | ')}`);
    } catch (e) { fallas.push(`${k}: ${String(e.message).slice(0, 200)}`); } await ctx.close(); }
  // e. reducir movimiento
  { const [ctx, pg] = await nueva(440, 'light', true); await pg.waitForTimeout(1200);
    const an = await pg.evaluate(() => { const c = document.querySelector('#view .fl-cielo'); return c ? c.getAnimations({ subtree: true }).filter(x => x.playState === 'running').length : -1; });
    ok(an === 0, `reducir: ${an} animaciones corriendo`); const d = await mueve(pg); ok(d <= 0.5, `reducir: la franja se movió ${d} px`);
    ok(!pg.__err.length, `reducir: errores de consola ${pg.__err.join(' | ')}`); await ctx.close(); }
  await br.close();
  console.log(JSON.stringify({ prueba: 'franja5', mutante: MUT, comprobaciones: comprob, pasan: comprob - fallas.length, fallas }, null, 1));
  process.exit(fallas.length ? 1 : 0); })();
