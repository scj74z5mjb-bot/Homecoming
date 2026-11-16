// F · nota para B2: un «earned» que no es lista (objeto) en lo guardado. La app abre, pero Ajustes pierde «Tus datos»
// (Descargar respaldo, Restaurar, Borrar todo) y la consola dice «e.includes is not a function». Control: earned como lista.
const L = require('./f-lib.cjs');
(async () => { const s = await L.server(); const br = await L.chromium.launch();
  for (const caso of ['lista', 'objeto']) { const ctx = await br.newContext({ viewport: { width: 390, height: 844 }, serviceWorkers: 'block' }); const err = []; const pg = await L.pagina(ctx, s.url, err);
    await pg.evaluate(c => { loadDemo('base'); delete S.demo; S.toured = true; S.nameAsked = true; S.earned = c === 'lista' ? [] : {}; save(true); }, caso);
    await pg.reload(); await L.listo(pg); await pg.waitForTimeout(600); await pg.click('[data-action=settings]'); await pg.waitForTimeout(1000);
    const r = await pg.evaluate(() => ({ grupos: document.querySelectorAll('#view .aj-grupo').length, respaldo: !!document.querySelector('#view [data-action=backup]'), restaurar: !!document.querySelector('#view [data-action=restore]'), borrar: !!document.querySelector('#view [data-action=reset]') }));
    console.log('earned como', caso, JSON.stringify(r), 'errores:', JSON.stringify(err)); await ctx.close(); }
  await br.close(); await s.close(); })();
