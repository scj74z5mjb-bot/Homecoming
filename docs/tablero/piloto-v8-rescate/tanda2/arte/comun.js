// Tanda 2 · «Arte: dónde se queda y dónde sale» · piezas comunes de armar.js, lado.js, medir.js e inventario.js. Usa el arnés (lib.js) sin cambiarlo.
// Versiones de cada hoja:
//   app        = la 7.114 sin v8
//   final      = la maqueta «final» (la configuración de piezas-sueltas.js: corredor.css + vidrio-*.css + sus JS + los dataset de <html>)
//   sin-dibujo = final (corredor.css línea 274 ya esconde el dibujo de las hojas). En las 3 hojas del gasto del año, final + arte-sin-dibujo.css
//   al-lado    = final + tanda1/hojas-con-campos/hc-dibujo-al-lado.css (cargado al final, sin editarlo)
//   aprobada   = final, tal cual (solo para las 3 hojas del gasto del año: el recibo a 96 × 72, aprobado por Wil)
// FALLA=1 agrega falla.css al final en las versiones de la maqueta (para ver fallar medir.js).
const fs = require('fs'), path = require('path'); const L = require('../../lib'); const T = require('../../textos-lib');
const D = path.join(__dirname, '..', '..'), B = __dirname, p = x => path.join(D, x);
const ANCHOS = [[320, 568], [360, 780], [375, 667], [390, 844], [393, 852], [402, 874], [414, 896], [430, 932], [440, 956]];
const ALTO = Object.fromEntries(ANCHOS);
// lista de piezas-sueltas.js (la «final»), mismo orden
const CSS = ['vidrio.css', 'vidrio-espacios.css', 'vidrio-ayuda.css', 'vidrio-hojas.css', 'vidrio-hoja-fondo.css', 'vidrio-encabezado-390.css', 'vidrio-anillo.css', 'vidrio-anillo-centro.css', 'vidrio-fila-resaltada.css', 'vidrio-gasto-estados.css', 'vidrio-titulo-hojas.css'];
const AL_LADO = path.join(D, 'tanda1', 'hojas-con-campos', 'hc-dibujo-al-lado.css');
const SIN_GASTO = path.join(B, 'arte-sin-dibujo.css');
const FALLA = process.env.FALLA ? [path.join(B, process.env.FALLA === '1' ? 'falla.css' : process.env.FALLA)] : [];
// las hojas que suben desde abajo con dibujo en la 7.114. datos: ejemplo de loadDemo (y un cambio de datos, si hace falta). abrir: toques reales.
const tq = (pg, s) => pg.click(s, { timeout: 5000 });
const tab = async (pg, t) => { await tq(pg, `nav [data-action=tab][data-tab=${t}]`); await pg.waitForTimeout(1300); };
const gasto = async pg => { await tab(pg, 'savings'); await tq(pg, '#view [data-action=yr-list]'); await pg.waitForTimeout(1500); await tq(pg, '#sheet.open [data-action=yearly-view][data-id=y1]'); await pg.waitForTimeout(1800); };
const HOJAS = {
  'pago-extra': { nombre: 'Anotar un pago extra', clave: 'wings', datos: 'base', camino: 'Hoy › «Anotar un pago extra ›»', abrir: async pg => { await tab(pg, 'today'); await tq(pg, '#view [data-action=extra]'); await pg.waitForTimeout(1600); }, importa: '#xAmt', importaQue: 'campo «Monto»' },
  'por-dia': { nombre: 'Por día', clave: 'wallet_mini', datos: 'base', camino: 'Tu plata › «Por día ›»', abrir: async pg => { await tab(pg, 'savings'); await tq(pg, '#view [data-action=perday]'); await pg.waitForTimeout(1600); } },
  'que-podes-mover': { nombre: 'Qué podés mover', clave: 'coins_move', datos: 'tight', camino: 'ejemplo «tight» · Tu plata › «Qué podés mover ›» (sale solo cuando no alcanza)', abrir: async pg => { await tab(pg, 'savings'); await tq(pg, '#view [data-action=move]'); await pg.waitForTimeout(1600); } },
  'queres-ahorrar': { nombre: '¿Querés ahorrar? Acá te ayudo', clave: 'piggy', datos: 'base', camino: 'Progreso › «¿Querés ahorrar? Acá te ayudo ›»', importa: '#cahRows', importaQue: 'los pasos', abrir: async pg => { await tab(pg, 'progress'); await tq(pg, '#view [data-action=ahorrar]'); await pg.waitForTimeout(1600); } },
  'siguiente-meta': { nombre: 'Siguiente paso: tres meses (shSavNext)', clave: 'piggy', datos: 'base', camino: 'Progreso › «Siguiente paso ›»', abrir: async pg => { await tab(pg, 'progress'); await tq(pg, '#view [data-action=sav-next]'); await pg.waitForTimeout(1600); } },
  'camino': { nombre: 'Cuánto del camino llevás', clave: 'lamp', datos: 'base', camino: 'Progreso › «Cuánto del camino llevás ›»', abrir: async pg => { await tab(pg, 'progress'); await tq(pg, '#view [data-action=way]'); await pg.waitForTimeout(1600); } },
  'cual-conviene': { nombre: '¿Cuál me conviene?', clave: 'calc', datos: 'tight', camino: 'ejemplo «tight» · Deudas › «¿Cuál me conviene? ›» (sale solo cuando bola de nieve y avalancha dan distinto)', abrir: async pg => { await tab(pg, 'debts'); await tq(pg, '#view [data-action=method-info]'); await pg.waitForTimeout(1600); } },
  'lo-basico': { nombre: 'Lo básico', clave: 'wallet_mini', datos: 'base', camino: 'Tu plata › «Lo básico ›»', abrir: async pg => { await tab(pg, 'savings'); await tq(pg, '#view [data-action=ess]'); await pg.waitForTimeout(1600); }, importa: '#sheetBody input', importaQue: 'primer campo' },
  'gasto': { nombre: 'Un gasto del año (Marchamo)', clave: 'receipt', datos: 'base', gasto: true, camino: 'Tu plata › «Ver los 3 gastos del año ›» › Marchamo', abrir: gasto, importa: '#yvRows .runway strong', importaQue: 'el monto' },
  'gasto-de-cual': { nombre: '¿De cuál {mes} es este pago?', clave: 'receipt', datos: 'base', gasto: true, camino: 'Tu plata › gastos del año › Marchamo › Cambiar › Mes: Octubre › Guardar › «Ya lo pagué»', abrir: async pg => { await gasto(pg); await tq(pg, '#sheet.open [data-action=yearly][data-id=y1]'); await pg.waitForTimeout(1300); await pg.selectOption('#sheet.open #yMon', '10'); await tq(pg, '#sheet.open [data-action=yearly-save]'); await pg.waitForTimeout(1600); await tq(pg, '#sheet.open [data-action=yearly-paid]'); await pg.waitForTimeout(1600); }, importa: '#yvWhich', importaQue: 'las dos cajitas' },
  'gasto-ya-anotaste': { nombre: 'Ya anotaste el de {mes} {año}… ¿Es otro pago?', clave: 'receipt', datos: 'base', gasto: true, cambio: () => { const y = S.yearly.find(x => x.id === 'y1'); y.paid = '2025-12-10'; delete y.next; save(true); render(); }, camino: 'dato: Marchamo con un pago anotado el 10 dic 2025 (puesto en S, no por toques) · Tu plata › gastos del año › Marchamo › «Ya lo pagué»', abrir: async pg => { await gasto(pg); await tq(pg, '#sheet.open [data-action=yearly-paid]'); await pg.waitForTimeout(1600); }, importa: '.yv-aq', importaQue: 'la pregunta' },
};
// lo primero que importa, si la hoja no tiene uno propio arriba: el primer dato grande (.big / .mx-hero / .bar / input) dentro de #sheetBody
const IMPORTA_DEF = '#sheetBody .big, #sheetBody .mx-hero, #sheetBody input, #sheetBody select, #sheetBody .bar, #sheetBody .cajitas';
const versiones = h => HOJAS[h].gasto ? ['app', 'aprobada', 'sin-dibujo'] : ['app', 'sin-dibujo', 'al-lado'];
function cssDe(h, v) { if (v === 'app') return null; const extra = CSS.map(p); if (v === 'al-lado') extra.push(AL_LADO); if (v === 'sin-dibujo' && HOJAS[h] && HOJAS[h].gasto) extra.push(SIN_GASTO); return extra.concat(FALLA); }
async function maqueta(pg, extra) {
  if (!extra) { await L.maqueta(pg, null); return; }
  await pg.evaluate(() => { const r = document.documentElement.dataset; r.fondo = 'brillo-de-noche-tambien-de-dia'; r.anillo = 'colores-de-noche'; r.encabezado = 'titulo-grande-bajo-la-barra'; r.encabezadoEn = 'todas'; });
  await L.maqueta(pg, { css: p('corredor.css'), js: p('corredor.js'), extra });
  for (const j of ['hojas-detalle.js', 'ayuda.js', 'anillo-centro.js']) await pg.addScriptTag({ content: fs.readFileSync(p(j), 'utf8') });
}
// abre una hoja en una versión: página nueva, ejemplo, maqueta, toques. Devuelve [ctx, pg]. Lanza error si la hoja no abrió.
async function abrir(br, h, v, w, th, alto) {
  const H = HOJAS[h]; const [ctx, pg] = await L.nuevo(br, w, alto || ALTO[w]); await L.estado(pg, H.datos, th);
  if (H.cambio) { await pg.evaluate(H.cambio); await pg.waitForTimeout(400); }
  await maqueta(pg, cssDe(h, v)); await pg.waitForTimeout(1200);
  await H.abrir(pg); await pg.waitForTimeout(500);
  if (!(await pg.evaluate(() => !!document.querySelector('#sheet.open')))) throw new Error('la hoja no abrió: ' + h + ' ' + v);
  return [ctx, pg];
}
const tn = th => th === 'light' ? 'dia' : 'noche';
// medidas de la hoja abierta (px de CSS). El dibujo: el .card-art directo de #sheetBody.
const geo = (sel) => { const S0 = document.querySelector('#sheet.open'), B0 = S0.querySelector('#sheetBody'), r0 = S0.getBoundingClientRect();
  const vis = el => { const r = el.getBoundingClientRect(), s = getComputedStyle(el); return r.width > 0 && r.height > 0 && s.display !== 'none' && s.visibility !== 'hidden' && !el.closest('details:not([open]) > :not(summary)'); };
  const caja = el => { const r = el.getBoundingClientRect(); return { id: el.id || el.getAttribute('data-action') || (typeof el.className === 'string' ? el.className.split(' ')[0] : '') || el.tagName.toLowerCase(), top: +r.top.toFixed(1), bottom: +r.bottom.toFixed(1), left: +r.left.toFixed(1), right: +r.right.toFixed(1), w: +r.width.toFixed(1), h: +r.height.toFixed(1) }; };
  const art = B0.querySelector(':scope>.card-art'); const artV = art && vis(art) ? caja(art) : null;
  const h = B0.querySelector(':scope>h3'); let lineas = null; if (h) { const rg = document.createRange(); rg.selectNodeContents(h); lineas = new Set([...rg.getClientRects()].filter(x => x.width > 1).map(x => Math.round(x.top))).size; }
  // lo que se toca: lo que la persona puede tocar dentro de la hoja (sin el que está dentro de otro que se toca)
  const toques = [...S0.querySelectorAll('button,summary,input,select,textarea,a[href],[role=button],[data-action]')].filter(vis).filter(e => !e.parentElement.closest('button,[data-action],a[href]')).map(caja);
  // el dibujo no toca: texto, campos, botones
  let toca = []; if (artV) { const R = art.getBoundingClientRect(); const cruza = x => Math.min(x.right, R.right) - Math.max(x.left, R.left) > 0.5 && Math.min(x.bottom, R.bottom) - Math.max(x.top, R.top) > 0.5;
    const tw = document.createTreeWalker(S0, NodeFilter.SHOW_TEXT); let n; while ((n = tw.nextNode())) { if (!n.textContent.trim() || art.contains(n)) continue; const pe = n.parentElement; if (!vis(pe)) continue; const rg = document.createRange(); rg.selectNodeContents(n); for (const x of rg.getClientRects()) if (x.width > 0.5 && cruza(x)) { toca.push('texto «' + n.textContent.trim().slice(0, 30) + '»'); break; } }
    for (const f of S0.querySelectorAll('input,select,textarea,button,[data-action],a[href]')) { if (!vis(f) || art.contains(f) || f.contains(art)) continue; if (cruza(f.getBoundingClientRect())) toca.push('campo/botón ' + (f.id || f.getAttribute('data-action') || f.className)); } }
  const imp = sel ? [...S0.querySelectorAll(sel)].find(vis) : null;
  return { pantalla: [innerWidth, innerHeight], hoja: caja(S0), alto: Math.round(r0.height), altoTodo: Math.round(S0.scrollHeight), desliza: S0.scrollHeight > S0.clientHeight + 2,
    titulo: h ? { texto: h.textContent.trim(), letra: getComputedStyle(h).fontSize + '/' + getComputedStyle(h).fontWeight, lineas, caja: caja(h) } : null,
    dibujo: artV, dibujoToca: [...new Set(toca)], toques, importa: imp ? { id: caja(imp).id, desdeArriba: +(imp.getBoundingClientRect().top - r0.top).toFixed(1) } : null };
};
const importaDe = h => HOJAS[h].importa || IMPORTA_DEF;
// pool de trabajos (de a N a la vez)
async function pool(trabajos, n) { let i = 0; const uno = async () => { while (i < trabajos.length) { const t = trabajos[i++]; await t(); } }; await Promise.all(Array.from({ length: n }, uno)); }
// recorte de la foto entera (las fotos con «clip» pintan mal el desenfoque de la hoja; ver MEDIDAS-hojas-con-campos)
async function recorte(pg, file, clip) { const tmp = file + '.entera.png'; await pg.screenshot({ path: tmp });
  require('child_process').execFileSync('python3', ['-c', 'import sys;from PIL import Image;im=Image.open(sys.argv[1]);x,y,w,h=[float(v) for v in sys.argv[3:7]];s=float(sys.argv[7]);im.crop((round(x*s),round(y*s),round((x+w)*s),round((y+h)*s))).save(sys.argv[2])', tmp, file, clip.x, clip.y, clip.width, clip.height, 2].map(String)); fs.rmSync(tmp); }
module.exports = { L, T, D, B, ANCHOS, ALTO, CSS, HOJAS, versiones, cssDe, maqueta, abrir, tn, geo, importaDe, pool, recorte, tab, tq };
