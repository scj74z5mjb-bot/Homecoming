// Actualizar en medio de «Armá tu plan»: borrador .wiz escrito por la v7.114 o la v7.87, y se abre la v8 (mismo origen file://).
const L = require('./lib.cjs'); const W = __dirname;
(async () => { const br = await L.chromium.launch();
  for (const c of ['fe399f0f', '1d030a22']) { const { ctx, pg, errs } = await L.nuevo(br);
    await pg.goto('file://' + W + '/old/' + c + '.html'); await pg.waitForFunction(() => typeof render === 'function' && typeof wizOpen === 'function', null, { timeout: 40000 }); await pg.waitForTimeout(600);
    await pg.evaluate(() => { loadDemo('cards'); S.toured = true; save(true); wizOpen(); render(); }); await pg.waitForTimeout(500);
    // avanzar un paso con el botón de la pantalla, si hay
    await pg.evaluate(() => { const b = document.querySelector('#view [data-action=wiz-next],#view [data-action^=wiz-go]'); if (b) b.click(); }); await pg.waitForTimeout(500);
    const wizV = await pg.evaluate(k => localStorage.getItem(k + '.wiz'), L.KEY);
    await pg.goto('about:blank'); await L.abrir(pg);
    const st = await pg.evaluate(() => ({ wiz: !!wiz, step: wiz && wiz.step, vista: document.getElementById('view').innerText.replace(/\s+/g, ' ').slice(0, 120) }));
    console.log(c, 'borrador', wizV ? wizV.length + ' letras, claves ' + Object.keys(JSON.parse(wizV)).join(',') : 'ninguno', '→ v8', JSON.stringify(st), 'errores', JSON.stringify(errs));
    await ctx.close(); }
  await br.close(); })();
