// F · con el almacenamiento lleno, «Descargar respaldo» (Ajustes → Tus datos): ¿baja el archivo? ¿qué aviso ve la persona?
// Control: lo mismo con espacio libre.
const L = require('./f-lib.cjs'), fs = require('fs');
(async () => { const s = await L.server(); const br = await L.chromium.launch();
  for (const caso of ['con espacio', 'lleno']) {
    const ctx = await br.newContext({ viewport: { width: 390, height: 844 }, serviceWorkers: 'block', acceptDownloads: true, hasTouch: true }); const err = []; const pg = await L.pagina(ctx, s.url, err);
    await pg.evaluate(() => { loadDemo('base'); delete S.demo; delete S.demoSig; S.toured = true; S.nameAsked = true; S.bkAt = '2026-10-01'; save(true); }); await pg.reload(); await L.listo(pg); await pg.waitForTimeout(600);
    await pg.click('[data-action=settings]'); await pg.waitForTimeout(800); await pg.click('#view .aj-grupo[data-g=datos] .aj-rot button'); await pg.waitForTimeout(500);
    if (caso === 'lleno') await pg.evaluate(() => { let lo = 0, hi = 1 << 24; while (lo < hi) { const m = (lo + hi + 1) >> 1; try { localStorage.setItem('relleno', '₡'.repeat(m)); lo = m; } catch (e) { hi = m - 1; } } });
    const avisos = []; await pg.exposeFunction('__av', x => avisos.push(x));
    await pg.evaluate(() => { const e = document.getElementById('toast'); new MutationObserver(() => { if (e.classList.contains('on')) window.__av(e.textContent.trim()); }).observe(e, { attributes: true, childList: true, subtree: true, characterData: true }); });
    const [dl] = await Promise.all([pg.waitForEvent('download', { timeout: 10000 }).catch(() => null), pg.click('#view [data-action=backup]')]); await pg.waitForTimeout(2500);
    let bytes = 0; if (dl) { const p = L.SCR + '/descargas/lleno-' + caso.replace(' ', '-') + '.json'; await dl.saveAs(p); bytes = fs.statSync(p).size; }
    const fin = await pg.evaluate(() => document.getElementById('toast').textContent.trim());
    console.log(caso, '| bajó el archivo:', !!dl, bytes + ' bytes', '| avisos que salieron:', JSON.stringify([...new Set(avisos)]), '| aviso al final:', fin, '| err', err.length); await ctx.close(); }
  await br.close(); await s.close(); })().catch(e => { console.error('FALLA', e); process.exit(1); });
