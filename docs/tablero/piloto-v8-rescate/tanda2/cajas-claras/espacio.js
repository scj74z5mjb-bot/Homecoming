// Cajas claras · «todo con su espacio» (Wil, 13 nov; regla en tanda1/LEEME-AGENTES.md): cada caja que toca cajas-claras.css
// (.cajita, .btn.soft, .chip.on, .seg, .mp-row.sel, .cah-why, .tab.on, .rc-edit) a 8 px o más de cualquier texto de afuera y de cualquier
// otra cosa con fondo o borde, arriba, abajo y a los lados. El texto se mide por la caja de sus renglones (Range), no por la tinta: si la caja
// de renglón ya está a 8 px o más, la tinta también. Con el arreglo puesto (no cambia medidas: solo colores y el color de un borde que ya existía).
// En cada hoja de datos/rutas.json, a 440 y 320, de día. Sale con 1 si algo mide menos de MIN (8).
// Uso: HC_PUERTO=8128 bash ./con-servidor-p.sh node tanda2/cajas-claras/espacio.js
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'); const C = require('./comun');
const MIN = +(process.env.MIN || 8);
const MED = (MIN) => {
  const R = document.querySelector('#sheet.open'); if (!R) return [];
  const SEL = '.cajita,.btn.soft,.chip.on,.seg,.mp-row.sel,.cah-why,.tab.on,.rc-edit';
  const vis = e => { const r = e.getBoundingClientRect(); if (r.width < 1 || r.height < 1) return false; for (let x = e; x && x !== document.body; x = x.parentElement) { const s = getComputedStyle(x); if (s.display === 'none' || s.visibility === 'hidden' || +s.opacity < 0.05) return false; } return true; };
  const pinta = e => { const s = getComputedStyle(e); const bg = s.backgroundColor; return (bg && !/rgba\(0, 0, 0, 0\)|transparent/.test(bg)) || ['Top', 'Left'].some(k => parseFloat(s['border' + k + 'Width']) > 0 && !/rgba\(0, 0, 0, 0\)/.test(s['border' + k + 'Color'])) || e.tagName === 'IMG' || e.tagName === 'INPUT'; };
  const gap = (a, b) => { const hx = Math.min(a.right, b.right) - Math.max(a.left, b.left), vy = Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top);
    if (hx > 0 && vy > 0) return -1; if (hx > 0) return Math.max(b.top - a.bottom, a.top - b.bottom); if (vy > 0) return Math.max(b.left - a.right, a.left - b.right); return Infinity; };
  const out = [];
  const cajas = [...R.querySelectorAll(SEL)].filter(vis);
  const textos = []; const tw = document.createTreeWalker(R, NodeFilter.SHOW_TEXT); let n;
  while ((n = tw.nextNode())) { if (!n.textContent.trim() || !vis(n.parentElement)) continue; const rg = document.createRange(); rg.selectNodeContents(n); for (const r of rg.getClientRects()) if (r.width > 1 && r.height > 1) textos.push({ el: n.parentElement, r, t: n.textContent.trim().slice(0, 30) }); }
  const otras = [...R.querySelectorAll('*')].filter(e => vis(e) && pinta(e) && e !== R);
  for (const c of cajas) { const cr = c.getBoundingClientRect(); const nom = c.tagName.toLowerCase() + '.' + [...c.classList].join('.');
    for (const t of textos) { if (c.contains(t.el) || t.el.contains(c)) continue; const g = gap(cr, t.r); if (g < MIN) out.push({ caja: nom, cajaTxt: c.innerText.replace(/\s+/g, ' ').trim().slice(0, 30), con: 'texto «' + t.t + '»', px: g === -1 ? 'encima' : +g.toFixed(1) }); }
    for (const o of otras) { if (c.contains(o) || o.contains(c)) continue; const g = gap(cr, o.getBoundingClientRect()); if (g < MIN) out.push({ caja: nom, cajaTxt: c.innerText.replace(/\s+/g, ' ').trim().slice(0, 30), con: o.tagName.toLowerCase() + '.' + [...o.classList].slice(0, 2).join('.'), px: g === -1 ? 'encima' : +g.toFixed(1) }); } }
  return out;
};
(async () => {
  const rutas = JSON.parse(fs.readFileSync(path.join(C.O, 'datos', 'rutas.json'), 'utf8')).rutas.filter(r => r.tab !== 'settings');
  const SN = { base: null, pro: fs.readFileSync(path.join(C.HS, 'datos', 'estado-pro.json'), 'utf8'), vacio: fs.readFileSync(path.join(C.O, 'datos', 'estado-vacio.json'), 'utf8') };
  const br = await chromium.launch(); const mal = []; let medidas = 0;
  for (const est of ['base', 'pro', 'vacio']) for (const [w, h] of [[440, 956], [320, 568]]) {
    const [ctx, pg] = await C.abrir(br, w, h, 'light', SN[est], { arreglo: true }); const snap = await pg.evaluate(() => JSON.stringify(S));
    for (const r of rutas.filter(x => x.estado === est)) { await C.volver(pg, snap, r.tab, r.pasos); await C.quieto(pg); const m = await pg.evaluate(MED, MIN); medidas++;
      const vistos = new Set(); for (const x of m) { const k = JSON.stringify(x); if (vistos.has(k)) continue; vistos.add(k); mal.push(Object.assign({ estado: est, hoja: r.cadena.join(' › '), ancho: w }, x)); } }
    await ctx.close(); }
  await br.close(); const out = { hojasMedidas: medidas, menosDe8: mal.length, mal }; fs.writeFileSync(path.join(C.O, 'datos', 'espacio.json'), JSON.stringify(out, null, 1));
  console.log(JSON.stringify(out, null, 1).slice(0, 6000)); process.exitCode = mal.length ? 1 : 0;
})();
