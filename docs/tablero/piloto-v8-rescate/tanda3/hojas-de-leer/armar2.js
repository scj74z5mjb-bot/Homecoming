// Tanda 3b · capturas de la hoja de una deuda («saldo arriba») y de «Por quincena» (sin cajas), y su ALTO antes y después.
// Versiones: antes = 7.114 · despues-viejo = Vidrio + leer.css (tanda 3) · despues = Vidrio + leer.css + leer-deuda.css + leer-quincena.css + leer-deuda.js.
// A 440, 390, 360 y 320, día y noche; la deuda en sus 4 estados (base, largo, muchos, vacia), la quincena con el PRO.
// Dos fotos por caso: la pantalla, y el ALTO COMPLETO (la ventana se estira al alto de la hoja para que se vea el historial entero).
// Alto de la hoja = scrollHeight de #sheetBody. Sale con 1 si «Por quincena» queda más alta que «despues-viejo» en algún ancho o tema.
// Uso: HC_PUERTO=8129 bash ./con-servidor-p.sh node tanda3/hojas-de-leer/armar2.js   → $HC_SCRATCH/leer-tmp/capturas2/{deuda2,quincena2}/ y datos/altos2.json
//   FALLA=1 FALLA_CSS=falla2.css carga la falla a propósito en «despues» · ANCHOS=320 · SOLO=deuda
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'); const C = require('./comun');
const ANCHOS = (process.env.ANCHOS || '440,390,360,320').split(',').map(Number); const VS = { antes: 'app', 'despues-viejo': 'leer', despues: 'deuda2' };
const CASOS = [['deuda', 'base'], ['deuda', 'largo'], ['deuda', 'muchos'], ['deuda', 'vacia'], ['quincena', 'pro']].filter(([h]) => !process.env.SOLO || h === process.env.SOLO);
const OUT = path.join(process.env.HC_SCRATCH, 'leer-tmp', 'capturas2'); const altos = {}; const mal = [];
(async () => { const br = await chromium.launch();
  for (const [nv, v] of Object.entries(VS)) for (const [h, g] of CASOS) for (const w of ANCHOS) for (const th of ['light', 'dark']) {
    const keepF = process.env.FALLA; if (nv !== 'despues') delete process.env.FALLA; // la falla solo en «despues»
    const [ctx, pg] = await C.nuevo(br, w, th, g); await C.maqueta(pg, v); if (keepF) process.env.FALLA = keepF;
    if (!(await C.abrirHoja(pg, h))) { mal.push(`${nv} ${h} ${g} ${w}: no abrió`); await ctx.close(); continue; }
    const d = path.join(OUT, h + '2'); fs.mkdirSync(d, { recursive: true }); const k = `${h}-${g}-${w}-${C.tn(th)}`;
    await pg.screenshot({ path: path.join(d, `${nv}-${k}.png`) });
    const alto = await pg.evaluate(() => { const b = document.querySelector('#sheet.open #sheetBody'); const s = document.querySelector('#sheet.open'); return { cuerpo: b.scrollHeight, hoja: s.scrollHeight }; });
    (altos[k] = altos[k] || {})[nv] = alto.cuerpo;
    // alto completo: la ventana se estira al alto de la hoja (+ lo que hay arriba de ella si sube desde abajo)
    const top = await pg.evaluate(() => Math.max(0, document.querySelector('#sheet.open').getBoundingClientRect().top));
    await pg.setViewportSize({ width: w, height: Math.max(C.ALTO[w], Math.ceil(alto.hoja + top + 2)) }); await pg.waitForTimeout(600);
    await pg.screenshot({ path: path.join(d, `${nv}-${k}-completa.png`) });
    await ctx.close(); }
  await br.close();
  for (const [k, a] of Object.entries(altos)) { if (k.startsWith('quincena') && a.despues > a['despues-viejo']) mal.push(`${k}: «Por quincena» más alta: ${a.despues} > ${a['despues-viejo']} px`); console.log(k.padEnd(28), JSON.stringify(a)); }
  fs.writeFileSync(path.join(C.B, 'datos', 'altos2' + (process.env.FALLA ? '-falla' : '') + '.json'), JSON.stringify(altos, null, 1));
  if (mal.length) { console.log('FALLA\n' + mal.join('\n')); process.exitCode = 1; } else console.log('PASA'); })();
