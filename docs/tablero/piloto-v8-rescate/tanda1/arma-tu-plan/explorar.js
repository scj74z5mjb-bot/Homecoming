// Mirar: capturas de página entera de cada estado a un ancho. Uso: node explorar.js [ancho] [tema] [versiones] [filtro]
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const C = require('./comun');
const W = +(process.argv[2] || 390), TH = process.argv[3] || 'light', VERS = (process.argv[4] || 'antes,v8').split(','), F = process.argv[5] || '';
const OUT = path.join(C.YO, 'explorar'); fs.mkdirSync(OUT, { recursive: true });
(async () => {
  const br = await chromium.launch(); const H = (C.ANCHOS.find(a => a[0] === W) || [W, 844])[1];
  for (const v of VERS) { const [ctx, pg] = await C.L.nuevo(br, W, H); await C.preparar(pg, TH); await C.poner(pg, v);
    for (const [n, f] of Object.entries(C.ESTADOS)) { if (F && !n.includes(F)) continue; const t0 = Date.now();
      await C.reiniciar(pg); const sel = await f(pg); await pg.waitForTimeout(250);
      await pg.screenshot({ path: path.join(OUT, `${n}-${v}-${W}-${TH === 'light' ? 'dia' : 'noche'}.png`), fullPage: sel !== '#sheet.open' });
      console.log(n, v, Date.now() - t0, 'ms', pg._err.length ? 'ERR ' + pg._err.join(' | ') : ''); }
    await ctx.close(); }
  await br.close(); })();
