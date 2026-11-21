// 116-Q54: el camino del «Sí» de la tarjeta «¿Ya pagaste?» de Hoy hasta anotar el pago: ¿baja el saldo igual que «Ya pagué»? (app de Homecoming)
const { chromium } = require('playwright');
(async () => {
  const [APP] = process.argv.slice(2);
  const br = await chromium.launch({ executablePath: process.env.CHROME });
  const ctx = await br.newContext({ viewport: { width: 440, height: 956 }, serviceWorkers: 'block', reducedMotion: 'reduce' });
  const pg = await ctx.newPage(); await pg.clock.install({ time: new Date('2026-11-20T10:00:00-06:00') });
  await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof loadDemo === 'function', null, { timeout: 30000 });
  await pg.evaluate(() => { loadDemo('base'); delete S.demo; delete S.demoSig;
    S.debts = [{ id: 'd1', name: 'Tarjeta', type: 'card', balance: 440000, apr: 36, min: 46000, due: 5, ins: 0, color: 0 }];
    S.payments = []; S.budget = 46000; S.toured = true; save(true); closeSheet(true); tab = 'today'; render(); });
  await pg.waitForTimeout(800);
  const si = await pg.evaluate(() => { const b = [...document.querySelectorAll('#view [data-action]')].find(x => x.innerText.trim() === 'Sí'); if (!b) return null; const r = { accion: b.dataset.action }; b.click(); return r; });
  await pg.waitForTimeout(900);
  const hoja = await pg.evaluate(() => ({ abierta: !!document.querySelector('#sheet [data-action=pay-confirm]'), texto: (document.querySelector('#sheet') || {}).innerText?.slice(0, 200) }));
  let res = null, camino = [];
  if (!hoja.abierta) { // «Sí» abre la lista «Por pagar»: ahí se toca «Ya pagué» de la Tarjeta, como lo haría la persona
    const b2 = await pg.evaluate(() => { const b = [...document.querySelectorAll('#sheet [data-action]')].find(x => x.innerText.trim() === 'Ya pagué'); if (!b) return null; const r = b.dataset.action; b.click(); return r; });
    camino.push('lista: ' + b2); await pg.waitForTimeout(900);
  }
  const conf = await pg.evaluate(() => { const b = document.querySelector('#sheet [data-action=pay-confirm]'); if (!b) return null; const m = (document.querySelector('#sheet input') || {}).value; b.click(); return m; });
  camino.push('hoja con ' + conf); await pg.waitForTimeout(1000);
  res = await pg.evaluate(() => ({ saldo: S.debts[0].balance, pagos: S.payments.length }));
  console.log(JSON.stringify({ si, hoja, camino, res }));
  await br.close();
})().catch(e => { console.error(e); process.exit(1); });
