// Atacante B · ayudas comunes. Solo lee /home/user/Homecoming; no modifica nada.
const { chromium } = require('playwright');
const APP = process.env.APP || '/home/user/Homecoming/app/index.html';
const KEY = 'homecoming.v7.proto';
const URL = 'file://' + APP;
async function nuevo(br, o = {}) {
  const ctx = await br.newContext({ viewport: { width: 440, height: 956 }, deviceScaleFactor: 1, serviceWorkers: 'block', reducedMotion: 'reduce',
    locale: 'es-CR', timezoneId: 'America/Costa_Rica', hasTouch: true, acceptDownloads: true, ...(o.ctx || {}) });
  const errs = [];
  const pg = await ctx.newPage();
  pg.on('pageerror', e => errs.push('pageerror: ' + String(e.message).slice(0, 200)));
  pg.on('console', m => { if (m.type() === 'error') errs.push('console: ' + m.text().slice(0, 200)); });
  pg.on('dialog', d => d.dismiss().catch(() => {}));
  if (!o.realClock) await pg.clock.setFixedTime(new Date(o.time || '2026-11-14T10:00:00-06:00'));
  await pg.addInitScript(() => { window.__x = 0; });
  if (o.init) await pg.addInitScript(o.init, o.initArg);
  return { ctx, pg, errs };
}
const listo = pg => pg.waitForFunction(() => typeof render === 'function' && typeof loadDemo === 'function', null, { timeout: 40000 });
async function abrir(pg, url) { await pg.goto(url || URL); await listo(pg); await pg.waitForTimeout(700); }
async function recargar(pg) { await pg.goto('about:blank'); await abrir(pg); }
// siembra con un ejemplo, recorrido visto, y recarga
async function sembrar(pg, demo = 'base', extra) {
  await abrir(pg);
  await pg.evaluate(([d, x]) => { loadDemo(d); S.toured = true; if (x) Object.assign(S, x); save(true); }, [demo, extra || null]);
  await recargar(pg);
}
const guardado = pg => pg.evaluate(k => localStorage.getItem(k), KEY);
// estado visible y resumido
const resumen = pg => pg.evaluate(k => {
  let st = null, raw = null; try { raw = localStorage.getItem(k); st = raw ? JSON.parse(raw) : null; } catch (e) { st = 'ROTO'; }
  const tx = document.getElementById('toast'); const cf = document.getElementById('confirm');
  return { enS: { debts: Array.isArray(S && S.debts) ? S.debts.length : typeof (S && S.debts), payments: Array.isArray(S && S.payments) ? S.payments.length : typeof (S && S.payments), onboarded: S && S.onboarded, lang: S && S.lang, theme: S && S.theme },
    guardado: st === 'ROTO' ? 'ROTO' : st ? { debts: Array.isArray(st.debts) ? st.debts.length : typeof st.debts, payments: Array.isArray(st.payments) ? st.payments.length : typeof st.payments, bytes: raw.length } : null,
    toast: tx && tx.classList.contains('on') ? tx.textContent : '', confirmAbierto: !!(cf && cf.classList.contains('open')), confirmTxt: cf && cf.classList.contains('open') ? (document.getElementById('confirmText') || {}).textContent : '',
    xss: window.__x || 0, iny: document.querySelectorAll('img[src="x"],svg[onload],[onerror],script[data-x]').length, polluted: ({}).polluted, polluted2: Object.prototype.hasOwnProperty('polluted') || Object.prototype.hasOwnProperty('isAdmin') };
}, KEY);
// texto de pantalla con cosas raras
const rarezas = pg => pg.evaluate(() => { const t = document.body.innerText; const m = t.match(/NaN|undefined|Infinity|Invalid Date|\[object Object\]|null h|₡-|−₡NaN/g); return m ? [...new Set(m)] : []; });
// recorre las cuatro pestañas y devuelve rarezas por pestaña
async function pestanas(pg) {
  const r = {};
  for (const tb of ['today', 'debts', 'savings', 'progress']) {
    const ok = await pg.evaluate(tb => { const n = document.querySelector('nav [data-action=tab][data-tab=' + tb + ']'); if (!n) return false; n.click(); return true; }, tb);
    await pg.waitForTimeout(350);
    r[tb] = ok ? (await rarezas(pg)).join(',') || 'ok' : 'SIN PESTAÑA';
  }
  return r;
}
// carga un archivo por el input real; contesta la confirmación con sí (o no)
async function restaurar(pg, file, contestar = true) {
  const t0 = await pg.evaluate(() => { const e = document.getElementById('toast'); if (e) { e.classList.remove('on'); e.textContent = ''; } return 1; });
  await pg.setInputFiles('#restoreFile', file);
  let conf = '';
  try { await pg.waitForFunction(() => { const c = document.getElementById('confirm'); const t = document.getElementById('toast'); return (c && c.classList.contains('open')) || (t && t.classList.contains('on')); }, null, { timeout: 20000 }); } catch (e) { return { conf: '', toast: '(nada en 20 s)' }; }
  conf = await pg.evaluate(() => { const c = document.getElementById('confirm'); return c && c.classList.contains('open') ? document.getElementById('confirmText').textContent : ''; });
  if (conf) {
    if (contestar) await pg.click('#confirmYes'); else await pg.click('#confirmNo').catch(() => pg.keyboard.press('Escape'));
    await pg.waitForTimeout(700);
  }
  const toast = await pg.evaluate(() => { const t = document.getElementById('toast'); return t && t.classList.contains('on') ? t.textContent : ''; });
  return { conf, toast };
}
// cambia el tema con toques reales: Ajustes › Preferencias › Tema › (oscuro/claro) y vuelve
async function cambiarTema(pg, v) {
  await pg.locator('[data-action=settings]:visible').first().click({ timeout: 5000 }); await pg.waitForTimeout(600);
  if (!(await pg.locator('[data-action=set-f][data-k=theme]').first().isVisible())) { await pg.locator('.aj-grupo[data-g=app] .aj-rot').first().click(); await pg.waitForTimeout(400); }
  await pg.locator('[data-action=set-f][data-k=theme]').first().click(); await pg.waitForTimeout(600);
  const actual = await pg.evaluate(() => S.theme); v = v || (actual === 'dark' ? 'light' : 'dark');
  await pg.locator('#sheet.open [data-action=theme-set][data-t=' + v + ']').click(); await pg.waitForTimeout(600);
  return v;
}
module.exports = { cambiarTema, chromium, APP, KEY, URL, nuevo, listo, abrir, recargar, sembrar, guardado, resumen, rarezas, pestanas, restaurar };
