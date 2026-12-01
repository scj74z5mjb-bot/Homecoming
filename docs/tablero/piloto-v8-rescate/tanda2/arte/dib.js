// Lista los dibujos pintados dentro de un selector: clave de WEBP (o «svg»), caja en px de CSS, contenedor. Lo mismo que cuenta textos-lib.js (img pintadas y svg de 40 px o más), con nombre y tamaño.
module.exports = (pg, sel = 'body') => pg.evaluate(sel => {
  const R = document.querySelector(sel); if (!R) return null;
  const pintado = el => { let op = 1; for (let e = el; e && e.nodeType === 1; e = e.parentElement) { const s = getComputedStyle(e); if (s.display === 'none' || s.visibility === 'hidden') return false; op *= parseFloat(s.opacity); if (op <= 0.05) return false; if (e !== el && s.overflow !== 'visible') { const r = e.getBoundingClientRect(); if (r.width < 1 || r.height < 1) return false; } if (e === R) break; } const r = el.getBoundingClientRect(); return r.width > 0.5 && r.height > 0.5; };
  const clave = src => { for (const [k, v] of Object.entries(WEBP)) { if (v && typeof v === 'object' && (v.day === src || v.night === src)) return k + (v.night === src && v.day !== src ? '(noche)' : ''); } return src ? 'img' : '?'; };
  const caja = el => { const r = el.getBoundingClientRect(); return [Math.round(r.left), Math.round(r.top), Math.round(r.width), Math.round(r.height)]; };
  const donde = el => { const c = el.closest('.card-art,.fr-art,.onb-art,.house-r,.ach-jar,.stk-zoom,.ach-slot,.tour-art,.jar-r,section,#sheet,#toast'); return c ? (c.id ? '#' + c.id : '.' + [...c.classList].join('.')) : el.parentElement.tagName; };
  const out = [];
  for (const el of R.querySelectorAll('img')) if (pintado(el)) out.push({ k: clave(el.currentSrc || el.src), caja: caja(el), en: donde(el) });
  for (const el of R.querySelectorAll('svg')) { if (el.parentElement.closest('svg') || !pintado(el)) continue; const r = el.getBoundingClientRect(); if (r.width < 40 || r.height < 40) continue; out.push({ k: 'svg ' + (el.getAttribute('viewBox') || '') + ' ' + (el.getAttribute('class') || ''), caja: caja(el), en: donde(el) }); }
  return out; }, sel);
