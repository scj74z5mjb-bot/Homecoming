// «Tus horas» (revelación de la bienvenida, capa v8 17-tus-horas.js): ¿el número y su «h» caben en la pantalla?
// Recorre la bienvenida tocando y escribiendo como una persona, con varios salarios y deudas, y mide la caja del número y de la «h».
const L = require('./lib.cjs');
const CASOS = (process.env.CASOS || '500000/50000/1308,500000/50000/400000,500000/50000/1,25000000/200000/250000,9999999/50000/1,150000000/500000/350000').split(',').map(s => s.split('/'));
const ANCHOS = (process.env.ANCHOS || '320,360,390,440').split(',').map(Number), ALTO = { 320: 568, 360: 780, 390: 844, 440: 956 };
(async () => { const br = await L.chromium.launch(); const out = [];
  for (const rm of (process.env.RM || 'reduce,no-preference').split(',')) for (const w of ANCHOS) {
    const ctx = await br.newContext({ viewport: { width: w, height: ALTO[w] }, deviceScaleFactor: 1, serviceWorkers: 'block', reducedMotion: rm, locale: 'es-CR', timezoneId: 'America/Costa_Rica' });
    const pg = await ctx.newPage(); const err = [];
    if (process.env.MUTANTE) await pg.addInitScript(() => { addEventListener('DOMContentLoaded', () => { const st = document.createElement('style'); st.textContent = 'body.th-on #view section.th .th-p1 .big{font-variant-numeric:normal!important}'; document.head.appendChild(st); }); }); pg.on('pageerror', e => err.push(e.message.slice(0, 120)));
    for (const [debt, pay, sal] of CASOS) {
      await pg.goto('file://' + L.APP); await pg.evaluate(() => localStorage.clear()); await pg.reload(); await L.listo(pg); await pg.waitForTimeout(700);
      const sig = async () => { await pg.evaluate(() => [...document.querySelectorAll('#view [data-action=onb-next]')].find(b => b.checkVisibility()).click()); await pg.waitForTimeout(400); };
      await sig(); await pg.fill('#onbName', 'Ana'); await sig();
      await pg.fill('#onbIn', debt); await sig(); await pg.fill('#onbIn', pay); await sig();
      await pg.fill('#onbIn', sal); await pg.fill('#onbDay', '15'); await sig(); if (await pg.evaluate(() => onbStep) === 4) await sig();
      await pg.evaluate(() => document.querySelector('[data-action=onb-hw][data-h="40"]').click()); await pg.waitForTimeout(200); await sig(); if (await pg.evaluate(() => onbStep) === 5) await sig();
      const medir = () => pg.evaluate(() => { const b = document.querySelector('.onb-reveal .big'), h = document.querySelector('.th-h'), r = b && b.getBoundingClientRect(), rh = h && h.getBoundingClientRect();
        const rango = document.createRange(); if (b) rango.selectNodeContents(b); const tinta = b ? rango.getBoundingClientRect() : null;
        return { txt: b && b.textContent.trim(), fs: b && b.style.fontSize, cajaDer: r && Math.round(r.right), tintaDer: tinta && Math.round(tinta.right), hDer: rh && Math.round(rh.right), vw: innerWidth, sw: document.documentElement.scrollWidth, fuentes: document.fonts.status }; });
      const m = {}; for (const ms of [300, 1500, 4000]) { await pg.waitForTimeout(ms - (m.t || 0)); m['t' + ms] = await medir(); m.t = ms; }
      if (process.env.FOTO) await pg.screenshot({ path: __dirname + `/rev-${w}-${rm}-${sal}.png` });
      const fuera = Object.entries(m).filter(([k, v]) => typeof v === 'object' && (v.hDer > v.vw || v.tintaDer > v.vw || v.sw > v.vw));
      out.push({ w, rm, debt, pay, sal, fin: m.t4000, fuera: fuera.map(([k, v]) => k + ': h ' + v.hDer + ' tinta ' + v.tintaDer + ' sw ' + v.sw + ' de ' + v.vw) });
      console.log((fuera.length ? '!! ' : '   ') + w + ' ' + rm + ' deuda ' + debt + ' salario ' + sal + ' → ' + JSON.stringify(m.t4000) + (fuera.length ? ' FUERA ' + JSON.stringify(out[out.length - 1].fuera) : ''));
    }
    if (err.length) console.log('errores', err); await ctx.close(); }
  await br.close(); })();
