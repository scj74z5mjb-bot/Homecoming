// Diagnóstico de t5 s1/s7: ¿por qué una pestaña libre no pasa a la versión nueva? Mira swHad/swPend/swBusy y sus partes.
// MODO=demo (datos de ejemplo) o MODO=real (S con una deuda, toured=true, sin recorrido) o MODO=bienvenida
const C = require('./comun.cjs'); const fs = require('fs');
const MODO = process.env.MODO || 'demo';
(async () => {
  await C.publicar('A'); const d = C.W + '/perfiles/t5b-' + MODO; fs.rmSync(d, { recursive: true, force: true });
  const ctx = await C.chromium.launchPersistentContext(d, { viewport: { width: 440, height: 956 }, args: ['--disable-gpu'] });
  const p = ctx.pages()[0] || await ctx.newPage(); const navs = []; p.on('load', () => navs.push(new Date().toISOString().slice(17, 23)));
  await p.goto(C.BASE, { waitUntil: 'load' }); await C.esperarSW(p);
  if (MODO === 'demo') { await p.click('[data-action=onb-demo]'); await C.dormir(800); }
  if (MODO === 'real') { await p.click('[data-action=onb-demo]'); await C.dormir(800); await p.evaluate(() => { try { if (tourI >= 0) endTour(); } catch (e) {} S.toured = true; S.tourStep = null; save(true); }); }
  if (MODO !== 'bienvenida') { await p.reload({ waitUntil: 'load' }); await C.dormir(1000); } // segunda apertura: ya controlada al cargar (swHad=true)
  const estado = () => p.evaluate(() => { const a = document.activeElement; return { marca: window.MARCA, swPend, busy: swBusy(), onb: onb(), wiz: !!wiz, setScr: !!setScr, sheet: sheetOpen(), ask: askOpen(), tourI, activo: a && a.tagName, ctrl: !!navigator.serviceWorker.controller }; }).catch(e => String(e).slice(0, 80));
  const R = { antes: await estado() };
  await p.evaluate(() => { window.__cc = 0; navigator.serviceWorker.addEventListener('controllerchange', () => window.__cc++); });
  await C.publicar('B'); await p.evaluate(() => document.dispatchEvent(new Event('visibilitychange')));
  for (let i = 0; i < 8; i++) { await C.dormir(1500); const e = await estado(); e.cc = await p.evaluate(() => window.__cc).catch(() => null); R['t' + (i + 1) * 1.5] = e; if (e.marca === 'B') break; }
  R.navegaciones = navs;
  console.log(JSON.stringify(R, null, 1)); await ctx.close(); await C.publicar('A');
})();
