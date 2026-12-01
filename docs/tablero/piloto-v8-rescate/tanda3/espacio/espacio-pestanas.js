// «Todo con su espacio» en las 4 pestañas aprobadas (Vidrio, con el acceso «Anotar») y en la barra de pestañas. Usa ../../espacio-lib.js. Solo mide.
// Uso (desde v8-piloto/): HC_PUERTO=8126 bash ./con-servidor-p.sh node tanda3/espacio/espacio-pestanas.js
//   ANCHOS=320,440 · TEMAS=light,dark · ESTADOS=normal,largo · MIN=8 · SALIDA=<json>
// Sale con 1 si hay un par a menos de MIN px que no esté en PERMITIDO (cada permiso con su razón).
const { chromium } = require('playwright'); const fs = require('fs'); const C = require('../../tanda2/anotar/comun'); const { pegados } = require('../../espacio-lib');
const MIN = +(process.env.MIN || 8); const ANCHOS = C.ANCHOS.filter(a => !process.env.ANCHOS || process.env.ANCHOS.split(',').map(Number).includes(a[0]));
const TEMAS = (process.env.TEMAS || 'light,dark').split(','); const ESTADOS = (process.env.ESTADOS || 'normal,largo').split(',');
const RAICES = ['#view', 'nav.tabs'];
const PERMITIDO = [];
(async () => { const br = await chromium.launch(); const todo = {}; let casos = 0;
  for (const st of ESTADOS) for (const [w, h] of ANCHOS) for (const th of TEMAS) {
    const [ctx, pg] = await C.abrir(br, w, h, th, 'anotar', st);
    const tabs = await pg.evaluate(() => [...document.querySelectorAll('nav.tabs .tab')].map(b => b.dataset.tab));
    for (const tab of tabs) { await pg.click(`nav.tabs .tab[data-tab=${tab}]`); await pg.waitForTimeout(900);
      for (const raiz of RAICES) { const r = await pg.evaluate(pegados, { raiz, min: MIN }); casos++;
        for (const p of r.pares) { const k = `${tab} · ${raiz} · ${p.a} | ${p.b} · ${p.eje} · ${p.clase}`; const o = todo[k] || (todo[k] = { tab, raiz, a: p.a, b: p.b, eje: p.eje, clase: p.clase, tipo: p.tipo, min: p.px, max: p.px, donde: new Set() }); o.min = Math.min(o.min, p.px); o.max = Math.max(o.max, p.px); o.donde.add(`${st} ${w} ${th === 'light' ? 'día' : 'noche'}`); } } }
    await ctx.close(); }
  await br.close();
  const filas = Object.values(todo).map(o => ({ ...o, n: o.donde.size, ejemplo: [...o.donde][0], donde: [...o.donde] })).sort((x, y) => x.min - y.min);
  const mal = filas.filter(f => !PERMITIDO.some(re => re.test(f.a + ' | ' + f.b)));
  for (const f of filas) console.log(`${f.min}${f.max !== f.min ? ' a ' + f.max : ''} px · ${f.clase} · ${f.eje} · ${f.tab} ${f.raiz} · ${f.a}  |  ${f.b} · ${f.tipo} · en ${f.n} (p. ej. ${f.ejemplo})`);
  if (process.env.SALIDA) fs.writeFileSync(process.env.SALIDA, JSON.stringify({ min: MIN, casos, filas }, null, 1));
  console.log(`${casos} casos medidos · ${filas.length} pares distintos a menos de ${MIN} px · ${mal.length} sin permiso`);
  if (mal.length) { console.log('FALLA'); process.exit(1); } console.log('PASA'); })();
