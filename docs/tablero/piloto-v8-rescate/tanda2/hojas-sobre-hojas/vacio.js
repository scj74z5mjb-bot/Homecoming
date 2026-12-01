// ¿Dónde queda peor? Mide, con la maqueta final y la regla puesta (columna «sin»), cuánto de la pantalla llena lo que hay adentro de las tres hojas que pasarían a pantalla
// (yv, ahorrar, bg), y lo compara con pantallas que ya existen. «Lleno» = de arriba de la pantalla al borde de abajo de lo último que se ve, ÷ alto de la ventana.
// También cuenta los botones que dicen «Atrás» (el de la barra y uno propio de la hoja).  Uso: HC_PUERTO=8125 bash ./con-servidor-p.sh node tanda2/hojas-sobre-hojas/vacio.js
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'); const M = require('./motor');
const CASOS = {
  'Marchamo (yv) · pasaría a pantalla': { tab: 'savings', abrir: async pg => { await pg.click('#view [data-action=yr-list]'); await M.quieto(pg); await pg.click('#sheet.open [data-action=yearly-view][data-id=y1]'); } },
  '¿Querés ahorrar? (ahorrar) · pasaría a pantalla': { tab: 'progress', abrir: pg => pg.click('#view [data-action=ahorrar]') },
  'Casa (bg, PRO) · pasaría a pantalla': { tab: 'savings', inicio: 'estado-pro.json', abrir: pg => pg.click('#view [data-action=bg-g][data-g=casa]') },
  'Gastos del año (yrlist) · ya es pantalla': { tab: 'savings', abrir: pg => pg.click('#view [data-action=yr-list]') },
  'Tarjeta (hist) · ya es pantalla': { tab: 'debts', abrir: pg => pg.locator('#view [data-action=dhist]').first().click() },
  'Tus intereses (intereses) · ya es pantalla': { tab: 'progress', abrir: pg => pg.click('#view [data-action=intereses]').catch(() => pg.evaluate(() => shInt())) },
};
(async () => { const br = await chromium.launch(); const res = {};
  for (const [w, h] of [[440, 956], [390, 844], [320, 568]]) for (const [nom, c] of Object.entries(CASOS)) {
    const [ctx, pg] = await M.abrir(br, w, h, 'light', 'sin', null, c.inicio); await pg.click(`nav [data-action=tab][data-tab=${c.tab}]`); await M.quieto(pg); await c.abrir(pg); await M.quieto(pg);
    const r = await pg.evaluate(() => { const sh = $('sheet'); const top = sh.getBoundingClientRect().top; let fondo = 0;
      for (const e of $('sheetBody').querySelectorAll('*')) { const r = e.getBoundingClientRect(), s = getComputedStyle(e); if (r.width < 1 || r.height < 1 || s.visibility === 'hidden' || s.display === 'none') continue; fondo = Math.max(fondo, r.bottom + sh.scrollTop); }
      const atras = [...sh.querySelectorAll('button')].filter(b => b.getBoundingClientRect().width > 0 && /atrás/i.test(b.textContent)).map(b => b.textContent.trim());
      return { pantalla: sh.classList.contains('full'), lleno: Math.round((fondo - top) / innerHeight * 100), alto: innerHeight, atras }; });
    res[`${nom} @${w}`] = r; console.log(w, nom, JSON.stringify(r), pg._err.length ? pg._err : ''); await ctx.close(); }
  fs.writeFileSync(path.join(__dirname, 'datos', 'vacio.json'), JSON.stringify(res, null, 1)); await br.close(); })();
