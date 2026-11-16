// D · después del primer toque en «Anotar el pago» (y en «Agregar» del ahorro), ¿cuánto tiempo sigue el mismo botón bajo el dedo?
// Mientras siga, un segundo toque (doble toque) lo vuelve a tocar y guarda otra vez. Mide elementFromPoint cada cuadro durante 600 ms,
// y además prueba toques de dedo reales (touchscreen.tap) separados 30..300 ms.
const { abrir } = require('./lib.cjs');
(async () => { const { br, pg, errores, ir } = await abrir(); await ir();
  await pg.evaluate(() => { loadDemo('base'); S.toured = true; save(true); }); const SNAP = await pg.evaluate(() => JSON.stringify(S));
  const base = async (tb) => { await pg.evaluate(sn => localStorage.setItem(KEY, sn), SNAP); await pg.reload(); await pg.waitForFunction(() => typeof render === 'function' && document.querySelector('#view')); await pg.waitForTimeout(600); await pg.evaluate(tb => document.querySelector('nav [data-action=tab][data-tab=' + tb + ']').click(), tb); await pg.waitForTimeout(500); };
  const CASOS = [{ n: 'Ya pagué', tab: 'today', abre: '#view .pila [data-action=pay]', btn: '#sheet [data-action=pay-confirm]', k: () => S.payments.length },
                 { n: 'Agregué al ahorro', tab: 'progress', abre: '#view [data-action=fund][data-k=add]', fill: ['#fAmt', '15000'], btn: '#sheet [data-action=fund-save]', k: () => fundLog().length }];
  for (const c of CASOS) {
    await base(c.tab); await pg.click(c.abre); await pg.waitForTimeout(700); if (c.fill) await pg.fill(...c.fill);
    const r = await pg.evaluate(async (sel) => { const b = document.querySelector(sel), q = b.getBoundingClientRect(), x = q.left + q.width / 2, y = q.top + q.height / 2; const L = []; const t0 = performance.now();
      b.click(); await new Promise(res => { (function f() { const e = document.elementFromPoint(x, y); L.push([Math.round(performance.now() - t0), e === b || b.contains(e) ? 'MISMO BOTÓN' : (e ? (e.id || e.className || e.tagName).toString().slice(0, 30) : 'nada')]); if (performance.now() - t0 < 600) requestAnimationFrame(f); else res(); })(); });
      const cambios = L.filter((v, i) => i === 0 || v[1] !== L[i - 1][1]); return { x, y, cambios }; }, c.btn);
    console.log(c.n, '· botón en', Math.round(r.x), Math.round(r.y), '· qué hay bajo el dedo después del 1.er toque:', JSON.stringify(r.cambios));
    for (const gap of [30, 80, 120, 160, 200, 300]) {
      await base(c.tab); await pg.click(c.abre); await pg.waitForTimeout(700); if (c.fill) await pg.fill(...c.fill);
      const a = await pg.evaluate(c.k); const bb = await pg.locator(c.btn).boundingBox(); const x = bb.x + bb.width / 2, y = bb.y + bb.height / 2;
      await pg.touchscreen.tap(x, y); await pg.waitForTimeout(gap); await pg.touchscreen.tap(x, y); await pg.waitForTimeout(1500);
      const b = await pg.evaluate(c.k); const sh = await pg.evaluate(() => { const s = document.querySelector('#sheet.open h3'); return s ? s.textContent : '-'; });
      console.log('   dedo, 2 toques a', gap, 'ms → guardó', b - a, 'vez/veces; hoja abierta después:', sh);
    }
  }
  console.log('errores', errores); await br.close(); })();
