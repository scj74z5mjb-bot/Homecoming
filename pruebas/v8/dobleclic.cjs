// spec 6v8.19 (pruebas adversariales de la v8, H3): un doble clic o dos toques rápidos no guardan dos veces.
// Casos (datos de ejemplo, 440 × 956 con dedo; reloj fijo): agregar una deuda, un gasto del año, «Anotar a mano» del PRO y
// «Ya pagué»; cada uno con doble clic de ratón y con dos toques a 100 ms. Se cuenta lo guardado: tiene que subir en 1.
// Controles: un solo clic guarda 1; dos guardados separados (abrir de nuevo y guardar a los 800 ms) guardan 2.
// Sale con 1 si algo falla. MUTANTE=1 apaga la capa (window.__v8DobleClic=false): tiene que fallar.
// Escrita a partir del guion del revisor D de la ronda adversarial (rd-doble.cjs).  Uso (desde pruebas/): node v8/dobleclic.cjs
'use strict';
const { chromium } = require('playwright'); const path = require('path');
const APP = 'file://' + path.resolve(__dirname, '../../app/index.html');
const CUENTA = () => ({ pagos: S.payments.length, deudas: S.debts.length, anual: (S.yearly || []).length, pro: ((S.pro && S.pro.g) || []).length });
(async () => {
  const br = await chromium.launch({ executablePath: process.env.CHROME || undefined });
  const ctx = await br.newContext({ viewport: { width: 440, height: 956 }, serviceWorkers: 'block', locale: 'es-CR', timezoneId: 'America/Costa_Rica', hasTouch: true, isMobile: true, deviceScaleFactor: 2 });
  const pg = await ctx.newPage(); const err = [];
  pg.on('pageerror', e => err.push(String(e.message).slice(0, 160)));
  pg.on('console', m => { if (m.type() === 'error') err.push('console: ' + m.text().slice(0, 160)); });
  pg.on('dialog', d => d.dismiss().catch(() => {}));
  if (process.env.MUTANTE === '1') await pg.addInitScript(() => { addEventListener('DOMContentLoaded', () => { window.__v8DobleClic = false; }); setTimeout(() => { window.__v8DobleClic = false; }, 0); });
  await pg.clock.setFixedTime(new Date('2026-11-14T10:00:00-06:00'));
  await pg.goto(APP); await pg.waitForFunction(() => typeof render === 'function' && typeof loadDemo === 'function' && document.querySelector('#view'), null, { timeout: 60000 });
  if (process.env.MUTANTE === '1') await pg.evaluate(() => { window.__v8DobleClic = false; });
  await pg.evaluate(() => { loadDemo('base'); S.toured = true; save(true); });
  const SNAP = await pg.evaluate(() => JSON.stringify(S));
  const base = async tb => { await pg.evaluate(sn => localStorage.setItem(KEY, sn), SNAP); await pg.reload(); await pg.waitForFunction(() => typeof render === 'function' && document.querySelector('#view')); await pg.waitForTimeout(700);
    if (process.env.MUTANTE === '1') await pg.evaluate(() => { window.__v8DobleClic = false; });
    await pg.evaluate(tb => { const n = document.querySelector('nav [data-action=tab][data-tab=' + tb + ']'); if (n) n.click(); }, tb); await pg.waitForTimeout(600); };
  const CASOS = [
    { n: 'Agregar deuda', tab: 'debts', abrir: () => pg.evaluate(() => shDebt('')), llenar: async () => { await pg.fill('#dName', 'Prueba doble'); await pg.fill('#dBal', '100000'); await pg.fill('#dApr', '30'); await pg.fill('#dMin', '10000'); }, btn: '#sheet [data-action=debt-save]', k: 'deudas' },
    { n: 'Gasto del año', tab: 'savings', abrir: () => pg.evaluate(() => shYearly('')), llenar: async () => { await pg.fill('#yName', 'Marchamo prueba'); await pg.fill('#yAmt', '120000'); }, btn: '#sheet [data-action=yearly-save]', k: 'anual' },
    { n: 'Anotar a mano (PRO)', tab: 'savings', abrir: () => pg.evaluate(() => shHand()), llenar: async () => { await pg.fill('#pfAmt', '5000'); }, btn: '#sheet [data-action=pf-hand-add]', k: 'pro' },
    { n: 'Ya pagué', tab: 'today', abrir: () => pg.evaluate(() => { const b = [...document.querySelectorAll('#view [data-action=pay]')].find(x => x.checkVisibility()); b.click(); }), llenar: null, btn: '#sheet [data-action=pay-confirm]', k: 'pagos' },
  ];
  let bien = 0, total = 0; const fallas = [];
  const ver = (nom, ok, dato) => { total++; if (ok) bien++; else fallas.push(nom); console.log((ok ? '✓ ' : '✗ ') + nom + ' · ' + dato); };
  const tocar = async (c, modo) => {
    const bb = await pg.locator(c.btn).boundingBox(); const x = bb.x + bb.width / 2, y = bb.y + bb.height / 2;
    if (modo === 'dblclick') await pg.mouse.dblclick(x, y);
    else if (modo === 'tap2-100') { await pg.touchscreen.tap(x, y); await pg.waitForTimeout(100); await pg.touchscreen.tap(x, y); }
    else await pg.touchscreen.tap(x, y);
  };
  for (const c of CASOS) for (const modo of ['dblclick', 'tap2-100', 'uno', 'dos-separados']) {
    await base(c.tab);
    try { await c.abrir(); await pg.waitForTimeout(700); if (c.llenar) await c.llenar(); } catch (e) { ver(`${c.n} · ${modo}: se abre`, false, String(e.message).slice(0, 120)); continue; }
    const a = await pg.evaluate(CUENTA);
    await tocar(c, modo === 'dos-separados' ? 'uno' : modo);
    if (modo === 'dos-separados') { await pg.waitForTimeout(800); await c.abrir(); await pg.waitForTimeout(700); if (c.llenar) await c.llenar(); await tocar(c, 'uno'); }
    await pg.waitForTimeout(1500); const b = await pg.evaluate(CUENTA);
    const d = b[c.k] - a[c.k], quiere = modo === 'dos-separados' ? 2 : 1;
    ver(`${c.n} · ${modo}: guarda ${quiere}`, d === quiere, `${c.k} ${a[c.k]} → ${b[c.k]}`);
  }
  total++; if (!err.length) bien++; else fallas.push('errores de consola');
  console.log(err.length ? '✗ errores de consola: ' + err.slice(0, 3).join(' | ') : '✓ sin errores de consola');
  await br.close();
  console.log(`\n${bien} de ${total}${process.env.MUTANTE ? ' (MUTANTE=1)' : ''} · doble clic no guarda dos veces (spec 6v8.19)`);
  process.exit(fallas.length ? 1 : 0);
})();
