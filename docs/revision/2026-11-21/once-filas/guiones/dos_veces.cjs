// 116-Q54 «el saldo baja dos veces», medido en la v8 de Homecoming (no es código de Kimi).
// Persona nueva el 20 nov: anota su tarjeta con el saldo de HOY (ya pagó la cuota del 5). ¿La app le pide «Ya pagué» de noviembre? ¿Qué pasa con el saldo?
const { chromium } = require('playwright');
(async () => {
  const APP = process.argv[2], DIA = process.argv[3] || '2026-11-20', DUE = +(process.argv[4] || 5);
  const br = await chromium.launch({ executablePath: process.env.CHROME });
  const ctx = await br.newContext({ viewport: { width: 440, height: 956 }, serviceWorkers: 'block', reducedMotion: 'reduce' });
  const pg = await ctx.newPage(); await pg.clock.install({ time: new Date(DIA + 'T10:00:00-06:00') });
  await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof loadDemo === 'function', null, { timeout: 30000 });
  const antes = await pg.evaluate((DUE) => {
    loadDemo('base'); delete S.demo; delete S.demoSig;
    S.debts = [{ id: 'd1', name: 'Tarjeta', type: 'card', balance: 440000, apr: 36, min: 46000, due: DUE, ins: 0, color: 0 }];
    S.payments = []; S.budget = 46000; S.toured = true; save(true); closeSheet(true); tab = 'today'; render();
    const v = document.querySelector('#view').innerText;
    return { tocaba: /Tocaba pagar/.test(v), yaPague: /Ya pagué/.test(v), linea: (v.match(/To(?:ca|caba) pagar[^\n]*/) || [''])[0], saldo: S.debts[0].balance };
  }, DUE);
  // «Ya pagué» como lo haría la persona: abre la hoja de la deuda con el monto que propone la app y confirma
  const boton = await pg.evaluate(() => { const b = [...document.querySelectorAll('#view [data-action]')].find(x => /Ya pagué/.test(x.innerText)); if (!b) return null; const r = { accion: b.dataset.action, texto: b.innerText.trim() }; b.click(); return r; });
  await pg.waitForTimeout(500);
  const hoja = await pg.evaluate(() => ({ monto: (document.querySelector('#sheet input') || {}).value, texto: document.querySelector('#sheet').innerText.slice(0, 300) }));
  await pg.evaluate(() => document.querySelector('[data-action=pay-confirm]').click()); await pg.waitForTimeout(900);
  const preg = await pg.evaluate(() => { const b = document.querySelector('[data-action=pay-all]'); return b ? b.innerText : null; });
  if (preg) { await pg.evaluate(() => document.querySelector('[data-action=pay-all]').click()); await pg.waitForTimeout(500); }
  const despues = await pg.evaluate(() => ({ saldo: S.debts[0].balance, pagos: S.payments.map(p => ({ fecha: p.date, total: p.total, interes: p.interest })) }));
  console.log(JSON.stringify({ dia: DIA, vence: DUE, antes, boton, hoja, pregunta: preg, despues }, null, 1));
  await br.close();
})().catch(e => { console.error(e); process.exit(1); });
