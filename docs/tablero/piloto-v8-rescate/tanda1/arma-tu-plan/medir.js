// Tanda 1 · «Armá tu plan» · PRUEBA. Sale con código 1 si algo falla. Para cada ancho (9) × tema (día, noche) × estado (comun.js):
// abre la 7.114 sola (A) y la maqueta (B), lleva las dos al MISMO estado por el mismo camino, y en B revisa:
//   fuera / cortado / encimado (revisar5.js, sin cambios) y ancho del documento; zonas de toque ≥ 44 × 44; filas de dos campos alineadas abajo y del
//   mismo alto; todos los campos del formulario del mismo alto; campos sueltos de borde a borde con el margen de la pantalla (20, o 16 bajo 360);
//   UN solo botón albaricoque por paso; el campo enfocado con borde ≥ 3:1 contra el fondo; 0 errores de consola;
//   «no se pierde nada»: textos-lib.js de A contra B en la misma zona (permitidos: lista vacía).
// Además guarda, para contraste8.py, una captura de B con la caja y el color de cada texto (CONTRASTE=carpeta; por omisión tmp-contraste/).
// Uso: HC_PUERTO=8122 bash ./con-servidor-p.sh node tanda1/arma-tu-plan/medir.js
//   SOLO=320,390  anchos · TEMAS=light|dark · ESTADOS=p1,p5 (filtro por nombre) · FALLA=ruta.css (se carga al final en B, para ver fallar) · SALIDA=nombre del json
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const C = require('./comun'); const T = require('../../textos-lib'); const revisar = require('../../revisar5.js');
const SOLO = process.env.SOLO ? process.env.SOLO.split(',').map(Number) : null, TEMAS = (process.env.TEMAS || 'light,dark').split(','), FE = process.env.ESTADOS ? process.env.ESTADOS.split(',') : null;
const FALLA = process.env.FALLA || '', CT = path.join(C.YO, process.env.CONTRASTE || 'tmp-contraste'), SAL = process.env.SALIDA || (FALLA ? 'medir-falla' : 'medir');
const SOLO_C = !!process.env.SOLO_CONTRASTE; // solo las fotos para contraste8.py (sin la 7.114 ni las demás pruebas)
const PERMITIDO = []; // en los pasos de Armá tu plan: vacía. Cada renglón de abajo lleva su porqué en MEDIDAS-arma-tu-plan.md
// Solo en las dos ENTRADAS (Hoy y Deudas, pantallas de la base aprobada, que esta capa no cambia): la fila «¿Cómo funciona esta pantalla? ›» pasó al «?»
// de la barra (aprobado, fila 6 del pase): su flecha decorativa «›» ya no se pinta y su nombre queda sin la flecha. No es de esta capa.
const PERMITIDO_ENTRADA = ['txt: ›', 'toca: tour | ¿cómo funciona esta pantalla? ›', 'toca: tour | ¿cómo funciona esta pantalla?'];
fs.mkdirSync(CT, { recursive: true }); fs.mkdirSync(path.join(C.YO, 'datos'), { recursive: true });
const chequeo = ([sel, W, estado]) => {
  const Z = document.querySelector(sel); const out = { toque: [], dos: [], alturas: {}, borde: [], albaricoque: [], foco: null };
  if (!Z) return { zona: false };
  const vis = el => { const r = el.getBoundingClientRect(), s = getComputedStyle(el); if (!(r.width > 0 && r.height > 0) || s.display === 'none' || s.visibility === 'hidden') return false; if (el.closest('details:not([open]) > :not(summary)')) return false; let op = 1; for (let e = el; e && e.nodeType === 1; e = e.parentElement) { op *= parseFloat(getComputedStyle(e).opacity); } return op > 0.05 && !el.closest('.sr'); };
  const nom = el => (el.id ? '#' + el.id + ' ' : '') + (el.getAttribute('data-action') || el.tagName.toLowerCase()) + ' «' + (el.innerText || el.value || el.placeholder || el.getAttribute('aria-label') || '').replace(/\s+/g, ' ').trim().slice(0, 30) + '»';
  // zonas de toque: lo que se toca; un checkbox cuenta por su etiqueta (toda la etiqueta lo marca)
  for (const el of Z.querySelectorAll('button, a[href], [role=button], [data-action], input, summary, label.wz-check')) {
    if (!vis(el) || el.parentElement.closest('button')) continue; if (el.type === 'checkbox' && el.closest('label')) continue;
    const r = el.getBoundingClientRect(); if (r.width < 43.5 || r.height < 43.5) out.toque.push(nom(el) + ' ' + Math.round(r.width) + '×' + Math.round(r.height)); }
  // filas de dos campos
  // por FILA de la cuadrícula de 2 columnas: las celdas visibles en orden, de 2 en 2 (con «Compra a cuotas» hay 3 campos: la 1.ª fila tiene 2 y el 3.º queda solo,
  // igual que en la 7.114; un campo solo en su fila no tiene con quién alinearse). Ronda de cobertura: antes se tomaban los 3 como una sola fila.
  for (const t of Z.querySelectorAll('.two')) { const celdas = [...t.children].filter(vis); for (let f = 0; f < celdas.length; f += 2) {
    const ins = celdas.slice(f, f + 2).flatMap(c => [...c.querySelectorAll('input,select')].filter(vis)).map(x => x.getBoundingClientRect()); if (ins.length > 1) { const b = ins.map(r => r.bottom), h = ins.map(r => r.height); if (Math.max(...b) - Math.min(...b) > 1 || Math.max(...h) - Math.min(...h) > 1) out.dos.push('fila ' + (f / 2 + 1) + ': abajo ' + b.map(Math.round).join('/') + ' alto ' + h.map(Math.round).join('/')); } } }
  // alturas de los campos del formulario (no el campo chico de «Lo de más» dentro del recibo del paso 5: es parte de una fila de 44, como en la 7.114)
  const campos = [...Z.querySelectorAll('input:not([type=checkbox]):not(.rc-in),select')].filter(vis);
  for (const i of campos) { const h = Math.round(i.getBoundingClientRect().height); out.alturas[h] = (out.alturas[h] || 0) + 1; }
  // de borde a borde: un campo que no está en una fila de dos ocupa todo el ancho entre los márgenes
  const M = W < 360 ? 16 : 20;
  for (const i of campos) { if (i.closest('.two') || i.closest('.brk-row')) continue; const r = i.getBoundingClientRect(); if (Math.abs(r.left - M) > 1 || Math.abs(W - M - r.right) > 1) out.borde.push(nom(i) + ' ' + Math.round(r.left) + '→' + Math.round(r.right) + ' (margen ' + M + ')'); }
  // albaricoque: fondo #F1B38C pintado
  for (const el of Z.querySelectorAll('*')) { if (!vis(el)) continue; const c = getComputedStyle(el).backgroundColor; if (/^rgba?\(241, 179, 140(, 1)?\)$/.test(c)) out.albaricoque.push(nom(el)); }
  // el campo enfocado: su borde contra el fondo de la página
  const a = document.activeElement; if (a && a.tagName === 'INPUT' && Z.contains(a)) {
    const lum = c => { const m = c.match(/[\d.]+/g).map(Number); const f = v => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); }; return 0.2126 * f(m[0]) + 0.7152 * f(m[1]) + 0.0722 * f(m[2]); };
    const fondo = getComputedStyle(document.documentElement).getPropertyValue('--vd-base').trim() || '#F6F1E7'; const hx = h => { const n = parseInt(h.slice(1), 16); return `rgb(${n >> 16 & 255}, ${n >> 8 & 255}, ${n & 255})`; };
    const b = getComputedStyle(a).borderTopColor, L1 = lum(b), L2 = lum(hx(fondo)); out.foco = { borde: b, fondo, ratio: Math.round((Math.max(L1, L2) + .05) / (Math.min(L1, L2) + .05) * 100) / 100 }; }
  return out; };
// textos para contraste8.py: cada nodo de texto visible de la zona, en coordenadas de la página entera
const itemsContraste = sel => { const Z = document.querySelector(sel); const items = []; if (!Z) return { w: innerWidth, items };
  const tw = document.createTreeWalker(Z, NodeFilter.SHOW_TEXT); let n;
  while ((n = tw.nextNode())) { const t = n.textContent.replace(/\s+/g, ' ').trim(); if (!t) continue; const p = n.parentElement; const s = getComputedStyle(p); if (s.display === 'none' || s.visibility === 'hidden' || p.closest('.sr') || p.closest('svg') || p.closest('details:not([open]) > :not(summary)')) continue; // lo de un «details» cerrado no se ve (Chromium igual le da cajas)
    let op = 1; for (let e = p; e && e.nodeType === 1; e = e.parentElement) op *= parseFloat(getComputedStyle(e).opacity); if (op < 0.05) continue;
    const rg = document.createRange(); rg.selectNodeContents(n); for (const r of rg.getClientRects()) { if (r.width < 2 || r.height < 2) continue; const m = s.color.match(/[\d.]+/g).map(Number);
      items.push({ t, x: r.left + scrollX, y: r.top + scrollY, w: r.width, h: r.height, c: m.slice(0, 3), a: (m[3] === undefined ? 1 : m[3]) * op, fs: parseFloat(s.fontSize), fw: +s.fontWeight }); } }
  for (const i of Z.querySelectorAll('input:not([type=checkbox])')) { if (!i.value && !i.placeholder) continue; const r = i.getBoundingClientRect(); if (!r.width) continue; const s = getComputedStyle(i); const col = i.value ? s.color : getComputedStyle(i, '::placeholder').color; const m = col.match(/[\d.]+/g).map(Number);
    items.push({ t: i.value || i.placeholder, x: r.left + scrollX + 14, y: r.top + scrollY + 12, w: Math.max(8, r.width - 28), h: r.height - 24, c: m.slice(0, 3), a: m[3] === undefined ? 1 : m[3], fs: parseFloat(s.fontSize), fw: +s.fontWeight }); }
  return { w: innerWidth, items }; };
(async () => {
  const br = await chromium.launch(); const fallas = [], res = {}; let casos = 0, pasan = 0;
  for (const [W, H] of C.ANCHOS) { if (SOLO && !SOLO.includes(W)) continue;
    for (const th of TEMAS) { const tn = th === 'light' ? 'dia' : 'noche';
      const [cA, A] = await C.L.nuevo(br, W, H), [cB, B] = await C.L.nuevo(br, W, H);
      if (!SOLO_C) await C.preparar(A, th); await C.preparar(B, th); if (!SOLO_C) await C.poner(A, 'antes'); await C.poner(B, 'v8', FALLA ? [FALLA] : []);
      for (const [n, f] of Object.entries(C.ESTADOS)) { if (FE && !FE.some(x => n.includes(x))) continue;
        const k = `${n}-${W}-${tn}`; const mal = [];
        if (!SOLO_C) await C.reiniciar(A); await C.reiniciar(B); const sel = await f(B); if (!SOLO_C) await f(A); await A.waitForTimeout(200); await B.waitForTimeout(300);
        if (SOLO_C) { const full = sel !== '#sheet.open'; const it = await B.evaluate(itemsContraste, sel); const st = await B.addStyleTag({ content: '*,*::first-line,*::placeholder{color:transparent!important;-webkit-text-fill-color:transparent!important;text-shadow:none!important;caret-color:transparent!important}svg text{fill:transparent!important}' }); await B.waitForTimeout(150); await B.screenshot({ path: path.join(CT, `c-${k}.png`), fullPage: full }); fs.writeFileSync(path.join(CT, `c-${k}.png.json`), JSON.stringify(it)); await st.evaluate(n => n.remove()); console.log(k, 'foto'); continue; }
        const zA = await T.visibles(A, sel), zB = await T.visibles(B, sel);
        const d = T.comparar(zA || [], zB || [], n.startsWith('entrada') ? PERMITIDO_ENTRADA : PERMITIDO); if (!zA || !zB) mal.push('zona ' + sel + ' no está');
        if (d.faltan.length) mal.push('faltan: ' + d.faltan.join(' ; ')); if (d.sobran.length) mal.push('sobran: ' + d.sobran.join(' ; '));
        const rv = await B.evaluate(revisar); const docW = await B.evaluate(() => document.documentElement.scrollWidth);
        if (rv.fuera.length) mal.push('fuera: ' + rv.fuera.join(' ; ')); const cort = rv.cortado.filter(x => !/^sr /.test(x)); /* .sr: texto solo para el lector de pantalla (clip de 1 px en la 7.114), no se ve */ if (cort.length) mal.push('cortado: ' + cort.join(' ; ')); if (rv.encima.length) mal.push('encimado: ' + rv.encima.join(' ; '));
        if (docW > W) mal.push('el documento mide ' + docW + ' de ancho');
        const q = await B.evaluate(chequeo, [sel, W, n]);
        if (q.toque.length) mal.push('toque < 44: ' + q.toque.join(' ; ')); if (q.dos.length) mal.push('fila de dos: ' + q.dos.join(' ; '));
        if (Object.keys(q.alturas).length > 1) mal.push('campos de distinto alto: ' + JSON.stringify(q.alturas)); if (q.borde.length) mal.push('no va de borde a borde: ' + q.borde.join(' ; '));
        const esPaso = n.startsWith('p'); if (esPaso && q.albaricoque.length !== 1) mal.push('albaricoque ×' + q.albaricoque.length + ': ' + q.albaricoque.join(' ; ')); if (!esPaso && q.albaricoque.length > 1) mal.push('albaricoque ×' + q.albaricoque.length);
        if (n.includes('foco') && (!q.foco || q.foco.ratio < 3)) mal.push('foco: ' + JSON.stringify(q.foco));
        if (B._err.length) { mal.push('errores de consola: ' + B._err.join(' | ')); B._err.length = 0; }
        // contraste: captura de página entera (o de la ventana con la hoja) + cajas de texto
        // como prueba9.js: la foto va con el texto transparente (contraste8.py busca el fondo dentro de la caja de cada texto)
        const full = sel !== '#sheet.open'; const it = await B.evaluate(itemsContraste, sel);
        const st = await B.addStyleTag({ content: '*,*::first-line,*::placeholder{color:transparent!important;-webkit-text-fill-color:transparent!important;text-shadow:none!important;caret-color:transparent!important}svg text{fill:transparent!important}' }); await B.waitForTimeout(150);
        await B.screenshot({ path: path.join(CT, `c-${k}.png`), fullPage: full }); fs.writeFileSync(path.join(CT, `c-${k}.png.json`), JSON.stringify(it)); await st.evaluate(n => n.remove()); await B.waitForTimeout(80);
        casos++; if (!mal.length) pasan++; else fallas.push(k + ' → ' + mal.join(' || '));
        res[k] = { pasa: !mal.length, mal, textos: { antes: d.antes, despues: d.despues }, alturas: q.alturas, albaricoque: q.albaricoque, foco: q.foco, revision: [rv.fuera.length, rv.cortado.length, rv.encima.length] };
        console.log(k, mal.length ? 'FALLA ' + mal.join(' || ').slice(0, 400) : 'pasa'); }
      await cA.close(); await cB.close(); } }
  const fj = path.join(C.YO, 'datos', SAL + (process.env.SOLO ? '-' + process.env.SOLO.replace(/,/g, '_') : '') + (process.env.TEMAS ? '-' + process.env.TEMAS : '') + '.json');
  // con ESTADOS=…, se juntan con lo que ya había en el archivo (los casos medidos ahora reemplazan a los de antes)
  let todo = res; if (FE) { try { const v = JSON.parse(fs.readFileSync(fj, 'utf8')).res || {}; todo = { ...v, ...res }; } catch (e) {} }
  const tf = Object.entries(todo).filter(([k, v]) => !v.pasa).map(([k, v]) => k + ' → ' + v.mal.join(' || '));
  fs.writeFileSync(fj, JSON.stringify({ casos: Object.keys(todo).length, pasan: Object.values(todo).filter(v => v.pasa).length, fallas: tf, res: todo }, null, 1)); await br.close();
  console.log(`\n${pasan} de ${casos} casos pasan`); if (fallas.length) { console.log('FALLA:\n' + fallas.join('\n')); process.exit(1); } console.log('PASA');
})();
