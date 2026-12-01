const { chromium } = require('playwright'); const C = require('../comun'); const R = require('../recorrido');
(async () => { const br = await chromium.launch(); const [ctx, pg] = await C.nuevo(br, 390, 'light'); await C.maqueta(pg, 'al-lado'); await C.HOJAS.extra(pg); await R.PASOS.enfocado(pg, 'extra');
  await pg.screenshot({ path: __dirname + '/fecha-antes.png', clip: { x: 0, y: 500, width: 390, height: 200 } });
  await pg.addStyleTag({ content: process.argv[2] || '' }); await pg.waitForTimeout(300);
  await pg.screenshot({ path: __dirname + '/fecha-despues.png', clip: { x: 0, y: 500, width: 390, height: 200 } }); await br.close(); })();
