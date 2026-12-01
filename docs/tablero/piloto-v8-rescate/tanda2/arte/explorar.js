// Exploración: qué data-action hay en cada pestaña de la 7.114 con el ejemplo «base», y qué dibujos cuenta textos-lib.
const { chromium } = require('playwright'); const L = require('../../lib'); const T = require('../../textos-lib');
(async () => { const br = await chromium.launch(); const [ctx, pg] = await L.nuevo(br, 440, 956); await L.estado(pg, 'base', 'light'); await L.maqueta(pg, null);
  for (const tab of ['today', 'debts', 'savings', 'progress']) { await pg.click(`nav [data-action=tab][data-tab=${tab}]`); await pg.waitForTimeout(1300);
    const acts = await pg.evaluate(() => [...document.querySelectorAll('#view [data-action]')].map(e => e.dataset.action + (e.dataset.id ? '#' + e.dataset.id : '') + ' «' + e.innerText.replace(/\s+/g, ' ').trim().slice(0, 50) + '»'));
    const dib = (await T.visibles(pg, 'body')).filter(x => x.startsWith('dibujo'));
    console.log('==', tab, '\n ', acts.join('\n  '), '\n  DIBUJOS:', JSON.stringify(dib)); }
  await br.close(); })();
