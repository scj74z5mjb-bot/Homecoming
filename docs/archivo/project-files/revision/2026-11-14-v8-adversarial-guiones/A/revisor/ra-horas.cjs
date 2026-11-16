// Revisor A · A1: «Tus horas» con cifras de muchos «1». Bienvenida por la interfaz; mide la tinta real del número con un Range.
const { chromium } = require('playwright');
const APP = 'file:///home/user/Homecoming/app/index.html';
const HR = process.env.HORAS ? process.env.HORAS.split(',').map(h => [String(Math.round(+h * 500000 / 173 + 50)), '500000']) : null;
const ANCHOS = process.env.ANCHOS ? process.env.ANCHOS.split(',').map(x => x.split('x').map(Number)) : [[320, 568], [390, 844], [440, 956]];
const CASOS0 = [['32113000', '500000'], ['3000000', '467000'], ['25700000', '400000'], ['17340000', '1560000'], ['5000000', '500000']];
(async () => { const br = await chromium.launch(); try {
  for (const [W, H] of ANCHOS) for (const [deuda, sal] of (HR || CASOS0)) {
    const ctx = await br.newContext({ viewport: { width: W, height: H }, serviceWorkers: 'block', reducedMotion: 'reduce' }); const pg = await ctx.newPage();
    await pg.clock.setFixedTime(new Date('2026-11-14T10:00:00-06:00'));
    await pg.goto(APP); await pg.waitForFunction(() => typeof render === 'function' && typeof onbStep !== 'undefined', null, { timeout: 30000 }); await pg.waitForTimeout(500);
    const tap = async s => { await pg.evaluate(s => { const b = [...document.querySelectorAll(s)].find(b => b.checkVisibility()); if (b) b.click(); }, s); await pg.waitForTimeout(350); };
    const step = () => pg.evaluate(() => onbStep);
    await tap('[data-action=onb-next]'); await pg.fill('#onbName', 'Prueba'); await tap('[data-action=onb-next]');
    for (const [v, st] of [[deuda, 2], [null, 3], [sal, 4]]) { await pg.fill('#onbIn', v || '50000'); if (st === 4) await pg.fill('#onbDay', '15'); await tap('[data-action=onb-next]'); if (await step() === st) await tap('[data-action=onb-next]'); }
    await tap('[data-action=onb-hw][data-h="40"]'); await tap('[data-action=onb-next]'); await pg.waitForTimeout(4500);
    const r = await pg.evaluate(() => { const b = document.querySelector('.th-p1 .big'); if (!b) return { sinBig: true, step: onbStep };
      const rg = document.createRange(); rg.selectNodeContents(b); const rs = [...rg.getClientRects()]; const der = Math.max(...rs.map(x => x.right));
      // ¿algún antepasado recorta?
      let clip = null; for (let e = b; e && e !== document.body; e = e.parentElement) { const o = getComputedStyle(e); if (o.overflowX !== 'visible') { clip = { tag: e.className.toString().slice(0, 30), right: Math.round(e.getBoundingClientRect().right), ov: o.overflowX }; break; } }
      const cs = getComputedStyle(b), cv = document.createElement('canvas').getContext('2d'); cv.font = cs.fontWeight + ' ' + cs.fontSize + ' ' + cs.fontFamily;
      const txt = b.textContent.trim();
      return { txt, fs: cs.fontSize, fam: cs.fontFamily.slice(0, 20), pjsCargada: document.fonts.check('700 20px "PJS v8"'), tintaDer: Math.round(der), vw: innerWidth, limite: innerWidth - 16, clip,
        canvasTexto: Math.round(cv.measureText(txt).width), canvasCeros: Math.round(cv.measureText(txt.replace(/\d/g, '0')).width), domAncho: Math.round(der - Math.min(...rs.map(x => x.left))) }; });
    console.log((r.clip && r.tintaDer > r.clip.right ? '!! ' : '   ') + W + ' ' + deuda + '/' + sal + ' ' + JSON.stringify(r));
    if (process.env.SHOT) await pg.screenshot({ path: __dirname + '/ra-shot-' + W + '-' + r.txt.replace(/\W/g, '') + '.png' });
    await ctx.close();
  }
} finally { await br.close(); } })();
