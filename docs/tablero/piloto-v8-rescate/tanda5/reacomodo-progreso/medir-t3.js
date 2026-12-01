// medir-t3.js · prueba de «Todo un camino» (ronda 3), SOLA: su cuenta es propia, no sale de ninguna resta. Sale con 1 si algo falla.
// Uso: node medir-t3.js                 → 9 anchos, día y noche, 9 estados; el camino y la versión simple (data-reac-futuro=lista, en 5 estados)
//      ANCHO=440 ESTADOS=base,pagadas VARIS=camino FALLA=<x> node medir-t3.js → sabotaje (lista abajo); guarda datos/medir-t3-falla-<x>.json
// Compara contra la v8 de hoy (mismo ancho y estado), que se lee SIN la capa. Reglas:
//   fuera-cortado · espacio-8px (espacio-lib) · toques-44 · contraste-texto y contraste-graficos (contraste-rp.py, peor píxel) · consola
//   textos            la pantalla entera: lo de hoy − lo que la lista deja salir + lo que tiene que entrar = lo que hay, texto por texto y con su cuenta
//   parada-a-parada   cada fila de lo hecho lleva SU nombre, SU cifra, «Pagado» y SU fecha (armados aquí con los datos y las hojas de la v8), en su lugar;
//                     cada deuda que falta lleva SU nombre, SU «en N meses» y SU mes (los de «Tu lista» de la v8, fila por fila); la casa, la frase de Deudas
//   totales           «Tus intereses», «Ahorro de emergencia» y «Tus logros» dicen lo mismo que sus tarjetas de la v8 (menos lo que la lista deja salir)
//   orden-del-camino  de arriba hacia abajo: la puerta, lo hecho, «Hoy», los totales, lo que falta, la casa (medido por posición en pantalla)
//   un-borde          un solo borde izquierdo para todo el texto, uno derecho para cifras y barra, uno para las flechas; las filas de lo hecho, todas con la misma forma
//   boton-entero      la barra y sus marcas están dentro del botón del ahorro; «Con tu plan te ahorrás» dentro del de intereses; no queda otra puerta escondida a la vista
//   accesible         ningún botón a la vista con tabIndex −1 ni dentro de aria-hidden; ninguna flecha «›» en el nombre que oye el lector de pantalla;
//                     el nombre de cada fila de lo hecho trae su fecha entera
//   sin-movimiento    al entrar a la pestaña (sin «reducir movimiento») nada de la capa se anima
const { chromium } = require('playwright'); const h = require('./h'); const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const TODOS = [320, 360, 375, 390, 393, 402, 414, 430, 440];
const ANCHOS = process.env.ANCHO ? process.env.ANCHO.split(',').map(Number) : TODOS;
const FALLA = process.env.FALLA || '';
const TEMAS = ['light', 'dark'], ESTADOS = process.env.ESTADOS ? process.env.ESTADOS.split(',') : h.ESTADOS;
const VARIS = process.env.VARIS ? process.env.VARIS.split(',') : ['camino', 'lista'];
const VARI_ESTADOS = { lista: ['base', 'nueva', 'pagadas', 'muchos', 'largo'] };
const VIS = 3;
const { pegados } = require('/mnt/project-files/diseno/v8-piloto/espacio-lib.js');
const TMP = path.join(h.S0, 'reac-progreso', 'contraste-t3' + (FALLA ? '-falla-' + FALLA : '')); fs.rmSync(TMP, { recursive: true, force: true }); fs.mkdirSync(TMP, { recursive: true });

// lo que SALE de la pestaña (lista exacta: de qué nodo de la v8, por qué y adónde va)
const SALEN = [
  { de: 'tuLista', solo: 'camino', porque: '«Tu lista» se vuelve a pintar como las paradas que faltan (mismas deudas, mismo orden, mismas fechas); salen el rótulo «Tu lista» y el número de orden de cada fila (lo dice la posición en la línea)', destino: 'el camino, de «Hoy» hacia abajo' },
  { de: 'fundBtns', porque: '«Agregué» y «Usé» salen del bloque del ahorro: quedan en «Anotar» («Agregué a mi ahorro», «Usé mi ahorro»), en la barra', destino: 'Anotar' },
  { de: 'intDoor', porque: '«Ver tus intereses»: ahora el total entero es el botón que abre esa hoja', destino: 'el total «Tus intereses»' },
  { de: 'flOpen', porque: '«Entradas y salidas · N»: ahora la abre el total «Ahorro de emergencia» entero', destino: 'el total «Ahorro de emergencia»' },
  { de: 'cahDoor', porque: '«¿Querés ahorrar? Acá te ayudo» pasa a la hoja «Siguiente paso» (última fila); sin nada anotado ni saldo, la abre el total del ahorro', destino: 'hoja «Siguiente paso»' },
];
const N = s => String(s || '').replace(/[  ]/g, ' ').replace(/­/g, '').replace(/\s+/g, ' ').trim();
const TEXTOS = sel => { const N = s => String(s || '').replace(/[  ]/g, ' ').replace(/­/g, '').replace(/\s+/g, ' ').trim(); const out = [];
  for (const root of document.querySelectorAll(sel)) for (const e of [root, ...root.querySelectorAll('*')]) { if (!e.checkVisibility() || e.closest('.reel,.sr,svg')) continue; const own = [...e.childNodes].some(n => n.nodeType === 3 && N(n.nodeValue)); if (!own) continue; const t = N(e.textContent); if (t && t !== '›') out.push(t); }
  return out; };
// la v8 de hoy, sin la capa: lo que hay, lo que sale por nodo, las filas de las dos hojas, «Tu lista» fila por fila y la frase del final de Deudas
const BASE = async pg => {
  const r = await pg.evaluate(TX => { const T = eval('(' + TX + ')'), N = s => String(s || '').replace(/[  ]/g, ' ').replace(/\s+/g, ' ').trim(); const o = { antes: T('#view'), salen: {} };
    for (const [k, s] of Object.entries({ tuLista: '#tuLista', fundBtns: '#fundBtns', cahDoor: '#cahDoor', intDoor: '#intCard .door', flOpen: '#flOpen' })) o.salen[k] = T(s);
    o.hayFl = !!document.getElementById('flOpen'); o.haySn = !!document.getElementById('savNext'); o.hayCah = !!document.getElementById('cahDoor');
    o.vacio = N(t('history_empty')); o.hoy = N(t('tab_today')); o.pagado = N(t('paid_done')); o.agregue = N(t('sh_fund_add')); o.use = N(t('sh_fund_use'));
    o.pagos = S.payments.map((p, i) => ({ id: p.id, f: String(p.date), i }));
    o.mov = fundLog().map((x, i) => ({ f: String(x.date), i, mas: x.amount >= 0, fecha: N(dateWords(x.date)) }));
    o.filasLista = [...document.querySelectorAll('#tuLista .tl-row')].map(r => [...r.querySelectorAll('.tl-n small, .tl-name, .tl-cdi b, .tl-mo')].map(e => N(e.textContent)));
    o.cuenta = N((document.querySelector('#tuLista .tl-count') || {}).textContent); o.tach = T('#tuLista .tl-done'); o.lista = T('#tuLista');
    o.int = T('#intCard'); o.aho = T('#fundTop'); o.sn = T('#savNext'); o.cah = T('#cahDoor'); o.stk = T('#stkCard'); o.puerta = T('#paysRow');
    o.finPlant = [t('plan_end_now'), t('plan_end_one'), t('plan_end_about', { n: '§' })].map(N);
    tab = 'debts'; render(); const pe = document.querySelector('#view #planOrder, #view #planEnd'); o.finTxt = N(pe ? pe.textContent : ''); tab = 'progress'; render();
    return o; }, TEXTOS.toString()); await pg.waitForTimeout(250);
  r.filasPagos = {}; if (await pg.evaluate(() => !!document.querySelector('#view [data-action=pays]'))) { await pg.click('#view [data-action=pays]'); await pg.waitForTimeout(450);
    r.filasPagos = await pg.evaluate(TX => { const T = eval('(' + TX + ')'); const o = {}; document.querySelectorAll('#paysList .row-btn').forEach((b, k) => { b.dataset.mk = k; o[b.dataset.p] = T(`#paysList .row-btn[data-mk="${k}"]`); }); return o; }, TEXTOS.toString());
    await pg.evaluate(() => closeSheet(true)); await pg.waitForTimeout(300); }
  r.filasMov = []; if (r.hayFl) { await pg.click('#view [data-action=fund-log]'); await pg.waitForTimeout(450);
    r.filasMov = await pg.evaluate(TX => { const T = eval('(' + TX + ')'); const o = []; document.querySelectorAll('#sheetBody div.row-btn').forEach((b, k) => { b.dataset.mk = k; o.push(T(`#sheetBody div.row-btn[data-mk="${k}"]`)); }); return o; }, TEXTOS.toString());
    await pg.evaluate(() => closeSheet(true)); await pg.waitForTimeout(300); }
  return r;
};
function multiset(a) { const m = new Map(); a.forEach(x => m.set(x, (m.get(x) || 0) + 1)); return m; }
function resta(a, b) { const A = multiset(a), B = multiset(b), o = []; for (const [k, n] of A) { const d = n - (B.get(k) || 0); for (let i = 0; i < d; i++) o.push(k); } return o; }
// lo que tiene que haber, armado aquí con los datos y con lo que dicen las hojas y «Tu lista» de la v8 (no con la capa)
function esperado(B, simple) {
  const P = B.pagos.slice().sort((a, b) => b.f.localeCompare(a.f) || b.i - a.i).map(p => ({ k: 'p', f: p.f, tx: B.filasPagos[p.id] }));
  const M = B.mov.slice().sort((a, b) => b.f.localeCompare(a.f) || b.i - a.i).map((m, k) => ({ k: 'a', f: m.f, m, tx: B.filasMov[k] }));
  const todo = [...P, ...M].map((o, i) => ({ o, i })).sort((a, b) => b.o.f.localeCompare(a.o.f) || a.i - b.i).map(z => z.o);
  let vis = todo.slice(0, VIS); if (!simple) vis = vis.reverse(); // en el camino, la más vieja arriba
  const filas = vis.map(o => { if (o.k === 'p') { const r = o.tx || ['FALTA LA FILA EN LA HOJA', '', '', '']; return [N(r[0].slice(0, r[0].length - r[1].length)), N(r[2].slice(0, r[2].length - r[3].length)), B.pagado, r[1]]; }
    const r = o.tx || ['FALTA LA FILA EN LA HOJA']; return [o.m.mas ? B.agregue : B.use, r[r.length - 1], o.m.fecha]; });
  let frase = ''; for (const p of B.finPlant) { const m = B.finTxt.match(new RegExp(p.replace(/[.*+?^${}()|[\]\\]/g, '\\$&').replace('§', '\\d+'))); if (m) { frase = m[0]; break; } }
  const vivas = B.filasLista.length, tach = B.cuenta ? [B.cuenta, ...B.tach] : [];
  if (!vivas) frase = '';
  const fin = simple ? [] : frase ? [frase] : (!vivas && tach.length ? tach : []);
  const kept = B.hayCah && B.hayFl && !B.haySn;
  const sale = [...(simple ? [] : B.salen.tuLista), ...B.salen.fundBtns, ...B.salen.intDoor, ...B.salen.flOpen, ...(kept ? [] : B.salen.cahDoor)];
  const entra = [...filas.flat(), ...(todo.length ? [] : [B.vacio]), ...(simple ? [] : [B.hoy, ...B.filasLista.flat(), ...(vivas ? tach : []), ...fin])];
  const int = resta(B.int, B.salen.intDoor), aho = [...resta(B.aho, B.salen.fundBtns), ...B.sn, ...(kept ? B.cah : []), ...(simple ? [] : [])];
  return { total: todo.length, filas, falta: simple ? [] : B.filasLista, fin, tachHoy: simple || !vivas ? [] : tach, sale, entra, int, aho };
}
const fallas = [], cuenta = {}; const ok = (regla, bien, que) => { cuenta[regla] = cuenta[regla] || { si: 0, total: 0 }; cuenta[regla].total++; if (bien) cuenta[regla].si++; else fallas.push(regla + ' · ' + que); };
const SABOTAJE = {
  fuera: '#view .rt-hecha .amt{margin-right:-90px!important}',
  encima: '#view .rt-logros .rp-tira{margin-top:-30px!important}',
  espacio: '#view .rt-ahorro>#savNext{margin-top:-14px!important;min-height:0!important;padding-top:0!important;border-top:0!important}',
  toque: '#view .rt-puerta .door{min-height:30px!important;padding-top:2px!important;padding-bottom:2px!important}',
  contraste: '#view .rt-cuando,#view .rt-cuando *{color:#C9C3B8!important}',
  grafico: '#view .rt-punto{--rt-c:#EFE6DC!important}#view .rt-ruta .rt-parada::before,#view .rt-ruta .rt-hoy::before{background:#EFE6DC!important}#view .rt-pill{background:#EFE6DC!important}',
  perdido: '#view #savNext{display:none!important}',
  borde: '#view .rt-prox .name{padding-left:6px!important}',
  forma: '#view .rt-ruta>.rt-hecha:nth-of-type(2)>.row-btn>.amt{grid-column:2 / 4!important;grid-row:2!important;text-align:left!important}#view .rt-ruta>.rt-hecha:nth-of-type(2)>.row-btn>.rt-cuando{grid-row:3!important}',
  movimiento: '@keyframes sabmueve{from{outline-offset:0}to{outline-offset:.01px}}#view .rt-punto{animation:sabmueve 5s linear infinite!important}',
};
const UNA = (cuerpo) => `window.__v8runs.push(()=>{const r=document.querySelector('#view .rt-ruta');if(!r||r.dataset.sab)return;r.dataset.sab=1;${cuerpo}})`;
const SABOTAJE_JS = {
  nuevo: UNA("const p=document.createElement('p');p.className='hint sab';p.textContent='Vas muy bien, seguí así';r.appendChild(p);"),
  cifra: UNA("const a=r.querySelector('.rt-hecha .amt');if(a)a.textContent='₡165,001';"),
  orden: UNA("const P=r.querySelectorAll('.rt-hecha');if(P.length>1)P[0].before(P[1]);"),
  fecha: UNA("const F=r.querySelectorAll('.rt-hecha .rt-fecha');if(F.length>1){const a=F[0].textContent;F[0].textContent=F[1].textContent;F[1].textContent=a;}"),
  cifras: UNA("const A=r.querySelectorAll('.rt-hecha .amt');if(A.length>1){const a=A[0].textContent;A[0].textContent=A[1].textContent;A[1].textContent=a;}"),
  nombres: UNA("const A=r.querySelectorAll('.rt-hecha .rt-n');if(A.length>1){const a=A[0].textContent;A[0].textContent=A[1].textContent;A[1].textContent=a;}"),
  futuro: UNA("const F=r.querySelectorAll('.rt-falta .rt-mo');if(F.length>1){const a=F[0].textContent;F[0].textContent=F[1].textContent;F[1].textContent=a;}"),
  casa: UNA("const f=r.querySelector('.rt-fin-t');if(f)f.textContent=f.textContent.replace(/\\d+/,n=>String(+n+1));const c=r.querySelector('.rt-fin .tl-count');if(c)c.textContent='Ya se fueron 2 de 3';"),
  hoy: UNA("const hy=r.querySelector('.rt-hoy'),p=r.querySelector('.rt-hecha');if(hy&&p)p.before(hy);"),
  boton: UNA("const b=r.querySelector('#fundTop'),f=b&&b.querySelector('.fundbar'),m=b&&b.querySelector('.fundmarks');if(b&&f){b.after(f);if(m)f.after(m);}"),
  aria: UNA("const s=r.querySelector('#savNext')||r.querySelector('#stkCard .door');if(s)s.tabIndex=-1;"),
  flecha: UNA("const c=r.querySelector('.rt-hecha .chev');if(c)c.removeAttribute('aria-hidden');"),
  error: "window.__v8runs.push(()=>{if(tab==='progress')console.error('sabotaje')})",
};
if (FALLA && !SABOTAJE[FALLA] && !SABOTAJE_JS[FALLA]) { console.log('sabotaje desconocido: ' + FALLA); process.exit(2); }

(async () => {
  await h.servir(); const br = await chromium.launch();
  const abrir = async (w, vari, mueve) => { const [ctx, pg] = await h.nuevo(br, w, 900, 'v8', mueve ? {} : { reducedMotion: 'reduce' });
    await h.estado(pg, 'base', 'light'); await h.capa(pg, vari === 'v8' ? null : 'todo-un-camino', vari === 'lista' ? { reacFuturo: 'lista' } : null);
    if (vari !== 'v8' && SABOTAJE[FALLA]) await pg.addStyleTag({ content: SABOTAJE[FALLA] });
    if (vari !== 'v8' && SABOTAJE_JS[FALLA]) await pg.addScriptTag({ content: SABOTAJE_JS[FALLA] });
    return pg; };
  let CACHE; { const pg = await abrir(440, 'v8'); CACHE = await h.guardarEstados(pg, ESTADOS); await pg.context().close(); }
  for (const w of ANCHOS) {
    const V = {}; { const v8 = await abrir(w, 'v8'); for (const st of ESTADOS) { await h.reponer(v8, CACHE[st], 'light'); const b = await BASE(v8);
        b.pares = (await v8.evaluate(pegados, { raiz: '#view .cr-hoja', min: 8 })).pares.map(p => `${p.clase}|${p.a}|${p.b}`);
        b.toques = await v8.evaluate(() => [...document.querySelectorAll('#view button, #view [data-action]')].filter(e => e.checkVisibility()).map(e => ({ e, r: e.getBoundingClientRect() })).filter(x => x.r.width >= 1 && (x.r.width < 43.5 || x.r.height < 43.5)).map(x => (x.e.id || x.e.dataset.action || x.e.className)));
        V[st] = b; } await v8.context().close(); }
    for (const vari of VARIS) {
      const simple = vari === 'lista'; const pg = await abrir(w, vari);
      for (const th of TEMAS) for (const st of ESTADOS) {
        if (simple && !VARI_ESTADOS.lista.includes(st)) continue;
        const B = V[st], E = esperado(B, simple); const id = `${vari}·${st}·${th}·${w}`; await h.reponer(pg, CACHE[st], th); pg._err.length = 0; await pg.evaluate(() => render()); await pg.waitForTimeout(200);
        // 1 · nada fuera de pantalla ni cortado
        const r1 = await pg.evaluate(() => { const W = innerWidth, o = []; for (const e of document.querySelectorAll('#view *')) { if (!e.checkVisibility()) continue; const r = e.getBoundingClientRect(); if (r.width < 1 || r.height < 1) continue; if (r.right > W + 0.5 || r.left < -0.5) o.push('fuera ' + (e.id || e.className || e.tagName) + ' ' + r.left.toFixed(0) + '→' + r.right.toFixed(0)); const cs = getComputedStyle(e); if ((cs.overflow === 'hidden' || cs.textOverflow === 'ellipsis') && e.children.length === 0 && e.textContent.trim() && (e.scrollWidth > e.clientWidth + 1 || e.scrollHeight > e.clientHeight + 1)) o.push('cortado ' + e.textContent.trim().slice(0, 20));
          if (e.matches('.rt-big,.rt-n,.rt-cuando') && e.scrollWidth > e.clientWidth + 1) o.push('cortado ' + e.textContent.trim().slice(0, 20)); } return o; });
        ok('fuera-cortado', !r1.length, id + ' ' + r1.slice(0, 3).join(' | '));
        // 2 · «todo con su espacio»: 8 px (4 dentro de un mismo control), nada encimado; se permite solo el par que la v8 ya trae igual
        const r2 = await pg.evaluate(pegados, { raiz: '#view .cr-hoja', min: 8 });
        const pares = r2.pares.filter(p => !B.pares.includes(`${p.clase}|${p.a}|${p.b}`)).map(p => `${p.clase} ${p.a} / ${p.b} ${p.px}px`);
        ok('espacio-8px', !pares.length, id + ' ' + pares.slice(0, 3).join(' | '));
        // 3 · toques de 44 × 44
        const r3 = await pg.evaluate(() => [...document.querySelectorAll('#view button, #view [data-action]')].filter(e => e.checkVisibility()).map(e => ({ e, r: e.getBoundingClientRect() })).filter(x => x.r.width >= 1 && (x.r.width < 43.5 || x.r.height < 43.5)).map(x => (x.e.id || x.e.dataset.action || x.e.className) + ' ' + x.r.width.toFixed(1) + '×' + x.r.height.toFixed(1)));
        const t3 = r3.filter(x => !B.toques.includes(x.split(' ')[0]));
        ok('toques-44', !t3.length, id + ' ' + t3.join(' | '));
        // 4 · contraste: foto de la hoja entera; textos, puntos, aros, tramos de línea (entera y punteada), tres puntos, pastilla y la casa
        const Hh = await pg.evaluate(() => document.documentElement.scrollHeight); await pg.setViewportSize({ width: w, height: Math.max(900, Hh + 20) }); await pg.evaluate(() => scrollTo(0, 0)); await pg.waitForTimeout(120);
        const info = await pg.evaluate(() => { const e = document.querySelector('#view .cr-hoja'); const R = e.getBoundingClientRect(); const items = [], gr = [];
          const rgb = c => { const m = c.match(/[\d.]+/g).map(Number); return [m[0], m[1], m[2]]; }, al = c => { const m = c.match(/[\d.]+/g).map(Number); return m.length > 3 ? m[3] : 1; };
          const wk = document.createTreeWalker(e, NodeFilter.SHOW_TEXT);
          for (let n = wk.nextNode(); n; n = wk.nextNode()) { const s = n.nodeValue.trim(); if (!s || s === '›') continue; const p = n.parentElement; if (!p.checkVisibility() || p.closest('svg')) continue; const rg = document.createRange(); rg.selectNodeContents(n);
            for (const q of rg.getClientRects()) { if (q.width < 1) continue; const cs = getComputedStyle(p); items.push({ t: s, x: q.left - R.left, y: q.top - R.top, w: q.width, h: q.height, c: rgb(cs.color), a: al(cs.color) * +cs.opacity, fs: parseFloat(cs.fontSize), fw: +cs.fontWeight }); } }
          const pt = (x, y) => [x - R.left, y - R.top], vis = s => [...document.querySelectorAll(s)].filter(x => x.checkVisibility());
          vis('#view .rt-punto').forEach((s, i) => { const q = s.getBoundingClientRect(), cy = q.top + q.height / 2, hueco = s.matches('.rt-hueco');
            gr.push({ que: (hueco ? 'aro-' : 'punto-') + i, pts: [{ trazo: pt(hueco ? q.left + 1.5 : q.left + q.width / 2, cy), afuera: pt(q.left - 3, cy), hueco: pt(hueco ? q.left + q.width / 2 : q.left - 3, cy) }] }); });
          vis('#view .rt-ruta .rt-parada:not(.rt-ultima), #view .rt-ruta .rt-hoy:not(.rt-ultima)').forEach((s, i) => { if (getComputedStyle(s, '::before').display === 'none') return; const q = s.getBoundingClientRect(), f = parseFloat(getComputedStyle(s).getPropertyValue('--f')) || 30, y = q.top + f + 4 + 3;
            gr.push({ que: (s.matches('.rt-pasado') ? 'linea-' : 'punteada-') + i, pts: [{ trazo: pt(q.left + 14, y), afuera: pt(q.left + 8, y), hueco: pt(q.left + 20, y) }] }); });
          vis('#view .rt-puntos').forEach(s => { const q = s.getBoundingClientRect(); gr.push({ que: 'tres-puntos', pts: [{ trazo: pt(q.left + 2, q.top + 2), afuera: pt(q.left - 4, q.top + 2), hueco: pt(q.left + 8, q.top + 2) }] }); });
          vis('#view .rt-pill').forEach(s => { const q = s.getBoundingClientRect(), cy = q.top + q.height / 2; gr.push({ que: 'pastilla-hoy', pts: [{ trazo: pt(q.left + 4, cy), afuera: pt(q.left - 3, cy), hueco: pt(q.left - 3, cy) }] }); });
          vis('#view .rt-marca').forEach(s => { const q = s.getBoundingClientRect(); gr.push({ que: 'casa-tallo', pts: [{ trazo: pt(q.left + 6, q.top + 6), afuera: pt(q.left - 3, q.top + 6), hueco: pt(q.left + 15, q.top + 6) }] }); });
          return { w: R.width, items, graficos: gr }; });
        const f = `${TMP}/c-${vari}-${st}-${th}-${w}.png`; await pg.locator('#view .cr-hoja').screenshot({ path: f, animations: 'disabled' }); fs.writeFileSync(f + '.json', JSON.stringify({ w: info.w, items: info.items }));
        if (info.graficos.length) { const g = `${TMP}/g-${vari}-${st}-${th}-${w}.png`; fs.copyFileSync(f, g); fs.writeFileSync(g + '.json', JSON.stringify({ w: info.w, graficos: info.graficos })); }
        await pg.setViewportSize({ width: w, height: 900 });
        // 5 · textos: la pantalla entera, texto por texto
        const despues = await pg.evaluate(TEXTOS, '#view'); const teorico = resta(B.antes, E.sale).concat(E.entra), faltan = resta(teorico, despues), sobran = resta(despues, teorico);
        ok('textos', !faltan.length && !sobran.length, id + ' falta en la pantalla: ' + JSON.stringify(faltan) + ' · entra sin permiso: ' + JSON.stringify(sobran));
        // 6 · lo que dice cada cosa, en su lugar (leído por elemento, con su posición)
        const D = await pg.evaluate(TX => { const T = eval('(' + TX + ')'); let k = 0; const de = e => { e.dataset.mk = 't' + (++k); return T(`[data-mk="t${k}"]`); }, vis = s => [...document.querySelectorAll(s)].filter(x => x.checkVisibility()), top = e => Math.round(e.getBoundingClientRect().top);
          const uno = s => { const e = vis(s)[0]; return e ? { tx: de(e), y: top(e) } : null; };
          const acc = b => { const c = b.cloneNode(true); c.querySelectorAll('[aria-hidden=true]').forEach(x => x.remove()); return (b.getAttribute('aria-label') || c.textContent).replace(/\s+/g, ' ').trim(); };
          const o = { hechas: vis('#rpCamino .rt-hecha').map(e => ({ tx: de(e), y: top(e), acc: acc(e.querySelector('button')), forma: getComputedStyle(e.querySelector('.amt')).gridRowStart })),
            falta: vis('#rpCamino .rt-falta').map(e => ({ tx: de(e), y: top(e) })), fin: uno('#rpCamino .rt-fin'), tachHoy: uno('#rpCamino .rt-grupo .rt-tach'), hoy: uno('#rpCamino .rt-pill'), puerta: uno('#rpCamino .rt-puerta'),
            int: uno('#rpCamino #intCard'), aho: uno('#rpCamino #fundProg'), stk: uno('#rpCamino #stkCard'), lista: uno('#rpCamino #tuLista'), vacio: uno('#rpCamino .rt-vacio') };
          // bordes: izquierdo del texto, derecho de cifras y barra, derecho de las flechas
          const L = s => vis(s).map(e => +e.getBoundingClientRect().left.toFixed(1)), Rr = s => vis(s).map(e => +e.getBoundingClientRect().right.toFixed(1));
          o.izq = L('#rpCamino .rt-n, #rpCamino .rt-cdi>*:first-child, #rpCamino .rt-total>.eyebrow, #rpCamino .rt-big, #rpCamino .rt-sub, #rpCamino .rt-total .runway, #rpCamino .door>.dl, #rpCamino .rt-fin-t, #rpCamino .rt-tach .tl-count, #rpCamino .rt-tach .eyebrow, #rpCamino .rt-falta .eyebrow, #rpCamino .rt-vacio, #rpCamino .fundbar, #rpCamino .rt-ahorro>.body');
          o.der = Rr('#rpCamino .rt-logros .val, #rpCamino .rt-puerta .val, #rpCamino .fundbar').concat(vis('#rpCamino .rt-hecha .amt').filter(a => getComputedStyle(a).gridRowStart === '1').map(e => +e.getBoundingClientRect().right.toFixed(1)));
          o.flechas = Rr('#rpCamino .chev');
          // el botón entero
          const dentro = (a, b) => { if (!a || !b) return false; const x = a.getBoundingClientRect(), y = b.getBoundingClientRect(); return a.closest('button') === b && x.left >= y.left - .5 && x.right <= y.right + .5 && x.top >= y.top - .5 && x.bottom <= y.bottom + .5; };
          const fb = document.querySelector('#rpCamino #fundTop'), ib = document.querySelector('#rpCamino #intCard');
          o.boton = { barra: !fb || !vis('#rpCamino .fundbar').length ? (vis('#view .fundbar').length ? false : null) : vis('#rpCamino .fundbar, #rpCamino .fundmarks').every(x => dentro(x, fb)), run: vis('#view .runway').every(x => dentro(x, ib)), escondidas: vis('#view #flOpen, #view [data-rp-act]').length, sueltas: vis('#view .fundbar, #view .fundmarks').filter(x => !x.closest('#rpCamino')).length };
          // lo que oye el lector de pantalla y lo que alcanza el teclado
          o.botones = vis('#rpCamino button').map(b => ({ n: acc(b), tab: b.tabIndex, oculto: !!b.closest('[aria-hidden=true]') }));
          o.flechasALaVista = vis('#rpCamino .chev').filter(c => c.getAttribute('aria-hidden') !== 'true').length;
          return o; }, TEXTOS.toString());
        const igual = (a, b) => JSON.stringify(a) === JSON.stringify(b);
        const pp = []; if (!igual(D.hechas.map(x => x.tx), E.filas)) pp.push('lo hecho ' + JSON.stringify(D.hechas.map(x => x.tx)) + ' esperado ' + JSON.stringify(E.filas));
        if (!igual(D.falta.map(x => x.tx), E.falta)) pp.push('lo que falta ' + JSON.stringify(D.falta.map(x => x.tx)) + ' esperado ' + JSON.stringify(E.falta));
        if (!igual(D.fin ? D.fin.tx : [], E.fin)) pp.push('la casa ' + JSON.stringify(D.fin && D.fin.tx) + ' esperado ' + JSON.stringify(E.fin));
        if (!igual(D.tachHoy ? D.tachHoy.tx : [], E.tachHoy)) pp.push('tachadas ' + JSON.stringify(D.tachHoy && D.tachHoy.tx) + ' esperado ' + JSON.stringify(E.tachHoy));
        if (!simple && !igual(D.hoy ? D.hoy.tx : [], [B.hoy])) pp.push('hoy ' + JSON.stringify(D.hoy && D.hoy.tx));
        if (simple && !igual(D.lista ? D.lista.tx : [], B.lista)) pp.push('Tu lista ' + JSON.stringify(D.lista && D.lista.tx) + ' esperado ' + JSON.stringify(B.lista));
        ok('parada-a-parada', !pp.length && D.hechas.length === Math.min(VIS, E.total), id + ' ' + pp.join(' · ').slice(0, 900));
        const tt = []; if (resta(D.int ? D.int.tx : [], E.int).length || resta(E.int, D.int ? D.int.tx : []).length) tt.push('intereses ' + JSON.stringify(D.int && D.int.tx) + ' esperado ' + JSON.stringify(E.int));
        if (resta(D.aho ? D.aho.tx : [], E.aho).length || resta(E.aho, D.aho ? D.aho.tx : []).length) tt.push('ahorro ' + JSON.stringify(D.aho && D.aho.tx) + ' esperado ' + JSON.stringify(E.aho));
        if (!igual(D.stk ? D.stk.tx : [], B.stk)) tt.push('logros ' + JSON.stringify(D.stk && D.stk.tx) + ' esperado ' + JSON.stringify(B.stk));
        if (!igual(D.puerta ? D.puerta.tx : [], B.puerta)) tt.push('puerta ' + JSON.stringify(D.puerta && D.puerta.tx) + ' esperado ' + JSON.stringify(B.puerta));
        ok('totales', !tt.length, id + ' ' + tt.join(' · ').slice(0, 900));
        // 7 · el orden, por posición en pantalla
        const ys = simple ? [D.int, D.aho, D.lista, D.stk, ...D.hechas, D.vacio, D.puerta] : [D.puerta, ...D.hechas, D.vacio, D.hoy, D.int, D.aho, D.stk, D.tachHoy, ...D.falta, D.fin];
        const yy = ys.filter(Boolean).map(x => x.y); ok('orden-del-camino', yy.every((y, i) => !i || y > yy[i - 1]), id + ' ' + JSON.stringify(yy));
        // 8 · un borde izquierdo, uno derecho, una forma
        const unico = a => new Set(a.map(x => Math.round(x))).size <= 1 && (!a.length || Math.max(...a) - Math.min(...a) <= 0.6); const formas = new Set(D.hechas.map(x => x.forma));
        ok('un-borde', unico(D.izq) && unico(D.der) && unico(D.flechas) && formas.size <= 1, id + ' izquierdos ' + JSON.stringify([...new Set(D.izq)]) + ' · derechos ' + JSON.stringify([...new Set(D.der)]) + ' · flechas ' + JSON.stringify([...new Set(D.flechas)]) + ' · formas ' + JSON.stringify([...formas]));
        // 9 · el botón entero
        ok('boton-entero', D.boton.barra !== false && D.boton.run && !D.boton.escondidas && !D.boton.sueltas, id + ' ' + JSON.stringify(D.boton));
        // 10 · accesible
        const ac = []; D.botones.forEach(b => { if (b.tab < 0) ac.push('tabIndex −1: ' + b.n.slice(0, 30)); if (b.oculto) ac.push('dentro de aria-hidden: ' + b.n.slice(0, 30)); if (!b.n) ac.push('botón sin nombre'); if (/›/.test(b.n)) ac.push('flecha en el nombre: ' + b.n.slice(0, 40)); });
        if (D.flechasALaVista) ac.push(D.flechasALaVista + ' flechas sin aria-hidden');
        D.hechas.forEach((x, i) => { const e = E.filas[i] || []; e.forEach(s => { if (!N(x.acc).includes(s)) ac.push('el nombre de la fila ' + i + ' («' + x.acc.slice(0, 60) + '») no trae «' + s + '»'); }); });
        ok('accesible', !ac.length, id + ' ' + ac.slice(0, 4).join(' | '));
        // 11 · consola sin errores
        ok('consola', !pg._err.length, id + ' ' + pg._err.join(' | ')); pg._err.length = 0;
      }
      await pg.context().close();
    }
    // 12 · sin movimiento propio: sin «reducir movimiento», al entrar a la pestaña nada de la capa se anima
    if (VARIS.includes('camino')) { const pg = await abrir(w, 'camino', true); await pg.evaluate(() => { tab = 'today'; render(); }); await pg.waitForTimeout(500);
      const n = await pg.evaluate(() => { document.querySelector('#nav [data-action=tab][data-tab=progress]').click(); return new Promise(r => setTimeout(() => r(document.getAnimations().filter(a => { const t = a.effect && a.effect.target; return t && t.closest && t.closest('.rt-todo') && (/(^|\s)rt-/.test(t.className || '') || a.effect.pseudoElement); }).map(a => (a.effect.target.className || '') + (a.effect.pseudoElement || ''))), 60)); });
      ok('sin-movimiento', n.length === 0, `camino·base·light·${w} animaciones ${JSON.stringify(n.slice(0, 4))}`); await pg.context().close(); }
    process.stderr.write(`ancho ${w} listo\n`);
  }
  await br.close(); h.cerrar();
  execFileSync('/usr/local/bin/python3', [path.join(__dirname, 'contraste-rp.py'), TMP], { encoding: 'utf8', maxBuffer: 1 << 28 });
  const C = JSON.parse(fs.readFileSync(TMP + '/contraste8.json', 'utf8'));
  for (const [k, v] of Object.entries(C.texto)) ok('contraste-texto', !v.noPasan.length, k + ' ' + v.noPasan.map(m => `«${m.t}» ${m.ratio} (${m.texto} sobre ${m.fondo})`).join('; '));
  for (const [k, v] of Object.entries(C.graficos)) for (const g of v) if (g.ratio != null) ok('contraste-graficos', g.pasa, `${k} ${g.que} ${g.ratio} (${g.color} sobre ${g.fondo})`);
  console.log('== «Todo un camino», sola' + (FALLA ? ' (sabotaje: ' + FALLA + ')' : ''));
  let si = 0, tot = 0; for (const [k, v] of Object.entries(cuenta)) { console.log(`${k.padEnd(20)} ${v.si} de ${v.total}`); si += v.si; tot += v.total; }
  console.log(`${'TOTAL'.padEnd(20)} ${si} de ${tot}`);
  const porRegla = {}; fallas.forEach(f => { const r = f.split(' · ')[0]; (porRegla[r] = porRegla[r] || []).push(f); });
  for (const [r, l] of Object.entries(porRegla)) { console.log(`\n-- ${r}: ${l.length} fallas; las primeras:`); l.slice(0, 5).forEach(x => console.log('  ' + x.slice(0, 600))); }
  fs.writeFileSync(path.join(__dirname, 'datos', 'medir-t3' + (FALLA ? '-falla-' + FALLA : '') + '.json'), JSON.stringify({ anchos: ANCHOS, estados: ESTADOS, varis: VARIS, cuenta, total: { si, tot }, fallas, salen: SALEN }, null, 1));
  process.exit(fallas.length ? 1 : 0);
})();
