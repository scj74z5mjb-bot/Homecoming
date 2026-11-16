// D · D1 en un teléfono lento: CPU frenada ×4 y ×6 (CDP Emulation.setCPUThrottlingRate). Dos toques de dedo en «Anotar el pago» y en «Agregar» del ahorro,
// separados 80..250 ms. Si el primer toque tarda en procesarse, el segundo se procesa con la hoja todavía en su lugar.
const { abrir } = require('./lib.cjs');
(async () => { const { br, ctx, pg, errores, ir } = await abrir(); await ir();
  await pg.evaluate(() => { loadDemo('base'); S.toured = true; save(true); }); const SNAP = await pg.evaluate(() => JSON.stringify(S));
  const cdp = await ctx.newCDPSession(pg);
  const base = async (tb) => { await cdp.send('Emulation.setCPUThrottlingRate', { rate: 1 }); await pg.evaluate(sn => localStorage.setItem(KEY, sn), SNAP); await pg.reload(); await pg.waitForFunction(() => typeof render === 'function' && document.querySelector('#view')); await pg.waitForTimeout(700); await pg.evaluate(tb => document.querySelector('nav [data-action=tab][data-tab=' + tb + ']').click(), tb); await pg.waitForTimeout(600); };
  const CASOS = [{ n: 'Ya pagué', tab: 'today', abre: '#view .pila [data-action=pay]', btn: '#sheet [data-action=pay-confirm]', k: () => JSON.parse(localStorage.getItem(KEY)).payments.length },
                 { n: 'Agregué al ahorro', tab: 'progress', abre: '#view [data-action=fund][data-k=add]', fill: ['#fAmt', '15000'], btn: '#sheet [data-action=fund-save]', k: () => (JSON.parse(localStorage.getItem(KEY)).fundLog || fundLog()).length }];
  let dobles = 0, total = 0;
  for (const rate of [4, 6]) for (const c of CASOS) for (const gap of [80, 120, 160, 250]) for (let rep = 0; rep < 2; rep++) {
    await base(c.tab); await pg.click(c.abre); await pg.waitForTimeout(800); if (c.fill) await pg.fill(...c.fill);
    const a = await pg.evaluate(c.k); const bb = await pg.locator(c.btn).boundingBox(); const x = bb.x + bb.width / 2, y = bb.y + bb.height / 2;
    await cdp.send('Emulation.setCPUThrottlingRate', { rate });
    await pg.touchscreen.tap(x, y); await pg.waitForTimeout(gap); await pg.touchscreen.tap(x, y); await pg.waitForTimeout(3000);
    await cdp.send('Emulation.setCPUThrottlingRate', { rate: 1 }); await pg.waitForTimeout(300);
    const b = await pg.evaluate(c.k); total++; if (b - a > 1) dobles++;
    console.log('CPU ×' + rate, c.n, gap + ' ms', '→ guardó', b - a, b - a > 1 ? '  <<< DOBLE' : '');
  }
  console.log('dobles', dobles, 'de', total, 'errores', errores); await br.close(); })();
