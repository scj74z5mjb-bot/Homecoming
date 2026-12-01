// «Dónde vive Anotar» · cuánto alto gana o pierde cada pestaña en cada versión (estado normal, español, de día).
// Por pestaña: alto de la página (document.scrollHeight) y alto de la barra; y lo que se ve sin deslizar arriba de la barra.
// Uso: HC_PUERTO=8130 bash ./con-servidor-p.sh node tanda3/anotar-lugar/alto.js  → datos/alto.json
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'); const C = require('./comun');
(async () => { const br = await chromium.launch(); const out = {};
  for (const [w, h] of [[320, 568], [390, 844], [440, 956]]) for (const [v, o, nom] of [['solo-hoy', {}, 'solo-hoy'], ['barra', {}, 'barra'], ['barra', { hoy: 'fila' }, 'barra (Hoy con fila)'], ['barra-sin-repetidos', {}, 'barra-sin-repetidos']]) {
    const [ctx, pg] = await C.abrir(br, w, h, 'light', v, 'normal', o);
    for (const tb of C.PESTANAS) { await C.pestana(pg, tb);
      const m = await pg.evaluate(() => { const n = document.querySelector('nav.tabs').getBoundingClientRect(); return { pagina: document.documentElement.scrollHeight, barra: Math.round(n.height), libre: Math.round(n.top) }; });
      out[`${w}|${tb}|${nom}`] = m; }
    if (pg._err.length) out[`${w}|errores|${nom}`] = pg._err; await ctx.close(); }
  await br.close(); fs.writeFileSync(path.join(__dirname, 'datos', 'alto.json'), JSON.stringify(out, null, 1));
  for (const [w] of [[320], [390], [440]]) for (const tb of C.PESTANAS) { const b = out[`${w}|${tb}|solo-hoy`];
    console.log(`${w} ${C.PNOM[tb].padEnd(9)} solo-hoy: página ${b.pagina}, barra ${b.barra}, libre arriba de la barra ${b.libre} · ` + ['barra', 'barra (Hoy con fila)', 'barra-sin-repetidos'].map(nm => { const x = out[`${w}|${tb}|${nm}`]; return `${nm}: página ${x.pagina - b.pagina >= 0 ? '+' : ''}${x.pagina - b.pagina}, barra +${x.barra - b.barra}, libre ${x.libre - b.libre}`; }).join(' · ')); }
})();
