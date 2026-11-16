// Sonda: carga cada conjunto y confirma que la app lo acepta (no vuelve a la bienvenida, hay cifras), lista lo que se puede tocar por pestaña.
// Uso: node sonda.cjs
const L = require('./lib.cjs');
(async () => {
  const b = await L.launch();
  for (const set of ['vacio', 'normal', 'pesado']) {
    const { page, errs, ctx } = await L.newPage(b);
    await L.seed(page, set); const t = await L.openApp(page); await page.waitForTimeout(1500);
    const info = await page.evaluate(() => {
      const r = { onboarded: S.onboarded, debts: S.debts.length, pays: S.payments.length, gastos: S.pro && S.pro.g ? S.pro.g.length : 0, earned: S.earned ? Object.keys(S.earned).length : 0,
        lsChars: (localStorage.getItem('homecoming.v7.proto') || '').length, view: document.getElementById('view').innerText.slice(0, 160).replace(/\s+/g, ' '), acts: {} };
      return r;
    });
    const acts = {};
    if (info.onboarded) for (const tb of ['today', 'debts', 'savings', 'progress']) {
      await page.click(`nav .tab[data-tab=${tb}]`); await page.waitForTimeout(400);
      acts[tb] = await page.evaluate(() => [...new Set([...document.querySelectorAll('#view [data-action]')].map(e => e.dataset.action + (e.dataset.l ? ':' + e.dataset.l : '')))].join(' '));
    }
    console.log(set, JSON.stringify(t), JSON.stringify(info), '\n', JSON.stringify(acts, null, 1), '\nerrores:', errs);
    await ctx.close();
  }
  await b.close();
})();
