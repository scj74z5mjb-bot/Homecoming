// Hojas con campos · «todo con su espacio» en las dos hojas y en todos sus estados (comprobación general de ../../espacio-lib.js).
// Uso: HC_PUERTO=8123 bash ./con-servidor-p.sh node tanda1/hojas-con-campos/espacio-todo.js
//   SIN_ARREGLO=1 quita el arreglo del 13 nov (para ver fallar) · VER=campos-sin-dibujo (por omisión) · ANCHOS=320,390,440 · TEMAS=light,dark · MIN=8 · SALIDA=<archivo json>
// Sale con 1 si hay un par a menos de MIN px que no esté en PERMITIDO.
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'); const C = require('./comun'); const { pegados } = require('../../espacio-lib');
const VER = process.env.VER || 'campos-sin-dibujo', MIN = +(process.env.MIN || 8);
const ANCHOS = (process.env.ANCHOS ? process.env.ANCHOS.split(',').map(Number) : C.ANCHOS.map(x => x[0])); const TEMAS = (process.env.TEMAS || 'light,dark').split(',');
const PERMITIDO = []; // expresiones regulares sobre «a | b»; cada una con su razón al lado
(async () => { const br = await chromium.launch(); const todo = {}; let casos = 0;
  for (const hoja of Object.keys(C.HOJAS)) for (const est of [...Object.keys(C.ESTADOS), ...(hoja === 'pago' ? ['cambiar'] : [])]) for (const w of ANCHOS) for (const th of TEMAS) {
    // «cambiar» = «Ya pagué» con «Cambiar intereses o fecha» abierto (no está en los estados de comun.js)
    let ctx, pg; try { [ctx, pg] = await C.abrir(br, VER, hoja, est === 'cambiar' ? 'abre' : est, w, th); if (est === 'cambiar') { await pg.click('#sheet.open details.yp-more summary'); await pg.waitForTimeout(500); if (!(await pg.evaluate(() => document.querySelector('#sheet.open details.yp-more').open))) throw new Error('no abrió «Cambiar intereses o fecha»'); } } catch (e) { console.log(`NO ABRE ${hoja} ${est} ${w} ${th}: ${e.message}`); process.exitCode = 1; continue; }
    if (process.env.SIN_ARREGLO) await pg.addStyleTag({ content: '#sheet #sheetBody>h3+.yp-n{margin-top:0!important}' }); // para ver fallar: vuelve a los 4 px que vio Wil
    for (const parte of ['arriba', 'abajo']) { if (parte === 'abajo' && !(await C.bajar(pg))) break;
      const r = await pg.evaluate(pegados, { raiz: '#sheet.open', min: MIN }); casos++;
      for (const p of r.pares) { const k = `${hoja} · ${p.a} | ${p.b} · ${p.eje} · ${p.clase}`; const o = todo[k] || (todo[k] = { hoja, a: p.a, b: p.b, eje: p.eje, clase: p.clase, tipo: p.tipo, min: p.px, max: p.px, donde: new Set() }); o.min = Math.min(o.min, p.px); o.max = Math.max(o.max, p.px); o.donde.add(`${est} ${w} ${th === 'light' ? 'día' : 'noche'}`); } }
    await ctx.close(); }
  await br.close();
  const filas = Object.values(todo).map(o => ({ ...o, n: o.donde.size, ejemplo: [...o.donde][0], donde: undefined })).sort((x, y) => x.min - y.min);
  const mal = filas.filter(f => !PERMITIDO.some(re => re.test(f.a + ' | ' + f.b)));
  for (const f of filas) console.log(`${f.min}${f.max !== f.min ? ' a ' + f.max : ''} px · ${f.clase} · ${f.eje} · ${f.hoja} · ${f.a}  |  ${f.b} · ${f.tipo} · en ${f.n} (p. ej. ${f.ejemplo})`);
  if (process.env.SALIDA) fs.writeFileSync(process.env.SALIDA, JSON.stringify({ ver: VER, min: MIN, casos, filas }, null, 1));
  console.log(`${casos} casos medidos · ${filas.length} pares distintos a menos de ${MIN} px · ${mal.length} sin permiso`);
  if (mal.length) { console.log('FALLA'); process.exit(1); } console.log('PASA'); })();
