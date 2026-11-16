// C1 y C2 · con céntimos, las partes que se ven no suman el total que se ve. Ejemplo «base» con 60 céntimos en cada saldo y en el ahorro.
// Uso: NODE_PATH=$(npm root -g) node repro-centimos.cjs   (MUTANTE=1: aplica fitRound a las filas del anillo y del camino en una copia, para ver que el chequeo cambia)
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const APP = process.env.APP || '/home/user/Homecoming/app/index.html', OUT = process.env.OUT || __dirname;
const ESTADO = { centavos: { d1: 620000.60, d2: 6400000.60, d3: 9200000.60 }, fondo: 1800000.60 };
(async () => {
  const br = await chromium.launch(); const ctx = await br.newContext({ viewport: { width: 440, height: 956 }, deviceScaleFactor: 1, serviceWorkers: 'block', reducedMotion: 'reduce', locale: 'es-CR', timezoneId: 'America/Costa_Rica' });
  const pg = await ctx.newPage(); const errs = []; pg.on('pageerror', e => errs.push(e.message));
  await pg.clock.setFixedTime(new Date('2026-11-14T10:00:00-06:00'));
  const listo = () => pg.waitForFunction(() => typeof render === 'function' && typeof loadDemo === 'function', null, { timeout: 30000 });
  await pg.goto('file://' + APP); await listo();
  await pg.evaluate(E => { loadDemo('base'); S.toured = true; S.debts.forEach(d => { d.balance = E.centavos[d.id]; }); S.fund.balance = E.fondo; S.fund.log = [{ id: 'f1', date: '2026-09-24', amount: E.fondo }]; save(true); }, ESTADO);
  await pg.goto('about:blank'); await pg.goto('file://' + APP); await listo(); await pg.waitForTimeout(600);
  const T = 'document.querySelector(s)';
  await pg.click('nav [data-action=tab][data-tab=debts]'); await pg.waitForTimeout(800);
  const deudas = await pg.evaluate(() => ({ total: document.querySelector('#totalCard .big').textContent.trim(), paradas: [...document.querySelectorAll('#dList .rc-parada')].map(f => [f.querySelector('.rc-nombre').textContent.trim(), f.querySelector('.amt').textContent.trim()]) }));
  await pg.screenshot({ path: path.join(OUT, 'C1-deudas.png'), fullPage: true });
  await pg.click('#totalCard [data-action=total]'); await pg.waitForTimeout(1500);
  const anillo = await pg.evaluate(() => ({ centro: [...document.querySelectorAll('#ringC text')].map(t => t.textContent), filas: [...document.querySelectorAll('#sheet .ring-rows .row-btn')].map(b => [b.querySelector('.name').firstChild.textContent, b.querySelector('.amt').textContent]) }));
  await pg.screenshot({ path: path.join(OUT, 'C1-anillo.png') });
  await pg.evaluate(() => closeSheet(true));
  await pg.click('nav [data-action=tab][data-tab=progress]'); await pg.waitForTimeout(800);
  const prog = await pg.evaluate(() => ({ fondo: document.querySelector('#fundTop .big').textContent, faltan: document.querySelector('#savNext .val').textContent }));
  await pg.click('#view [data-action=sav-next]'); await pg.waitForTimeout(900);
  const sig = await pg.evaluate(() => ({ meta: document.querySelector('#sheetBody .big').textContent, filas: [...document.querySelectorAll('#snRows .runway')].map(r => [r.querySelector('span').textContent, r.querySelector('strong').textContent]) }));
  await pg.screenshot({ path: path.join(OUT, 'C2-ahorro.png') });
  const m = s => +String(s).replace(/[^\d.]/g, '');
  const r = { estado: ESTADO, deudas, anillo, prog, sig,
    C1: { totalQueSeVe: m(deudas.total), sumaDeParadas: deudas.paradas.reduce((a, p) => a + m(p[1]), 0), centroAnillo: m(anillo.centro[1]), sumaFilasAnillo: anillo.filas.reduce((a, f) => a + m(f[1]), 0) },
    C2: { meta: m(sig.meta), tenes: m(sig.filas[0][1]), faltan: m(sig.filas[1][1]), tenesMasFaltan: m(sig.filas[0][1]) + m(sig.filas[1][1]) }, errores: errs };
  console.log(JSON.stringify(r, null, 1));
  await br.close();
})();
