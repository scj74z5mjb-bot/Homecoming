// Cajas claras · lo común de descubrir.js, barrer.js y capturas.js. Copia la forma de tanda2/hojas-sobre-hojas/motor.js (no lo cambia).
// Maqueta «final» de Vidrio: la lista de CSS de motor.js (con vidrio-hoja-cajas.css), PANT + yv/ahorrar/bg (fila 18), confirmación crema encima (fila 19).
// Variables: SIN_CAJAS=1 quita vidrio-hoja-cajas.css (para ver fallar la prueba); ARREGLO=1 suma cajas-claras.css (la propuesta).
const fs = require('fs'), path = require('path');
const D = '/mnt/project-files/diseno/v8-piloto'; const L = require(D + '/lib'); const T = require(D + '/textos-lib'); const p = x => path.join(D, x); const O = __dirname;
const HS = path.join(D, 'tanda2/hojas-sobre-hojas');
const CSS_BASE = ['vidrio.css', 'vidrio-espacios.css', 'vidrio-ayuda.css', 'vidrio-hojas.css', 'vidrio-hoja-fondo.css', 'vidrio-encabezado-390.css', 'vidrio-anillo.css', 'vidrio-anillo-centro.css', 'vidrio-fila-resaltada.css', 'vidrio-titulo-gasto.css', 'vidrio-gasto-estados.css', 'vidrio-titulo-hojas.css', 'vidrio-hoja-cajas.css'];
const SUMAR = ['yv', 'ahorrar', 'bg'];
function cssLista(op) {
  op = op || {}; let l = CSS_BASE.map(p);
  if (op.sinCajas ?? process.env.SIN_CAJAS) l = l.filter(x => !x.endsWith('vidrio-hoja-cajas.css'));
  if (op.arreglo ?? process.env.ARREGLO) l.push(path.join(O, 'cajas-claras.css'));
  return l;
}
// abre la app con la maqueta; snap = S (JSON) del estado de partida, con el tema puesto
async function abrir(br, w, h, th, snap, op) {
  const [ctx, pg] = await L.nuevo(br, w, h); await L.estado(pg, 'base', th);
  if (snap) { await pg.evaluate(([s, th]) => { S = JSON.parse(s); S.theme = th; save(true); applyTheme(); render(true); }, [snap, th]); await pg.waitForTimeout(400); }
  await pg.evaluate(() => { S.tips = { today: true, debts: true, money: true, progress: true }; S.proTour = 0; save(true); window.tipsMaybe = () => {}; window.proTourNow = () => {}; });
  await pg.evaluate(() => { const r = document.documentElement.dataset; r.fondo = 'brillo-de-noche-tambien-de-dia'; r.anillo = 'colores-de-noche'; r.encabezado = 'titulo-grande-bajo-la-barra'; r.encabezadoEn = 'todas'; });
  await L.maqueta(pg, { css: p('corredor.css'), js: p('corredor.js'), extra: cssLista(op) });
  for (const j of ['hojas-detalle.js', 'ayuda.js', 'anillo-centro.js']) await pg.addScriptTag({ content: fs.readFileSync(p(j), 'utf8') });
  await pg.evaluate(a => { a.forEach(x => { if (!PANT.includes(x)) PANT.push(x); }); }, SUMAR);
  // Ajustes oscuro (fila 22 de PASE-V8): la maqueta de tanda2/ajustes (estilo + agrupado + plegable), cargada encima, como en plegable-comun.js
  if (op && op.ajustes) { const A = path.join(D, 'tanda2/ajustes');
    for (const c of ['ajustes-estilo.css', 'ajustes-agrupado.css']) await pg.addStyleTag({ content: fs.readFileSync(path.join(A, c), 'utf8') });
    await pg.addScriptTag({ content: fs.readFileSync(path.join(A, 'ajustes-agrupado.js'), 'utf8') });
    await pg.evaluate(r => { const ren = () => { const h = document.querySelector('#view .aj-grupo[data-g=app] .aj-rot'); if (h && h.textContent !== r) h.textContent = r; }; ren(); new MutationObserver(ren).observe(document.querySelector('#view'), { childList: true, subtree: true }); }, 'Preferencias');
    await pg.addStyleTag({ content: fs.readFileSync(path.join(A, 'plegable.css'), 'utf8') }); await pg.addScriptTag({ content: fs.readFileSync(path.join(A, 'plegable.js'), 'utf8') }); }
  await pg.waitForTimeout(1000); return [ctx, pg];
}
// lo tocable visible de un alcance (la misma forma de inventario.js)
const lista = scope => {
  const R = scope === 'sheet' ? document.querySelector('#sheetBody') : document.querySelector('.app');
  const vis = e => { const r = e.getBoundingClientRect(); return r.width > 0 && r.height > 0 && getComputedStyle(e).visibility !== 'hidden'; };
  const out = [], cnt = {};
  for (const e of R.querySelectorAll('[data-action]')) { if (scope !== 'sheet' && (e.closest('#sheet') || e.closest('nav'))) continue; if (!vis(e)) continue;
    const ds = JSON.stringify(Object.assign({}, e.dataset)); cnt[ds] = (cnt[ds] || 0); out.push({ scope, ds, i: cnt[ds]++, txt: (e.getAttribute('aria-label') || e.innerText || '').replace(/\s+/g, ' ').trim().slice(0, 60) }); }
  return out;
};
const tocar = s => { const R = s.scope === 'sheet' ? document.querySelector('#sheetBody') : document.querySelector('.app');
  const m = [...R.querySelectorAll('[data-action]')].filter(e => (s.scope === 'sheet' || !(e.closest('#sheet') || e.closest('nav'))) && JSON.stringify(Object.assign({}, e.dataset)) === s.ds && e.getBoundingClientRect().width > 0);
  const e = m[s.i]; if (!e) return false; e.click(); return true; };
// vuelve al estado de partida (mismo S, sin recargar) y repite el camino; tab 'settings' abre Ajustes
async function volver(pg, snap, tab, pasos, espera) {
  await pg.evaluate(([snap, tab]) => { if (askOpen()) $('confirmNo').click(); closeSheet(true); if (typeof tourI !== 'undefined' && tourI >= 0) endTour(); if (typeof wiz !== 'undefined' && wiz) { try { wiz = null; } catch (e) {} }
    const th = S.theme; S = JSON.parse(snap); S.theme = th; save(true); render(true); const b = document.querySelector(`nav [data-action=tab][data-tab=${tab === 'settings' ? 'today' : tab}]`); b.click(); if (tab === 'settings') shSettings(); }, [snap, tab]);
  await pg.waitForTimeout(450);
  // Ajustes plegable: todos los grupos abiertos (así se ve todo lo que hay)
  if (tab === 'settings') { await pg.evaluate(() => document.querySelectorAll('#view .aj-cab[aria-expanded=false]').forEach(b => b.click())); await pg.waitForTimeout(250); }
  for (const s of pasos) { const ok = await pg.evaluate(tocar, s); if (!ok) return false; await pg.waitForTimeout(espera || 650); if (await pg.evaluate(() => askOpen())) return false; }
  return true;
}
const quieto = async pg => { await pg.waitForTimeout(700); await pg.waitForFunction(() => !document.querySelector('.reel'), null, { timeout: 4000 }).catch(() => {}); await pg.waitForTimeout(150); };
module.exports = { D, O, L, T, HS, p, abrir, cssLista, lista, tocar, volver, quieto, SUMAR };
