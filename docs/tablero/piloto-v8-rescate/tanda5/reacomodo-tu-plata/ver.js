// node ver.js <propuesta|-> <estado> <tema> <ancho> [hoja: basico|anual]  → capturas/_ver.png
const { chromium } = require('playwright'); const h = require('./h');
(async () => {
  const [prop, st, th, w, hoja] = process.argv.slice(2);
  await h.servir(); const br = await chromium.launch();
  const [ctx, pg] = await h.nuevo(br, +w, 800);
  await h.estado(pg, st, th);
  await h.capa(pg, prop === '-' ? null : prop);
  await pg.evaluate(() => { tab = 'today'; render(); tab = 'savings'; render(); window.scrollTo(0, 0); });
  await pg.waitForTimeout(900);
  if (hoja === 'basico') { await pg.click('#payOrder [data-action=ess]'); await pg.waitForTimeout(900); }
  if (hoja === 'anual') { await pg.click('#payOrder [data-scroll=yearlyCard]'); await pg.waitForTimeout(900); }
  if (hoja) { await pg.screenshot({ path: 'capturas/_ver.png' }); }
  else { const H = await pg.evaluate(() => document.documentElement.scrollHeight); await pg.setViewportSize({ width: +w, height: H }); await pg.waitForTimeout(300); await pg.screenshot({ path: 'capturas/_ver.png' }); }
  console.log('errores', pg._err);
  await br.close(); h.cerrar();
})();
