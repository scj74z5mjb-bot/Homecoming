// spec 6v8.49 punto 8 · respaldo escondido hasta que todo esté.
const { chromium } = require('playwright');
const { copiaMutante, cargar, ajustes, resultado } = require('./comun.cjs');

(async () => {
  const mut = copiaMutante('interruptor', `
    const shSettingsSinMutante = window.shSettings;
    window.shSettings = function(...args) {
      const r = shSettingsSinMutante.apply(this, args);
      const b = document.createElement('button');
      b.dataset.action = 'sync-sheet';
      b.textContent = 'Tu respaldo';
      document.getElementById('view').appendChild(b);
      return r;
    };
  `);
  const br = await chromium.launch({ executablePath: process.env.CHROME });
  let bien = 0, total = 0;
  const mal = [];
  try {
    for (const lang of ['es', 'en']) for (const w of [440, 390, 320]) for (const theme of ['light', 'dark']) {
      const ctx = await br.newContext({ viewport: { width: w, height: 900 }, serviceWorkers: 'block' });
      const pg = await ctx.newPage();
      if (process.env.COMPLETO) await pg.addInitScript(() => { window.HC_RESPALDO = true; });
      await cargar(pg, mut.app, { lang, theme });
      await ajustes(pg);
      const n = await pg.locator('#view [data-action=sync-sheet]:visible').count();
      const esperado = process.env.COMPLETO ? 1 : 0;
      total++;
      if (n === esperado) bien++;
      else mal.push(`${lang}/${w}/${theme}: ${n} entradas visibles; se esperaban ${esperado}`);
      await ctx.close();
    }
  } finally {
    await br.close();
    mut.limpiar();
  }
  resultado(bien, total, 'Respaldo49 interruptor', mal);
})().catch(e => { console.error(e); process.exit(1); });
