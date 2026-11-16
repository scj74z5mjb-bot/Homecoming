// Punto 4: dos pestañas de la misma app (mismo localStorage). En A se agrega una deuda; en B (abierta antes) se toca «Ya pagué».
// ¿B pisa lo de A sin avisar? Luego al revés: en A «Borrar todo», en B cambiar el tema: ¿vuelven los datos borrados?
const L = require('./lib.cjs'); const fs = require('fs'); const W = __dirname;
const espia = () => { window.__avisos = []; const go = () => { const t = document.getElementById('toast'); if (!t) return setTimeout(go, 50);
  new MutationObserver(() => { if (t.classList.contains('on')) { const x = t.textContent; if (window.__avisos[window.__avisos.length - 1] !== x) window.__avisos.push(x); } }).observe(t, { attributes: true, childList: true, subtree: true, characterData: true }); };
  document.addEventListener('DOMContentLoaded', go); };
const leer = pg => pg.evaluate(k => { const j = JSON.parse(localStorage.getItem(k) || 'null'); return j ? { debts: j.debts.map(d => d.name), payments: j.payments.length, theme: j.theme, onboarded: j.onboarded } : null; }, L.KEY);
(async () => { const br = await L.chromium.launch(); const out = {};
  const { ctx, pg: A, errs } = await L.nuevo(br); await A.addInitScript(espia); await L.sembrar(A, 'cards');
  const B = await ctx.newPage(); B.on('pageerror', e => errs.push('B ' + e.message)); await B.goto(L.URL); await L.listo(B); await B.waitForTimeout(700);
  out.inicio = await leer(A);
  // A: agregar deuda con toques reales
  await A.bringToFront(); await A.click('nav [data-action=tab][data-tab=debts]'); await A.waitForTimeout(400); await A.click('#view [data-action=edit][data-id=""]'); await A.waitForTimeout(600);
  await A.fill('#dName', 'Préstamo de A'); await A.fill('#dBal', '300000'); if (await A.$('#dApr')) await A.fill('#dApr', '24'); await A.fill('#dMin', '20000'); if (await A.$('#dDue')) await A.fill('#dDue', '10');
  await A.click('#sheet.open [data-action=debt-save]'); await A.waitForTimeout(900);
  out.trasA = await leer(A);
  // B (vieja): Ya pagué
  await B.bringToFront(); await B.evaluate(() => document.dispatchEvent(new Event('visibilitychange'))); await B.waitForTimeout(300);
  out.BveLaDeudaDeA = await B.evaluate(() => S.debts.some(d => d.name === 'Préstamo de A'));
  await B.click('#view .pila [data-action=pay] >> nth=0'); await B.waitForTimeout(600); await B.click('#sheet.open [data-action=pay-confirm]'); await B.waitForTimeout(1200);
  out.avisosB = await B.evaluate(() => window.__avisos || []);
  out.trasB = await leer(A);
  await L.recargar(A); out.Arecargada = await A.evaluate(() => ({ debts: S.debts.map(d => d.name), payments: S.payments.length }));
  out.seperdioLaDeudaDeA = !out.Arecargada.debts.includes('Préstamo de A');
  // Caso 2: A borra todo; B cambia el tema
  await A.click('[data-action=settings]').catch(() => {}); await A.waitForTimeout(500);
  const borro = await A.evaluate(() => { const b = document.querySelector('[data-action=reset]'); if (b) { b.click(); return true; } return false; });
  if (!borro) { // la fila puede estar dentro de «Más ›»
    await A.evaluate(() => { const m = [...document.querySelectorAll('[data-action]')].find(e => /Más|More/.test(e.textContent) && /set|more|mas/.test(e.dataset.action)); if (m) m.click(); }); await A.waitForTimeout(500);
    await A.evaluate(() => { const b = document.querySelector('[data-action=reset]'); if (b) b.click(); }); }
  await A.waitForTimeout(500); await A.click('#confirmYes').catch(() => {}); await A.waitForTimeout(800);
  out.trasBorrarEnA = await leer(A);
  await B.bringToFront(); await L.cambiarTema(B); await B.waitForTimeout(700);
  out.trasTemaEnB = await leer(A);
  await L.recargar(A); out.Arecargada2 = await A.evaluate(() => ({ onboarded: S.onboarded, debts: S.debts.length, payments: S.payments.length }));
  out.volvieronLosDatosBorrados = out.Arecargada2.onboarded === true && out.Arecargada2.debts > 0;
  out.errores = errs;
  console.log(JSON.stringify(out, null, 1)); fs.writeFileSync(W + '/dospestanas.json', JSON.stringify(out, null, 1)); await ctx.close(); await br.close(); })();
