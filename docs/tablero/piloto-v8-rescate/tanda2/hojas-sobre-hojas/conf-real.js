// Hilo de diseño, 13 nov: la pregunta de verdad («¿Quitar Tarjeta de tu plan?», Deudas › Tarjeta › Cambiar › Quitar de mi plan) con la confirmación oscura encima. Solo captura.
// También cuenta los «Atrás» visibles de la pantalla «Más» (Ajustes › Más).  Uso: HC_PUERTO=8126 SALIDA=<carpeta> bash ./con-servidor-p.sh node tanda2/hojas-sobre-hojas/conf-real.js
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'); const M = require('./motor');
(async () => { const br = await chromium.launch();
  for (const th of ['light', 'dark']) { const [ctx, pg] = await M.abrir(br, 440, 956, th, 'hoy'); await pg.addStyleTag({ content: fs.readFileSync(path.join(__dirname, 'confirm-oscura.css'), 'utf8') }); await pg.evaluate(() => { document.documentElement.dataset.confirm = 'oscura'; });
    for (const P of M.EJ.B.pasos) { await P.hacer(pg); await M.quieto(pg); }
    await pg.screenshot({ path: path.join(process.env.SALIDA, `B-3-oscura-440-${th === 'light' ? 'dia' : 'noche'}.png`) }); console.log('oscura', th, JSON.stringify(await M.firma(pg)), pg._err); await ctx.close(); }
  const [ctx, pg] = await M.abrir(br, 440, 956, 'light', 'hoy'); await pg.evaluate(() => { shMore(); }); await pg.waitForTimeout(1200);
  const r = await pg.evaluate(() => [...document.querySelectorAll('#sheet.open button, #sheet.open a')].filter(b => /Atrás/.test(b.textContent) && b.getBoundingClientRect().width > 0 && getComputedStyle(b).visibility !== 'hidden').map(b => ({ t: b.textContent.trim(), y: Math.round(b.getBoundingClientRect().top), cls: b.className, full: document.querySelector('#sheet').classList.contains('full'), alto: document.querySelector('#sheetBody').scrollHeight })));
  console.log('mas', JSON.stringify(r)); await pg.screenshot({ path: path.join(process.env.SALIDA, 'mas-440-dia.png') });
  await br.close(); })();
