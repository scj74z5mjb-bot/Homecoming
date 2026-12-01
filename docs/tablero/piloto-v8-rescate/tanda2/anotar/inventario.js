// Inventario: cada botón de cada pestaña (7.114 sin maqueta, ejemplo «base» y otros), con data-action y texto. Solo lee.
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const L = require('../../lib');
(async () => {
  const br = await chromium.launch(); const out = {};
  for (const st of (process.env.ESTADOS || 'base').split(',')) {
    const [ctx, pg] = await L.nuevo(br, 390, 844); await L.estado(pg, st, 'light');
    await pg.evaluate(() => { S.tips = { today: true, debts: true, money: true, progress: true }; save(true); });
    out[st] = {};
    for (const tb of ['today', 'debts', 'savings', 'progress']) {
      await pg.evaluate(t => document.querySelector(`nav [data-action=tab][data-tab=${t}]`).click(), tb); await pg.waitForTimeout(1500);
      out[st][tb] = await pg.evaluate(() => [...document.querySelectorAll('#view [data-action]')].map(b => [b.dataset.action, b.dataset.k || b.dataset.id || '', b.innerText.replace(/\s+/g, ' ').trim().slice(0, 60)]));
    }
    out[st].demo = await pg.evaluate(() => S.demo); out[st].pro = await pg.evaluate(() => typeof S.pro !== 'undefined' ? S.pro : null);
    await ctx.close();
  }
  fs.writeFileSync(path.join(__dirname, 'datos', 'inventario-botones.json'), JSON.stringify(out, null, 1));
  for (const st in out) for (const tb in out[st]) if (Array.isArray(out[st][tb])) console.log(st, tb, JSON.stringify(out[st][tb]));
  await br.close();
})();
