// Explorar: capturas y estructura de las dos hojas en la 7.114 y en la maqueta de hoy, 390 de día y de noche.
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'); const C = require('./comun');
const OUT = path.join(C.B, 'explorar'); fs.mkdirSync(OUT, { recursive: true });
const vs = (process.env.VS || 'app,sin-dibujo').split(','), hs = (process.env.HS || 'extra,pago').split(','), est = process.env.EST || 'abre', w = +(process.env.W || 390);
(async () => { const br = await chromium.launch();
  for (const v of vs) for (const h of hs) for (const th of ['light', 'dark']) {
    const [ctx, pg] = await C.abrir(br, v, h, est, w, th);
    const info = await pg.evaluate(() => { const S0 = document.querySelector('#sheet.open'); const out = [];
      for (const el of S0.querySelectorAll('#sheetBody *')) { const r = el.getBoundingClientRect(); if (r.width < 1 || r.height < 1) continue; const s = getComputedStyle(el); if (s.display === 'none' || s.visibility === 'hidden') continue;
        const own = [...el.childNodes].filter(n => n.nodeType === 3 && n.textContent.trim()).map(n => n.textContent.trim()).join(' ').slice(0, 40);
        if (!own && !/^(INPUT|SELECT|BUTTON|IMG|LABEL)$/.test(el.tagName) && !/card-art|cajita|two|btnrow|yp-amt/.test(el.className)) continue;
        out.push([el.tagName.toLowerCase() + (el.id ? '#' + el.id : '') + (typeof el.className === 'string' && el.className ? '.' + el.className.replace(/ /g, '.') : ''), Math.round(r.left), Math.round(r.top), Math.round(r.width), Math.round(r.height), s.fontSize + '/' + s.fontWeight, s.color, s.backgroundColor, s.borderColor + ' ' + s.borderWidth, own].join(' | ')); }
      return { clase: S0.className, n: S0.dataset.n, alto: [S0.scrollHeight, S0.clientHeight, S0.getBoundingClientRect().top], bg: getComputedStyle(S0).backgroundColor, out }; });
    const n = `${v}-${h}-${est}-${w}-${th === 'light' ? 'dia' : 'noche'}`; await pg.screenshot({ path: path.join(OUT, n + '.png') });
    if (info.alto[0] > info.alto[1] + 4) { await C.bajar(pg); await pg.waitForTimeout(400); await pg.screenshot({ path: path.join(OUT, n + '-bajada.png') }); }
    fs.writeFileSync(path.join(OUT, n + '.json'), JSON.stringify(info, null, 1)); console.log('==', n, info.clase, info.n, info.alto, info.bg, 'err', pg._err.length); if (process.env.V) console.log(info.out.join('\n'));
    await ctx.close(); }
  await br.close(); })();
