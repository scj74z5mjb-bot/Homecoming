// aro.js — «en la barra», paso «Anotar»: cuánto aire queda entre el aro (2 px, por dentro del botón de la barra) y lo que lleva adentro (el dibujo y la palabra),
// y entre el aro y los vecinos. Escribe datos/aro.json. No es una regla que salga con 1: es una medida para informar (la casa pide 8 px entre cosas distintas).
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const H = require('./h'), R = require('./rec');
(async () => {
  await H.servir(); const br = await chromium.launch(); const out = [];
  for (const [w, h, lang] of [[320, 568, 'es'], [440, 956, 'es'], [320, 568, 'en']]) {
    const [ctx, pg] = await H.nuevo(br, w, h, { quieto: true, dsf: 1 }); await H.estado(pg, 'base', 'light', lang); await H.capa(pg, 'recorrido-en-la-barra');
    await pg.evaluate(() => { S.toured = false; delete S.tips; delete S.tourStep; startTour(); }); await R.espera(pg, 2500, true);
    for (let i = 0; i < 2; i++) { await pg.click('#tourNext'); await pg.waitForTimeout(250); await R.espera(pg, 2500, true); }
    out.push(await pg.evaluate(([w, lang]) => { const b = document.querySelector('.tabs .tab.rec-aqui'); if (!b) return { w, lang, aro: false };
      const r = b.getBoundingClientRect(), tabs = [...document.querySelectorAll('.tabs .tab')], i = tabs.indexOf(b);
      const caja = e => { const rg = document.createRange(); rg.selectNodeContents(e); return rg.getBoundingClientRect(); };
      const lab = b.querySelector('.lg-dl') || b, L = caja(lab), ic = b.querySelector('svg'), I = ic ? ic.getBoundingClientRect() : null;
      const vec = j => { const e = tabs[j]; if (!e) return null; const c = e.cloneNode(true); const sp = [...e.querySelectorAll('span')].pop() || e; const q = caja(sp); return j < i ? r.left - q.right : q.left - r.right; };
      return { w, lang, aro: true, titulo: document.getElementById('tourT').textContent, boton: [Math.round(r.width), Math.round(r.height)], palabra: lab.textContent.trim(),
        aroAPalabra: { izq: +(L.left - (r.left + 2)).toFixed(1), der: +((r.right - 2) - L.right).toFixed(1), abajo: +((r.bottom - 2) - L.bottom).toFixed(1) }, aroADibujo: I ? { arriba: +(I.top - (r.top + 2)).toFixed(1) } : null,
        aroAPalabraVecina: { izq: +vec(i - 1).toFixed(1), der: +vec(i + 1).toFixed(1) } }; }, [w, lang]));
    await ctx.close(); }
  await br.close(); H.cerrar();
  fs.writeFileSync(path.join(__dirname, 'datos', 'aro.json'), JSON.stringify(out, null, 1)); for (const x of out) console.log(JSON.stringify(x));
})().catch(e => { console.error(e); try { H.cerrar(); } catch (x) {} process.exit(1); });
