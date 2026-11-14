// spec 6v8.18 (pruebas adversariales de la v8, H6): en «Tus horas» la cifra no se corta a la derecha. El tamaño se elige midiendo
// un clon del número en el DOM (con tabular-nums y el letter-spacing del CSS), no en canvas. Para 44 cifras de 4 y 5 dígitos
// (con la del informe, 1,021 h) a 9 anchos, de día y de noche: la tinta del número (un Range) queda dentro de su columna, de la
// sección y de la pantalla, en un renglón, y el tamaño no pasa del tope (112 px; 96 con 720 de alto o menos).
// MUTANTE=1 vuelve a la medida en canvas: tiene que fallar.  Uso (desde pruebas/): node v8/horascabe.cjs
'use strict';
const { chromium } = require('playwright'); const path = require('path');
const APP = 'file://' + path.resolve(__dirname, '../../app/index.html');
const ALTO = { 320: 568, 360: 780, 375: 812, 390: 844, 393: 852, 402: 874, 414: 896, 430: 932, 440: 956 };
const HORAS = [1021, 1888, 4444, 8888, 9999, 10888, 44444, 88888, 99999];
for (let i = 0, x = 7; i < 35; i++) { x = (x * 7919 + 104729) % 98000; HORAS.push(1000 + x); }   // 35 más, fijas
(async () => {
  const b = await chromium.launch({ executablePath: process.env.CHROME || undefined });
  let bien = 0, total = 0; const fallas = []; const peor = {};
  for (const w of Object.keys(ALTO).map(Number)) for (const th of ['light', 'dark']) {
    const ctx = await b.newContext({ viewport: { width: w, height: ALTO[w] }, serviceWorkers: 'block', reducedMotion: 'reduce' });
    const p = await ctx.newPage(); const err = []; p.on('pageerror', e => err.push(String(e.message)));
    if (process.env.MUTANTE === '1') await p.addInitScript(() => { window.__v8ThDom = false; });
    await p.goto(APP); await p.waitForFunction(() => typeof render === 'function', null, { timeout: 20000 });
    for (const h of HORAS) {
      const r = await p.evaluate(([th, h]) => {
        S.theme = th; applyTheme(); Object.assign(onbData, { sal: 500000, hw: 40, name: '' });
        onbData.debt = Math.round(h * onbData.sal / onbHm()); onbStep = 6; render();
        const s = document.querySelector('#view>section.th'); if (!s) return { no: true };
        const big = s.querySelector('.th-p1 .big'), p1 = s.querySelector('.th-p1');
        const rg = document.createRange(); rg.selectNodeContents(big); const rs = [...rg.getClientRects()].filter(x => x.width > 0);
        const der = Math.max(...rs.map(x => x.right)), izq = Math.min(...rs.map(x => x.left));
        const lineas = big.getBoundingClientRect().height < parseFloat(getComputedStyle(big).fontSize) * 1.6 ? 1 : 2;   // como tushoras.cjs (bigCabe)
        return { tx: big.textContent.trim(), px: parseFloat(getComputedStyle(big).fontSize), der, izq, p1: p1.getBoundingClientRect().right, sec: s.getBoundingClientRect().right, W: innerWidth, H: innerHeight, lineas };
      }, [th, h]);
      total++;
      const tope = r.H <= 720 ? 96 : 112;
      const ok = !r.no && r.der <= Math.min(r.p1, r.sec, r.W) + .5 && r.izq >= -.5 && r.lineas === 1 && r.px <= tope && r.px >= 36;
      if (ok) bien++; else if (fallas.length < 30) fallas.push(`${w} ${th} ${r.tx}: ${r.no ? 'no está «Tus horas»' : `derecha ${r.der.toFixed(1)} > ${Math.min(r.p1, r.sec, r.W).toFixed(1)}, ${r.px} px, ${r.lineas} renglón(es)`}`);
      if (!r.no) { const m = Math.min(r.p1, r.sec, r.W) - r.der; if (peor[w] === undefined || m < peor[w]) peor[w] = +m.toFixed(1); }
    }
    if (err.length) { total++; fallas.push(`${w} ${th}: errores ${err.slice(0, 2).join(' | ')}`); }
    await ctx.close();
  }
  await b.close();
  fallas.forEach(f => console.log('✗ ' + f));
  console.log('margen más chico a la derecha, por ancho (px): ' + JSON.stringify(peor));
  console.log(`\n${bien} de ${total}${process.env.MUTANTE ? ' (MUTANTE=1)' : ''} · «Tus horas»: la cifra cabe sin cortarse (spec 6v8.18)`);
  process.exit(bien === total ? 0 : 1);
})();
