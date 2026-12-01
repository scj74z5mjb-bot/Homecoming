// medir.js · prueba de la maqueta «Hoy» (tanda 5). Sale con 1 si algo falla.
// Uso (desde /home/user, con ruta completa): node medir.js            → 9 anchos, día y noche, los 14 estados, las dos propuestas y la variante «todas las paradas» (y esa, plegada)
//      ANCHOS=320,440 ESTADOS=base,uno-pagado node medir.js            → una parte   ·   EN=1 ANCHOS=320,440 node medir.js → en inglés
//      FALLA=<regla> ANCHOS=320,440 ESTADOS=base,uno-pagado node medir.js  → sabotaje: fuera | encima (se ve a 320) | espacio | toque | contraste | perdido | nuevo | paradas | linea | albaricoque | franja-eje | franja-pegada | franja-espacio | franja-contraste | franja-texto | error
// Compara cada propuesta contra la v8 de hoy en el mismo ancho, tema y estado. Reglas:
//   fuera-cortado   nada fuera de pantalla, de su fila, cortado ni encimado (dos textos de una fila que se pisan)
//   espacio-8px     «todo con su espacio» (../../espacio-lib.js, 8 px; 4 dentro de un mismo control) en todo lo que va debajo de la franja
//   toques-44       cada botón a la vista mide 44 × 44 o más
//   contraste       texto 4,5:1 (3:1 el grande) y puntos, tope y línea 3:1, en el peor píxel (contraste-hoy.py, copia de contraste8.py)
//   no-se-pierde    cada texto de la v8 de hoy sigue en Hoy, y no entra ninguno, salvo las listas EXACTAS de abajo
//   paradas=hoja    («El mes en el camino») cada parada dice lo mismo, en el mismo orden, que su fila en la hoja «Pagos de este mes»; las paradas son las filas
//                   sin pagar menos la primera, que es el pago de la franja; el encabezado cuenta las pagadas; la última parada es el día de pago.
//                   (variante «todas»: una parada por fila y la resaltada es la de la franja)
//   franja-camino   («Todo el mes en un camino») la marca y la línea de la franja van en el eje del bloque, con 4 px libres y 8 px hasta el texto; sin próximo pago no hay
//   espacio-8px-franja  («Todo el mes en un camino») «todo con su espacio» dentro de la franja, contra la v8 de hoy
//   albaricoque-1   un solo botón albaricoque a la vista
//   consola         sin errores de consola
const { chromium } = require('playwright'); const h = require('./h'); const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const TODOS = [320, 360, 375, 390, 393, 402, 414, 430, 440];
const ANCHOS = process.env.ANCHOS ? process.env.ANCHOS.split(',').map(Number) : TODOS;
const TEMAS = process.env.TEMAS ? process.env.TEMAS.split(',') : ['light', 'dark'];
const ESTADOS = process.env.ESTADOS ? process.env.ESTADOS.split(',') : h.ESTADOS;
const FALLA = process.env.FALLA || '', EN = !!process.env.EN; // EN=1: la app en inglés
// las pasadas: cada propuesta y, para «El mes en el camino», la variante «todas las paradas» y esa misma plegada (solo donde pliega: el estado «siete»)
const PASADAS = [{ k: 'hoy-ordenado', prop: 'hoy-ordenado' }, { k: 'mes-en-el-camino', prop: 'mes-en-el-camino', modo: 'sigue' }, { k: 'mes-en-el-camino+todas', prop: 'mes-en-el-camino', todas: true, modo: 'todas' }, { k: 'mes-en-el-camino+todas+plegar', prop: 'mes-en-el-camino', todas: true, plegar: true, modo: 'plegar', solo: ['siete'] },
  { k: 'camino-desde-arriba', prop: 'camino-desde-arriba', modo: 'sigue' }]
  .filter(p => !process.env.PROPS || process.env.PROPS.split(',').includes(p.k));
const { pegados } = require('/mnt/project-files/diseno/v8-piloto/espacio-lib.js');
const DATOS = path.join(__dirname, 'datos'); fs.mkdirSync(DATOS, { recursive: true });
const TMP = path.join(process.env.HC_SCRATCH || '/tmp', 'reac-hoy', 'contraste' + (FALLA ? '-falla-' + FALLA : process.env.EN ? '-en' + (process.env.PROPS ? '-' + process.env.PROPS.replace(/,/g, '+') : '') : process.env.PROPS ? '-' + process.env.PROPS.replace(/,/g, '+') : process.env.ANCHOS || process.env.ESTADOS ? '-parte' : '')); fs.rmSync(TMP, { recursive: true, force: true }); fs.mkdirSync(TMP, { recursive: true });

// ---------------------------------------------------------------- «no se pierde nada»
// Texto por texto (cada nodo de texto a la vista dentro de #view, sin lo que lleva aria-hidden).
const TEXTOS = () => { const N = s => String(s || '').replace(/[  ]/g, ' ').replace(/\s+/g, ' ').trim(); const out = []; const root = document.getElementById('view');
  const w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
  for (let n = w.nextNode(); n; n = w.nextNode()) { const s = N(n.nodeValue); if (!s || s === '›') continue; const p = n.parentElement; if (!p || !p.checkVisibility() || p.closest('[aria-hidden="true"]')) continue; out.push(s); }
  return out; };
// Lo que SALE de Hoy, con su cuenta EXACTA y su porqué. La cuenta se lee de la v8 de hoy por nodo (no por texto).
//   hoy-ordenado ....... nada.
//   mes-en-el-camino ... «Ver los N pagos del mes», 1 vez cuando la app pone ese acceso (2 pagos o más en el mes): sus pagos quedan a la vista
//                        y la misma hoja se abre desde el encabezado «Pagos de este mes».
const SALEN = () => { const N = s => String(s || '').replace(/[  ]/g, ' ').replace(/\s+/g, ' ').trim(); const d = document.querySelector('#view .cr-accesos .door[data-action=month] .dl'); if (!d || !d.checkVisibility()) return [];
  return [...d.childNodes].filter(n => n.nodeType === 3 && N(n.nodeValue)).map(n => N(n.nodeValue)); };
// Lo que ENTRA en «El mes en el camino», con su cuenta EXACTA: se calcula aquí, aparte de reac.js, con las funciones de la hoja «Pagos de este mes»
// (monthPayments, money, paid_on, due_on): «Pagos de este mes» 1 vez y, por cada parada a la vista, su nombre, su monto y su línea de fecha.
//   modo «sigue» (la propuesta): las paradas son los pagos sin pagar, menos el primero (ese es el de la franja). Ningún ✓.
//   modo «todas» (variante): una parada por pago del mes; un ✓ por cada pagada.
//   modo «plegar» (variante): con 2 o más pagados de más de 5 pagos, las pagadas no se ven (queda un ✓, el de la parada «N ya pagados», que es la frase del acceso, movida).
const ENTRAN = modo => { const N = s => String(s || '').replace(/[  ]/g, ' ').replace(/\s+/g, ' ').trim(); const mp = monthPayments(); if (!mp.length) return [];
  const np = mp.filter(x => x.paid).length, pliega = modo === 'plegar' && mp.length > 5 && np >= 2, pend = mp.filter(x => !x.paid);
  // «sigue» con una sola deuda (la app no pone el acceso del mes y no hay pagos que sigan): el bloque va sin encabezado
  const o = modo !== 'sigue' || pend.length > 1 || document.querySelector('#view .cr-accesos .door[data-action=month]') ? [N(t('this_month'))] : [];
  for (const x of (modo === 'sigue' ? pend.slice(1) : mp)) { if (x.paid && pliega) continue; o.push(N(x.d.name), N(money(x.paid ? x.paidTotal : x.amount)), N(x.paid ? t('paid_on', { day: ordDay(new Date(x.paid.date + 'T12:00').getDate()) }) : t('due_on', { day: ordDay(dueThisMonth(x.d)) }))); if (x.paid) o.push('✓'); }
  if (pliega) o.push('✓');
  return o; };
function multiset(a) { const m = new Map(); a.forEach(x => m.set(x, (m.get(x) || 0) + 1)); return m; }
function resta(a, b) { const A = multiset(a), B = multiset(b), o = []; for (const [k, n] of A) { const d = n - (B.get(k) || 0); for (let i = 0; i < d; i++) o.push(k); } return o; }

const fallas = [], cuenta = {}; const ok = (regla, bien, que) => { cuenta[regla] = cuenta[regla] || { si: 0, total: 0 }; cuenta[regla].total++; if (bien) cuenta[regla].si++; else fallas.push(regla + ' · ' + que); };

const SABOTAJE = {
  fuera: '#view #hoyCajitas .rc-mes-fila .rc-t,#view .rc-ruta .rc-parada>.amt{position:relative;left:400px}',
  encima: '#view #hoyCajitas .rc-mes-fila small{margin-left:-80px!important}#view .rc-ruta .rc-parada>.amt{margin-left:-80px!important}',
  espacio: 'html[data-reac] #view .cr-hoja>#hoyCajitas{margin-bottom:2px!important}',
  toque: '#view #hoyCajitas>.rc-mes-fila{min-height:30px!important;padding:2px 0!important}#view .rc-cab{min-height:30px!important}',
  contraste: '#view #hoyCajitas>.rc-mes-fila .rc-t,#view .rc-ruta .rc-parada>small{color:#C9C3B8!important}#view .rc-ruta .rc-tope{background:#EFE6DA!important}',
  perdido: '#view #hoyCajitas>.rc-mes-fila{display:none!important}#view #untilCard .sub{display:none!important}',
  linea: '#view .rc-ruta .rc-punto,#view .rc-ruta .rc-tope{position:relative;left:5px}',
  'franja-eje': '#view .cr-franja>.rc-baja{margin-left:6px}',
  'franja-pegada': '#view .cr-franja.rc-inicio .cr-heroe .pila-body{padding-left:calc(var(--rc-eje,34px) + 16px)!important}',
  'franja-espacio': '#view .cr-franja.rc-inicio .cr-heroe .pila-body .btn.wide{margin-top:2px!important}',
  'franja-texto': '#view .cr-franja .cr-heroe .linea,#view .cr-franja .cr-heroe .focus-body{color:#5E76CC!important}',
  'franja-contraste': '#view .cr-franja>.rc-baja{border-left-color:#5E76CC!important}#view .cr-franja>.rc-marca{background:#5E76CC!important;outline-color:#5E76CC!important}',
};
const SABOTAJE_JS = {
  nuevo: 'window.__v8runs.push(()=>{const c=document.querySelector("#view #hoyCajitas");if(c&&!c.querySelector(".sab")){const s=document.createElement("p");s.className="sab";s.textContent="₡99,999";c.appendChild(s);}});render();',
  paradas: 'window.__v8runs.push(()=>{const a=document.querySelector("#view .rc-ruta .rc-parada .amt");if(a&&a.textContent!=="₡1")a.textContent="₡1";});render();',
  error: 'window.__v8runs.push(()=>{if(tab==="today")console.error("sabotaje")});render();',
  albaricoque: 'window.__v8runs.push(()=>{const c=document.querySelector("#view .cr-hoja");if(c&&!c.querySelector(".sab2")){const b=document.createElement("button");b.className="btn apricot sab2";b.textContent="Ya pagué";c.appendChild(b);}});render();',
};

(async () => {
  await h.servir(); const br = await chromium.launch();
  const abrir = async (w, pasada) => {
    const [ctx, pg] = await h.nuevo(br, w, 2600, 'v8', { reducedMotion: 'reduce' });
    await h.estado(pg, 'base', 'light', { memo: true, en: EN });
    await h.capa(pg, pasada ? pasada.prop : null, { plegar: pasada && pasada.plegar, todas: pasada && pasada.todas });
    if (pasada && FALLA && SABOTAJE[FALLA]) await pg.addStyleTag({ content: SABOTAJE[FALLA] });
    if (pasada && FALLA && SABOTAJE_JS[FALLA]) await pg.addScriptTag({ content: SABOTAJE_JS[FALLA] });
    return pg;
  };
  for (const w of ANCHOS) {
    // una sola página a la vez: primero la v8 de hoy (lo que hay, lo que sale y lo que entra, por tema y estado), después cada pasada
    const V = {}; { const v8 = await abrir(w, null);
      for (const th of TEMAS) for (const st of ESTADOS) { await h.estado(v8, st, th, { memo: true, en: EN });
        V[th + st] = { antes: await v8.evaluate(TEXTOS), salen: await v8.evaluate(SALEN), entran: { sigue: await v8.evaluate(ENTRAN, 'sigue'), todas: await v8.evaluate(ENTRAN, 'todas'), plegar: await v8.evaluate(ENTRAN, 'plegar') }, pares: (await v8.evaluate(pegados, { raiz: '#view .cr-hoja', min: 8 })).pares.map(p => `${p.clase} ${p.a} / ${p.b}`), paresF: (await v8.evaluate(pegados, { raiz: '#view .cr-franja', min: 8 })).pares.map(p => `${p.clase} ${p.a} / ${p.b}`) }; }
      ok('consola', !v8._err.length, `v8·${w} ` + v8._err.join(' | ')); await v8.context().close(); }
    for (const pasada of PASADAS) {
      const pg = await abrir(w, pasada), arriba = pasada.prop === 'camino-desde-arriba', camino = pasada.prop === 'mes-en-el-camino' || arriba;
      for (const th of TEMAS) for (const st of ESTADOS.filter(s => !pasada.solo || pasada.solo.includes(s))) {
        const base = V[th + st]; const id = `${pasada.k}·${st}·${th}·${w}`; await h.estado(pg, st, th, { memo: true, en: EN }); await pg.waitForTimeout(80);
        // 1 · nada fuera de pantalla ni cortado
        const r1 = await pg.evaluate(() => { const W = innerWidth, o = []; for (const e of document.querySelectorAll('#view *')) { if (!e.checkVisibility()) continue; const r = e.getBoundingClientRect(); if (r.width < 1 || r.height < 1) continue; if (r.right > W + 0.5 || r.left < -0.5) o.push('fuera ' + (e.id || e.className || e.tagName) + ' ' + r.left.toFixed(0) + '→' + r.right.toFixed(0)); const cs = getComputedStyle(e); if ((cs.overflow === 'hidden' || cs.textOverflow === 'ellipsis') && e.children.length === 0 && e.textContent.trim() && (e.scrollWidth > e.clientWidth + 1 || e.scrollHeight > e.clientHeight + 1)) o.push('cortado ' + e.textContent.trim().slice(0, 20)); }
          // un texto que se sale de su fila o de su bloque (aunque siga dentro de la pantalla)
          for (const e of document.querySelectorAll('#view .rc-parada > *, #view .rc-cab > *, #view .rc-mes-fila *')) { if (!e.checkVisibility()) continue; const r = e.getBoundingClientRect(), p = e.closest('.rc-parada, .rc-cab, .rc-mes-fila').getBoundingClientRect(); if (r.width < 1) continue; if (r.right > p.right + 0.5 || r.left < p.left - 0.5 || r.bottom > p.bottom + 0.5 || r.top < p.top - 0.5) o.push('fuera de su fila ' + (e.className || e.tagName) + ' «' + e.textContent.trim().slice(0, 16) + '»'); }
          // dos textos de una misma fila que se pisan (espacio-lib no mide texto contra texto)
          for (const f of document.querySelectorAll('#view .rc-parada, #view .rc-cab, #view #hoyCajitas > *')) { if (!f.checkVisibility()) continue; const T = []; const w = document.createTreeWalker(f, NodeFilter.SHOW_TEXT);
            for (let n = w.nextNode(); n; n = w.nextNode()) { if (!n.nodeValue.trim() || !n.parentElement.checkVisibility()) continue; const g = document.createRange(); g.selectNodeContents(n); const q = g.getBoundingClientRect(); if (q.width > 0.5) T.push([n.nodeValue.trim().slice(0, 14), q]); }
            for (let i = 0; i < T.length; i++) for (let j = i + 1; j < T.length; j++) { const a = T[i][1], b = T[j][1]; if (Math.min(a.right, b.right) - Math.max(a.left, b.left) > 1 && Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top) > 1) o.push('encimado «' + T[i][0] + '» y «' + T[j][0] + '»'); } }
          return o; });
        ok('fuera-cortado', !r1.length, id + ' ' + r1.slice(0, 3).join(' | '));
        // 2 · encimado y «todo con su espacio» (8 px; 4 dentro de un mismo control): solo cuenta lo que no venía ya así en la v8 de hoy (eso se lista aparte)
        const r2 = (await pg.evaluate(pegados, { raiz: '#view .cr-hoja', min: 8 })).pares;
        const pares = r2.filter(p => !base.pares.includes(`${p.clase} ${p.a} / ${p.b}`)).map(p => `${p.clase} ${p.a} / ${p.b} ${p.px}px`);
        ok('espacio-8px', !pares.length, id + ' ' + pares.slice(0, 3).join(' | '));
        // 2b · las marcas del camino (pseudo-elementos y texto que espacio-lib no mide): la línea deja 4 px libres antes y después de cada marca, y cada marca queda en el eje
        if (camino) { const r2b = await pg.evaluate(() => { const o = []; const L = [...document.querySelectorAll('#view .rc-ruta .rc-parada')].filter(p => p.checkVisibility());
            L.forEach((p, i) => { const m = p.querySelector('.rc-punto, .rc-ok, .rc-tope'); if (!m) { o.push('parada sin marca'); return; } const R = p.getBoundingClientRect(), M = m.getBoundingClientRect(), cx = M.left + M.width / 2 - R.left; if (Math.abs(cx - 14) > 0.6) o.push('marca fuera del eje ' + cx.toFixed(1));
              const b = getComputedStyle(p, '::before'); if (i === L.length - 1) { if (b.display !== 'none' && b.content !== 'none') o.push('la última parada lleva tramo'); return; }
              const top = parseFloat(b.top), hgt = parseFloat(b.height), n = L[i + 1], nm = n.querySelector('.rc-punto, .rc-ok, .rc-tope').getBoundingClientRect(), rad = e => e.classList.contains('rc-ok') ? 8 : e.parentElement.classList.contains('rc-va') ? 13 : e.getBoundingClientRect().height / 2;
              const ini = R.top + top, fin = ini + hgt, bordeAb = M.top + M.height / 2 + rad(m), bordeArr = nm.top + nm.height / 2 - rad(n.querySelector('.rc-punto, .rc-ok, .rc-tope'));
              if (ini - bordeAb < 3.5) o.push('la línea toca su marca: ' + (ini - bordeAb).toFixed(1)); if (bordeArr - fin < 3.5) o.push('la línea toca la marca que sigue: ' + (bordeArr - fin).toFixed(1)); if (bordeArr - fin > 6 || ini - bordeAb > 6) o.push('la línea queda corta: ' + (ini - bordeAb).toFixed(1) + ' / ' + (bordeArr - fin).toFixed(1)); if (hgt < 8) o.push('tramo de ' + hgt.toFixed(1)); });
            const ru = document.querySelector('#view .rc-ruta.rc-sigue'); if (ru && L.length) { const b = getComputedStyle(ru, '::before'), m = L[0].querySelector('.rc-punto, .rc-ok, .rc-tope').getBoundingClientRect(), fin = ru.getBoundingClientRect().top + parseFloat(b.top) + parseFloat(b.height), d = m.top - fin; if (!(d >= 3.5 && d <= 6)) o.push('el tramo de entrada queda a ' + d.toFixed(1) + ' de la primera marca'); const debe = ru.classList.contains('rc-arriba') && !ru.classList.contains('rc-todo') ? 'dashed' : 'solid'; if (b.borderLeftStyle !== debe) o.push('el tramo de entrada es ' + b.borderLeftStyle + ' y debe ser ' + debe); }
            return o; });
          ok('linea-4px', !r2b.length, id + ' ' + r2b.slice(0, 3).join(' | ')); }
        // 2c · («Todo el mes en un camino») la franja es la primera parada: marca y línea en el eje del bloque, a la altura del número grande, con 4 px libres
        //      debajo del aro, antes del bloque y dentro del bloque; 8 px entre la marca o la línea y cualquier texto o botón; sin próximo pago, ni marca ni línea
        if (arriba) { const r2c = await pg.evaluate(() => { const o = []; const F = document.querySelector('#view .cr-franja'), pay = F && F.querySelector('.cr-heroe .pila-body [data-action=pay]'), m = F && F.querySelector(':scope > .rc-marca'), l = F && F.querySelector(':scope > .rc-baja'), sec = document.querySelector('#view #rcMes'), ru = sec && sec.querySelector('.rc-ruta');
            if (!sec) { if (m || l) o.push('hay marca en la franja y no hay camino'); return o; }
            const tit = F.querySelector('.cr-heroe .fr-body .focus-title'), hecha = !pay;   // con camino y sin próximo pago: todo el mes pagado; la franja también es la primera parada
            if (hecha && !tit) { o.push('sin próximo pago y sin el título de «todo pagado»'); return o; }
            if (!m || !l) { o.push('la franja no lleva marca o línea'); return o; }
            if (hecha !== F.classList.contains('rc-hecha')) o.push('la marca no es la que toca (' + (hecha ? 'debe ser el punto sin aro' : 'debe ser la resaltada') + ')');
            if (getComputedStyle(l).borderLeftStyle !== (hecha ? 'solid' : 'dashed')) o.push('la línea de la franja es ' + getComputedStyle(l).borderLeftStyle);
            if (Math.abs(m.getBoundingClientRect().width - (hecha ? 12 : 16)) > 0.6 || (parseFloat(getComputedStyle(m).outlineWidth) > 0 && getComputedStyle(m).outlineStyle !== 'none') === hecha) o.push('marca de ' + m.getBoundingClientRect().width + ' px, aro ' + getComputedStyle(m).outlineStyle);
            const eje = ru.getBoundingClientRect().left + 14, M = m.getBoundingClientRect(), Lr = l.getBoundingClientRect(), S = sec.getBoundingClientRect(), anc = F.querySelector('.cr-heroe .pila-body .big') || tit, ancR = anc.getBoundingClientRect(), lh = Math.min(ancR.height, parseFloat(getComputedStyle(anc).lineHeight) || ancR.height), big = { top: ancR.top, height: lh }, rr = hecha ? 6 : 13, cx = M.left + M.width / 2, cy = M.top + M.height / 2, lx = Lr.left + 1;
            if (Math.abs(cx - eje) > 0.6) o.push('marca de la franja fuera del eje ' + (cx - eje).toFixed(1)); if (Math.abs(lx - eje) > 0.6) o.push('línea de la franja fuera del eje ' + (lx - eje).toFixed(1));
            if (Math.abs(cy - (big.top + big.height / 2)) > 1) o.push('la marca no está a la altura del número: ' + (cy - (big.top + big.height / 2)).toFixed(1));
            const d1 = Lr.top - (cy + rr), d2 = S.top - Lr.bottom; if (!(d1 >= 3.5 && d1 <= 6)) o.push('la línea queda a ' + d1.toFixed(1) + ' de la marca'); if (!(d2 >= 3.5 && d2 <= 6)) o.push('la línea queda a ' + d2.toFixed(1) + ' del bloque'); if (Lr.height < 8) o.push('línea de ' + Lr.height.toFixed(1));
            const b = getComputedStyle(ru, '::before'), d3 = ru.getBoundingClientRect().top + parseFloat(b.top) - S.top; if (!(d3 >= 3.5 && d3 <= 6)) o.push('dentro del bloque la línea arranca a ' + d3.toFixed(1) + ' del borde');
            const cosas = [...F.querySelectorAll('.cr-heroe .pila-body > *, .cr-heroe .fr-body > *'), ...sec.querySelectorAll('.rc-cab > *')].filter(e => e.checkVisibility());
            for (const e of cosas) { let r = e.getBoundingClientRect(); if (e.tagName !== 'BUTTON') { const g = document.createRange(); g.selectNodeContents(e); const q = g.getBoundingClientRect(); if (q.width > 0.5) r = q; }
              const aro = r.bottom > cy - rr && r.top < cy + rr, d = r.left - (aro ? cx + rr : eje + 1); if (r.right > eje && d < 7.5) o.push('«' + e.textContent.trim().slice(0, 14) + '» a ' + d.toFixed(1) + ' px de la ' + (aro ? 'marca' : 'línea')); }
            return o; });
          ok('franja-camino', !r2c.length, id + ' ' + r2c.slice(0, 3).join(' | '));
          const r2d = (await pg.evaluate(pegados, { raiz: '#view .cr-franja', min: 8 })).pares, paresF = r2d.filter(p => !base.paresF.includes(`${p.clase} ${p.a} / ${p.b}`)).map(p => `${p.clase} ${p.a} / ${p.b} ${p.px}px`);
          ok('espacio-8px-franja', !paresF.length, id + ' ' + paresF.slice(0, 3).join(' | ')); }
        // 3 · toques de 44 × 44
        const r3 = await pg.evaluate(() => { const o = []; for (const e of document.querySelectorAll('#view button, #view [data-action]')) { if (!e.checkVisibility()) continue; const r = e.getBoundingClientRect(); if (r.width < 1) continue; if (r.width < 43.5 || r.height < 43.5) o.push((e.id || e.className || e.tagName) + ' ' + r.width.toFixed(1) + '×' + r.height.toFixed(1)); } return o; });
        ok('toques-44', !r3.length, id + ' ' + r3.join(' | '));
        // 4 · contraste: foto de todo lo que va debajo de la franja para contraste-hoy.py
        const info = await pg.evaluate(() => { const e = document.querySelector('#view .cr-hoja'); scrollTo(0, 0); const R = e.getBoundingClientRect(); const items = [], gr = [];
          const rgb = c => { const m = c.match(/[\d.]+/g).map(Number); return [m[0], m[1], m[2]]; }, al = c => { const m = c.match(/[\d.]+/g).map(Number); return m.length > 3 ? m[3] : 1; };
          const w = document.createTreeWalker(e, NodeFilter.SHOW_TEXT);
          for (let n = w.nextNode(); n; n = w.nextNode()) { const s = n.nodeValue.trim(); if (!s || s === '›') continue; const p = n.parentElement; if (!p.checkVisibility()) continue; const rg = document.createRange(); rg.selectNodeContents(n); const q = rg.getBoundingClientRect(); if (q.width < 1) continue; const cs = getComputedStyle(p); items.push({ t: s, x: q.left - R.left, y: q.top - R.top, w: q.width, h: q.height, c: rgb(cs.color), a: al(cs.color) * +cs.opacity, fs: parseFloat(cs.fontSize), fw: +cs.fontWeight }); }
          const pt = (x, y) => [x - R.left, y - R.top];
          document.querySelectorAll('#view .rc-ruta .rc-punto').forEach((s, i) => { const q = s.getBoundingClientRect(), cx = q.left + q.width / 2, cy = q.top + q.height / 2, r = q.width / 2; gr.push({ que: 'punto-' + i, pts: [{ trazo: pt(cx, cy), afuera: pt(cx + r + 1.5, cy), hueco: pt(cx - r - 1.5, cy) }] });
            if (s.parentElement.classList.contains('rc-va')) gr.push({ que: 'aro-' + i, pts: [{ trazo: pt(cx + r + 4, cy), afuera: pt(cx + r + 7, cy), hueco: pt(cx + r + 1.5, cy) }] }); });
          document.querySelectorAll('#view .rc-ruta .rc-tope').forEach(s => { const q = s.getBoundingClientRect(), cx = q.left + q.width / 2, cy = q.top + q.height / 2; gr.push({ que: 'tope', pts: [{ trazo: pt(cx, cy), afuera: pt(cx, q.top - 2.5), hueco: pt(cx, q.bottom + 2.5) }] }); });
          document.querySelectorAll('#view .rc-ruta .rc-parada').forEach((p, i) => { if (!p.checkVisibility()) return; const b = getComputedStyle(p, '::before'); if (b.display === 'none' || b.content === 'none') return; const P = p.getBoundingClientRect(), x = P.left + 14, y = P.top + parseFloat(b.top) + 1.5; gr.push({ que: 'linea-' + i, pts: [{ trazo: pt(x, y), afuera: pt(x + 5, y), hueco: pt(x - 5, y) }] }); });
          // el tramo de entrada (en «Todo el mes en un camino» cruza lo más azul del vidrio, desde el borde del bloque): arriba, donde el fondo es más azul (abajo no: con rayas la medida puede caer en un hueco)
          const ru0 = document.querySelector('#view .rc-ruta.rc-sigue'); if (ru0 && ru0.checkVisibility()) { const b = getComputedStyle(ru0, '::before'), P = ru0.getBoundingClientRect(), x = P.left + 14, y1 = P.top + parseFloat(b.top) + 1.5, y2 = P.top + parseFloat(b.top) + parseFloat(b.height) - 1.5;
            if (b.content !== 'none' && parseFloat(b.height) > 3) gr.push({ que: 'entrada', pts: [{ trazo: pt(x, y1), afuera: pt(x + 5, y1), hueco: pt(x - 5, y1) }] }); }
          return { w: R.width, items, graficos: gr }; });
        const f = `${TMP}/c-${id.replace(/·/g, '_')}.png`; await pg.locator('#view .cr-hoja').screenshot({ path: f, animations: 'disabled' }); fs.writeFileSync(f + '.json', JSON.stringify({ w: info.w, items: info.items }));
        if (info.graficos.length) { const g = `${TMP}/g-${id.replace(/·/g, '_')}.png`; fs.copyFileSync(f, g); fs.writeFileSync(g + '.json', JSON.stringify({ w: info.w, graficos: info.graficos })); }
        // 4b · («Todo el mes en un camino») la marca, su aro y la línea de la franja sobre el azul y sobre el desvanecido (arriba, al medio y abajo de la línea).
        //      Para medir el color del trazo y no caer en un hueco de las rayas, la línea se pinta llena solo durante la foto.
        if (arriba) { const gf = await pg.evaluate(() => { const F = document.querySelector('#view .cr-franja'), m = F && F.querySelector(':scope > .rc-marca'), l = F && F.querySelector(':scope > .rc-baja'), sec = document.querySelector('#view #rcMes'); if (!m || !l || !sec) return null; scrollTo(0, 0);
            const y0 = Math.floor(F.getBoundingClientRect().top), y1 = Math.ceil(sec.getBoundingClientRect().top), M = m.getBoundingClientRect(), Lr = l.getBoundingClientRect(), cx = M.left + M.width / 2, cy = M.top + M.height / 2 - y0, x = Lr.left + 1, gr = [];
            const hecha = F.classList.contains('rc-hecha'), rd = M.width / 2;
            gr.push({ que: 'franja-marca', pts: [{ trazo: [cx, cy], afuera: [cx + rd + 1.5, cy], hueco: [cx - rd - 1.5, cy] }] }); if (!hecha) gr.push({ que: 'franja-aro', pts: [{ trazo: [cx + 12, cy], afuera: [cx + 16, cy], hueco: [cx + 9.5, cy] }] });
            [['arriba', Lr.top + 2], ['medio', (Lr.top + Lr.bottom) / 2], ['abajo', Lr.bottom - 2]].forEach(([n, y]) => gr.push({ que: 'franja-linea-' + n, pts: [{ trazo: [x, y - y0], afuera: [x + 5, y - y0], hueco: [x - 5, y - y0] }] }));
            return { clip: { x: 0, y: y0, width: innerWidth, height: y1 - y0 }, w: innerWidth, graficos: gr }; });
          if (gf) { const st0 = await pg.addStyleTag({ content: '#view .cr-franja>.rc-baja{border-left-style:solid!important}' }); const g = `${TMP}/g-${id.replace(/·/g, '_')}_franja.png`; await pg.screenshot({ path: g, clip: gf.clip, animations: 'disabled' }); await st0.evaluate(e => e.remove()); fs.writeFileSync(g + '.json', JSON.stringify({ w: gf.w, graficos: gf.graficos })); } }
        // 4c · («Todo el mes en un camino») el texto de la franja, ahora a la izquierda: mismo método que el texto de abajo (peor píxel), sobre una foto de la franja
        if (arriba) { const tf = await pg.evaluate(() => { const e = document.querySelector('#view .cr-franja'); if (!e) return null; scrollTo(0, 0); const R = e.getBoundingClientRect(), items = [];
            const rgb = c => { const m = c.match(/[\d.]+/g).map(Number); return [m[0], m[1], m[2]]; }, al = c => { const m = c.match(/[\d.]+/g).map(Number); return m.length > 3 ? m[3] : 1; };
            const w = document.createTreeWalker(e, NodeFilter.SHOW_TEXT);
            for (let n = w.nextNode(); n; n = w.nextNode()) { const s = n.nodeValue.trim(); if (!s || s === '›') continue; const p = n.parentElement; if (!p.checkVisibility()) continue; const rg = document.createRange(); rg.selectNodeContents(n); const q = rg.getBoundingClientRect(); if (q.width < 1) continue; const cs = getComputedStyle(p); items.push({ t: s, x: q.left - R.left, y: q.top - R.top, w: q.width, h: q.height, c: rgb(cs.color), a: al(cs.color) * +cs.opacity, fs: parseFloat(cs.fontSize), fw: +cs.fontWeight }); }
            return { w: R.width, items }; });
          if (tf) { const f2 = `${TMP}/c-${id.replace(/·/g, '_')}_franja.png`; await pg.locator('#view .cr-franja').screenshot({ path: f2, animations: 'disabled' }); fs.writeFileSync(f2 + '.json', JSON.stringify({ w: tf.w, items: tf.items })); } }
        // 5 · no se pierde nada (contra la v8 de hoy, mismo estado): listas exactas
        const despues = await pg.evaluate(TEXTOS); const perd = resta(base.antes, despues), nuevos = resta(despues, base.antes);
        const debeSalir = camino && base.entran.todas.length ? base.salen : [], debeEntrar = camino ? base.entran[pasada.modo] : [];
        const saleSinPermiso = resta(perd, debeSalir), noSalio = resta(debeSalir, perd), entraSinPermiso = resta(nuevos, debeEntrar), noEntro = resta(debeEntrar, nuevos);
        ok('no-se-pierde', !saleSinPermiso.length && !noSalio.length && !entraSinPermiso.length && !noEntro.length, id + ' sale sin permiso: ' + JSON.stringify(saleSinPermiso) + ' · la lista dice que sale y no salió: ' + JSON.stringify(noSalio) + ' · entra sin permiso: ' + JSON.stringify(entraSinPermiso) + ' · la lista dice que entra y no entró: ' + JSON.stringify(noEntro));
        // 6 · un solo botón albaricoque
        const apri = await pg.evaluate(() => [...document.querySelectorAll('#view .btn.apricot')].filter(e => e.checkVisibility()).length); ok('albaricoque-1', apri <= 1, id + ' ' + apri);
        // 7 · («El mes en el camino», de día) las paradas dicen lo mismo que la hoja «Pagos de este mes», en el mismo orden; la resaltada es la de la franja
        if (camino && th === 'light') {
          const N = s => String(s || '').replace(/[  ]/g, ' ').replace(/\s+/g, ' ').trim();
          const hay = await pg.evaluate(() => !!document.querySelector('#view .rc-ruta'));
          if (hay) {
            if (await pg.evaluate(() => { const b = document.querySelector('#view .rc-pliegue'); if (b) b.click(); return !!b; })) await pg.waitForTimeout(60);
            const P = await pg.evaluate(() => ({ paradas: [...document.querySelectorAll('#view .rc-ruta .rc-parada:not(.rc-dia)')].map(p => [p.querySelector('.rc-nombre').textContent, p.querySelector('small').textContent, p.querySelector('.amt').textContent, p.querySelector('.rc-ok') ? '✓' : '', p.dataset.action + ':' + p.dataset.id]),
              va: (p => p ? [p.querySelector('.rc-nombre').textContent, p.querySelector('.amt').textContent, p.dataset.id] : null)(document.querySelector('#view .rc-ruta .rc-va')),
              franja: (b => b ? [document.querySelector('#view .pila .linea').firstChild.textContent, document.querySelector('#view .pila .big').textContent, b.dataset.id] : null)(document.querySelector('#view .pila [data-action=pay]')),
              ultima: (l => l.length ? l[l.length - 1].id : '')(document.querySelectorAll('#view .rc-ruta .rc-parada')), cab: !!document.querySelector('#view button.rc-cab') }));
            let filas = null;
            if (P.cab) { await pg.evaluate(() => document.querySelector('#view button.rc-cab').click()); await pg.waitForTimeout(450);
              filas = await pg.evaluate(() => { const sh = document.getElementById('sheet'); if (!sh.classList.contains('open')) return null; return { titulo: sh.querySelector('#sheetBody h3').textContent, filas: [...document.querySelectorAll('#payList .mp-row')].map(r => [r.querySelector('.mp-n span').textContent, r.querySelector('.mp-l small').textContent, r.querySelector('.mp-r .amt').textContent, r.querySelector('.mp-r .ok') ? '✓' : '', r.querySelector('.mp-open').dataset.action + ':' + r.querySelector('.mp-open').dataset.id]) }; });
              await pg.evaluate(() => { closeSheet(true); }); await pg.waitForTimeout(200); }
            // «sigue»: las paradas son las filas sin ✓ de la hoja, menos la primera, que tiene que ser el pago de la franja; el encabezado cuenta las que llevan ✓
            const sigue = pasada.modo === 'sigue', pendH = filas ? filas.filas.filter(r => !r[3]) : [], esperadas = filas ? (sigue ? pendH.slice(1) : filas.filas) : null, nPag = filas ? filas.filas.length - pendH.length : 0;
            const van = await pg.evaluate(() => (document.querySelector('#view .rc-cab .rc-van:not(.rc-fuera)') || {}).textContent || ''), debeVan = await pg.evaluate(n => n ? t(n === 1 ? 'focus_list_paid1' : 'focus_list_paid', { n }) : '', nPag);
            const igual = !P.cab || (filas && JSON.stringify(esperadas.map(r => r.map(N))) === JSON.stringify(P.paradas.map(r => r.map(N))) && N(filas.titulo) === N(await pg.evaluate(() => t('this_month'))) && N(van) === N(debeVan));
            const mismaVa = sigue ? (!P.va && (!P.cab ? P.paradas.length === 0 : P.franja ? !!pendH[0] && pendH[0][4] === 'dhist:' + P.franja[2] && N(pendH[0][0]) === N(P.franja[0]) && N(pendH[0][2]) === N(P.franja[1]) : !pendH.length || (!P.cab && P.paradas.length === 0))) : JSON.stringify((P.va || []).map(N)) === JSON.stringify((P.franja || []).map(N));
            ok('paradas=hoja', igual && mismaVa && P.ultima === 'untilCard', id + (igual ? '' : ' paradas ' + JSON.stringify(P.paradas) + ' ≠ hoja ' + JSON.stringify(filas) + ' · encabezado «' + van + '» debe ser «' + debeVan + '»') + (mismaVa ? '' : ' resaltada ' + JSON.stringify(P.va) + ' ≠ franja ' + JSON.stringify(P.franja)) + (P.ultima === 'untilCard' ? '' : ' la última parada no es el día de pago: ' + P.ultima));
          } else ok('paradas=hoja', !base.entran.todas.length, id + ' no hay camino y el mes tiene pagos');
        }
        // 8 · consola sin errores
        ok('consola', !pg._err.length, id + ' ' + pg._err.join(' | ')); pg._err.length = 0;
      }
      await pg.context().close();
    }
    process.stderr.write(`ancho ${w} listo ${new Date().toISOString()}\n`);
  }
  await br.close(); h.cerrar();
  // contraste (peor píxel)
  execFileSync('/usr/local/bin/python3', [path.join(__dirname, 'contraste-hoy.py'), TMP], { encoding: 'utf8', maxBuffer: 1 << 28 });
  const C = JSON.parse(fs.readFileSync(TMP + '/contraste8.json', 'utf8'));
  for (const [k, v] of Object.entries(C.texto)) ok('contraste-texto', !v.noPasan.length, k + ' ' + v.noPasan.map(m => `«${m.t}» ${m.ratio} (${m.texto} sobre ${m.fondo})`).join('; '));
  for (const [k, v] of Object.entries(C.graficos)) for (const g of v) if (g.ratio != null) ok('contraste-graficos', g.pasa, `${k} ${g.que} ${g.ratio} (${g.color} sobre ${g.fondo})`);
  console.log('== resultado' + (FALLA ? ' (sabotaje: ' + FALLA + ')' : '') + ` · anchos ${ANCHOS.join(', ')} · temas ${TEMAS.join(', ')} · ${ESTADOS.length} estados`);
  let si = 0, total = 0; for (const [k, v] of Object.entries(cuenta)) { console.log(`${k.padEnd(20)} ${v.si} de ${v.total}`); si += v.si; total += v.total; }
  console.log(`${'TODO'.padEnd(20)} ${si} de ${total}`);
  const porRegla = {}; fallas.forEach(f => { const r = f.split(' · ')[0]; (porRegla[r] = porRegla[r] || []).push(f); });
  for (const [r, l] of Object.entries(porRegla)) { console.log(`\n-- ${r}: ${l.length} fallas; las primeras:`); l.slice(0, 6).forEach(x => console.log('  ' + x.slice(0, 600))); }
  fs.writeFileSync(path.join(DATOS, 'medir' + (FALLA ? '-falla-' + FALLA : process.env.EN ? '-en' + (process.env.PROPS ? '-' + process.env.PROPS.replace(/,/g, '+') : '') : process.env.PROPS ? '-' + process.env.PROPS.replace(/,/g, '+') : process.env.ANCHOS || process.env.ESTADOS ? '-parte' : '') + '.json'), JSON.stringify({ anchos: ANCHOS, temas: TEMAS, estados: ESTADOS, cuenta, total: [si, total], fallas }, null, 1));
  process.exit(fallas.length ? 1 : 0);
})();
