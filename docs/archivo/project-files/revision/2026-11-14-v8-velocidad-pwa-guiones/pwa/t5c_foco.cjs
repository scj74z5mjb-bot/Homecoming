// P: después de cerrar una hoja con campo, ¿queda el cursor (activeElement) en el campo escondido? Si queda, swBusy() sigue en true y la versión nueva no se aplica.
// Cierra «Agregué a mi ahorro» de tres formas: closeSheet() (lo que llaman guardar/arrastrar), el botón X (click real) y Escape. Una pestaña, versión B publicada antes.
const C = require('./comun.cjs'); const fs = require('fs');
(async () => {
  const R = {};
  for (const forma of ['closeSheet', 'boton_x', 'escape', 'guardar']) {
    await C.publicar('A'); const d = C.W + '/perfiles/t5c-' + forma; fs.rmSync(d, { recursive: true, force: true });
    const ctx = await C.chromium.launchPersistentContext(d, { viewport: { width: 440, height: 956 }, args: ['--disable-gpu'] });
    const p = ctx.pages()[0]; await p.goto(C.BASE, { waitUntil: 'load' }); await C.esperarSW(p); await p.click('[data-action=onb-demo]'); await C.dormir(800);
    await p.evaluate(() => { try { if (tourI >= 0) endTour(); } catch (e) {} S.toured = true; S.tourStep = null; save(true); }); await p.reload({ waitUntil: 'load' }); await C.dormir(800);
    await p.evaluate(() => shFund('add')); await C.dormir(700);
    const campo = await p.evaluate(() => { const a = document.activeElement; return a && a.tagName + '#' + a.id; });
    if (forma === 'guardar') await p.keyboard.type('5000');
    await C.publicar('B'); await p.evaluate(() => document.dispatchEvent(new Event('visibilitychange'))); await C.dormir(5000);
    const antes = await p.evaluate(() => ({ marca: window.MARCA, swPend }));
    if (forma === 'closeSheet') await p.evaluate(() => closeSheet());
    if (forma === 'boton_x') { const x = await p.$('#sheet .sh-x, #sheet [data-action=close], #sheet button[aria-label]'); R[forma + '_boton'] = x ? await x.evaluate(e => e.outerHTML.slice(0, 120)) : 'no hay'; if (x) await x.click(); }
    if (forma === 'escape') await p.keyboard.press('Escape');
    if (forma === 'guardar') { const g = await p.$('#sheet [data-action=fund-save]'); if (g) await g.click(); }
    await C.dormir(400);
    const despues = await p.evaluate(() => { const a = document.activeElement; return { sheet: sheetOpen(), activo: a && a.tagName + '#' + a.id, dentro_de_la_hoja: !!a && document.getElementById('sheet').contains(a), busy: swBusy() }; }).catch(e => 'recargando');
    let t = null; const t0 = Date.now(); while (Date.now() - t0 < 8000) { const m = await p.evaluate(() => typeof S !== 'undefined' && document.readyState === 'complete' ? window.MARCA : null).catch(() => null); if (m === 'B') { t = Date.now() - t0; break; } await C.dormir(200); }
    R[forma] = { campo_con_cursor_al_abrir: campo, antes, despues_de_cerrar: despues, paso_a_B_ms: t };
    await ctx.close();
  }
  await C.publicar('A'); console.log(JSON.stringify(R, null, 1));
})();
