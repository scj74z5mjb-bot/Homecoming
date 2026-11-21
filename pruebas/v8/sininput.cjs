// 6bu.2 b: un valor viejo no dispara input; mide si las capas reajustan la letra o el campo desborda.
// Uso (desde pruebas/): NODE_PATH=$(npm root -g) node v8/sininput.cjs · APP= · CHROME=
const { chromium } = require('playwright');
const path = require('path');
const APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html');
const CHROME = process.env.CHROME || '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome';
(async () => {
  const br = await chromium.launch({ executablePath: CHROME });
  const out = [];
  const medir = pg => pg.evaluate(() => {
    const e = document.activeElement;
    if (!e) return null;
    const cs = getComputedStyle(e), r = e.getBoundingClientRect();
    return { id: e.id, valor: e.value, fontSize: cs.fontSize, scrollWidth: e.scrollWidth, clientWidth: e.clientWidth, derecha: r.right, ancho: innerWidth };
  });
  const ctx = await br.newContext({ viewport: { width: 390, height: 844 }, serviceWorkers: 'block', reducedMotion: 'reduce' });
  const pg = await ctx.newPage(); const errs = []; pg.on('pageerror', e => errs.push(String(e.message)));
  await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof loadDemo === 'function');
  await pg.evaluate(() => { loadDemo('base'); S.onboarded = true; S.toured = true; S.tips = { today: 1, debts: 1, savings: 1, progress: 1 }; save(true); shPay(S.debts[0].id); });
  await pg.waitForTimeout(400);
  await pg.locator('#pTotal').focus(); const p0 = await medir(pg);
  await pg.evaluate(() => { const e = document.getElementById('pTotal'); e.value = '123456789012345'; });
  await pg.waitForTimeout(250); const p1 = await medir(pg);
  out.push({ caso: 'Ya pagué', antes: p0, despues: p1, desborda: p1.scrollWidth > p1.clientWidth + 1 || p1.derecha > p1.ancho + 1 });
  await pg.evaluate(() => { closeSheet(true); localStorage.removeItem('homecoming.v7.proto'); location.reload(); });
  await pg.waitForFunction(() => typeof onb === 'function' && onb());
  await pg.locator('[data-action=onb-next]').click(); await pg.waitForTimeout(300);
  if (await pg.locator('#onbName').count()) await pg.locator('[data-action=onb-skip]').click();
  else await pg.locator('[data-action=onb-next]').click();
  await pg.waitForTimeout(300);
  await pg.locator('#onbIn').focus(); const o0 = await medir(pg);
  await pg.evaluate(() => { const e = document.getElementById('onbIn'); e.value = '123456789012345'; });
  await pg.waitForTimeout(250); const o1 = await medir(pg);
  out.push({ caso: 'Bienvenida', antes: o0, despues: o1, desborda: o1.scrollWidth > o1.clientWidth + 1 || o1.derecha > o1.ancho + 1 });
  console.log(JSON.stringify({ casos: out, desbordes: out.filter(x => x.desborda).length, errores: errs }, null, 1));
  await ctx.close(); await br.close();
  process.exit(out.some(x => x.desborda) || errs.length ? 1 : 0);
})();
