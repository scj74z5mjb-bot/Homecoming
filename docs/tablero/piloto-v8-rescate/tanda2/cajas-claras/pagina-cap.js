// Cajas claras · capturas para la página de Wil: cada caso en tres tomas (antes de día, después de día, de noche), recortadas a lo que cambia.
// Uso: OUT=<carpeta> HC_PUERTO=8126 bash ./con-servidor-p.sh node tanda2/cajas-claras/pagina-cap.js   ·   SOLO=5,10 corre solo esos casos
// Cada caso: ruta (índice en datos/rutas.json, o «a<N>» en rutas-ajustes.json), sel (lo que se recorta: la unión de todos los que calzan),
// pre (código que corre en la página antes de medir), foco (selector que se enfoca), arriba/abajo (px de aire del recorte).
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'); const C = require('./comun');
const OUT = process.env.OUT; if (!OUT) throw new Error('falta OUT');
const R = JSON.parse(fs.readFileSync(path.join(__dirname, 'datos/rutas.json'), 'utf8')).rutas, RA = JSON.parse(fs.readFileSync(path.join(__dirname, 'datos/rutas-ajustes.json'), 'utf8')).rutas;
const SNAPS = { base: null, ajustes: null, pro: fs.readFileSync(path.join(C.HS, 'datos', 'estado-pro.json'), 'utf8'), vacio: fs.readFileSync(path.join(__dirname, 'datos', 'estado-vacio.json'), 'utf8') };
const escribir = (id, v) => `(() => { const e = document.querySelector('#sheet.open #${id}'); if (!e) return; e.focus(); e.value = '${v}'; e.dispatchEvent(new Event('input', { bubbles: true })); e.blur(); })()`;
const CASOS = [
  { n: 1, nom: 'cajita', ruta: 5, pre: escribir('xamt', '50000'), sel: '.cajita' },
  { n: 2, nom: 'cajita-ysi', ruta: 10, sel: '.cajita' },
  { n: 3, nom: 'fila', ruta: 2, sel: '.mp-row', dos: true },
  { n: 4, nom: 'suave', ruta: 'a12', sel: '.btn.soft' },
  { n: 5, nom: 'ficha', ruta: 4, sel: '.chips', arriba: 44 },
  { n: 6, nom: 'tipo', ruta: 8, sel: '#dType', arriba: 40 },
  { n: 7, nom: 'verde', ruta: 23, sel: '#sheetBody', maxAlto: 300 },
  { n: 8, nom: 'rojo', ruta: 27, sel: '.btnrow', abajo: 24, arriba: 24 },
  { n: 9, nom: 'album', ruta: 25, sel: '.ach-row:has(em)', dos: true },
  { n: 10, nom: 'campo', ruta: 8, foco: 'input:not([type=hidden])', sel: 'input:not([type=hidden])', dos: true, arriba: 40 },
  { n: 11, nom: 'grupos', ruta: 40, sel: '#sheetBody', maxAlto: 420 },
];
(async () => { const br = await chromium.launch(); const solo = process.env.SOLO ? process.env.SOLO.split(',').map(Number) : null; fs.mkdirSync(OUT, { recursive: true });
  for (const c of CASOS) { if (solo && !solo.includes(c.n)) continue; const aj = typeof c.ruta === 'string'; const r = aj ? RA[+c.ruta.slice(1)] : R[c.ruta]; const estado = aj ? 'ajustes' : r.estado;
    for (const [toma, th, arreglo] of [['antes', 'light', false], ['despues', 'light', true], ['noche', 'dark', true]]) {
      const [ctx, pg] = await C.abrir(br, 440, 956, th, SNAPS[estado], { arreglo, ajustes: aj }); const snap = await pg.evaluate(() => JSON.stringify(S));
      const ok = await C.volver(pg, snap, r.tab, r.pasos); await C.quieto(pg); if (!ok) { console.log(`NO ABRE ${c.n} ${toma} ${r.tit}`); await ctx.close(); continue; }
      if (c.pre) { await pg.evaluate(c.pre); await pg.waitForTimeout(600); }
      const caja = async () => pg.evaluate(({ sel, dos, maxAlto }) => { const s = document.querySelector('#sheet.open'); let es = [...s.querySelectorAll(sel)].filter(e => { const q = e.getBoundingClientRect(); return q.width > 4 && q.height > 4 && (!e.checkVisibility || e.checkVisibility()); }); if (!es.length) return null; if (dos) es = es.slice(0, 2);
        const y0 = Math.min(...es.map(e => e.getBoundingClientRect().top)); let y1 = Math.max(...es.map(e => e.getBoundingClientRect().bottom)); if (maxAlto) y1 = Math.min(y1, y0 + maxAlto); return { y0, y1, n: es.length, que: es.slice(0, 3).map(e => e.tagName.toLowerCase() + '.' + (e.className || '').toString().split(' ').slice(0, 2).join('.') + ' «' + e.textContent.trim().slice(0, 18) + '»') }; }, c);
      let q = await caja(); if (!q) { console.log(`SIN ELEMENTO ${c.n} ${toma} ${r.tit} (${c.sel})`); await pg.screenshot({ path: path.join(OUT, `x-${c.n}-${c.nom}-${toma}-entera.png`) }); await ctx.close(); continue; }
      // que el recorte quede dentro de la pantalla: se desliza la hoja si hace falta
      if (q.y1 > 900 || q.y0 < 80) { await pg.evaluate(({ sel }) => { const e = [...document.querySelectorAll('#sheet.open ' + sel.split(',').join(',#sheet.open '))].find(x => x.getBoundingClientRect().height > 4); if (e) e.scrollIntoView({ block: 'center' }); }, c); await pg.waitForTimeout(500); q = await caja(); }
      if (c.foco) { await pg.evaluate(sel => { const e = [...document.querySelectorAll('#sheet.open ' + sel)].find(x => x.getBoundingClientRect().height > 4); if (e) e.focus(); }, c.foco); await pg.waitForTimeout(500); }
      if (!q || q.y1 - q.y0 < 4 || q.y0 > 940) { console.log(`FUERA DE PANTALLA ${c.n} ${toma}`); await ctx.close(); continue; }
      const y0 = Math.max(0, Math.floor(q.y0 - (c.arriba == null ? 16 : c.arriba))), y1 = Math.min(956, Math.ceil(q.y1 + (c.abajo == null ? 16 : c.abajo)));
      await pg.screenshot({ path: path.join(OUT, `c-${c.n}-${c.nom}-${toma}.png`), clip: { x: 0, y: y0, width: 440, height: y1 - y0 } });
      console.log(`${c.n} ${c.nom} ${toma} · ${r.tit} · y ${y0}–${y1} · ${q.n} elem · ${q.que.join(' ; ')}`); await ctx.close(); } }
  await br.close(); })();
