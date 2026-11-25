// spec 6v8.49 punto 6 · Lo que viene cambia cuando se prende el respaldo.
const { chromium } = require('playwright');
const { copiaMutante, cargar, ajustes, resultado } = require('./comun.cjs');

(async () => {
  const mut = copiaMutante('viene', `
    document.addEventListener('click', () => setTimeout(() => {
      const li = document.querySelector('#viene48-list li[data-k=pp_v_resp]');
      if (li) li.remove();
    }, 0));
  `);
  const br = await chromium.launch({ executablePath: process.env.CHROME });
  let bien = 0, total = 0;
  const mal = [];
  try {
    for (const lang of ['es', 'en']) {
      const pg = await br.newPage();
      if (process.env.COMPLETO) await pg.addInitScript(() => { window.HC_RESPALDO = true; });
      await cargar(pg, mut.app, { lang });
      await ajustes(pg);
      await pg.locator('#viene48 .viene48-b').click();
      await pg.waitForTimeout(100);
      const keys = await pg.locator('#viene48-list li').evaluateAll(es => es.map(e => e.dataset.k));
      const esperado = process.env.COMPLETO ? ['pp_v_tel', 'pp_v_par'] : ['pp_v_resp', 'pp_v_tel', 'pp_v_par'];
      total++;
      if (JSON.stringify(keys) === JSON.stringify(esperado)) bien++;
      else mal.push(`${lang}: ${keys} ≠ ${esperado}`);
      await pg.close();
    }
  } finally {
    await br.close();
    mut.limpiar();
  }
  resultado(bien, total, 'Respaldo49 Lo que viene', mal);
})().catch(e => { console.error(e); process.exit(1); });
