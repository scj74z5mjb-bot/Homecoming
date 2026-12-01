// Cajas claras · «no se pierde nada» (textos-lib.js, sin cambiarlo): cada hoja de datos/rutas.json (y las de Ajustes), con el arreglo contra sin el
// arreglo, mismo estado, ancho y tema. Lista de permitidos vacía. Sale con 1 si algo falta o sobra.
// FALLA=1 suma una regla que esconde la letra de las cajitas (#sheet .cajita{display:none}) para ver fallar la prueba.
// Uso: HC_PUERTO=8128 bash ./con-servidor-p.sh node tanda2/cajas-claras/perdidas.js
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const C = require('./comun');
(async () => {
  const rutas = JSON.parse(fs.readFileSync(path.join(C.O, 'datos', 'rutas.json'), 'utf8')).rutas.filter(r => r.tab !== 'settings')
    .concat(JSON.parse(fs.readFileSync(path.join(C.O, 'datos', 'rutas-ajustes.json'), 'utf8')).rutas.filter(r => !r.pasos.some(s => JSON.parse(s.ds).action === 'home')).map(r => Object.assign({}, r, { estado: 'ajustes' })));
  const SN = { base: null, ajustes: null, pro: fs.readFileSync(path.join(C.HS, 'datos', 'estado-pro.json'), 'utf8'), vacio: fs.readFileSync(path.join(C.O, 'datos', 'estado-vacio.json'), 'utf8') };
  const br = await chromium.launch(); const res = []; let comparadas = 0;
  for (const est of ['base', 'pro', 'vacio', 'ajustes']) for (const [w, h, th] of [[440, 956, 'light'], [320, 568, 'light']]) {
    const P = {}; for (const lado of ['sin', 'con']) { P[lado] = await C.abrir(br, w, h, th, SN[est], { ajustes: est === 'ajustes', arreglo: lado === 'con', sinCajas: false });
      if (lado === 'con' && process.env.FALLA) await P[lado][1].addStyleTag({ content: '#sheet .cajita{display:none!important}' }); P[lado].push(await P[lado][1].evaluate(() => JSON.stringify(S))); }
    for (const r of rutas.filter(x => x.estado === est)) { const L = {};
      for (const lado of ['sin', 'con']) { const [, pg, snap] = P[lado]; await C.volver(pg, snap, r.tab, r.pasos); await C.quieto(pg); L[lado] = await C.T.visibles(pg, r.vista ? '#view' : '#sheet.open'); }
      if (!L.sin || !L.con) { res.push({ est, hoja: r.cadena.join(' › '), w, th, error: 'no abrió' }); continue; }
      comparadas++; const d = C.T.comparar(L.sin, L.con, []); if (d.faltan.length || d.sobran.length) res.push({ est, hoja: r.cadena.join(' › '), w, th, ...d }); }
    for (const lado of ['sin', 'con']) await P[lado][0].close();
  }
  await br.close();
  const out = { comparadas, conDiferencia: res.length, res }; fs.writeFileSync(path.join(C.O, 'datos', `perdidas${process.env.FALLA ? '-falla' : ''}.json`), JSON.stringify(out, null, 1));
  console.log(JSON.stringify(out, null, 1).slice(0, 4000)); process.exitCode = res.length ? 1 : 0;
})();
