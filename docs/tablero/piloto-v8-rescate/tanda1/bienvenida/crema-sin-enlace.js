// Del hilo de diseño: «Casa sobre crema» sin el enlace «Ya uso Homecoming en otro teléfono» (así sale en la beta). Solo capturas.
const { chromium } = require('playwright'); const path = require('path'); const C = require('./comun');
(async () => { const br = await chromium.launch();
  for (const [w, h, th] of [[440, 956, 'light'], [440, 956, 'dark'], [320, 568, 'light'], [320, 568, 'dark'], [375, 667, 'light']]) { const [ctx, pg] = await C.nuevo(br, w, h, th, false); await C.maqueta(pg, 'despues', [], 'casa-sobre-crema'); await pg.waitForTimeout(1800);
    const n = `despues-crema-0-bienvenida-sin-enlace-${w}-${th === 'light' ? 'dia' : 'noche'}.png`; await pg.screenshot({ path: path.join(C.B, 'capturas', n) }); console.log(n, pg._err.length); await ctx.close(); }
  await br.close(); })();
