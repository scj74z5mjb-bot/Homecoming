// P: con la versión nueva pendiente (se cerró una hoja con el cursor en su campo), la persona toca la pestaña «Deudas».
// ¿Se recarga la app 0,7 s después del toque? ¿En qué pestaña queda? 3 corridas.
const C = require('./comun.cjs'); const fs = require('fs');
(async () => {
  const R = [];
  for (let i = 0; i < 3; i++) {
    await C.publicar('A'); const d = C.W + '/perfiles/t5d-' + i; fs.rmSync(d, { recursive: true, force: true });
    const ctx = await C.chromium.launchPersistentContext(d, { viewport: { width: 440, height: 956 }, args: ['--disable-gpu'] });
    const p = ctx.pages()[0]; await p.goto(C.BASE, { waitUntil: 'load' }); await C.esperarSW(p); await p.click('[data-action=onb-demo]'); await C.dormir(800);
    await p.evaluate(() => { try { if (tourI >= 0) endTour(); } catch (e) {} S.toured = true; S.tourStep = null; save(true); }); await p.reload({ waitUntil: 'load' }); await C.dormir(800);
    await p.evaluate(() => shFund('add')); await C.dormir(700);
    await C.publicar('B'); await p.evaluate(() => document.dispatchEvent(new Event('visibilitychange'))); await C.dormir(4000);
    await p.evaluate(() => closeSheet()); await C.dormir(3000);
    const pendiente = await p.evaluate(() => ({ marca: window.MARCA, swPend }));
    const boton = await p.$('[data-action=tab][data-tab=debts]'); const t0 = Date.now(); await boton.click();
    let t = null; while (Date.now() - t0 < 8000) { const m = await p.evaluate(() => typeof S !== 'undefined' && document.readyState === 'complete' ? window.MARCA : null).catch(() => null); if (m === 'B') { t = Date.now() - t0; break; } await C.dormir(100); }
    await C.dormir(500);
    R.push({ pendiente_3s_despues_de_cerrar: pendiente, recarga_tras_tocar_Deudas_ms: t, pestana_despues: await p.evaluate(() => tab).catch(() => null) });
    await ctx.close();
  }
  await C.publicar('A'); console.log(JSON.stringify({ corridas: R, mediana_ms: C.mediana(R.map(x => x.recarga_tras_tocar_Deudas_ms).filter(x => x != null)) }, null, 1));
})();
