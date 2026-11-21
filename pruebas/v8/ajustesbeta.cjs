// La unión conserva BETA y FB_PHONE: Ajustes abre y se llega a Moneda por la pantalla de Preferencias.
// Uso (desde pruebas/): NODE_PATH=$(npm root -g) node v8/ajustesbeta.cjs · APP=otra index.html
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
const APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html');
const CHROME = process.env.CHROME || '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome';
const fallas = []; let casos = 0;
const ok = (c, m) => { casos++; if (!c) fallas.push(m); };
(async () => {
  if (!fs.existsSync(APP)) { console.log('no está ' + APP); process.exit(1); }
  const br = await chromium.launch({ executablePath: CHROME });
  const ctx = await br.newContext({ viewport: { width: 390, height: 844 }, serviceWorkers: 'block', reducedMotion: 'reduce' });
  const pg = await ctx.newPage(), err = []; pg.on('pageerror', e => err.push(String(e.message).slice(0, 160)));
  await pg.clock.setFixedTime(new Date('2026-11-18T10:00:00-06:00'));
  await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof loadDemo === 'function' && typeof render === 'function');
  await pg.evaluate(() => { loadDemo('base'); S.onboarded = true; S.toured = true; S.tips = { today: 1, debts: 1, savings: 1, progress: 1 }; save(true); tab = 'today'; render(); });
  await pg.locator('header [data-action=settings]').click(); await pg.waitForTimeout(400);
  const ajustes = await pg.locator('#view .set-scr').isVisible();
  ok(ajustes, 'el engranaje no abrió la pantalla de Ajustes');
  let preferencias = false, moneda = false;
  if (ajustes) {
    await pg.locator('#view .aj-grupo[data-g=app] .aj-cab.reac-ir').click(); await pg.waitForTimeout(300);
    preferencias = await pg.locator('#sheet.open [data-action=cur-sheet]').isVisible();
  }
  ok(preferencias, 'Preferencias no dejó visible la fila Moneda');
  if (preferencias) {
    await pg.locator('#sheet.open [data-action=cur-sheet]').click(); await pg.waitForTimeout(300);
    moneda = await pg.locator('#sheet.open [data-action=currency][data-c="$"]').isVisible();
  }
  ok(moneda, 'la fila Moneda no abrió las monedas');
  if (moneda) { await pg.locator('#sheet.open [data-action=currency][data-c="$"]').click(); await pg.waitForTimeout(300); }
  ok(moneda && await pg.evaluate(() => S.cur === '$'), 'elegir dólares no cambió la moneda');
  ok(err.length === 0, `errores de consola: ${err.join(' | ')}`);
  await ctx.close(); await br.close();
  console.log(`ajustesbeta: ${casos - fallas.length} de ${casos}`); fallas.forEach(f => console.log('FALLA ' + f)); process.exit(fallas.length ? 1 : 0);
})();
