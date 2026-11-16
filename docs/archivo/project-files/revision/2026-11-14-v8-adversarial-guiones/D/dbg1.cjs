const { abrir, ESTADO } = require('./lib.cjs');
(async () => { const { br, pg, errores, ir } = await abrir(); await ir();
  const st = async (m) => console.log(m, JSON.stringify(await pg.evaluate(() => ({ step: onb() ? onbStep : 'no', lang: S.lang, k: Object.keys(localStorage), onbk: localStorage.getItem('homecoming.v7.proto.onb'), act: [...document.querySelectorAll('#view [data-action]')].map(e => e.dataset.action + (e.dataset.l || '')).join(',') }))));
  await st('inicio');
  await pg.evaluate(() => localStorage.clear()); await pg.reload(); await pg.waitForTimeout(1500); await st('tras clear+reload');
  console.log(errores); await br.close(); })();
