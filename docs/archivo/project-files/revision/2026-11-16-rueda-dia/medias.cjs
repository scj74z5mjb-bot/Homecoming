// Revisión 16 nov: doble clic en «Anotar el pago» con un pago a medias. El primer clic abre la pregunta «¿Pagaste todo?»
// (pay-all, fuera del seguro). ¿El segundo clic contesta la pregunta sin que la persona la lea? Falla (sale 1) si se anota
// un pago con el doble clic o con dos toques a 100 ms. Uso: node medias.cjs <árbol con app/>
const { chromium } = require('playwright'); const path = require('path');
const APP = 'file://' + path.resolve(process.argv[2], 'app/index.html');
(async () => {
  const b = await chromium.launch({ executablePath: process.env.CHROME }); const out = {}; let ok = true;
  for (const modo of (process.env.MODOS||'dblclick,dos_toques_100ms').split(',')) {
    const c = await b.newContext({ viewport: { width: 390, height: 844 }, serviceWorkers: 'block' }); const p = await c.newPage(); const err = []; p.on('pageerror', e => err.push(e.message));
    await p.clock.setFixedTime(new Date('2026-11-14T10:00:00-06:00')); await p.goto(APP); await p.waitForFunction(() => typeof loadDemo === 'function');
    await p.evaluate(() => { loadDemo('base'); S.toured = true; save(); render(); }); await p.waitForTimeout(300);
    const elegida = await p.evaluate(() => { const ym = localISO().slice(0, 7); const r = monthPayments().find(x => !x.paid && !x.d.gone && Math.round(x.plan || 0) - Math.ceil(dueMin(monthBase([x.d], ym)[0])) >= 2); if (!r) return null; return { id: r.d.id, monto: Math.ceil(dueMin(monthBase([r.d], ym)[0])), plan: Math.round(r.plan) }; });
    await p.evaluate(id => shPay(id), elegida.id); await p.waitForTimeout(700);
    const campo = await p.evaluate(() => { const e = document.querySelector('#sheet input[inputmode=decimal], #sheet input[data-amt]'); return e ? e.id : null; });
    await p.fill('#' + campo, String(elegida.monto)); await p.waitForTimeout(200);
    const n0 = await p.evaluate(() => S.payments.length);
    const bt = p.locator('#sheet [data-action=pay-confirm]');
    if (modo === 'un_clic') await bt.click(); else if (modo === 'dblclick') await bt.dblclick(); else { const r = await bt.boundingBox(); await p.mouse.click(r.x + r.width / 2, r.y + r.height / 2); await p.waitForTimeout(100); await p.mouse.click(r.x + r.width / 2, r.y + r.height / 2); }
    await p.waitForTimeout(900);
    const r = await p.evaluate(n0 => ({ pagos_nuevos: S.payments.length - n0, pregunta_abierta: !!document.querySelector('#sheet.open [data-action=pay-all]') }), n0);
    out[modo] = { campo, elegida, ...r, err: err.slice(0, 2) }; ok = ok && r.pagos_nuevos === 0 && r.pregunta_abierta; await c.close();
  }
  await b.close(); console.log(JSON.stringify(out)); process.exit(ok ? 0 : 1);
})();
