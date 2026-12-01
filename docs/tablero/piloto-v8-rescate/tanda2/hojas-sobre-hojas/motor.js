// Tanda 2 · hojas sobre hojas · motor común de armar/medir/lado.
// Dos columnas, las dos con la maqueta «final» de la v8 (la misma configuración de ejemplo-del-hilo.js):
//   «hoy» = Como funciona hoy (PANT de la 7.114, confirmación encima)
//   «sin» = Sin hoja sobre hoja (PANT + SUMAR, confirmación dentro de la hoja con dentro.js)
const fs = require('fs'), path = require('path');
const D = '/mnt/project-files/diseno/v8-piloto'; const L = require(D + '/lib'); const T = require(D + '/textos-lib'); const p = x => path.join(D, x); const O = __dirname;
const CSS = ['vidrio.css', 'vidrio-espacios.css', 'vidrio-ayuda.css', 'vidrio-hojas.css', 'vidrio-hoja-fondo.css', 'vidrio-encabezado-390.css', 'vidrio-anillo.css', 'vidrio-anillo-centro.css', 'vidrio-fila-resaltada.css', 'vidrio-titulo-gasto.css', 'vidrio-gasto-estados.css', 'vidrio-titulo-hojas.css', 'vidrio-hoja-cajas.css']; // hilo de diseño, 13 nov 00:06Z: suma el arreglo de la caja clara de «¿Querés ahorrar?»
// Lo que hay que sumar a PANT para que ninguna hoja abra otra hoja encima (sale del inventario; ver MEDIDAS)
const SUMAR = ['yv', 'ahorrar', 'bg'];
const ANCHOS = [[320, 568], [360, 780], [375, 812], [390, 844], [393, 852], [402, 874], [414, 896], [430, 932], [440, 956]];
const COL = { hoy: 'Como funciona hoy', sin: 'Sin hoja sobre hoja' };

async function abrir(br, w, h, th, col, falla, inicio) {
  const [ctx, pg] = await L.nuevo(br, w, h); await L.estado(pg, 'base', th);
  if (inicio) { await pg.evaluate(([s, th]) => { S = JSON.parse(s); S.theme = th; save(true); applyTheme(); render(true); }, [fs.readFileSync(path.join(O, 'datos', inicio), 'utf8'), th]); await pg.waitForTimeout(500); }
  // los consejos de cada pestaña no salen solos (igual en las dos columnas): si no, tapan la pantalla al volver a la pestaña
  await pg.evaluate(() => { S.tips = { today: true, debts: true, money: true, progress: true }; S.proTour = 0; save(true); });
  await pg.evaluate(() => { const r = document.documentElement.dataset; r.fondo = 'brillo-de-noche-tambien-de-dia'; r.anillo = 'colores-de-noche'; r.encabezado = 'titulo-grande-bajo-la-barra'; r.encabezadoEn = 'todas'; });
  await L.maqueta(pg, { css: p('corredor.css'), js: p('corredor.js'), extra: CSS.map(p) });
  for (const j of ['hojas-detalle.js', 'ayuda.js', 'anillo-centro.js']) await pg.addScriptTag({ content: fs.readFileSync(p(j), 'utf8') });
  if (col === 'sin') { await pg.evaluate(a => { a.forEach(x => { if (!PANT.includes(x)) PANT.push(x); }); }, SUMAR); if (process.env.CONF !== 'encima') await pg.addScriptTag({ content: fs.readFileSync(path.join(O, 'dentro.js'), 'utf8') }); } // hilo de diseño, 13 nov: CONF=encima deja la confirmación crema encima (la combinación que se recomienda)
  if (falla && falla.col === col && falla.css) await pg.addStyleTag({ content: falla.css });
  if (falla && falla.col === col && falla.js) await pg.addScriptTag({ content: falla.js });
  await pg.waitForTimeout(1200); return [ctx, pg];
}
const clic = async (pg, sel) => { await pg.locator(sel).first().click({ timeout: 5000 }); };
const tab = t => async pg => { await clic(pg, `nav [data-action=tab][data-tab=${t}]`); };
const fila = (scope, accion, texto) => async pg => { const loc = pg.locator(`${scope} [data-action=${accion}]`).filter({ hasText: texto }).or(pg.locator(`${scope} [data-action=${accion}][aria-label*="${texto}"]`)); await loc.first().click({ timeout: 5000 }); };
// espera a que los números que ruedan (carretes, 0,9–1,8 s) terminen: la app los cambia por el texto fijo a los 1,9 s
const quieto = async pg => { await pg.waitForTimeout(1100); await pg.waitForFunction(() => !document.querySelector('.reel'), null, { timeout: 4000 }).catch(() => {}); await pg.waitForTimeout(150); };
// Cada paso: nombre corto, camino en palabras de la app, y qué tocar. El paso 0 es la pestaña.
const EJ = {
  A: { titulo: 'Tu plata › Gastos del año › Marchamo › Cambiar', pasos: [
    { n: '0-tu-plata', camino: 'Tu plata', hacer: tab('savings') },
    { n: '1-gastos-del-ano', camino: 'Tu plata › Gastos del año', hacer: pg => clic(pg, '#view [data-action=yr-list]') },
    { n: '2-marchamo', camino: 'Tu plata › Gastos del año › Marchamo', hacer: pg => clic(pg, '#sheet.open [data-action=yearly-view][data-id=y1]') },
    { n: '3-cambiar', camino: 'Tu plata › Gastos del año › Marchamo › Cambiar', hacer: pg => clic(pg, '#sheet.open [data-action=yearly][data-id=y1]') } ] },
  B: { titulo: 'Deudas › Tarjeta › Cambiar › Quitar de mi plan', pasos: [
    { n: '0-deudas', camino: 'Deudas', hacer: tab('debts') },
    { n: '1-tarjeta', camino: 'Deudas › Tarjeta', hacer: fila('#view', 'dhist', 'Tarjeta') },
    { n: '2-cambiar', camino: 'Deudas › Tarjeta › Cambiar', hacer: pg => clic(pg, '#sheet.open [data-action=edit]') },
    { n: '3-quitar', camino: 'Deudas › Tarjeta › Cambiar › Quitar de mi plan (la confirmación)', hacer: pg => clic(pg, '#sheet.open [data-action=debt-remove]') } ] },
  C: { titulo: 'Tu plata (con el PRO) › Casa › Ver todos › un gasto › Quitar', inicio: 'estado-pro.json', pasos: [
    { n: '0-tu-plata', camino: 'Tu plata (con el PRO)', hacer: tab('savings') },
    { n: '1-casa', camino: 'Tu plata › Casa', hacer: pg => clic(pg, '#view [data-action=bg-g][data-g=casa]') },
    { n: '2-ver-todos', camino: 'Tu plata › Casa › Ver todos', hacer: pg => clic(pg, '#sheet.open [data-action=bg-list]') },
    { n: '3-gasto', camino: 'Tu plata › Casa › Ver todos › un gasto (₡14,000)', hacer: pg => clic(pg, '#sheet.open [data-action=pf-g]') },
    { n: '4-quitar', camino: 'Tu plata › Casa › Ver todos › un gasto › Quitar (la confirmación)', hacer: pg => clic(pg, '#sheet.open [data-action=pf-rm]') } ] },
  D: { titulo: 'Progreso › ¿Querés ahorrar? Acá te ayudo › Agregué', pasos: [
    { n: '0-progreso', camino: 'Progreso', hacer: tab('progress') },
    { n: '1-querés-ahorrar', camino: 'Progreso › ¿Querés ahorrar? Acá te ayudo', hacer: pg => clic(pg, '#view [data-action=ahorrar]') },
    { n: '2-agregue', camino: 'Progreso › ¿Querés ahorrar? Acá te ayudo › Agregué', hacer: pg => clic(pg, '#sheet.open [data-action=fund][data-k=add]') } ] },
};
// Estado: capas abiertas, si hay confirmación, la pestaña y los datos (S sin el tema)
const firma = pg => pg.evaluate(() => {
  const s = JSON.stringify(Object.assign({}, S, { theme: null })); let h = 5381; for (let i = 0; i < s.length; i++) h = ((h << 5) + h + s.charCodeAt(i)) >>> 0;
  const c = $('confirm');
  return { capas: sheetOpen() ? [...SH.map(r => shName(r)), $('sheet').dataset.n || ''] : [], full: sheetOpen() && $('sheet').classList.contains('full'), confirm: askOpen(), dentro: c.classList.contains('hs-dentro'), tab, datos: s.length + '-' + h.toString(36),
    titulo: sheetOpen() ? (($('sheetBody').querySelector('h3') || {}).textContent || '').replace(/\s+/g, ' ').trim() : '' };
});
// «no se pierde nada»: lo de arriba (la hoja o pantalla de encima, o la pestaña) más la confirmación si está aparte
async function textos(pg) {
  const f = await pg.evaluate(() => ({ hoja: sheetOpen(), conf: askOpen(), dentro: $('confirm').classList.contains('hs-dentro') }));
  let v = (await T.visibles(pg, f.hoja ? '#sheet.open' : '#view')) || [];
  if (f.conf && !f.dentro) v = v.concat((await T.visibles(pg, '#confirm.open')) || []);
  return v;
}
// fuera / cortado / encimado: la misma revisión de revisar5.js, pero en cada capa por separado (la hoja de arriba o la pestaña, y la confirmación si está aparte).
// Lo de una capa tapada por la de encima no cuenta como encimado: está tapado a propósito por el fondo oscurecido.
const revisarEn = sel => {
  const W = innerWidth, R = document.querySelector(sel); if (!R) return { fuera: [], cortado: [], encima: [] };
  const vis = el => { const r = el.getBoundingClientRect(), s = getComputedStyle(el); return r.width > 0 && r.height > 0 && s.display !== 'none' && s.visibility !== 'hidden' && s.opacity !== '0' && !el.closest('details:not([open]) > :not(summary)'); };
  const todos = [R, ...R.querySelectorAll('*')].filter(vis);
  const fuera = todos.filter(el => { const r = el.getBoundingClientRect(); return r.right > W + 0.5 || r.left < -0.5; }).map(el => (el.id || el.className || el.tagName) + ' ' + Math.round(el.getBoundingClientRect().left) + '→' + Math.round(el.getBoundingClientRect().right));
  const textos = todos.filter(el => [...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim()) || el.tagName === 'INPUT');
  const fb = document.querySelector('#sheet.open .full-bar'), fbB = fb ? fb.getBoundingClientRect().bottom - 14 : -1;
  const tapado = el => sel.startsWith('#sheet') && fb && !fb.contains(el) && el.getBoundingClientRect().top < fbB;
  const cortado = textos.filter(el => el.scrollWidth > el.clientWidth + 1 && el.clientWidth > 0 && getComputedStyle(el).overflowX !== 'visible' || (el.tagName === 'INPUT' && el.scrollWidth > el.clientWidth + 1)).map(el => (el.id || el.className || el.tagName) + ' ' + el.scrollWidth + '>' + el.clientWidth);
  const rects = textos.filter(el => !tapado(el)).map(el => { const rg = document.createRange(); rg.selectNodeContents(el); return { el, rs: [...rg.getClientRects()].filter(r => r.width > 1 && r.height > 1) }; });
  const encima = [];
  for (let i = 0; i < rects.length; i++) for (let j = i + 1; j < rects.length; j++) { const a = rects[i], b = rects[j]; if (a.el.contains(b.el) || b.el.contains(a.el)) continue;
    for (const ra of a.rs) for (const rb of b.rs) { const x = Math.min(ra.right, rb.right) - Math.max(ra.left, rb.left), y = Math.min(ra.bottom, rb.bottom) - Math.max(ra.top, rb.top); if (x > 2 && y > 2) encima.push(a.el.textContent.trim().slice(0, 25) + ' ✕ ' + b.el.textContent.trim().slice(0, 25)); } }
  return { fuera, cortado, encima: [...new Set(encima)] };
};
async function revisar(pg) {
  const f = await pg.evaluate(() => ({ hoja: sheetOpen(), conf: askOpen(), dentro: $('confirm').classList.contains('hs-dentro') }));
  const a = await pg.evaluate(revisarEn, f.hoja ? '#sheet.open' : '#view');
  if (f.conf && !f.dentro) { const b = await pg.evaluate(revisarEn, '#confirm.open'); for (const k of ['fuera', 'cortado', 'encima']) a[k] = a[k].concat(b[k]); }
  // además: la confirmación dentro de la hoja no puede quedar fuera de lo que se ve sin deslizar a mano (la app la lleva a la vista)
  if (f.conf) { const r = await pg.evaluate(() => { const c = $('confirm').getBoundingClientRect(); return [c.top, c.bottom, innerHeight]; }); if (r[0] < 0 || r[1] > r[2] + 0.5) a.fuera.push(`#confirm fuera de lo que se ve: ${r.map(Math.round).join('/')}`); }
  return a;
}
// Volver un paso: «boton» (‹ Atrás de la pantalla, el botón de la hoja o «Cancelar» de la confirmación), «navegador» (pg.goBack), «arrastre» (solo hojas que suben)
async function volver(pg, modo) {
  const f = await pg.evaluate(() => ({ hoja: sheetOpen(), full: $('sheet').classList.contains('full'), conf: askOpen() }));
  if (modo === 'navegador') { await pg.goBack({ timeout: 2500, waitUntil: 'commit' }).catch(() => {}); return 'pg.goBack()'; }
  if (modo === 'arrastre') { if (!f.hoja || f.full || f.conf) return null;
    await pg.evaluate(() => { const sh = $('sheet'); sh.scrollTop = 0; const ev = (n, y) => { const e = new Event(n, { bubbles: true, cancelable: true }); const t = y == null ? [] : [{ clientY: y }]; Object.defineProperty(e, 'touches', { value: t }); sh.dispatchEvent(e); };
      const y0 = sh.getBoundingClientRect().top + 30; ev('touchstart', y0); for (let d = 20; d <= 220; d += 20) ev('touchmove', y0 + d); ev('touchend', null); });
    return 'arrastrar 220 px hacia abajo'; }
  if (f.conf) { await clic(pg, '#confirm.open [data-action=confirm-no]'); return 'Cancelar'; }
  if (f.hoja && f.full) { await clic(pg, '#sheet.open #fullBar [data-action=full-back]'); return '‹ Atrás'; }
  if (f.hoja) { const b = await pg.evaluate(() => { const L = [...document.querySelectorAll('#sheetBody [data-action=sheet-back], #sheetBody [data-action=close]')].filter(e => e.getBoundingClientRect().width > 0); return L.length ? L[L.length - 1].innerText.trim() : null; });
    if (b) { await pg.evaluate(() => { const L = [...document.querySelectorAll('#sheetBody [data-action=sheet-back], #sheetBody [data-action=close]')].filter(e => e.getBoundingClientRect().width > 0); L[L.length - 1].scrollIntoView({ block: 'center' }); }); await pg.waitForTimeout(200);
      await pg.locator('#sheetBody [data-action=sheet-back]:visible, #sheetBody [data-action=close]:visible').last().click(); return 'botón «' + b + '»'; }
    await pg.mouse.click(Math.round((await pg.viewportSize()).width / 2), 6); return 'tocar afuera (la hoja no tiene botón para cerrar)'; }
  return null;
}
module.exports = { quieto, abrir, EJ, firma, textos, revisar, volver, SUMAR, ANCHOS, COL, T, L, O, D };
