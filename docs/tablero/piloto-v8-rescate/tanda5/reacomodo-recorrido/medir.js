// Prueba de la maqueta del recorrido. Sale con 1 si algo falla.
// Uso: node medir.js [--rapido]        PROPS=recorrido-al-dia,recorrido-por-paradas (por omisión las dos)
//      FALLA=<regla> node medir.js     sabotaje (matriz corta): existe | pantalla | cubre | tapa | toque | cortado | espacio | pasos | final | perdido | contraste | error
// Qué mide en CADA paso de cada recorrido (con «Siguiente» de verdad):
//   iluminado-existe      lo que el paso ilumina existe, se ve, y la ventana está puesta
//   iluminado-en-pantalla la ventana queda entera dentro de la pantalla y está sobre el elemento
//   ventana-cubre-60      la ventana cubre el 60 % o más de lo que se ve del elemento (la regla de recorrido.cjs); los cortes de la app en pantallas bajas, en CORTES (lista exacta)
//   tarjeta-no-tapa       la tarjeta no pisa la ventana (0 px²) y queda entera dentro de la pantalla
//   toque-44              «Siguiente»/«Listo» y «Saltar» miden 44 × 44 o más
//   tarjeta-entera        nada de la tarjeta sale de ella ni queda cortado (título, texto, línea de paradas, botones)
//   espacio-8px           «todo con su espacio» dentro de la tarjeta (espacio-lib, 8 px; 4 dentro de un mismo control)
//   pasos                 salen los pasos esperados, en orden: los de la v8 de hoy (datos/sondeo.json) con los cambios declarados; en el viaje,
//                         cada parada en su pestaña y la línea marca la parada (vistas llenas, la de ahora resaltada, 5 en total)
//   llega-al-final        después del último «Listo» el recorrido está cerrado, la app está en la pestaña que toca, sin hoja, y S es el mismo
//                         (todo S menos las marcas del recorrido, que se comprueban aparte)
//   no-se-pierde          (a) cada pestaña, sin recorrido abierto, dice lo mismo con mi capa que sin ella (lista de permitidos vacía);
//                         (b) cada paso de la v8 de hoy sigue saliendo, salvo los de PERMITIDOS (lista exacta, con su porqué)
//   contraste-texto / contraste-graficos   contraste8.py sobre la foto de la tarjeta (texto 4,5:1; la línea de paradas 3:1)
//   sin-errores           la consola no trae errores
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const H = require('./h'), R = require('./rec');
const { pegados } = require('/mnt/project-files/diseno/v8-piloto/espacio-lib.js');
const FALLA = process.env.FALLA || '', RAPIDO = process.argv.includes('--rapido') || !!FALLA || !!process.env.SOLO; // SOLO (una combinación) nunca escribe sobre los datos de la corrida completa
const PROPS = (process.env.PROPS || 'recorrido-al-dia,recorrido-por-paradas').split(',');
const SOND = JSON.parse(fs.readFileSync(path.join(__dirname, 'datos', 'sondeo.json'), 'utf8'));
const SUF = PROPS.length === 1 ? '-' + PROPS[0].replace('recorrido-', '') : ''; // una sola propuesta: sus archivos llevan su nombre y no pisan los de la corrida de las dos
let PROP_AHORA = '';
const TMP = path.join(process.env.HC_SCRATCH || '/tmp', 'reac-recorrido', 'contraste' + (FALLA ? '-falla-' + FALLA : '') + SUF); fs.rmSync(TMP, { recursive: true, force: true }); fs.mkdirSync(TMP, { recursive: true });
const ALTO = { 320: 568, 360: 740, 375: 667, 390: 844, 393: 852, 402: 874, 414: 896, 430: 932, 440: 956 };
const ANCHOS = [320, 360, 375, 390, 393, 402, 414, 430, 440];

// ---- lista de permitidos EXACTA de «no se pierde nada» (b): pasos de la v8 de hoy que ya no salen, con su porqué
const PERMITIDOS = [
  { recorrido: 'pro', paso: 'pro_t2_t', por: 'con el reacomodo de Tu plata los grupos viven en la pantalla «Lo básico»; el recorrido no entra a una pantalla (abrir una hoja lo cierra)' },
  { recorrido: 'pro', paso: 'pro_t3_t', por: '«Cambiar montos» (#bgEdit) queda dentro de la pantalla «Lo básico»' },
  { recorrido: 'pro', paso: 'pro_t4_t', por: '«Pegar lo del banco» queda dentro de la pantalla «Lo básico» (en el ejemplo ya no salía: el botón no está)' },
];
// ---- cortes de la app en pantallas bajas (regla ventana-cubre-60): lista exacta
const CORTES = [
  { w: 320, paso: 'ct_mn2_t', props: ['recorrido-al-dia'], por: '«Tu mes» no cabe entera sobre la tarjeta a 320 × 568: la app la corta entre dos filas (spec 6l G). Ya pasa en la v8 de hoy' },
  { w: 320, paso: 'ct_debts2_t', por: 'NUEVO con esta capa: el camino (3 paradas y la marca, 378 px) no cabe sobre la tarjeta a 320 × 568; la ventana enseña las dos primeras paradas' },
];
// frases que cambian en un paso que sigue saliendo (la clave vieja → la nueva)
const CAMBIAN = { ct_debts3_b: 'rec_debts3_b', pro_t1_b: 'rec_pro_b' };

// ---- sabotajes: uno por regla
const SAB = {
  existe: { css: '#view .rc-ruta{visibility:hidden!important}#view #jarHero{visibility:hidden!important}' },
  // (un primer sabotaje, correr el elemento 220 px a la izquierda, no hizo fallar la regla: la app recorta la ventana al borde de la pantalla y la deja sobre lo que se ve.
  //  Este corre la capa entera 70 px hacia arriba: la ventana ya no está sobre lo iluminado y, arriba, sale de la pantalla)
  pantalla: { css: '#tourLayer{transform:translateY(-70px)!important}' },
  cubre: { css: '#view #jarHero{min-height:1500px!important}#view #planHead{min-height:1500px!important}' },
  tapa: { css: '.tour{transform:translateY(-140px)!important}' },
  toque: { css: '.tour .btnrow .btn{min-height:36px!important;height:36px!important;padding-top:0!important;padding-bottom:0!important}' },
  cortado: { css: '.tour h3{white-space:nowrap!important;width:640px!important}.tour .rec-linea{margin-left:-48px!important}' },
  espacio: { css: '.tour .rec-linea{margin-bottom:-6px!important}.tour .tour-dots{margin-top:2px!important;margin-bottom:-12px!important}' },
  pasos: { js: `(function(){const o=TIPS.today;TIPS.today=function(){return o.apply(this,arguments).filter(x=>x.t!=='an_door');};})()` },
  final: { js: `(function(){const o=window.endTour;window.endTour=function(){const r=o.apply(this,arguments);S.budget=(+S.budget||0)+1;tab='progress';return r;};})()` },
  perdido: { css: '#view #planOrder{display:none!important}' },
  contraste: { css: '.tour p{color:#C9C3B8!important}.tour .rec-linea .rec-p,.tour .rec-linea .rec-aro,.tour .rec-linea .rec-t{stroke:#E8E2D6!important}.tour .rec-linea .rec-p.vista,.tour .rec-linea .rec-p.ahora,.tour .rec-linea .rec-tallo{fill:#E8E2D6!important}.tour .tour-dots i{background:#F3EEE4!important}' },
  // solo «en la barra»
  riel: { css: 'html[data-rec=barra] .tour.rec-barra .rec-linea svg{transform:translateX(14px)!important}' },
  flota: { css: 'html[data-rec=barra] .tour.rec-barra{bottom:150px!important}' },
  tapada: { css: 'html[data-rec=barra] body.rec-b .tabs{z-index:10!important}' },
  sinmarca: { css: 'html[data-rec=barra] .tabs .tab.rec-aqui{outline:none!important}' },
  error: { js: `setInterval(()=>{console.error('sabotaje: error de consola')},400)` },
};
if (FALLA && !SAB[FALLA]) { console.error('FALLA desconocida: ' + FALLA + ' (' + Object.keys(SAB).join(' | ') + ')'); process.exit(2); }

const PASOS = []; let QUIETO_AHORA = false;
const RES = {}; const ok = (regla, cond, det) => { const r = RES[regla] = RES[regla] || { n: 0, mal: [] }; r.n++; if (!cond) r.mal.push(det); };
const inter = (a, b) => Math.max(0, Math.min(a.x + a.w, b.x + b.w) - Math.max(a.x, b.x)) * Math.max(0, Math.min(a.y + a.h, b.y + b.h) - Math.max(a.y, b.y));

// pasos esperados: los de la v8 de hoy en ese estado, con los cambios declarados
function esperados(prop, st, tb) {
  const hoy = (SOND.hoy[st][tb] || { pasos: [] }).pasos.map(p => p.kt);
  if (tb === 'today') { const k = hoy.indexOf('ct_today4_t'); return k < 0 ? hoy.concat(['an_door']) : hoy.slice(0, k).concat(['an_door'], hoy.slice(k)); }
  if (tb === 'pro') return hoy.length ? ['pro_t1_t'] : [];
  return hoy;
}
function viajeEsperado(st) {
  const hoy = SOND.hoy[st], t = hoy.today.pasos.map(p => p.kt), d = hoy.debts.pasos.map(p => p.kt), pr = hoy.progress.pasos.map(p => p.kt);
  const L = [[t.includes('ct_today2_t') ? 'ct_today2_t' : t[0], 'today', 0], [d.includes('ct_debts2_t') ? 'ct_debts2_t' : 'ct_debts1_t', 'debts', 1], ['an_door', 'debts', 2], ['ct_mn1_t', 'savings', 3], ['ct_prog1_t', 'progress', 4]];
  if (pr.includes('ct_prog_int_t')) L.push(['ct_prog_int_t', 'progress', 4]);
  return L;
}
const TEXTOS = () => { const v = document.getElementById('view'); const o = {}; v.innerText.split('\n').map(s => s.replace(/\s+/g, ' ').trim()).filter(Boolean).forEach(s => { o[s] = (o[s] || 0) + 1; }); return o; };
const reset = pg => pg.evaluate(() => { try { if (tourI >= 0) endTour(false); } catch (e) {} if (sheetOpen()) closeSheet(true); setScr = null; S.toured = true; S.tips = { today: 1, debts: 1, money: 1, savings: 1, progress: 1 }; S.proTour = 2; delete S.tourStep; delete S.proStep; Object.keys(tourHold).forEach(k => delete tourHold[k]); tourAfter = null; save(true); tab = 'today'; render(); scrollTo(0, 0); });
const ABRE = {
  ayuda: tb => async pg => { await pg.click(`#nav [data-action=tab][data-tab=${tb}]`); await pg.waitForTimeout(450); await pg.click('.door.how[data-action=tour][data-tt]'); },
  pro: () => pg => pg.evaluate(() => { tab = 'savings'; render(); startTour('pro', 0); }),
  solo: () => pg => pg.evaluate(() => { S.toured = false; delete S.tips; delete S.tourStep; save(true); startTour(); }),
  otraVez: () => async pg => { await pg.evaluate(() => document.querySelector('[data-action=settings]').click()); await pg.waitForTimeout(600); await pg.evaluate(() => document.querySelector('[data-action=tour]:not([data-tt])').click()); },
};
// «en la barra»: la franja, la barra y el riel en el paso abierto
const BARRAINFO = () => {
  const c = document.getElementById('tour'), C = c.getBoundingClientRect(), n = document.querySelector('.tabs'), N = n.getBoundingClientRect(), tabs = [...n.querySelectorAll('.tab')];
  const cv = document.createElement('canvas'); cv.width = cv.height = 1; const cx2 = cv.getContext('2d', { willReadFrequently: true });
  const rgb = col => { cx2.clearRect(0, 0, 1, 1); cx2.fillStyle = '#000'; cx2.fillStyle = col; cx2.fillRect(0, 0, 1, 1); const d = cx2.getImageData(0, 0, 1, 1).data; return [d[0], d[1], d[2]]; };
  const lugares = tabs.map(e => { const r = e.getBoundingClientRect(), cx = r.left + r.width / 2, cy = r.top + r.height / 2, top = document.elementFromPoint(cx, cy), cs = getComputedStyle(e), ac = e.getAttribute('aria-current');
    return { cx, encima: !!top && !!top.closest('.tabs'), aqui: e.classList.contains('rec-aqui'), activa: !!ac && ac !== 'false', aro: cs.outlineStyle + ' ' + cs.outlineWidth, aroColor: rgb(cs.outlineColor) }; });
  const x = tourL[tourI], el = x && document.querySelector(x.sel), pieza = document.querySelector('#tourLayer .tour-c');
  return { franja: { x: C.left, y: C.top, w: C.width, h: C.height, b: C.bottom, pos: getComputedStyle(c).position }, barraTop: N.top, lugares, puntos: [...c.querySelectorAll('.rec-linea .rec-p')].map(s => { const r = s.getBoundingClientRect(); return r.left + r.width / 2; }),
    paradas: tourL.map(y => y.parada || 0), i: tourI, enBarra: !!el && !!el.closest('.tabs'), ventanaApagada: pieza ? getComputedStyle(pieza).opacity === '0' : null, fondoBarra: rgb(getComputedStyle(n).backgroundColor) };
};
// mide la tarjeta en el paso abierto
const TARJETA = () => {
  const c = document.getElementById('tour'), C = c.getBoundingClientRect(), mal = [];
  const vis = e => e.checkVisibility ? e.checkVisibility({ opacityProperty: true, visibilityProperty: true }) : true;
  for (const e of c.querySelectorAll('*')) { if (!vis(e)) continue; const cs = getComputedStyle(e); if (cs.position === 'absolute' && parseFloat(cs.width) <= 1) continue; // la cuenta, solo para el lector de pantalla
    const r = e.getBoundingClientRect(); if (r.width < 1 || r.height < 1) continue;
    if (r.left < C.left - .5 || r.right > C.right + .5 || r.top < C.top - .5 || r.bottom > C.bottom + .5) mal.push((e.id || e.className || e.tagName) + ' fuera de la tarjeta');
    if (/^(H3|P|BUTTON)$/.test(e.tagName) && e.scrollWidth > e.clientWidth + 1) mal.push((e.id || e.tagName) + ' cortado'); }
  if (c.scrollHeight > c.clientHeight + 1) mal.push('la tarjeta se desplaza por dentro');
  return mal;
};
const FOTO = () => { const e = document.getElementById('tour'), Rr = e.getBoundingClientRect(), items = [], gr = [];
  // el color calculado puede venir como color(srgb …) (los tokens de la v8 usan color-mix): se pinta en un lienzo de 1 px y se lee
  const cv = document.createElement('canvas'); cv.width = cv.height = 1; const cx2 = cv.getContext('2d', { willReadFrequently: true });
  const px = c => { cx2.clearRect(0, 0, 1, 1); cx2.fillStyle = '#000'; cx2.fillStyle = c; cx2.fillRect(0, 0, 1, 1); return cx2.getImageData(0, 0, 1, 1).data; };
  const rgb = c => { const d = px(c); const a = d[3] / 255 || 1; return [Math.round(d[0]), Math.round(d[1]), Math.round(d[2])]; }, al = c => px(c)[3] / 255;
  const w = document.createTreeWalker(e, NodeFilter.SHOW_TEXT);
  for (let n = w.nextNode(); n; n = w.nextNode()) { const s = n.nodeValue.trim(); if (!s) continue; const p = n.parentElement; if (!p.checkVisibility()) continue; const cs = getComputedStyle(p); if (cs.position === 'absolute' && parseFloat(cs.width) <= 1) continue;
    const rg = document.createRange(); rg.selectNodeContents(n); const q = rg.getBoundingClientRect(); if (q.width < 1) continue; items.push({ t: s, x: q.left - Rr.left, y: q.top - Rr.top, w: q.width, h: q.height, c: rgb(cs.color), a: al(cs.color) * +cs.opacity, fs: parseFloat(cs.fontSize), fw: +cs.fontWeight }); }
  const pt = (x, y) => [x - Rr.left, y - Rr.top];
  // la línea de paradas: cada punto y cada tramo contra el fondo de la tarjeta (arriba y abajo). La de ahora: el aro. Las huecas: su borde.
  e.querySelectorAll('.rec-linea .rec-p').forEach((s, i) => { const q = s.getBoundingClientRect(), cx = q.left + q.width / 2, cy = q.top + q.height / 2, hueca = !s.classList.contains('vista') && !s.classList.contains('ahora');
    gr.push({ que: 'parada-' + (i + 1) + (hueca ? '-hueca' : s.classList.contains('ahora') ? '-ahora' : '-vista'), pts: [{ trazo: pt(hueca ? q.left + .5 : cx, cy), afuera: pt(cx, q.top - 7), hueco: pt(cx, q.bottom + 7) }] }); });
  e.querySelectorAll('.rec-linea .rec-aro').forEach(s => { const q = s.getBoundingClientRect(); gr.push({ que: 'aro-de-ahora', pts: [{ trazo: pt(q.left + .5, q.top + q.height / 2), afuera: pt(q.left - 4, q.top + q.height / 2), hueco: pt(q.left + 2.5, q.top + q.height / 2) }] }); });
  e.querySelectorAll('.rec-linea .rec-t').forEach((s, i) => { const q = s.getBoundingClientRect(), y = q.top + q.height / 2; gr.push({ que: 'tramo-' + (i + 1), pts: [{ trazo: pt(q.left + 2, y), afuera: pt(q.left + 2, y - 6), hueco: pt(q.left + 2, y + 6) }] }); });
  const casa = e.querySelector('.rec-tallo'); if (casa) { const q = casa.getBoundingClientRect(); gr.push({ que: 'marca-tallo', pts: [{ trazo: pt(q.left + 3, q.top + 7), afuera: pt(q.left + 3, q.top - 4), hueco: pt(q.left + 3, q.bottom + 4) }] }); }
  e.querySelectorAll('.tour-dots i.on').forEach(s => { if (!s.checkVisibility()) return; const q = s.getBoundingClientRect(); gr.push({ que: 'punto-de-ahora', pts: [{ trazo: pt(q.left + q.width / 2, q.top + q.height / 2), afuera: pt(q.left + q.width / 2, q.top - 4), hueco: pt(q.left + q.width / 2, q.bottom + 4) }] }); });
  return { w: Rr.width, items, graficos: gr }; };

async function unRecorrido(pg, id, abre, esperado, viaje, fotoId, cadena) {
  await reset(pg); await pg.waitForTimeout(200);
  const antes = await pg.evaluate(R.HUELLA);
  const extra = [];
  const pasos = await R.correr(pg, abre, async (p, n) => {
    extra.push({ tarjeta: await pg.evaluate(TARJETA), pares: (await pg.evaluate(pegados, { raiz: '#tour', min: 8 })).pares, barra: viaje && PROP_AHORA === 'recorrido-en-la-barra' ? await pg.evaluate(BARRAINFO) : null });
    if (fotoId && (n === 2 || n === 1)) { const info = await pg.evaluate(FOTO); const f = `${TMP}/c-${fotoId}-p${n}.png`; await pg.locator('#tour').screenshot({ path: f, animations: 'disabled' }); fs.writeFileSync(f + '.json', JSON.stringify({ w: info.w, items: info.items }));
      if (info.graficos.length) { const g = `${TMP}/g-${fotoId}-p${n}.png`; fs.copyFileSync(f, g); fs.writeFileSync(g + '.json', JSON.stringify({ w: info.w, graficos: info.graficos })); } }
  }, 14, cadena, QUIETO_AHORA);
  const despues = await pg.evaluate(R.HUELLA);
  PASOS.push({ id, pasos: pasos.map(p => ({ kt: p.kt, kb: p.kb, titulo: p.titulo, texto: p.texto, sel: p.sel, tab: p.tab, parada: p.linea ? p.linea.ahora + 1 : null, el: p.el, hueco: p.hueco, tarjeta: p.tarjeta, vw: p.vw, vh: p.vh })) });
  // pasos esperados
  const salen = pasos.map(p => p.kt), quiere = viaje ? esperado.map(x => x[0]) : esperado;
  ok('pasos', salen.join() === quiere.join(), `${id}: salen [${salen.join(' ')}] y se esperaban [${quiere.join(' ')}]`);
  pasos.forEach((p, k) => {
    const pid = `${id} paso ${k + 1} (${p.kt})`;
    ok('iluminado-existe', !!p.el && p.elVisible && p.el.w > 1 && p.el.h > 1 && !!p.hueco && !p.usaAlt, `${pid}: ${!p.el ? 'no hay elemento' : !p.elVisible ? 'no se ve' : p.usaAlt ? 'ilumina el respaldo ' + p.alt + ', no ' + p.sel : !p.hueco ? 'sin ventana' : 'mide ' + p.el.w + '×' + p.el.h}`);
    if (p.el && p.hueco) {
      const h = p.hueco, dentro = h.x >= -.5 && h.y >= -.5 && h.x + h.w <= p.vw + .5 && h.y + h.h <= p.vh + .5;
      const visEl = { x: Math.max(0, p.el.x), y: Math.max(0, p.el.y), w: Math.min(p.vw, p.el.x + p.el.w) - Math.max(0, p.el.x), h: Math.min(p.vh, p.el.y + p.el.h) - Math.max(0, p.el.y) };
      const av = Math.max(0, visEl.w) * Math.max(0, visEl.h), cub = av > 0 ? inter(h, visEl) / av : 0;
      // la ventana está SOBRE el elemento (no en otro lado): toda ella cae dentro de la caja del elemento más su margen de 9 px
      const caja = { x: p.el.x - 10, y: p.el.y - 10, w: p.el.w + 20, h: p.el.h + 20 }, sobre = inter(h, caja) >= .98 * h.w * h.h;
      ok('iluminado-en-pantalla', dentro && sobre, `${pid}: ventana ${JSON.stringify(h)} en pantalla ${p.vw}×${p.vh}; elemento ${JSON.stringify(p.el)}${sobre ? '' : ' · la ventana no está sobre el elemento'}`);
      // la regla de recorrido.cjs: la ventana cubre el 60 % o más de lo que se ve del elemento. Lo que la app corta a propósito en pantallas bajas
      // (spec 6l G: lo muy alto se corta entre dos filas) va en CORTES, lista exacta: ancho, paso y porqué; un corte que no esté ahí es falla
      const corte = CORTES.find(c => c.w === p.vw && c.paso === p.kt && (!c.props || c.props.includes(PROP_AHORA))); if (corte && cub < .6) corte.visto = (corte.visto || 0) + 1;
      ok('ventana-cubre-60', cub >= .6 || !!corte, `${pid}: la ventana cubre ${Math.round(cub * 100)} % de lo que se ve (${p.vw}×${p.vh}); elemento de ${Math.round(p.el.h)} px de alto, ventana de ${Math.round(h.h)}`);
      const t = p.tarjeta, enP = t.x >= -.5 && t.y >= -.5 && t.x + t.w <= p.vw + .5 && t.y + t.h <= p.vh + .5;
      ok('tarjeta-no-tapa', inter(t, h) < 1 && enP, `${pid}: la tarjeta ${JSON.stringify(t)} pisa ${Math.round(inter(t, h))} px² de la ventana ${JSON.stringify(h)}${enP ? '' : ' y sale de la pantalla'}`);
    }
    const b = extra[k].barra;
    if (b) {
      // la franja va pegada encima de la barra (8 px; nunca flota) y la barra queda a la vista, encima de lo oscuro
      const gap = b.barraTop - b.franja.b;
      ok('franja-sobre-la-barra', b.franja.pos === 'fixed' && gap >= 7.5 && gap <= 12.5 && b.lugares.length === 5 && b.lugares.every(l => l.encima), `${pid}: de la franja a la barra ${gap.toFixed(1)} px (${b.franja.pos}); lugares de la barra a la vista: ${b.lugares.filter(l => l.encima).length} de 5`);
      // cada lugar de la barra tiene encima sus puntos del riel (el centro de sus puntos, a 1,5 px o menos del centro del lugar)
      const malos = [0, 1, 2, 3, 4].filter(i => { const xs = b.puntos.filter((x, j) => b.paradas[j] === i); if (!xs.length) return true; const m = xs.reduce((u, x) => u + x, 0) / xs.length; return Math.abs(m - b.lugares[i].cx) > 1.5; });
      ok('parada-sobre-su-lugar', b.puntos.length === b.paradas.length && !malos.length, `${pid}: ${b.puntos.length} puntos para ${b.paradas.length} pasos; lugares sin sus puntos encima: [${malos.join(',')}]`);
      // la parada donde estás va marcada en la barra: la pestaña elegida, o el aro en «Anotar» (y entonces la página entera queda oscura)
      const pa = b.paradas[b.i], l = b.lugares[pa], otros = b.lugares.filter((x, i) => i !== pa && x.aqui).length, conAro = l.aqui && /^solid/.test(l.aro) && parseFloat(l.aro.split(' ')[1]) >= 2;
      ok('marca-en-la-barra', (b.enBarra ? conAro && b.ventanaApagada === true : l.activa && !l.aqui) && !otros, `${pid}: lugar ${pa + 1}: elegida ${l.activa}, aro ${l.aqui ? l.aro : 'no'}, ventana apagada ${b.ventanaApagada}, otros lugares con aro ${otros}`);
      if (b.enBarra) { const lum = c => { const f = v => { v /= 255; return v <= .03928 ? v / 12.92 : Math.pow((v + .055) / 1.055, 2.4); }; return .2126 * f(c[0]) + .7152 * f(c[1]) + .0722 * f(c[2]); }, a = lum(l.aroColor), z = lum(b.fondoBarra), ratio = (Math.max(a, z) + .05) / (Math.min(a, z) + .05);
        ok('contraste-graficos', ratio >= 3, `${pid}: aro de «Anotar» ${ratio.toFixed(2)} (rgb ${l.aroColor} sobre rgb ${b.fondoBarra}; de los colores calculados, no de la foto)`); }
    }
    ok('toque-44', p.btnSig.w >= 44 && p.btnSig.h >= 44 && p.btnSal.w >= 44 && p.btnSal.h >= 44, `${pid}: «${p.siguiente}» ${p.btnSig.w}×${p.btnSig.h}, «${p.saltar}» ${p.btnSal.w}×${p.btnSal.h}`);
    ok('tarjeta-entera', !extra[k].tarjeta.length, `${pid}: ${extra[k].tarjeta.join('; ')}`);
    ok('espacio-8px', !extra[k].pares.length, `${pid}: ${extra[k].pares.slice(0, 3).map(x => `${x.a} ↔ ${x.b} ${x.px} px (${x.clase})`).join(' | ')}`);
    if (viaje) { const e = esperado[k] || [];
      // en la barra el riel lleva un punto por paso (dos en Progreso si tiene dos pasos); en «por paradas», uno por parada
      const BR = PROP_AHORA === 'recorrido-en-la-barra', tot = BR ? pasos.length : 5, aho = BR ? k : e[2];
      ok('pasos', p.tab === e[1] && !!p.linea && p.linea.total === tot && p.linea.ahora === aho && p.linea.llenas === aho && !p.cuentaVisible && !p.puntosVisibles && p.linea.dice === p.cuenta && /\d/.test(p.cuenta),
        `${pid}: pestaña ${p.tab} (esperada ${e[1]}), línea ${JSON.stringify(p.linea)} (esperada parada ${e[2]} de 5), cuenta a la vista ${p.cuentaVisible}, puntos a la vista ${p.puntosVisibles}`); }
    else ok('pasos', !p.linea && p.cuentaVisible && p.cuenta === `${p.i + 1} de ${p.n}`.replace(' de ', p.cuenta.includes(' of ') ? ' of ' : ' de '), `${pid}: cuenta «${p.cuenta}» a la vista ${p.cuentaVisible}, línea ${!!p.linea}`);
  });
  // llega al final y la app queda como estaba
  const finTab = viaje ? 'today' : null;
  ok('llega-al-final', despues.datos === antes.datos && !despues.touring && !despues.capa && !despues.sheet && (viaje ? despues.tab === 'today' : true) && (!viaje || (despues.marcas.toured === true && JSON.stringify(despues.marcas.tips) === JSON.stringify({ debts: true, money: true, progress: true }) && !despues.marcas.tourStep)),
    `${id}: ${despues.datos !== antes.datos ? 'S cambió · ' : ''}${despues.touring || despues.capa ? 'el recorrido sigue abierto · ' : ''}${despues.sheet ? 'quedó una hoja abierta · ' : ''}pestaña ${despues.tab} · marcas ${JSON.stringify(despues.marcas)}`);
  return pasos;
}

(async () => {
  await H.servir(); const br = await chromium.launch(); const t0 = Date.now(); let errores = 0, combos = 0;
  // combos: [estado, ancho, tema, idioma, quieto]
  const M = [];
  if (process.env.SOLO) M.push(['base', 440, 'light', 'es', true]);
  else if (RAPIDO) { M.push(['base', 440, 'light', 'es', true], ['base', 320, 'light', 'es', true]); if (!FALLA) M.push(['pro', 440, 'dark', 'es', true], ['base', 440, 'light', 'es', false]); else M.push(['pro', 440, 'light', 'es', true]); }
  else {
    // «base»: los 9 anchos, de día y de noche. Los otros casos: 320 y 440 de día, 440 de noche. Inglés: 320 y 440. Con movimiento: 440 y 320.
    // (lo demás va con «reducir movimiento» para que la corrida no dependa del tiempo: la colocación final es la misma)
    for (const w of ANCHOS) for (const th of ['light', 'dark']) M.push(['base', w, th, 'es', true]);
    for (const st of H.ESTADOS.filter(s => s !== 'base')) { M.push([st, 320, 'light', 'es', true], [st, 440, 'light', 'es', true], [st, 440, 'dark', 'es', true]); }
    M.push(['base', 320, 'light', 'en', true], ['base', 440, 'light', 'en', true]);
    M.push(['base', 440, 'light', 'es', false], ['base', 320, 'light', 'es', false]); // con movimiento
  }
  for (const prop of PROPS) {
    const viajeP = prop === 'recorrido-por-paradas' || prop === 'recorrido-en-la-barra'; PROP_AHORA = prop;
    for (const [st, w, th, lang, quieto] of M) {
      combos++; QUIETO_AHORA = quieto;
      const [ctx, pg] = await H.nuevo(br, w, ALTO[w], { quieto, dsf: 1 });
      await H.estado(pg, st, th, lang); await H.capa(pg, prop, FALLA && SAB[FALLA].css ? SAB[FALLA].css : '');
      if (FALLA && SAB[FALLA].js) await pg.addScriptTag({ content: SAB[FALLA].js });
      const id0 = `${prop.replace('recorrido-', '')} ${st} ${w} ${th === 'dark' ? 'noche' : 'día'}${lang === 'en' ? ' inglés' : ''}${quieto ? '' : ' con movimiento'}`;
      const foto = (!quieto || lang === 'en') ? null : (st === 'base' && (w === 320 || w === 440)) ? `${prop.replace('recorrido-', '')}-${st}-${w}-${th}` : null;
      if (viajeP) {
        await unRecorrido(pg, id0 + ' · viaje', st === 'nueva' ? ABRE.solo() : ABRE.otraVez(), viajeEsperado(st), true, foto);
        // el «?» sigue abriendo solo el detalle de la pestaña (una por combo: Hoy; en «base», también Deudas)
        await unRecorrido(pg, id0 + ' · «?» de Hoy', ABRE.ayuda('today'), esperados(prop, st, 'today'), false, null);
        if (st === 'base' || st === 'cuotas' || st === 'una') await unRecorrido(pg, id0 + ' · «?» de Deudas', ABRE.ayuda('debts'), esperados(prop, st, 'debts'), false, null);
      } else {
        for (const tb of ['today', 'debts', 'savings', 'progress']) {
          // con el PRO encendido, al terminar el de Tu plata la app abre sola el del PRO (proChain, spec 6az.4): la corrida sigue hasta que ese también cierra
          const cad = tb === 'savings' && st === 'pro';
          await unRecorrido(pg, `${id0} · ${tb}${cad ? ' (y sigue el del PRO)' : ''}`, ABRE.ayuda(tb), esperados(prop, st, tb).concat(cad ? esperados(prop, st, 'pro') : []), false, tb === 'debts' ? foto : null, cad); }
        if (st === 'nueva') await unRecorrido(pg, `${id0} · today (sale solo)`, ABRE.solo(), esperados(prop, st, 'today'), false, null);
        const ep = esperados(prop, st, 'pro'); if (ep.length || st === 'pro') await unRecorrido(pg, `${id0} · pro`, ABRE.pro(), ep, false, null);
      }
      // no se pierde nada (a): cada pestaña sin recorrido, con mi capa, dice lo mismo que con las capas con voto solas (sondeo aparte: se mide aquí mismo)
      if (w === 440 && th === 'light' && quieto) {
        await reset(pg);
        const con = {}; for (const tb of ['today', 'debts', 'savings', 'progress']) { await pg.evaluate(tb => { tab = tb; render(); scrollTo(0, 0); }, tb); await pg.waitForTimeout(250); con[tb] = await pg.evaluate(TEXTOS); }
        const [c2, p2] = await H.nuevo(br, w, ALTO[w], { quieto: true, dsf: 1 }); await H.estado(p2, st, th, lang); await H.capa(p2, 'capas');
        for (const tb of ['today', 'debts', 'savings', 'progress']) { await p2.evaluate(tb => { tab = tb; render(); scrollTo(0, 0); }, tb); await p2.waitForTimeout(250); const sin = await p2.evaluate(TEXTOS);
          const falta = Object.keys(sin).filter(k => (con[tb][k] || 0) < sin[k]), sobra = Object.keys(con[tb]).filter(k => (sin[k] || 0) < con[tb][k]);
          ok('no-se-pierde', !falta.length && !sobra.length, `${id0} · pantalla ${tb}: falta ${JSON.stringify(falta.slice(0, 3))} · sobra ${JSON.stringify(sobra.slice(0, 3))}`); }
        await c2.close();
      }
      ok('sin-errores', !pg._err.length, `${id0}: ${pg._err.slice(0, 3).join(' | ')}`); errores += pg._err.length;
      await ctx.close();
    }
  }
  await br.close(); H.cerrar();
  // no se pierde nada (b): cada paso de la v8 de hoy sigue saliendo en el recorrido de su pestaña, salvo la lista exacta
  for (const st of H.ESTADOS) for (const tb of ['today', 'debts', 'savings', 'progress', 'pro']) {
    const hoy = SOND.hoy[st][tb].pasos.map(p => p.kt), nuevo = esperados('recorrido-al-dia', st, tb);
    for (const k of hoy) { const perm = PERMITIDOS.find(x => x.recorrido === tb && x.paso === k); ok('no-se-pierde', nuevo.includes(k) || !!perm, `${st} ${tb}: el paso ${k} de la v8 de hoy ya no sale y no está en la lista de permitidos`); }
  }
  for (const p of PERMITIDOS) { const usado = H.ESTADOS.some(st => SOND.hoy[st][p.recorrido].estatico.some(x => x.t === p.paso)); ok('no-se-pierde', usado, `permitido sin uso: ${p.recorrido} ${p.paso}`); }
  // contraste (peor píxel) con contraste8.py de la raíz
  let salida = '';
  try { salida = execFileSync('/usr/local/bin/python3', [path.join(__dirname, 'contraste-rec.py'), TMP], { encoding: 'utf8' }); } catch (e) { ok('contraste-texto', false, 'contraste8.py no corrió: ' + String(e.message).slice(0, 200)); }
  if (fs.existsSync(TMP + '/contraste8.json')) { const C = JSON.parse(fs.readFileSync(TMP + '/contraste8.json', 'utf8'));
    for (const [k, v] of Object.entries(C.texto)) ok('contraste-texto', !v.noPasan.length, k + ' ' + v.noPasan.map(m => `«${m.t}» ${m.ratio}`).join('; '));
    for (const [k, v] of Object.entries(C.graficos)) for (const g of v) if (g.ratio != null) ok('contraste-graficos', g.pasa, `${k} ${g.que} ${g.ratio} (${g.color} sobre ${g.fondo})`);
    fs.writeFileSync(path.join(__dirname, 'datos', 'contraste' + (FALLA ? '-falla-' + FALLA : RAPIDO ? '-rapido' : '') + SUF + '.json'), JSON.stringify(C, null, 1)); }
  if (!FALLA) fs.writeFileSync(path.join(__dirname, 'datos', 'pasos' + (RAPIDO ? '-rapido' : '') + (PROPS.length === 1 ? '-' + PROPS[0].replace('recorrido-', '') : '') + '.json'), JSON.stringify(PASOS, null, 1));
  // resumen
  let mal = 0; const resumen = {};
  console.log(`== medir.js ${FALLA ? '(SABOTAJE ' + FALLA + ') ' : ''}${RAPIDO ? '(matriz corta) ' : ''}· ${PROPS.join(' + ')} · ${combos} combinaciones · ${Math.round((Date.now() - t0) / 1000)} s`);
  if (!FALLA && !RAPIDO) for (const c of CORTES) if (!c.props || c.props.some(x => PROPS.includes(x))) ok('ventana-cubre-60', !!c.visto, `corte permitido sin uso: ${c.w} ${c.paso}`);
  for (const k of ['iluminado-existe', 'iluminado-en-pantalla', 'ventana-cubre-60', 'tarjeta-no-tapa', 'toque-44', 'tarjeta-entera', 'espacio-8px', 'pasos', 'llega-al-final', 'no-se-pierde', 'contraste-texto', 'contraste-graficos', 'franja-sobre-la-barra', 'parada-sobre-su-lugar', 'marca-en-la-barra', 'sin-errores']) {
    const r = RES[k] || { n: 0, mal: [] }; resumen[k] = { pasan: r.n - r.mal.length, de: r.n }; mal += r.mal.length;
    console.log(`${r.mal.length ? '✗' : '✓'} ${k.padEnd(22)} ${r.n - r.mal.length} de ${r.n}`);
    for (const m of r.mal.slice(0, FALLA ? 3 : 8)) console.log('     · ' + m);
    if (r.mal.length > (FALLA ? 3 : 8)) console.log('     · … y ' + (r.mal.length - (FALLA ? 3 : 8)) + ' más');
  }
  fs.writeFileSync(path.join(__dirname, 'datos', 'medir' + (FALLA ? '-falla-' + FALLA : RAPIDO ? '-rapido' : '') + (PROPS.length === 1 ? '-' + PROPS[0].replace('recorrido-', '') : '') + '.json'), JSON.stringify({ falla: FALLA, rapido: RAPIDO, props: PROPS, combos, resumen, mal: Object.fromEntries(Object.entries(RES).map(([k, v]) => [k, v.mal])) }, null, 1));
  console.log(mal ? `FALLA: ${mal} comprobaciones no pasan` : 'TODO PASA');
  process.exit(mal ? 1 : 0);
})();
