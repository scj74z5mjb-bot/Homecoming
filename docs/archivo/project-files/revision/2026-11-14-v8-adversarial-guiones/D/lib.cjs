// Banco común del atacante D. Solo lee la app; nunca escribe en el repo.
const { chromium } = require('playwright');
const APP = process.env.APP || '/home/user/Homecoming/app/index.html';
const URL0 = process.env.URL0 || ('file://' + APP);
async function abrir(opt = {}) {
  const br = await chromium.launch();
  const ctx = await br.newContext(Object.assign({ viewport: { width: 440, height: 956 }, deviceScaleFactor: 1, serviceWorkers: 'block', reducedMotion: 'no-preference', locale: 'es-CR', timezoneId: 'America/Costa_Rica', hasTouch: true }, opt.ctx || {}));
  const pg = await ctx.newPage(); const errores = [];
  pg.on('pageerror', e => errores.push(String(e.message).slice(0, 200)));
  pg.on('console', m => { if (m.type() === 'error') errores.push('console: ' + m.text().slice(0, 200)); });
  pg.on('dialog', d => d.dismiss().catch(() => {}));
  ctx.on('page', p => { if (p !== pg) p.close().catch(() => {}); });
  if (opt.clock !== false) { if (opt.install) await pg.clock.install({ time: new Date(opt.time || '2026-11-14T10:00:00-06:00') }); else await pg.clock.setFixedTime(new Date(opt.time || '2026-11-14T10:00:00-06:00')); }
  const listo = () => pg.waitForFunction(() => typeof render === 'function' && typeof loadDemo === 'function' && document.querySelector('#view'), null, { timeout: 60000 });
  const ir = async (u) => { await pg.goto(u || URL0); await listo(); await pg.waitForTimeout(500); };
  return { br, ctx, pg, errores, listo, ir };
}
const ESTADO = () => { const sh = document.querySelector('#sheet.open'); let wz = null; try { wz = wiz ? { step: wiz.step } : null; } catch (e) {} let ob = null; try { ob = onb() ? onbStep : null; } catch (e) {}
  return { tab: window.tab, onb: ob, wiz: wz, hoja: sh ? ((sh.querySelector('h3') || {}).textContent || '(hoja)').trim().slice(0, 60) : '', conf: !!document.querySelector('#confirm.open'), lang: S.lang, theme: document.documentElement.classList.contains('light') ? 'light' : 'dark' }; };
// texto visible de la vista y de la hoja
const TEXTO = () => { const vis = e => e && e.checkVisibility && e.checkVisibility({ opacityProperty: true, visibilityProperty: true });
  const pick = sel => [...document.querySelectorAll(sel)].filter(vis).map(e => e.innerText).join('\n');
  return { view: pick('#view'), sheet: pick('#sheet.open'), conf: pick('#confirm.open'), nav: pick('#nav') }; };
module.exports = { abrir, ESTADO, TEXTO, URL0, APP };
