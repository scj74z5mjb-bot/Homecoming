// Cajas claras · «la hoja es igual de día y de noche»: abre cada hoja de datos/rutas.json (y las de Ajustes) a 440 px, de día y de noche, con la maqueta
// + cajas-claras.css, y compara elemento por elemento dentro de #sheet.open: fondo, letra, los cuatro bordes y sombra.
// Sale con 1 si un elemento visible difiere. SIN=1 quita las reglas de color de cajas-claras.css (para ver fallar). SOLO=texto filtra hojas por título. FOCO=1 enfoca el primer campo.
// Uso: HC_PUERTO=8126 bash ./con-servidor-p.sh node tanda2/cajas-claras/igual.js
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'); const C = require('./comun');
const lee = f => JSON.parse(fs.readFileSync(path.join(__dirname, 'datos', f), 'utf8')).rutas;
// igual que barrer.js: las de rutas.json fuera de Ajustes, y las de Ajustes (sin «home») con estado «ajustes»
const rutas = lee('rutas.json').filter(r => r.tab !== 'settings').concat(lee('rutas-ajustes.json').filter(r => !r.pasos.some(x => JSON.parse(x.ds).action === 'home')).map(r => Object.assign(r, { estado: 'ajustes' })));
// Diferencias que SÍ se esperan (cada una con su razón). Se comparan contra «elemento | qué difiere».
const PERMITIDO = [
  [/^div#(sheet|fullBar)\b[^|]*\| fondo:/, 'el fondo de la hoja y de su barra: aprobado distinto (de día rgba(37,43,58,.96), de noche rgba(22,26,36,.96)); la regla es para lo que va DENTRO'],
  [/^button[^|]*\.btn\b[^|]*\| fondo: día rgb\(48, 77, 181\) · noche rgb\(181, 198, 255\) ; letra: día rgb\(246, 241, 231\) · noche rgb\(32, 43, 82\)/, 'el botón principal de la hoja («Guardar», «Listo»): no se toca acá, espera su decisión con dibujo (en las hojas con campos ya es albaricoque, fila 23 de PASE-V8)'],
];
const FUERA = r => r.vista || (r.estado === 'ajustes' && !r.pasos.length) ? 'es pantalla, no hoja' : /^Tema$/.test(r.tit || '') ? 'la hoja «Tema» marca el tema elegido, que es justo lo que cambia' : null;
const SNAPS = { base: null, ajustes: null, pro: fs.readFileSync(path.join(C.HS, 'datos', 'estado-pro.json'), 'utf8'), vacio: fs.readFileSync(path.join(__dirname, 'datos', 'estado-vacio.json'), 'utf8') };
const firma = () => { const s = document.querySelector('#sheet.open'); if (!s) return null; const o = {};
  const ruta = e => { const p = []; for (let x = e; x && x !== s; x = x.parentElement) p.unshift(x.tagName.toLowerCase() + ':' + [...x.parentElement.children].indexOf(x)); return p.join('>'); };
  for (const e of [s, ...s.querySelectorAll('*')]) { if (e.closest('svg') && e.tagName.toLowerCase() !== 'svg') continue; const r = e.getBoundingClientRect(); if (r.width < 1 || r.height < 1) continue; if (e.checkVisibility && !e.checkVisibility()) continue;
    const c = getComputedStyle(e); o[ruta(e)] = { q: e.tagName.toLowerCase() + (e.id ? '#' + e.id : '') + (typeof e.className === 'string' && e.className ? '.' + e.className.trim().split(/\s+/).join('.') : '') + ' «' + (e.textContent || '').trim().replace(/\s+/g, ' ').slice(0, 22) + '»',
      v: [c.backgroundColor, c.backgroundImage.slice(0, 60), c.color, c.borderTopColor + c.borderTopWidth, c.borderBottomColor + c.borderBottomWidth, c.borderLeftColor + c.borderLeftWidth, c.boxShadow, c.outlineColor + c.outlineWidth, c.fill, c.stroke].join(' | ') }; }
  return o; };
(async () => { const br = await chromium.launch(); const dif = {}, fuera = [], tits = new Set(); let hojas = 0, noAbre = 0;
  // cajas-claras.css entero (la regla de color y la sección 6 de espacios). SIN=1 le quita las reglas de color (las que empiezan con «html.light #sheet»).
  let css = fs.readFileSync(path.join(__dirname, 'cajas-claras.css'), 'utf8'); if (process.env.SIN) css = css.replace(/^html\.light #sheet[^{]*\{[^}]*\}/gm, '');
  for (const estado of Object.keys(SNAPS)) { const aj = estado === 'ajustes'; const pags = {};
    const rs = rutas.filter(x => x.estado === estado && (!process.env.SOLO || (x.tit || '').toLowerCase().includes(process.env.SOLO.toLowerCase()))); if (!rs.length) continue;
    for (const th of ['light', 'dark']) { const [ctx, pg] = await C.abrir(br, 440, 956, th, SNAPS[estado], { arreglo: false, ajustes: aj }); await pg.addStyleTag({ content: css }); pags[th] = { ctx, pg, snap: await pg.evaluate(() => JSON.stringify(S)) }; }
    for (const r of rs) { const fu = FUERA(r); if (fu) { fuera.push(`${r.tit}: ${fu}`); continue; }
      const f = {}; let ok = true;
      for (const th of ['light', 'dark']) { const { pg, snap } = pags[th];
        ok = ok && await C.volver(pg, snap, r.tab, r.pasos); if (!ok) break; await C.quieto(pg);
        if (process.env.FOCO) { await pg.evaluate(() => { const i = [...document.querySelectorAll('#sheet.open input,#sheet.open select')].find(e => e.getBoundingClientRect().height > 0); if (i) i.focus(); }); await pg.waitForTimeout(350); }
        f[th] = await pg.evaluate(firma); }
      if (!ok || !f.light || !f.dark) { noAbre++; console.log('NO ABRE', r.estado, (r.cadena || []).join(' › ')); continue; } hojas++; tits.add(r.tit);
      for (const k of Object.keys(f.light)) { const a = f.light[k], b = f.dark[k]; if (!b) { (dif['FALTA de noche | ' + a.q] = dif['FALTA de noche | ' + a.q] || new Set()).add(r.tit); continue; } if (a.v !== b.v) { const A = a.v.split(' | '), B = b.v.split(' | '); const cual = ['fondo', 'imagen', 'letra', 'borde arriba', 'borde abajo', 'borde izq', 'sombra', 'contorno', 'relleno svg', 'trazo svg'].filter((n, i) => A[i] !== B[i]).map((n) => { const i = ['fondo', 'imagen', 'letra', 'borde arriba', 'borde abajo', 'borde izq', 'sombra', 'contorno', 'relleno svg', 'trazo svg'].indexOf(n); return `${n}: día ${A[i]} · noche ${B[i]}`; }).join(' ; ');
          const key = a.q.replace(/«.*»/, '').trim() + ' | ' + cual; (dif[key] = dif[key] || new Set()).add(r.tit + ' ' + a.q.match(/«.*»/)[0]); } } }
    for (const th of ['light', 'dark']) await pags[th].ctx.close(); }
  await br.close(); const todas = Object.keys(dif).sort((a, b) => dif[b].size - dif[a].size); const perm = todas.filter(k => PERMITIDO.some(([re]) => re.test(k))), ks = todas.filter(k => !perm.includes(k));
  for (const k of ks) console.log(`${dif[k].size} · ${k} · p. ej. ${[...dif[k]].slice(0, 2).join(' / ')}`);
  for (const k of perm) console.log(`(esperada) ${dif[k].size} · ${k.slice(0, 150)}`);
  for (const x of fuera) console.log('(fuera) ' + x);
  console.log(`${hojas} hojas comparadas (${tits.size} títulos distintos) · ${noAbre} no abrieron · ${fuera.length} fuera · ${perm.length} diferencias esperadas · ${ks.length} diferencias sin permiso entre día y noche`); if (ks.length || noAbre) { console.log('FALLA'); process.exit(1); } console.log('PASA'); })();
