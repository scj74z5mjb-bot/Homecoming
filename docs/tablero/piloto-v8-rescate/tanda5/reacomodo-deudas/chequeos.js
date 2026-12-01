// Chequeos dentro de la página (Deudas). Solo miden.
const { pegados } = require('./espacio-lib');
const T = require('./textos-lib');
// fuera de pantalla, cortado, toques < 44 × 44
function reglas() {
  const vw = innerWidth, out = { fuera: [], cortado: [], toque: [] };
  const nom = e => e.tagName.toLowerCase() + (e.id ? '#' + e.id : '') + (typeof e.className === 'string' && e.className ? '.' + e.className.trim().split(/\s+/).slice(0, 2).join('.') : '') + ' «' + (e.innerText || e.getAttribute('aria-label') || '').trim().replace(/\s+/g, ' ').slice(0, 30) + '»';
  const vis = e => { const r = e.getBoundingClientRect(); if (r.width < 1 || r.height < 1) return false; for (let x = e; x && x.nodeType === 1; x = x.parentElement) { const s = getComputedStyle(x); if (s.display === 'none' || s.visibility === 'hidden' || +s.opacity < 0.05) return false; } return true; };
  // lo que un antepasado recorta a propósito (el «Ya pagué» escondido detrás de cada fila, que sale al deslizar) no cuenta como «fuera»
  const recortado = e => { const r = e.getBoundingClientRect(); for (let x = e.parentElement; x && x.nodeType === 1; x = x.parentElement) { const s = getComputedStyle(x); if (s.overflowX !== 'visible') { const c = x.getBoundingClientRect(); if (r.left >= c.right - 0.5 || r.right <= c.left + 0.5) return true; } } return false; };
  const de = document.documentElement; if (de.scrollWidth > vw + 0.5) out.fuera.push('se desliza a los lados: ' + de.scrollWidth + ' px');
  for (const e of document.querySelectorAll('#view *')) {
    if (e.closest('svg') && e.tagName.toLowerCase() !== 'svg') continue; if (!vis(e)) continue;
    const r = e.getBoundingClientRect(), s = getComputedStyle(e);
    if ((r.right > vw + 0.5 || r.left < -0.5) && !recortado(e)) out.fuera.push(nom(e) + ' ' + Math.round(r.left) + '…' + Math.round(r.right));
    if (e.matches('.sw-pay')) continue;
    if ((s.overflowX !== 'visible' || s.textOverflow === 'ellipsis') && e.scrollWidth > e.clientWidth + 1 && e.innerText && e.innerText.trim()) out.cortado.push(nom(e) + ' ancho ' + e.clientWidth + '<' + e.scrollWidth);
    if (s.overflowY !== 'visible' && e.scrollHeight > e.clientHeight + 1 && e.innerText && e.innerText.trim()) out.cortado.push(nom(e) + ' alto ' + e.clientHeight + '<' + e.scrollHeight);
  }
  // texto encima de texto (espacio-lib no lo mide): cajas de cada renglón, recortadas 2 px por lado; dos renglones de nodos distintos que se pisan
  const R = []; const tw = document.createTreeWalker(document.querySelector('#view'), NodeFilter.SHOW_TEXT); let tn;
  while ((tn = tw.nextNode())) { if (!tn.nodeValue.trim()) continue; const p = tn.parentElement; if (!p || p.closest('svg') || !vis(p)) continue; const rg = document.createRange(); rg.selectNodeContents(tn);
    for (const q of rg.getClientRects()) if (q.width > 4 && q.height > 4) R.push({ n: tn, t: tn.nodeValue.trim().slice(0, 24), l: q.left + 2, r: q.right - 2, t0: q.top + 2, b: q.bottom - 2 }); }
  out.textoEncima = [];
  for (let i = 0; i < R.length; i++) for (let j = i + 1; j < R.length; j++) { const a = R[i], b = R[j]; if (a.n === b.n) continue;
    if (Math.min(a.r, b.r) - Math.max(a.l, b.l) > 1 && Math.min(a.b, b.b) - Math.max(a.t0, b.t0) > 1) out.textoEncima.push('«' + a.t + '» / «' + b.t + '»'); }
  for (const e of document.querySelectorAll('#view button, #view a[href], #view [data-action], #view [role=button]')) {
    if (!vis(e) || e.matches('.sw-pay')) continue; const r = e.getBoundingClientRect();
    if (r.width < 44 - 0.01 || r.height < 44 - 0.01) out.toque.push(nom(e) + ' ' + r.width.toFixed(1) + '×' + r.height.toFixed(1));
  }
  return out;
}
// largo: bloques que se ven en la hoja (tarjetas y secciones) y alto total
function largo() {
  const vis = e => { const r = e.getBoundingClientRect(); if (r.height < 1) return false; for (let x = e; x && x.nodeType === 1; x = x.parentElement) { const s = getComputedStyle(x); if (s.display === 'none' || s.visibility === 'hidden') return false; } return true; };
  const B = [...document.querySelectorAll('#view .cr-hoja > section, #view .cr-hoja > div.card, #view .cr-hoja > .focus-card')].filter(vis);
  return { bloques: B.length, nombres: B.map(b => b.id || b.className.split(' ').filter(c => /^rc-|^card$/.test(c)).join('.')), alto: document.documentElement.scrollHeight };
}
// cifras: cada monto ₡ que se ve en #view (texto pintado), con cuántas veces
function cifras(lineas) {
  const m = {}; for (const l of lineas) { if (!l.startsWith('txt: ')) continue; for (const x of l.match(/₡-?\d{1,3}(,\d{3})*(\.\d+)?/g) || []) m[x] = (m[x] || 0) + 1; } return m;
}
async function medirCaso(pg, min) {
  const r = await pg.evaluate(reglas);
  const esp = await pg.evaluate(pegados, { raiz: '#view', min: min || 8 });
  r.espacio = esp.pares.map(p => `${p.clase} ${p.px}px ${p.eje} ${p.a} | ${p.b}`);
  r.encimado = esp.pares.filter(p => p.clase === 'encimado').map(p => `${p.px}px ${p.a} | ${p.b}`);
  r.visibles = await T.visibles(pg, '#view');
  r.largo = await pg.evaluate(largo);
  r.cifras = cifras(r.visibles);
  return r;
}
// Contraste: renglones de texto de #view .cr-hoja con su color, para contraste8.py (formato c-*.png.json)
function itemsTexto() {
  const out = []; const tw = document.createTreeWalker(document.querySelector('#view .cr-hoja') || document.body, NodeFilter.SHOW_TEXT); let n;
  const vis = e => { for (let x = e; x && x.nodeType === 1; x = x.parentElement) { const s = getComputedStyle(x); if (s.display === 'none' || s.visibility === 'hidden' || +s.opacity < 0.05) return false; } return true; };
  while ((n = tw.nextNode())) { const s0 = n.nodeValue.trim(); if (!s0) continue; const p = n.parentElement; if (!p || !vis(p)) continue; const cs = getComputedStyle(p);
    const m = cs.color.match(/[\d.]+/g).map(Number); const rg = document.createRange(); rg.selectNodeContents(n);
    for (const q of rg.getClientRects()) { if (q.width < 2 || q.height < 2) continue; out.push({ t: s0.slice(0, 40), x: q.left + scrollX, y: q.top + scrollY, w: q.width, h: q.height, c: m.slice(0, 3), a: m.length > 3 ? m[3] : 1, fs: parseFloat(cs.fontSize), fw: +cs.fontWeight }); } }
  return { w: innerWidth, items: out };
}
// gráficos del camino (≥ 3:1): cada punto, la línea (llena y suave) y las dos piezas de la marca, con un punto del trazo y uno de afuera
function itemsGraficos() {
  const g = [], X = (r, f) => r.left + scrollX + r.width * f, Y = (r, f) => r.top + scrollY + r.height * f;
  for (const d of document.querySelectorAll('#view .rc-ruta .ring-dot')) { const r = d.getBoundingClientRect(); const rb = d.closest('.row-btn'); const hueco = rb.matches('.rc-pagada,.rc-cero');
    g.push({ que: 'punto ' + (rb.querySelector('.rc-nombre') || rb).textContent.trim().slice(0, 16), pts: [{ trazo: [hueco ? r.left + scrollX + 1.5 : X(r, .5), Y(r, .5)], afuera: [r.left + scrollX - 3, Y(r, .5)], hueco: [r.right + scrollX + (rb.matches('.rc-va') ? 1.5 : 3), Y(r, .5)] }] }); }
  for (const p of document.querySelectorAll('#view .rc-ruta .rc-parada')) { const r = p.getBoundingClientRect(); const cs = getComputedStyle(p, '::before'); if (cs.display === 'none') continue;
    const x = r.left + scrollX + 14, top = r.top + scrollY + parseFloat(cs.top), h = parseFloat(cs.height); const pts = [];
    for (let k = 1; k < 8; k++) { const y = top + h * k / 8; pts.push({ trazo: [x, y], afuera: [x - 6, y], hueco: [x + 6, y] }); }
    g.push({ que: (p.classList.contains('rc-llena') ? 'línea llena ' : 'línea suave ') + p.style.getPropertyValue('--i'), pts, raya: true }); }
  const mk = document.querySelector('#view .rc-marca'); if (mk) { const r = mk.getBoundingClientRect();
    g.push({ que: 'marca: tallo', pts: [{ trazo: [r.left + scrollX + 6, r.top + scrollY + 6], afuera: [r.left + scrollX - 4, r.top + scrollY + 6], hueco: [r.left + scrollX + 18, r.top + scrollY + 4] }] });
    g.push({ que: 'marca: puerta', pts: [{ trazo: [r.left + scrollX + 18, r.top + scrollY + 22], afuera: [r.left + scrollX + 6, r.top + scrollY + 22], hueco: [r.left + scrollX + 28, r.top + scrollY + 22] }] }); }
  return { w: innerWidth, graficos: g };
}
module.exports = { medirCaso, itemsTexto, itemsGraficos, T };
