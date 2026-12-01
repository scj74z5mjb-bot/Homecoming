// recorrido.js · el recorrido de Hoy abierto con una propuesta puesta: una captura por paso, para mirar si la ventana ilumina bien.
// Uso (desde /home/user): PROP=camino-desde-arriba [W=440] [ST=base] node recorrido.js  → capturas/recorrido-<prop>-<estado>-<ancho>-dia-paso-N.png y, por paso, qué ilumina y dónde queda
const { chromium } = require('playwright'); const h = require('./h'); const path = require('path');
const PROP = process.env.PROP || 'camino-desde-arriba', W = +(process.env.W || 440), ST = process.env.ST || 'base';
(async () => {
  await h.servir(); const br = await chromium.launch(); const [ctx, pg] = await h.nuevo(br, W, W <= 320 ? 568 : 956, 'v8', { reducedMotion: 'reduce' }); await h.estado(pg, ST, 'light'); await h.capa(pg, PROP === 'v8' ? null : PROP);
  const L = await pg.evaluate(() => TIPS.today().map(x => ({ sel: x.sel, alt: x.alt || null }))); await pg.evaluate(() => { startTour('today'); }); await pg.waitForTimeout(1000);
  for (let i = 0; i < L.length; i++) {
    const r = await pg.evaluate(p => { const el = document.querySelector(p.sel) || (p.alt && document.querySelector(p.alt)); if (!el) return null; const b = el.getBoundingClientRect();
      const m = document.querySelector('#view .cr-franja > .rc-marca'), l = document.querySelector('#view .cr-franja > .rc-baja'), mb = m && m.getBoundingClientRect(), lb = l && l.getBoundingClientRect();
      return { blanco: [Math.round(b.left), Math.round(b.top), Math.round(b.right), Math.round(b.bottom)], marca: mb ? [Math.round(mb.left), Math.round(mb.top), Math.round(mb.right), Math.round(mb.bottom)] : null, linea: lb ? [Math.round(lb.left), Math.round(lb.top), Math.round(lb.bottom)] : null, paso: typeof tourI === 'number' ? tourI : null, alto: innerHeight }; }, L[i]);
    const f = path.join(__dirname, 'capturas', `recorrido-${PROP}-${ST}-${W}-dia-paso-${i + 1}.png`); await pg.screenshot({ path: f }); console.log(`paso ${i + 1} · ${L[i].sel} · ${JSON.stringify(r)} · ${f}`);
    await pg.evaluate(() => { const nx = [...document.querySelectorAll('button')].find(b => b.checkVisibility() && /^(Siguiente|Listo)/.test(b.innerText.trim())); if (nx) nx.click(); }); await pg.waitForTimeout(800); }
  console.log('errores de consola: ' + pg._err.length + ' ' + JSON.stringify(pg._err.slice(0, 3))); await br.close(); h.cerrar(); process.exit(pg._err.length ? 1 : 0);
})();
