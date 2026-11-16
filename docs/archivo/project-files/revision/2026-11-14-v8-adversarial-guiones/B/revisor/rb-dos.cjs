// Revisor B · B1 propio: dos pestañas por http://127.0.0.1 (no file://). A anota «Ya pagué»; B (vieja) cambia el tema.
// Variante FIX=1: inyecta el arreglo propuesto (listener de storage → load(); render()) y mide escrituras (bucle) y errores.
const { chromium } = require('playwright');
const KEY = 'homecoming.v7.proto';
const URL = process.env.URL; const FIX = process.env.FIX === '1';
const init = (fix) => {
  window.__w = 0; const o = Storage.prototype.setItem;
  Storage.prototype.setItem = function (k, v) { if (k === 'homecoming.v7.proto') window.__w++; return o.apply(this, arguments); };
  if (fix) addEventListener('storage', e => { if (e.key === 'homecoming.v7.proto' || e.key === null) { try { load(); render(true); window.__fixRuns = (window.__fixRuns || 0) + 1; } catch (err) { window.__fixErr = String(err); } } });
};
const listo = pg => pg.waitForFunction(() => typeof render === 'function' && typeof loadDemo === 'function', null, { timeout: 40000 });
const leer = pg => pg.evaluate(k => { const j = JSON.parse(localStorage.getItem(k) || 'null'); return j ? { pagos: j.payments.length, tema: j.theme, deudas: j.debts.length, onboarded: j.onboarded } : null; }, KEY);
async function tema(pg) {
  if (!(await pg.locator('[data-action=set-f][data-k=theme]').first().isVisible().catch(()=>false)) && !(await pg.locator('.aj-grupo[data-g=app] .aj-rot').first().isVisible().catch(()=>false))) { await pg.locator('[data-action=settings]:visible').first().click(); await pg.waitForTimeout(600); }
  if (!(await pg.locator('[data-action=set-f][data-k=theme]').first().isVisible())) { await pg.locator('.aj-grupo[data-g=app] .aj-rot').first().click(); await pg.waitForTimeout(400); }
  await pg.locator('[data-action=set-f][data-k=theme]').first().click(); await pg.waitForTimeout(600);
  const v = (await pg.evaluate(() => S.theme)) === 'dark' ? 'light' : 'dark';
  await pg.locator('#sheet.open [data-action=theme-set][data-t=' + v + ']').click(); await pg.waitForTimeout(600);
}
(async () => {
  const br = await chromium.launch(); const out = { FIX };
  const ctx = await br.newContext({ viewport: { width: 390, height: 844 }, serviceWorkers: 'block', reducedMotion: 'reduce', locale: 'es-CR', timezoneId: 'America/Costa_Rica', hasTouch: true });
  await ctx.addInitScript(init, FIX);
  const errs = []; const mk = async n => { const p = await ctx.newPage(); p.on('pageerror', e => errs.push(n + ' ' + e.message.slice(0, 150))); await p.clock.setFixedTime(new Date('2026-11-14T10:00:00-06:00')); return p; };
  const A = await mk('A');
  await A.goto(URL); await listo(A); await A.evaluate(() => { loadDemo('base'); S.toured = true; save(true); }); await A.goto('about:blank'); await A.goto(URL); await listo(A); await A.waitForTimeout(800);
  const B = await mk('B'); await B.goto(URL); await listo(B); await B.waitForTimeout(800);
  out.inicio = await leer(A);
  await A.bringToFront(); await A.click('#view .pila [data-action=pay] >> nth=0'); await A.waitForTimeout(700); await A.click('#sheet.open [data-action=pay-confirm]'); await A.waitForTimeout(1200);
  out.trasPagoEnA = await leer(A);
  await B.bringToFront(); await B.waitForTimeout(500);
  out.B_enMemoria_pagos = await B.evaluate(() => S.payments.length);
  await B.keyboard.press('Escape').catch(() => {}); await B.waitForTimeout(300);
  await tema(B); await B.waitForTimeout(800);
  out.trasTemaEnB = await leer(A);
  out.pagoDeAPerdido = out.trasTemaEnB.pagos < out.trasPagoEnA.pagos;
  // ¿bucle de escrituras con el arreglo? contamos 3 s quietos
  const w0 = [await A.evaluate(() => window.__w), await B.evaluate(() => window.__w)]; await A.waitForTimeout(3000);
  const w1 = [await A.evaluate(() => window.__w), await B.evaluate(() => window.__w)];
  out.escriturasEn3sQuietos = [w1[0] - w0[0], w1[1] - w0[1]];
  out.fixRuns = [await A.evaluate(() => window.__fixRuns || 0), await B.evaluate(() => window.__fixRuns || 0)];
  out.fixErr = [await A.evaluate(() => window.__fixErr || ''), await B.evaluate(() => window.__fixErr || '')];
  // Borrar todo en A; B no hace nada más que cambiar el tema
  await A.bringToFront(); await A.goto('about:blank'); await A.goto(URL); await listo(A); await A.waitForTimeout(700);
  await A.evaluate(() => { const b = document.querySelector('[data-action=reset]'); if (b) b.click(); else { const s = document.querySelector('[data-action=settings]'); s && s.click(); } }); await A.waitForTimeout(600);
  if (!(await A.evaluate(() => !!document.querySelector('#confirm.open')))) { await A.evaluate(() => { const g = [...document.querySelectorAll('.aj-grupo .aj-rot')]; g.forEach(x => x.click()); }); await A.waitForTimeout(400); await A.evaluate(() => { const b = document.querySelector('[data-action=reset]'); b && b.click(); }); await A.waitForTimeout(600); }
  await A.click('#confirmYes').catch(e => out.sinConfirm = String(e).slice(0, 80)); await A.waitForTimeout(900);
  out.trasBorrarEnA = await leer(A);
  await B.bringToFront(); await B.waitForTimeout(500);
  out.B_tras_borrar = await B.evaluate(() => ({ onboarded: S.onboarded, texto: document.body.innerText.slice(0, 60).replace(/\s+/g, ' ') }));
  if (!FIX) { await B.keyboard.press('Escape').catch(() => {}); await tema(B).catch(e => out.temaErr = String(e).slice(0, 80)); await B.waitForTimeout(700); out.trasTemaEnB2 = await leer(A); out.revivieron = !!(out.trasTemaEnB2 && out.trasTemaEnB2.onboarded && out.trasTemaEnB2.deudas > 0); }
  out.errores = errs;
  console.log(JSON.stringify(out, null, 1));
  await ctx.close(); await br.close();
})().catch(e => { console.error('FALLO', e); process.exit(1); });
