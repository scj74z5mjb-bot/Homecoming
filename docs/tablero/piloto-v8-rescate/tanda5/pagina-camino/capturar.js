// Capturas (alto completo, 2x, 440, de día y de noche) para la página «El camino: dos cosas por decidir».
// Uso: node capturar.js   Salida: cap/*.png y cap/datos.json (orden de cada pantalla y altos en px de CSS)
const { chromium } = require('playwright'); const path = require('path'), fs = require('fs'); const C = require('./lib-camino'); const D = path.join(__dirname, 'cap');
(async () => { await C.L.servir(); const br = await chromium.launch(); const datos = {};
  const foto = async (pg, f, w) => { const h = await pg.evaluate(() => document.documentElement.scrollHeight); await pg.setViewportSize({ width: w, height: h }); await pg.waitForTimeout(350); await pg.screenshot({ path: path.join(D, f) }); const c = await pg.evaluate(() => { const r = (document.querySelector('#view #planCard') || document.querySelector('#tuLista')).getBoundingClientRect(); return [Math.round(r.top + scrollY), Math.round(r.bottom + scrollY)]; }); await pg.setViewportSize({ width: w, height: 956 }); await pg.waitForTimeout(150); return { h, caja: c }; };
  for (const [th, T] of [['light', 'dia'], ['dark', 'noche']]) for (const w of th === 'light' ? [440, 320] : [440]) {
    const [ctx, pg] = await C.L.nuevo(br, w, 956); await C.E.capa(pg);
    // 1 · el orden
    await C.dosOrdenes(pg, th);
    datos['lista-' + w + '-' + T] = await pg.evaluate(() => { const T = tlData(); return { lista: T.live.map(x => [x.d.name, x.m]), camino: wiOrder().map(i => S.debts[i].name), va: moreTo(S.debts, S.budget, S.method).map(i => S.debts[i].name), pago: S.budget, metodo: S.method }; });
    await pg.evaluate(() => { delete document.documentElement.dataset.reac; document.querySelector('nav [data-action=tab][data-tab=progress]').click(); }); await pg.waitForTimeout(900);
    const caja = await pg.evaluate(() => { const r = document.querySelector('#tuLista').getBoundingClientRect(); return { y: r.top + scrollY, h: r.height }; });
    datos['progreso-' + w + '-' + T] = { alto: await foto(pg, `progreso-${w}-${T}.png`, w), tuLista: caja };
    for (const [o, n] of [[null, 'plan'], ['lista', 'lista']]) { await C.camino(pg, o, false); datos[`orden-${n}-${w}-${T}`] = { alto: await foto(pg, `orden-${n}-${w}-${T}.png`, w), paradas: await C.paradas(pg) }; }
    // 2 · el plegado, con ocho deudas, en el orden del plan (el que Wil votó; en este ejemplo coincide con el de «Tu lista»)
    await C.ochoReal(pg, th);
    await C.camino(pg, null, false); datos[`ocho-entero-${w}-${T}`] = { alto: await foto(pg, `ocho-entero-${w}-${T}.png`, w), paradas: await C.paradas(pg) };
    await C.camino(pg, null, true); datos[`ocho-plegado-${w}-${T}`] = { alto: await foto(pg, `ocho-plegado-${w}-${T}.png`, w), paradas: await C.paradas(pg), frase: await pg.evaluate(() => document.querySelector('#view .rc-pliegue span').textContent) };
    await pg.evaluate(() => document.querySelector('#view .rc-pliegue').click()); await pg.waitForTimeout(400);
    datos[`ocho-abierto-${w}-${T}`] = { alto: await foto(pg, `ocho-abierto-${w}-${T}.png`, w), paradas: await C.paradas(pg) };
    if (pg._err.length) console.log('ERRORES', w, th, pg._err); await ctx.close(); }
  await br.close(); C.L.cerrar(); fs.writeFileSync(path.join(D, 'datos.json'), JSON.stringify(datos, null, 1));
  for (const k in datos) console.log(k, JSON.stringify(datos[k]).slice(0, 420)); })();
