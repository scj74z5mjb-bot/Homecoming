// Pedido del hilo de diseño (12 nov): tres formas de la confirmación, con la maqueta final de la v8.
//  «Confirmación crema, encima (como hoy)» · «Confirmación oscura, encima» (confirm-oscura.css) · «Confirmación dentro de la hoja» (dentro.js)
// Dos superficies: sobre la hoja de un gasto del año (Tu plata › Gastos del año › Marchamo) y sobre una pestaña sin hoja (Hoy).
// La pregunta es la de la app, abierta desde el código: ask(t('remove_confirm',{name:'Marchamo'}), t('remove_short'), true).
// OJO: en la 7.114 «Quitar de mi plan» de un gasto del año NO pregunta (quita en el acto); es el caso que pidió el hilo de diseño para ver la pieza.
// Sobre una pestaña no hay hoja: «dentro de la hoja» no aplica y no se dibuja.
// Guarda capturas y cajas (texto, botones, confirmación) en conf/ y mide el contraste con conf-contraste.py.
// Uso (con el servidor ya levantado o con con-servidor-p.sh): HC_PUERTO=8125 node tanda2/hojas-sobre-hojas/confirmaciones.js
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const M = require('./motor'); const OUT = path.join(__dirname, 'conf'); fs.mkdirSync(OUT, { recursive: true });
const OPC = { crema: 'Confirmación crema, encima (como hoy)', oscura: 'Confirmación oscura, encima', dentro: 'Confirmación dentro de la hoja' };
const SUP = {
  hoja: async pg => { await pg.click('nav [data-action=tab][data-tab=savings]'); await M.quieto(pg); await pg.click('#view [data-action=yr-list]'); await M.quieto(pg); await pg.click('#sheet.open [data-action=yearly-view][data-id=y1]'); await M.quieto(pg); },
  pestana: async pg => { await M.quieto(pg); },
};
(async () => { const br = await chromium.launch(); const res = {}; let mal = 0;
  for (const [w, h] of [[440, 956], [320, 568]]) for (const th of ['light', 'dark']) for (const sup of Object.keys(SUP)) for (const op of Object.keys(OPC)) {
    if (sup === 'pestana' && op === 'dentro') continue;
    const k = `${sup}-${op}-${w}-${th === 'light' ? 'dia' : 'noche'}`;
    const [ctx, pg] = await M.abrir(br, w, h, th, op === 'dentro' ? 'sin' : 'hoy');
    if (op === 'oscura') { await pg.addStyleTag({ content: fs.readFileSync(path.join(__dirname, 'confirm-oscura.css'), 'utf8') }); await pg.evaluate(() => { document.documentElement.dataset.confirm = 'oscura'; }); }
    if (op === 'dentro') await pg.evaluate(() => { window.__hsDentroAlFinal = true; });
    // en «dentro», Marchamo es pantalla (yv está en SUMAR); para ver la pieza sobre la misma hoja que las otras dos, se saca yv de PANT solo en esta lámina
    if (op === 'dentro') await pg.evaluate(() => { const i = PANT.indexOf('yv'); if (i >= 0) PANT.splice(i, 1); });
    await SUP[sup](pg);
    await pg.evaluate(() => { ask(t('remove_confirm', { name: 'Marchamo' }), t('remove_short'), true); }); await pg.waitForTimeout(900);
    // sin el anillo de foco del teclado sobre «Cancelar» (la app lo enfoca a los 50 ms; con el dedo no se ve): las capturas y el contraste miden el botón, no el anillo
    await pg.evaluate(() => { if (document.activeElement) document.activeElement.blur(); }); await pg.waitForTimeout(150);
    const g = await pg.evaluate(() => { const c = $('confirm'), R = e => { const r = e.getBoundingClientRect(); return { x: r.left, y: r.top, w: r.width, h: r.height }; };
      const cs = e => getComputedStyle(e); const rgb = s => (s.match(/[\d.]+/g) || []).map(Number);
      return { vw: innerWidth, conf: R(c), dentro: c.classList.contains('hs-dentro'), texto: { ...R($('confirmText')), c: rgb(cs($('confirmText')).color), t: $('confirmText').textContent },
        no: { ...R($('confirmNo')), c: rgb(cs($('confirmNo')).color), bg: cs($('confirmNo')).backgroundColor, borde: cs($('confirmNo')).borderTopColor, t: $('confirmNo').textContent },
        si: { ...R($('confirmYes')), c: rgb(cs($('confirmYes')).color), bg: cs($('confirmYes')).backgroundColor, t: $('confirmYes').textContent },
        fondoConf: cs(c).backgroundColor, radio: cs(c).borderRadius, hoja: sheetOpen() };
    });
    const rv = await M.revisar(pg);
    await pg.screenshot({ path: path.join(OUT, k + '.png') }); fs.writeFileSync(path.join(OUT, k + '.json'), JSON.stringify(g));
    res[k] = { opcion: OPC[op], g, revision: [rv.fuera.length, rv.cortado.length, rv.encima.length], errores: pg._err };
    if (rv.fuera.length + rv.cortado.length + rv.encima.length || pg._err.length) { mal++; console.log('MAL', k, JSON.stringify(rv), pg._err); }
    console.log(k, g.fondoConf, g.radio, 'dentro', g.dentro); await ctx.close(); }
  fs.writeFileSync(path.join(OUT, 'confirmaciones.json'), JSON.stringify(res, null, 1)); await br.close(); if (mal) process.exit(1); })();
