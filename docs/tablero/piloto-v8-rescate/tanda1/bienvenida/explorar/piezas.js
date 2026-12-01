// Ronda 4: recorta la caja de una pieza (PIEZA=nombre del png) con 24 px alrededor, en la 7.114 y en la maqueta, quietas. Uso: PIEZA=barrio-perro TAM='[440,956]' TEMA=dark node explorar/piezas.js
const { chromium } = require('playwright'); const C = require('../comun'); const path = require('path');
const [w, h] = JSON.parse(process.env.TAM || '[440,956]'), th = process.env.TEMA || 'dark', P = process.env.PIEZA || 'barrio-calle';
(async () => { const br = await chromium.launch();
  for (const [v, cam] of [['antes', ''], ['despues', ''], ['despues', 'casa-sobre-crema']]) {
    const [ctx, pg] = await C.nuevo(br, w, h, th, true); await C.maqueta(pg, v, [], cam); await pg.waitForTimeout(1800);
    await pg.evaluate(() => { for (const a of document.getAnimations()) { const t = a.effect && a.effect.getComputedTiming(); if (t && t.iterations === Infinity) { a.pause(); a.currentTime = 0; } else { try { a.finish(); } catch (e) {} } } });
    const b = await pg.evaluate(P => { const vis = el => { for (let n = el; n && !n.classList.contains('bz-escena'); n = n.parentElement) { const s = getComputedStyle(n); if (s.display === 'none' || s.visibility === 'hidden' || +s.opacity < .5) return false; } return true; };
      const i = [...document.querySelectorAll('#view .bz-escena img')].find(i => (i.getAttribute('src') || '').includes(P) && vis(i)); if (!i) return null; const r = i.getBoundingClientRect(); return [r.left, r.top, r.width, r.height]; }, P);
    if (!b) { console.log(v, cam, 'sin pieza'); await ctx.close(); continue; }
    const clip = { x: Math.max(0, b[0] - 24), y: Math.max(0, b[1] - 24), width: Math.min(w, b[2] + 48), height: b[3] + 48 }; clip.width = Math.min(clip.width, w - clip.x);
    const n = path.join(__dirname, `pieza-${P}-${v}${cam ? '-crema' : ''}-${w}-${th}.png`); await pg.screenshot({ path: n, clip }); console.log(n.split('/').pop(), b.map(Math.round)); await ctx.close(); }
  await br.close(); })();
