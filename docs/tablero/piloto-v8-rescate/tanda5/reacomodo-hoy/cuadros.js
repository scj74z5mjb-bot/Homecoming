// cuadros.js · el movimiento de «El mes en el camino»: cuadros cada 100 ms a 440 de día y la prueba del movimiento. Sale con 1 si algo falla.
// Uso (desde /home/user): node cuadros.js   ·   FALLA=lento|sin-freno|dos-veces node cuadros.js   (sabotajes)
// Los cuadros se sacan poniendo cada animación en su tiempo exacto (pausa + currentTime), no con esperas: 0, 100, … 600 ms.
// Reglas: (1) empieza sin línea y termina con toda la línea; (2) se dibuja de arriba hacia abajo (ningún tramo va más adelantado que el de arriba);
// (3) todo termina en 600 ms o menos; (4) una sola vez: al volver a pintar Hoy sin salir de la pestaña no se repite; (5) con «reducir movimiento» no hay
// ninguna animación en el camino y la línea ya está puesta.
const { chromium } = require('playwright'); const h = require('./h'); const fs = require('fs'), path = require('path');
const FALLA = process.env.FALLA || '', ST = process.env.ST || 'base', PROP = process.env.PROP || 'mes-en-el-camino'; // PROP=camino-desde-arriba: «Todo el mes en un camino» (la línea de la franja es el primer tramo)
const SAB = { lento: '#view .rc-ruta.rc-anima .rc-parada::before,#view .rc-ruta.rc-anima.rc-sigue::before,#view .cr-franja>.rc-baja.rc-anima{animation-duration:900ms!important}', 'sin-freno': '#view .rc-ruta.rc-anima .rc-parada::before,#view .rc-ruta.rc-anima.rc-sigue::before,#view .cr-franja>.rc-baja.rc-anima{animation:rc-traza 300ms linear both!important}#view .rc-ruta.rc-anima .rc-tope{animation:rc-llega 150ms ease-out 450ms both!important}' };
const OUT = path.join(__dirname, 'cuadros'); fs.mkdirSync(OUT, { recursive: true });
const fallas = []; let n = 0; const ok = (bien, que) => { n++; if (!bien) fallas.push(que); };
const LEER = () => { const L = [...document.querySelectorAll('#view .rc-ruta .rc-parada')].filter(p => p.checkVisibility() && !p.classList.contains('rc-ultima'));
  const sy = p => { const m = getComputedStyle(p, '::before').transform; if (!m || m === 'none') return 1; const v = m.match(/matrix\(([^)]+)\)/)[1].split(',').map(Number); return v[3]; };
  const tope = document.querySelector('#view .rc-ruta .rc-tope'); const an = document.getAnimations().filter(a => a.effect && a.effect.target && a.effect.target.closest && (a.effect.target.closest('.rc-ruta') || a.effect.target.classList.contains('rc-baja')));
  const ru = document.querySelector('#view .rc-ruta'), ent = ru.classList.contains('rc-sigue') ? [(m => { if (!m || m === 'none') return 1; return m.match(/matrix\(([^)]+)\)/)[1].split(',').map(Number)[3]; })(getComputedStyle(ru, '::before').transform)] : [];
  const fb = document.querySelector('#view .cr-franja > .rc-baja'); if (fb) ent.unshift((m => { if (!m || m === 'none') return 1; return m.match(/matrix\(([^)]+)\)/)[1].split(',').map(Number)[3]; })(getComputedStyle(fb).transform)); // la línea de la franja: el primer tramo
  return { tramos: ent.concat(L.map(sy)), tope: tope ? +getComputedStyle(tope).opacity : null, anima: document.querySelector('#view .rc-ruta').classList.contains('rc-anima'), n: an.length, fin: an.length ? Math.max(...an.map(a => { const t = a.effect.getComputedTiming(); return t.endTime; })) : 0 }; };
const ENTRAR = () => { tab = 'debts'; render(); tab = 'today'; render(); scrollTo(0, 0); };
(async () => {
  await h.servir(); const br = await chromium.launch();
  // ---- con movimiento
  { const [ctx, pg] = await h.nuevo(br, 440, 1400, 'v8'); await h.estado(pg, ST, 'light'); await h.capa(pg, PROP); if (FALLA && SAB[FALLA]) await pg.addStyleTag({ content: SAB[FALLA] });
    await pg.evaluate(ENTRAR); await pg.evaluate(() => document.getAnimations().forEach(a => a.pause()));
    const cuadros = [];
    for (let t = 0; t <= 600; t += 100) { await pg.evaluate(t => document.getAnimations().forEach(a => { a.currentTime = t; }), t); const r = await pg.evaluate(LEER); cuadros.push({ t, ...r });
      if (!FALLA) { const f = path.join(OUT, `${PROP}-${ST}-440-dia-${String(t).padStart(3, '0')}ms.png`);
        if (PROP === 'camino-desde-arriba') { const c = await pg.evaluate(() => { const a = document.querySelector('#view .cr-heroe').getBoundingClientRect(), b = document.querySelector('#view #rcMes').getBoundingClientRect(); return { x: 0, y: Math.floor(a.top) - 8, width: innerWidth, height: Math.ceil(b.bottom - a.top) + 16 }; }); await pg.screenshot({ path: f, clip: c }); }
        else await pg.locator('#view #rcMes').screenshot({ path: f }); } }
    const c0 = cuadros[0], cf = cuadros[cuadros.length - 1];
    ok(c0.anima && c0.n > 0, 'al entrar a Hoy no hay movimiento (no se puso .rc-anima o no hay animaciones)');
    ok(c0.tramos.every(s => s < 0.01) && c0.tope < 0.01, 'a 0 ms ya hay línea o tope: ' + JSON.stringify(c0));
    ok(cf.tramos.every(s => s > 0.99) && cf.tope > 0.99, 'a 600 ms falta línea o tope: ' + JSON.stringify(cf));
    ok(cuadros.every(c => c.tramos.every((s, i) => i === 0 || s <= c.tramos[i - 1] + 0.001)), 'no se dibuja de arriba hacia abajo: ' + JSON.stringify(cuadros.map(c => c.tramos.map(s => +s.toFixed(2)))));
    ok(cuadros.every(c => c.tope < 0.01 || c.tramos.every(s => s > 0.99)), 'el tope llega antes que la línea: ' + JSON.stringify(cuadros.map(c => [c.t, c.tope])));
    ok(c0.fin <= 600.5, 'el movimiento dura ' + c0.fin + ' ms (tope: 600)');
    // una sola vez: se deja terminar y se vuelve a pintar Hoy sin salir de la pestaña
    await pg.evaluate(() => document.getAnimations().forEach(a => a.finish())); if (FALLA === 'dos-veces') await pg.addScriptTag({ content: 'window.__v8runs.push(()=>{const r=document.querySelector("#view .rc-ruta");if(r)r.classList.add("rc-anima")});' });
    await pg.evaluate(() => { render(); }); await pg.waitForTimeout(100); const r2 = await pg.evaluate(LEER);
    ok(!r2.anima && r2.n === 0, 'se repite al volver a pintar Hoy: ' + JSON.stringify(r2));
    console.log('cuadros (tramos de arriba a abajo, de 0 = sin dibujar a 1 = entero; tope = opacidad):'); cuadros.forEach(c => console.log(`  ${String(c.t).padStart(3)} ms  tramos ${c.tramos.map(s => s.toFixed(2)).join(' ')}  tope ${c.tope.toFixed(2)}`)); console.log('  fin de la última animación: ' + c0.fin + ' ms · animaciones: ' + c0.n);
    ok(!pg._err.length, 'consola: ' + pg._err.join(' | ')); await ctx.close(); }
  // ---- con «reducir movimiento»
  { const [ctx, pg] = await h.nuevo(br, 440, 1400, 'v8', { reducedMotion: 'reduce' }); await h.estado(pg, ST, 'light'); await h.capa(pg, PROP); if (FALLA === 'sin-freno') await pg.addStyleTag({ content: SAB[FALLA] });
    await pg.evaluate(ENTRAR); const r = await pg.evaluate(LEER);
    ok(r.n === 0 && r.tramos.every(s => s > 0.99) && r.tope > 0.99, 'con «reducir movimiento» algo se mueve o falta: ' + JSON.stringify(r));
    console.log('con «reducir movimiento»: animaciones ' + r.n + ' · tramos ' + r.tramos.map(s => s.toFixed(2)).join(' ') + ' · tope ' + r.tope);
    ok(!pg._err.length, 'consola: ' + pg._err.join(' | ')); await ctx.close(); }
  await br.close(); h.cerrar();
  console.log(`\nmovimiento${FALLA ? ' (sabotaje: ' + FALLA + ')' : ''}: ${n - fallas.length} de ${n}`); fallas.forEach(f => console.log('  FALLA · ' + f.slice(0, 500)));
  fs.mkdirSync(path.join(__dirname, 'datos'), { recursive: true }); fs.writeFileSync(path.join(__dirname, 'datos', 'cuadros' + (PROP === 'mes-en-el-camino' ? '' : '-' + PROP) + (FALLA ? '-falla-' + FALLA : '') + '.json'), JSON.stringify({ n, fallas }, null, 1));
  process.exit(fallas.length ? 1 : 0);
})();
