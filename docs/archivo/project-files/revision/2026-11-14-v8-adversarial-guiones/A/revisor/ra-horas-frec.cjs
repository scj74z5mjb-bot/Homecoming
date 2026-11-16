// Revisor A · A1: ¿qué tanto pasa? En la pantalla real de «Tus horas» (390×844 y 375×667), un clon del número con la misma clase;
// para cada cifra de 4 y 5 dígitos se elige el tamaño con la misma regla de la app (17-tus-horas.js:66-67) y se mide la tinta real con un Range.
const { chromium } = require('playwright');
const APP = 'file:///home/user/Homecoming/app/index.html';
(async () => { const br = await chromium.launch(); try {
  for (const [W, H] of [[390, 844], [375, 667], [430, 932], [360, 780]]) {
    const ctx = await br.newContext({ viewport: { width: W, height: H }, serviceWorkers: 'block', reducedMotion: 'reduce' }); const pg = await ctx.newPage();
    await pg.goto(APP); await pg.waitForFunction(() => typeof render === 'function' && typeof onbStep !== 'undefined', null, { timeout: 30000 }); await pg.waitForTimeout(500);
    const tap = async s => { await pg.evaluate(s => { const b = [...document.querySelectorAll(s)].find(b => b.checkVisibility()); if (b) b.click(); }, s); await pg.waitForTimeout(350); };
    await tap('[data-action=onb-next]'); await pg.fill('#onbName', 'Prueba'); await tap('[data-action=onb-next]');
    for (const [v, st] of [['5000000', 2], ['50000', 3], ['500000', 4]]) { await pg.fill('#onbIn', v); if (st === 4) await pg.fill('#onbDay', '15'); await tap('[data-action=onb-next]'); if (await pg.evaluate(() => onbStep) === st) await tap('[data-action=onb-next]'); }
    await tap('[data-action=onb-hw][data-h="40"]'); await tap('[data-action=onb-next]'); await pg.waitForTimeout(4500);
    const r = await pg.evaluate(() => {
      const big = document.querySelector('.th-p1 .big'), p1 = document.querySelector('.th-p1'), sec = document.querySelector('.onb-reveal.th');
      const clipR = sec.getBoundingClientRect().right, w = p1.clientWidth - 2, cs = getComputedStyle(big), cv = document.createElement('canvas').getContext('2d');
      const cl = big.cloneNode(false); cl.removeAttribute('id'); cl.style.visibility = 'hidden'; cl.style.position = 'absolute'; cl.style.left = big.getBoundingClientRect().left - p1.getBoundingClientRect().left + 'px'; cl.style.top = '0'; p1.style.position = p1.style.position || 'relative'; p1.appendChild(cl);
      const fit = s => { let px = innerHeight <= 720 ? 96 : 112; const a = p => { cv.font = cs.fontWeight + ' ' + p + 'px ' + cs.fontFamily; return cv.measureText(s).width * 1.02 - s.length * .035 * p; }; while (px > 36 && a(px) > w) px -= 2; return px; };
      const res = {}; const ej = [];
      for (const [lo, hi] of [[1000, 9999], [10000, 99999]]) { let n = 0, cut = 0, cutMas10 = 0;
        for (let h = lo; h <= hi; h += (hi > 9999 ? 7 : 1)) { const s = h.toLocaleString('en-US') + ' h', px = fit(s); cl.style.fontSize = px + 'px'; cl.textContent = s;
          const rg = document.createRange(); rg.selectNodeContents(cl); const right = Math.max(...[...rg.getClientRects()].map(x => x.right)); n++;
          if (right > clipR + .5) { cut++; if (right > clipR + 10) cutMas10++; if (ej.length < 12 && Math.random() < .02) ej.push(s + ' ' + px + 'px +' + Math.round(right - clipR)); } }
        res[lo + '-' + hi] = { n, recortadas: cut, pct: +(100 * cut / n).toFixed(1), masDe10px: cutMas10 }; }
      return { clipR, res, ej };
    });
    console.log(W + 'x' + H, JSON.stringify(r)); await ctx.close();
  }
} finally { await br.close(); } })();
