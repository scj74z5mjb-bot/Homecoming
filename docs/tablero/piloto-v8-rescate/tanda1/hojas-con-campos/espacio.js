// Hojas con campos · ¿cada cosa tiene su espacio? (Wil, 13 nov: «el cuadrito está pegando con el texto de arriba… siempre un pequeñito espacio»)
// En «Ya pagué», en los 9 anchos, de día y de noche: espacio entre la TINTA del título y el cuadrito de color, y entre el cuadrito y lo que sigue.
// La tinta del título se mide con un Range sobre su texto (la caja de línea es más alta que las letras). Sale con 1 si un espacio es menor que MIN (8 px).
// Uso: HC_PUERTO=8123 bash ./con-servidor-p.sh node tanda1/hojas-con-campos/espacio.js   (VER=campos-sin-dibujo por omisión · FOTO=<carpeta> guarda un recorte a 440 y 320)
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'); const C = require('./comun');
const VER = process.env.VER || 'campos-sin-dibujo', MIN = +(process.env.MIN || 8);
(async () => { const br = await chromium.launch(); const mal = []; const filas = [];
  for (const [w] of C.ANCHOS) for (const th of ['light', 'dark']) {
    const [ctx, pg] = await C.nuevo(br, w, th); await C.maqueta(pg, VER); await C.HOJAS.pago(pg);
    const m = await pg.evaluate(() => { const s = document.querySelector('#sheet.open'); const h = s.querySelector('h3'); const f = s.querySelector('.cr-ficha'); const n = s.querySelector('.yp-n');
      const r = document.createRange(); r.selectNodeContents(h); const hr = h.getBoundingClientRect();
      // tinta: baja de la última línea menos el espacio bajo la línea base (aprox.: alto de la x y descendentes con canvas)
      const cs = getComputedStyle(h); const cv = document.createElement('canvas').getContext('2d'); cv.font = `${cs.fontWeight} ${cs.fontSize} ${cs.fontFamily}`; const tm = cv.measureText(h.textContent);
      const lh = parseFloat(cs.lineHeight), fs = parseFloat(cs.fontSize); const baseline = hr.bottom - (lh - (tm.fontBoundingBoxAscent + tm.fontBoundingBoxDescent)) / 2 - tm.fontBoundingBoxDescent; const tintaAbajo = baseline + tm.actualBoundingBoxDescent;
      const fr = f.getBoundingClientRect(); const sig = n.nextElementSibling || n.parentElement.nextElementSibling; let sr = sig.getBoundingClientRect(); let e = sig; while (sr.height === 0 && e.nextElementSibling) { e = e.nextElementSibling; sr = e.getBoundingClientRect(); }
      return { cajaTitulo: +(fr.top - hr.bottom).toFixed(1), tinta: +(fr.top - tintaAbajo).toFixed(1), abajo: +(sr.top - fr.bottom).toFixed(1), sigue: (e.className || e.tagName) + ' «' + e.textContent.trim().slice(0, 20) + '»', titulo: cs.fontSize + '/' + cs.lineHeight, ficha: [Math.round(fr.left), Math.round(fr.top), Math.round(fr.width), Math.round(fr.height)] }; });
    filas.push(`${w} ${th === 'light' ? 'día' : 'noche'}: título→cuadrito, caja ${m.cajaTitulo} px · tinta ${m.tinta} px · cuadrito→${m.sigue} ${m.abajo} px · título ${m.titulo}`);
    if (m.tinta < MIN) mal.push(`${w} ${th}: tinta del título a ${m.tinta} px del cuadrito (mínimo ${MIN})`); if (m.abajo < MIN) mal.push(`${w} ${th}: cuadrito a ${m.abajo} px de lo que sigue (mínimo ${MIN})`);
    if (process.env.FOTO && (w === 440 || w === 320)) await pg.screenshot({ path: path.join(process.env.FOTO, `espacio-${VER}-${w}-${th === 'light' ? 'dia' : 'noche'}.png`) });
    await ctx.close(); }
  console.log(filas.join('\n')); await br.close(); if (mal.length) { console.log('FALLA: ' + mal.length + '\n' + mal.join('\n')); process.exit(1); } console.log('PASA'); })();
