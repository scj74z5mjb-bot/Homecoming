const { chromium } = require('playwright'); const h = require('./h');
(async () => {
  const [prop, st, th, w, sel, out] = process.argv.slice(2);
  await h.servir(); const br = await chromium.launch();
  const [ctx, pg] = await h.nuevo(br, +w, 1400);
  await h.estado(pg, st, th); await h.capa(pg, prop);
  await pg.evaluate(() => { tab = 'today'; render(); tab = 'savings'; render(); });
  await pg.waitForTimeout(900);
  await pg.locator(sel).first().screenshot({ path: out || 'capturas/_zoom.png' });
  console.log(await pg.evaluate(() => [...document.querySelectorAll('.reac-seg')].map(s => s.className.split(' ').pop() + ':' + s.getBoundingClientRect().width.toFixed(1)).join(' ') + ' | ' + [...document.querySelectorAll('#payOrder .reac-toque')].map(b => b.dataset.k + '@' + b.style.left + '+' + b.style.width).join(' ')));
  console.log(pg._err); await br.close(); h.cerrar();
})();
