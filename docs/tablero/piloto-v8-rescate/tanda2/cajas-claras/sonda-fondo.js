// Cajas claras · sonda: qué fondo, opacidad y desenfoque tiene la hoja en dos rutas donde se ve un texto de atrás (rutas 5 y a12).
// Uso: HC_PUERTO=8126 bash ./con-servidor-p.sh node tanda2/cajas-claras/sonda-fondo.js
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'); const C = require('./comun');
const R = JSON.parse(fs.readFileSync(path.join(__dirname, 'datos/rutas.json'), 'utf8')).rutas, RA = JSON.parse(fs.readFileSync(path.join(__dirname, 'datos/rutas-ajustes.json'), 'utf8')).rutas;
(async () => { const br = await chromium.launch();
  for (const [nom, r, aj] of [['5', R[5], false], ['a12', RA[12], true]]) for (const th of ['light', 'dark']) {
    const [ctx, pg] = await C.abrir(br, 440, 956, th, null, { arreglo: true, ajustes: aj }); const snap = await pg.evaluate(() => JSON.stringify(S));
    const ok = await C.volver(pg, snap, r.tab, r.pasos); await C.quieto(pg);
    const m = await pg.evaluate(() => { const s = document.querySelector('#sheet.open'); if (!s) return null; const out = []; let e = s; for (let i = 0; i < 3 && e; i++, e = e.parentElement) { const c = getComputedStyle(e); out.push({ el: e.tagName + '#' + e.id + '.' + (e.className || '').toString().slice(0, 40), bg: c.backgroundColor, img: c.backgroundImage.slice(0, 90), op: c.opacity, bf: c.backdropFilter || c.webkitBackdropFilter }); }
      const b = document.querySelector('#sheetBody'); const cb = b ? getComputedStyle(b) : null; return { cadena: out, body: cb ? { bg: cb.backgroundColor, op: cb.opacity } : null, hojas: document.querySelectorAll('.sheet,.scr-copy,[class*=copy]').length, clases: [...document.querySelectorAll('body > *')].map(x => x.tagName + '#' + x.id + '.' + (x.className || '').toString().slice(0, 30)).slice(0, 12) }; });
    console.log(nom, th, ok, r.tit, JSON.stringify(r.pasos).slice(0, 160)); console.log(JSON.stringify(m)); await ctx.close(); }
  await br.close(); })();
