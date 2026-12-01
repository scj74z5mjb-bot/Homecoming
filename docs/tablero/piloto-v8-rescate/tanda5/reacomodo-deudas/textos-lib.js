// Prueba de «no se pierde nada» (12 nov): lista lo que la persona puede leer o tocar en una zona de la pantalla,
// para comparar la 7.114 con la maqueta. La escribió el hilo de diseño; los agentes que arman maquetas la usan y NO la cambian.
// Uso dentro de un script de Playwright:
//   const T = require('<ruta>/textos-lib');
//   const antes = await T.visibles(pg, '#sheet.open');      // en la 7.114 sin maqueta
//   const despues = await T.visibles(pg2, '#sheet.open');   // con la maqueta puesta, mismo estado, mismo ancho, mismo tema
//   const d = T.comparar(antes, despues, PERMITIDO);        // PERMITIDO: lista de renglones exactos que sí pueden faltar o sobrar, cada uno con su porqué en MEDIDAS
//   if (d.faltan.length || d.sobran.length) { console.log(JSON.stringify(d, null, 1)); process.exitCode = 1; }
// Qué cuenta: cada dibujo («dibujo»), cada nodo de texto visible («txt»), cada campo («campo»: tipo, etiqueta, texto de ejemplo), cada cosa que se toca («toca»: su nombre).
// «Visible» = pintado: con caja, sin display:none, sin visibility:hidden, con opacidad acumulada > 0,05 y sin un ancestro que lo recorte a cero.
// No exige que esté dentro de la ventana: lo que se alcanza deslizando la hoja cuenta.
async function visibles(pg, sel) {
  return pg.evaluate(sel => {
    const R = document.querySelector(sel); if (!R) return null;
    const pintado = el => {
      let op = 1;
      for (let e = el; e && e.nodeType === 1; e = e.parentElement) {
        const s = getComputedStyle(e); if (s.display === 'none' || s.visibility === 'hidden') return false;
        op *= parseFloat(s.opacity); if (op <= 0.05) return false;
        if (e !== el && s.overflow !== 'visible') { const r = e.getBoundingClientRect(); if (r.width < 1 || r.height < 1) return false; }
        if (e === R) break;
      }
      const r = el.getBoundingClientRect(); return r.width > 0.5 && r.height > 0.5;
    };
    const limpio = t => (t || '').replace(/\s+/g, ' ').trim();
    const out = [];
    const tw = document.createTreeWalker(R, NodeFilter.SHOW_TEXT); let n;
    while ((n = tw.nextNode())) {
      const t = limpio(n.textContent); if (!t) continue; const p = n.parentElement;
      if (!p || p.closest('script,style,template,title,desc')) continue;
      const rg = document.createRange(); rg.selectNodeContents(n); const rr = rg.getBoundingClientRect();
      if (rr.width < 0.5 || rr.height < 0.5) continue;
      if (!pintado(p)) continue;
      const s = getComputedStyle(p); if (parseFloat(s.fontSize) < 1) continue;
      // texto transparente o del mismo color exacto que no se ve: color con alfa 0
      const m = (s.color || '').match(/[\d.]+/g); if (m && m.length === 4 && +m[3] === 0) continue;
      out.push('txt: ' + t);
    }
    for (const el of R.querySelectorAll('input, select, textarea')) {
      if (el.type === 'hidden' || !pintado(el)) continue;
      const lab = el.labels && el.labels[0] ? limpio(el.labels[0].innerText) : '';
      out.push('campo: ' + [el.tagName.toLowerCase(), el.type || '', el.id || el.name || '', limpio(el.getAttribute('aria-label')), lab, limpio(el.placeholder)].join(' | ').toLowerCase()); // en minúsculas: innerText trae las MAYÚSCULAS de text-transform, que es estilo y no texto; el texto exacto ya va en los renglones «txt»
    }
    for (const el of R.querySelectorAll('button, a[href], [role=button], [data-action]')) {
      if (!pintado(el)) continue;
      out.push(('toca: ' + (el.getAttribute('data-action') || el.tagName.toLowerCase()) + ' | ' + (limpio(el.getAttribute('aria-label')) || limpio(el.innerText) || limpio(el.title))).toLowerCase());
    }
    // dibujos (12 nov 20:25Z: el hilo de construcción halló que la base v8 esconde el dibujo de las hojas): cada <img> pintado y cada <svg> de 40 px o más.
    // El tamaño no entra en el renglón (un dibujo se puede escalar entero); sí su identidad: huella del src, o viewBox y cantidad de piezas.
    const huella = s => { let h = 5381; const paso = Math.max(1, Math.floor(s.length / 4000)); for (let i = 0; i < s.length; i += paso) h = ((h << 5) + h + s.charCodeAt(i)) >>> 0; return s.length + '-' + h.toString(36); };
    for (const el of R.querySelectorAll('img')) { if (!pintado(el)) continue; out.push('dibujo: img | ' + huella(el.currentSrc || el.src || '')); }
    for (const el of R.querySelectorAll('svg')) { if (el.parentElement.closest('svg') || !pintado(el)) continue; const r = el.getBoundingClientRect(); if (r.width < 40 || r.height < 40) continue; out.push('dibujo: svg | ' + (el.getAttribute('viewBox') || '') + ' | ' + el.querySelectorAll('*').length + ' piezas'); }
    return out;
  }, sel);
}
// Compara como bolsas (cuenta repeticiones; no importa el orden). permitido: renglones exactos que se aceptan de un lado o del otro.
function comparar(antes, despues, permitido) {
  const ok = new Set(permitido || []);
  const bolsa = L => { const m = new Map(); for (const x of L) m.set(x, (m.get(x) || 0) + 1); return m; };
  const A = bolsa(antes), B = bolsa(despues), faltan = [], sobran = [];
  for (const [k, v] of A) { const d = v - (B.get(k) || 0); if (d > 0 && !ok.has(k)) faltan.push(d > 1 ? k + '  (×' + d + ')' : k); }
  for (const [k, v] of B) { const d = v - (A.get(k) || 0); if (d > 0 && !ok.has(k)) sobran.push(d > 1 ? k + '  (×' + d + ')' : k); }
  return { antes: antes.length, despues: despues.length, faltan, sobran };
}
module.exports = { visibles, comparar };
