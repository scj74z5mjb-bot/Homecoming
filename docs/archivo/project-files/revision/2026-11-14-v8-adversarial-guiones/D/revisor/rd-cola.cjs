// Revisor D · D1 en un teléfono lento: ¿cuánto tarda el primer toque en procesarse, y qué pasa si el segundo toque llega mientras el hilo principal sigue ocupado?
// Sin código inyectado que frene: solo Emulation.setCPUThrottlingRate. El segundo toque se manda SIN esperar a que el primero termine (como un dedo real).
const { abrir, CUENTA } = require('./rd-lib.cjs');
(async () => { const { br, ctx, pg, err, base } = await abrir(); const cdp = await ctx.newCDPSession(pg);
  const CASOS = [{ n: 'Ya pagué', tab: 'today', abre: async () => pg.click('#view .pila [data-action=pay]'), btn: '#sheet [data-action=pay-confirm]', k: 'pagos' },
                 { n: 'Agregué', tab: 'progress', abre: async () => { await pg.click('#view [data-action=fund][data-k=add]'); await pg.waitForTimeout(700); await pg.fill('#fAmt', '15000'); }, btn: '#sheet [data-action=fund-save]', k: 'fl' }];
  // 1) duración del manejador del clic y hasta el primer cuadro después
  for (const rate of [1, 4, 6]) for (const c of CASOS) {
    await base(c.tab); await c.abre(); await pg.waitForTimeout(800);
    await pg.evaluate(() => { window.__m = {}; addEventListener('click', () => { __m.t0 = performance.now(); }, true); addEventListener('click', () => { __m.t1 = performance.now(); requestAnimationFrame(() => { __m.t2 = performance.now(); }); }, false); });
    await cdp.send('Emulation.setCPUThrottlingRate', { rate });
    await pg.locator(c.btn).click(); await pg.waitForTimeout(2500); await cdp.send('Emulation.setCPUThrottlingRate', { rate: 1 });
    const m = await pg.evaluate(() => __m); console.log('CPU ×' + rate, c.n, '| manejador', Math.round(m.t1 - m.t0), 'ms | hasta el primer cuadro', Math.round(m.t2 - m.t0), 'ms');
  }
  // 2) dos toques de dedo, el segundo mandado a los G ms del primero sin esperar a que el primero se procese
  const tapRaw = (x, y) => Promise.all([cdp.send('Input.dispatchTouchEvent', { type: 'touchStart', touchPoints: [{ x, y }] })]).then(() => cdp.send('Input.dispatchTouchEvent', { type: 'touchEnd', touchPoints: [] }));
  let tot = 0, dob = 0;
  for (const rate of [1, 4, 6]) for (const c of CASOS) for (const gap of [60, 100, 150]) {
    await base(c.tab); await c.abre(); await pg.waitForTimeout(800);
    const a = await pg.evaluate(CUENTA); const bb = await pg.locator(c.btn).boundingBox(); const x = bb.x + bb.width / 2, y = bb.y + bb.height / 2;
    await cdp.send('Emulation.setCPUThrottlingRate', { rate });
    const p1 = tapRaw(x, y); await new Promise(r => setTimeout(r, gap)); const p2 = tapRaw(x, y); await Promise.all([p1, p2]);
    await pg.waitForTimeout(3000); await cdp.send('Emulation.setCPUThrottlingRate', { rate: 1 }); await pg.waitForTimeout(300);
    const b = await pg.evaluate(CUENTA); tot++; const d = b[c.k] - a[c.k]; if (d > 1) dob++;
    console.log('CPU ×' + rate, c.n, gap + ' ms', '→ guardó', d, d > 1 ? '<<< DOBLE' : '');
  }
  console.log('dobles', dob, 'de', tot, 'errores', err.length ? err : 0); await br.close(); })();
