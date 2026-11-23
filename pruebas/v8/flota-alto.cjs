// Fila 28 (bienvenida «Objetos flotando»), arreglo del 23 nov: después de render() (cambiar el tema o el idioma) los dibujos
// quedan dentro de la franja. render() cambiaba el alto del cielo dos veces en la misma tarea y el ResizeObserver no lo veía:
// a 320 × 568 los dibujos quedaban acomodados a 175 px de alto en un cielo de 101 y se cortaban abajo.
// Mide: cada dibujo a la vista (con su giro y su vaivén, 12 lecturas en 1,2 s) dentro del cielo, y el k de la vuelta igual al
// de una carga nueva del mismo tamaño. 320×568, 360×780, 390×844, 440×956; día y noche; tema y idioma.
// Uso: node v8/flota-alto.cjs   ·   MUTANTE=1 (window.__v8FlotaReAlto=false) tiene que fallar.
const { chromium } = require('playwright'); const path = require('path');
const APP = process.env.APP || path.resolve(__dirname, '../../app/index.html'); const MUT = process.env.MUTANTE === '1';
const TAM = [[320, 568], [360, 780], [390, 844], [440, 956]];
const MIDE = () => { const c = document.querySelector('#view .fl-cielo'); if (!c) return null; const r = c.getBoundingClientRect(); let peor = -1e9;
  document.querySelectorAll('#view .fl-cielo .fl-obj img').forEach(im => { const q = im.getBoundingClientRect(); if (q.right < r.left || q.left > r.right) return; peor = Math.max(peor, q.bottom - r.bottom, r.top - q.top); });
  return { peor, k: window.__v8Flota && window.__v8Flota.vuelta.k, H: c.clientHeight }; };
(async () => { const br = await chromium.launch({ executablePath: process.env.CHROME || undefined }); const fallas = []; let comprob = 0; const ok = (c, m) => { comprob++; if (!c) fallas.push(m); };
  const abrir = async (w, h, th) => { const ctx = await br.newContext({ viewport: { width: w, height: h }, serviceWorkers: 'block' }); const pg = await ctx.newPage(); pg.__err = [];
    pg.on('pageerror', e => pg.__err.push(String(e.message).slice(0, 150)));
    if (MUT) await pg.addInitScript(() => { window.__v8FlotaReAlto = false; });
    await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof render === 'function', null, { timeout: 20000 });
    if (th) await pg.evaluate(th => { S.theme = th; applyTheme(); }, th); return [ctx, pg]; };
  for (const [w, h] of TAM) {
    const [c0, p0] = await abrir(w, h); await p0.waitForTimeout(1200); const base = await p0.evaluate(MIDE); await c0.close();
    for (const th of ['light', 'dark']) for (const como of ['tema', 'idioma']) { const k = `${w}×${h} ${th} ${como}`; const [ctx, pg] = await abrir(w, h, th);
      try { await pg.waitForTimeout(800);
        await pg.evaluate(([th, como]) => { if (como === 'tema') { S.theme = th === 'light' ? 'dark' : 'light'; applyTheme(); S.theme = th; applyTheme(); } else { S.lang = 'en'; render(); S.lang = 'es'; } render(); }, [th, como]);
        await pg.waitForTimeout(300); let peor = -1e9, m;
        for (let i = 0; i < 12; i++) { m = await pg.evaluate(MIDE); peor = Math.max(peor, m ? m.peor : 1e9); await pg.waitForTimeout(100); }
        ok(peor <= 0.5, `${k}: un dibujo sale ${peor.toFixed(1)} px de la franja`);
        ok(m && base && m.H === base.H ? Math.abs(m.k - base.k) < 0.002 : true, `${k}: el tamaño de los dibujos (${m && m.k.toFixed(3)}) no es el de una carga nueva (${base && base.k.toFixed(3)})`);
        ok(pg.__err.length === 0, `${k}: errores ${pg.__err.join(' / ')}`);
      } finally { await ctx.close(); } } }
  await br.close(); console.log(JSON.stringify({ prueba: 'v8/flota-alto.cjs', mutante: MUT, comprobaciones: comprob, pasan: comprob - fallas.length, fallas }, null, 1)); process.exit(fallas.length ? 1 : 0);
})();
