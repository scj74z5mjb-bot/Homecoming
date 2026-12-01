// Exploración 2: abre cada acción de cada pestaña (7.114, «base», 440 de día) y lista los dibujos y las acciones de la hoja que sale.
const { chromium } = require('playwright'); const L = require('../../lib'); const T = require('../../textos-lib');
(async () => { const br = await chromium.launch();
  for (const tab of ['today', 'debts', 'savings', 'progress']) {
    const [c0, p0] = await L.nuevo(br, 440, 956); await L.estado(p0, 'base', 'light'); await p0.click(`nav [data-action=tab][data-tab=${tab}]`); await p0.waitForTimeout(1200);
    const n = await p0.evaluate(() => document.querySelectorAll('#view [data-action]').length); await c0.close();
    for (let i = 0; i < n; i++) { const [ctx, pg] = await L.nuevo(br, 440, 956); await L.estado(pg, 'base', 'light'); await L.maqueta(pg, null); await pg.click(`nav [data-action=tab][data-tab=${tab}]`); await pg.waitForTimeout(1200);
      const a = await pg.evaluate(i => { const e = document.querySelectorAll('#view [data-action]')[i]; const r = e.dataset.action + ' «' + e.innerText.replace(/\s+/g, ' ').trim().slice(0, 30) + '»'; if (['tab', 'tour', 'fund'].includes(e.dataset.action)) return null; e.click(); return r; }, i);
      if (!a) { await ctx.close(); continue; } await pg.waitForTimeout(1600);
      const info = await pg.evaluate(() => { const s = document.querySelector('#sheet.open'); if (!s) return null; const h = s.querySelector('h3,h1'); return { full: s.classList.contains('full'), titulo: h && h.innerText.trim().slice(0, 50), acts: [...s.querySelectorAll('[data-action]')].map(e => e.dataset.action + '«' + e.innerText.replace(/\s+/g, ' ').trim().slice(0, 25) + '»').join(' · ') }; });
      const dib = (await T.visibles(pg, 'body')).filter(x => x.startsWith('dibujo'));
      console.log(tab, '|', a, '→', JSON.stringify(info), '| DIBUJOS', JSON.stringify(dib)); await ctx.close(); } }
  await br.close(); })();
