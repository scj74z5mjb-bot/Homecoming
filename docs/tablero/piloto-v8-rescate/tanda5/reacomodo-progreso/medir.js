// medir.js · prueba de la maqueta «Progreso» (tanda 5). Sale con 1 si algo falla.
// Uso: node medir.js            → los 9 anchos, día y noche, los 9 estados, las dos propuestas (y la variante «Ver las otras {n}» en base y muchos)
//      ANCHO=440 node medir.js  → una tanda (guarda datos/tandas/medir-440.json);  node medir.js --resumen  → junta las tandas, corre el contraste y decide
//      FALLA=<regla> ANCHO=440 ESTADOS=base,muchos node medir.js → sabotaje: fuera | encima | espacio | toque | contraste | grafico | movimiento | perdido | nuevo | cifra | orden | error | tope | mes (los dos últimos, de «Todo un camino»: ESTADOS=ahorro-3m,pagadas)
// Compara contra la v8 de hoy (mismo ancho y estado). Reglas:
//   fuera-cortado · espacio-8px (espacio-lib: pegado o encimado; 4 px dentro de un mismo control) · toques-44 · contraste (contraste-rp.py, peor píxel)
//   no-se-pierde (lo que sale tiene que estar en PERMITIDOS_SALEN, con su cuenta exacta, leída por nodo en la v8 de hoy)
//   nada-nuevo (lo que entra tiene que ser EXACTAMENTE el texto de las filas de las hojas «Historial de pagos» y «Entradas y salidas» de la v8 de hoy,
//   el nombre de un sticker que esa parada trajo, o la frase history_empty) · orden-y-tope (camino: 5 paradas, la más nueva arriba) · consola
const { chromium } = require('playwright'); const h = require('./h'); const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const TODOS = [320, 360, 375, 390, 393, 402, 414, 430, 440];
const ANCHOS = process.env.ANCHO ? process.env.ANCHO.split(',').map(Number) : TODOS;
const RESUMEN = process.argv.includes('--resumen'), FALLA = process.env.FALLA || '', TANDA = !!process.env.ANCHO && !FALLA;
const TEMAS = ['light', 'dark'], ESTADOS = process.env.ESTADOS ? process.env.ESTADOS.split(',') : h.ESTADOS;
const PROPS = process.env.PROPS ? process.env.PROPS.split(',') : ['lo-que-llevas', 'camino-recorrido', 'todo-un-camino', 'camino-recorrido+otras', 'lo-que-llevas+lista', 'camino-recorrido+lista'];
// variantes por votar: +otras = «Ver las otras {n}» abre el resto ahí mismo (se mide en base y muchos) · +lista = «Tu lista» se queda en Progreso (se mide en base, muchos, pagadas y largo)
const VARI = { otras: { reacResto: 'otras' }, lista: { reacLista: 'queda' } }, VARI_ESTADOS = { otras: ['base', 'muchos'], lista: ['base', 'muchos', 'pagadas', 'largo'] };
const { pegados } = require('/mnt/project-files/diseno/v8-piloto/espacio-lib.js');
const SUF = process.env.SUF || ''; // SUF=-t3: un sabotaje corrido solo para una propuesta guarda sus datos aparte
const TMP = path.join(h.S0, 'reac-progreso', 'contraste' + (FALLA ? '-falla-' + FALLA : '') + SUF); if (FALLA) fs.rmSync(TMP, { recursive: true, force: true }); fs.mkdirSync(TMP, { recursive: true });
const TANDAS = path.join(__dirname, 'datos', 'tandas'); fs.mkdirSync(TANDAS, { recursive: true });

// ------------------------------------------------ lo que SALE de Progreso: de qué nodo, qué texto, por qué y adónde va (lista exacta)
const PERMITIDOS_SALEN = [
  { de: 'tuLista', t: /^Tu lista$/, porque: 'rótulo del bloque «Tu lista», que sale: el orden y cuándo termina cada deuda es el camino de Deudas (PASE fila 31)', destino: 'Deudas' },
  { de: 'tuLista', t: /^Ya se (fue 1|fueron \d+) de \d+$/, porque: 'la cuenta de deudas terminadas de «Tu lista»: en el camino de Deudas son las paradas de arriba, con la línea llena', destino: 'Deudas' },
  { de: 'tuLista', t: /^\d+$/, porque: 'el número de orden de cada fila de «Tu lista»: en Deudas es la posición de la parada', destino: 'Deudas' },
  { de: 'tuLista', t: /^La próxima$/, porque: 'el rótulo de la primera fila de «Tu lista»', destino: 'Deudas' },
  { de: 'tuLista', t: 'NOMBRE', porque: 'el nombre de cada deuda en «Tu lista»: es el nombre de su parada en Deudas', destino: 'Deudas' },
  { de: 'tuLista', t: /^(en (\d+ (año|años|mes|meses))( y \d+ (mes|meses))?|este mes)$/, porque: '«en 4 meses» de cada fila de «Tu lista»', destino: 'Deudas' },
  { de: 'tuLista', t: /^(ene|feb|mar|abr|may|jun|jul|ago|set|oct|nov|dic)\. \d{4}$/, porque: 'el mes en que termina cada deuda', destino: 'Deudas' },
  { de: 'tuLista', t: /^Tachadas$/, porque: 'rótulo de las deudas terminadas en «Tu lista»', destino: 'Deudas' },
  { de: 'tuLista', t: 'TACHADA', porque: 'cada deuda terminada («✓ nombre») de «Tu lista»: en Deudas es una parada con el punto hueco', destino: 'Deudas' },
  { de: 'fundBtns', t: /^Agregué$/, porque: 'el botón «Agregué» sale del bloque del ahorro: queda en «Anotar» («Agregué a mi ahorro»), en la barra', destino: 'Anotar' },
  { de: 'fundBtns', t: /^Usé$/, porque: 'el botón «Usé» sale del bloque del ahorro: queda en «Anotar» («Usé mi ahorro»), en la barra', destino: 'Anotar' },
  // «Todo un camino»: las dos tarjetas pasan a ser una parada de una fila; lo demás de cada tarjeta vive en la hoja que abre su parada
  { de: 'intRun', t: /^Con tu plan te ahorrás$/, porque: 'la fila del ahorro de la tarjeta «Tus intereses»: la hoja de intereses lo dice con su rótulo («Con tu plan te ahorrás en intereses»)', destino: 'hoja «Tus intereses»', solo: 'todo-un-camino' },
  { de: 'intRun', t: /^₡[\d,.]+$/, porque: 'el monto de esa fila: es el mismo número grande de la hoja de intereses', destino: 'hoja «Tus intereses»', solo: 'todo-un-camino' },
  { de: 'intDoor', t: /^Ver tus intereses$/, porque: 'la puerta de la tarjeta: ahora la parada entera abre la misma hoja', destino: 'la parada «Tus intereses»', solo: 'todo-un-camino' },
  { de: 'savNext', t: /^(Siguiente paso|Tres meses: listo)$/, porque: 'el rótulo de la fila del siguiente paso: la parada «Ahorro de emergencia» abre esa misma hoja', destino: 'la parada «Ahorro de emergencia»', solo: 'todo-un-camino' },
  { de: 'savNext', t: /^(faltan )?₡[\d,.]+$/, porque: 'lo que falta (o la meta cumplida): está en la hoja que abre la parada («Te faltan», «Tenés hoy»)', destino: 'hoja del siguiente paso', solo: 'todo-un-camino' },
  { de: 'cahDoor', t: /^¿Querés ahorrar\? Acá te ayudo$/, porque: 'la fila pasa a la hoja que abre la parada «Ahorro de emergencia» (última fila)', destino: 'hoja del siguiente paso', solo: 'todo-un-camino' },
  { de: 'cahDoor', t: /^¿Querés ahorrar\? Acá te ayudo$/, porque: 'solo en «Lo que llevás» y solo si hay «Siguiente paso» y «Entradas y salidas»: la fila pasa a la hoja «Siguiente paso»', destino: 'Siguiente paso', solo: 'lo-que-llevas' },
];
const N = s => String(s || '').replace(/[  ]/g, ' ').replace(/­/g, '').replace(/\s+/g, ' ').trim();
// el texto visible: por cada elemento con texto propio, su texto entero (sin la flecha «›» ni los carretes de los números)
const TEXTOS = sel => { const N = s => String(s || '').replace(/[  ]/g, ' ').replace(/­/g, '').replace(/\s+/g, ' ').trim(); const out = [];
  for (const root of document.querySelectorAll(sel)) for (const e of [root, ...root.querySelectorAll('*')]) { if (!e.checkVisibility() || e.closest('.reel,.sr,svg')) continue; const own = [...e.childNodes].some(n => n.nodeType === 3 && N(n.nodeValue)); if (!own) continue; const t = N(e.textContent); if (t && t !== '›') out.push(t); }
  return out; };
// en la v8 de hoy: lo que hay, lo que sale (por nodo), las filas de las dos hojas y los pares pegados que ya vienen así
const BASE = async pg => {
  const r = await pg.evaluate(TX => { const T = eval('(' + TX + ')'); const o = { antes: T('#view'), salen: {} };
    for (const id of ['tuLista', 'fundBtns', 'cahDoor']) o.salen[id] = T('#' + id);
    o.salen.intRun = T('#intCard .runway'); o.salen.intDoor = T('#intCard .door'); o.salen.savNext = T('#savNext'); o.meses = t('month_names').split(','); o.fmtMy = t('date_my');
    o.hayFl = !!document.getElementById('flOpen'); o.haySn = !!document.getElementById('savNext');
    o.nombres = S.debts.map(d => d.name); o.vacio = t('history_empty');
    // los datos, para armar el orden por fuera de la capa: pagos (fecha, orden) y movimientos del ahorro
    o.pagos = S.payments.map((p, i) => ({ id: p.id, f: String(p.date), i, gave: (p.gave || []).filter(x => (S.earned || []).includes(x)).map(x => t('ach_' + x)), gaveIds: (p.gave || []).filter(x => (S.earned || []).includes(x)) }));
    o.mov = fundLog().map((x, i) => ({ f: String(x.date), i, gave: (x.gave || []).filter(z => (S.earned || []).includes(z)).map(z => t('ach_' + z)), gaveIds: (x.gave || []).filter(z => (S.earned || []).includes(z)) }));
    return o; }, TEXTOS.toString());
  // las filas de «Historial de pagos», con clic real en su puerta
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
// lo que tiene que ENTRAR en «El camino recorrido»: las 5 paradas más nuevas (o todas, abierto), con el texto de sus hojas; el orden se arma aquí, no en la capa
function esperadoCamino(B, cuantas) {
  const P = B.pagos.slice().sort((a, b) => b.f.localeCompare(a.f) || b.i - a.i).map(p => ({ f: p.f, tx: B.filasPagos[p.id] || null, gave: p.gave }));
  const M = B.mov.slice().sort((a, b) => b.f.localeCompare(a.f) || b.i - a.i).map((m, k) => ({ f: m.f, tx: B.filasMov[k] || null, gave: m.gave }));
  const todo = [...P, ...M].map((o, i) => ({ o, i })).sort((a, b) => b.o.f.localeCompare(a.o.f) || a.i - b.i).map(z => z.o);
  const vis = todo.slice(0, cuantas); const tx = []; vis.forEach(o => { (o.tx || ['FALTA LA FILA EN LA HOJA']).forEach(x => tx.push(x)); o.gave.forEach(g => tx.push(N(g))); });
  return { total: todo.length, fechas: vis.map(o => o.f), tx };
}
// lo que tiene que ENTRAR en «Todo un camino»: de las 5 paradas más nuevas, el nombre, el día (número) y la cifra de su fila en la hoja, y un rótulo por mes
// (date_my con month_names). No entra el nombre de ningún sticker. Los stickers de cada parada: los últimos 3 que trajo. Todo se arma aquí con los datos
function esperadoTodo(B) {
  const P = B.pagos.slice().sort((a, b) => b.f.localeCompare(a.f) || b.i - a.i).map(p => ({ f: p.f, tx: B.filasPagos[p.id] || null, ids: p.gaveIds }));
  const M = B.mov.slice().sort((a, b) => b.f.localeCompare(a.f) || b.i - a.i).map((m, k) => ({ f: m.f, tx: B.filasMov[k] || null, ids: m.gaveIds }));
  const todo = [...P, ...M].map((o, i) => ({ o, i })).sort((a, b) => b.o.f.localeCompare(a.o.f) || a.i - b.i).map(z => z.o);
  const vis = todo.slice(0, 5), tx = []; let mes = null;
  vis.forEach(o => { const m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(o.f), ym = m[1] + '-' + m[2]; if (ym !== mes) { tx.push(N(B.fmtMy.replace('{month}', B.meses[+m[2] - 1]).replace('{year}', +m[1]))); mes = ym; }
    const r = o.tx || ['FALTA LA FILA EN LA HOJA', '']; tx.push(N(r[0].slice(0, r[0].length - r[1].length)), String(+m[3]), ...r.slice(2)); });
  return { total: todo.length, fechas: vis.map(o => o.f), tx, stk: vis.map(o => o.ids.slice(-3)) };
}
const fallas = [], cuenta = {}; const ok = (regla, bien, que) => { cuenta[regla] = cuenta[regla] || { si: 0, total: 0 }; cuenta[regla].total++; if (bien) cuenta[regla].si++; else fallas.push(regla + ' · ' + que); };
const SABOTAJE = {
  fuera: '#view .cr-hoja #fundProg .door .val,#view .rp-fija .amt{margin-right:-90px!important}',
  encima: '#view .rp-tira{margin-top:-28px!important}',
  espacio: '#view .rp-tira{column-gap:2px!important}#view .rp-punto{margin-left:26px!important}',
  toque: '#view .cr-hoja .door{min-height:30px!important;padding:2px 0!important}',
  contraste: '#view .cr-hoja .door .dl,#view .rp-ruta .name small{color:#C9C3B8!important}',
  perdido: '#view #savNext,#view .rp-fija small{display:none!important}',
  grafico: '#view .rp-punto{background:#EFE6DC!important;border-color:#EFE6DC!important}#view .rp-parada::before,#view .rp-mas::before,#view .rp-puntos{border-color:#EFE6DC!important;color:#EFE6DC!important}',
  movimiento: '@keyframes sabmueve{from{outline-offset:0}to{outline-offset:.01px}}#view .rp-camino .rp-punto,#view .rp-logros .rp-tira{animation:sabmueve 5s linear infinite!important}',
};
const SABOTAJE_JS = {
  nuevo: "window.__v8runs.push(()=>{const h=document.querySelector('#view .cr-hoja');if(h&&tab==='progress'&&!h.querySelector('.sab')){const p=document.createElement('p');p.className='hint sab';p.textContent='Vas muy bien, seguí así';h.appendChild(p);}})",
  cifra: "window.__v8runs.push(()=>{const a=document.querySelector('#view .rp-ruta .amt');if(a&&a.firstChild&&a.firstChild.nodeType===3&&!a.dataset.sab){a.dataset.sab=1;a.firstChild.nodeValue='₡165,001';}})",
  orden: "window.__v8runs.push(()=>{const r=document.querySelector('#view .rp-ruta');if(r&&!r.dataset.sab){r.dataset.sab=1;const P=[...r.querySelectorAll('.rp-parada:not(.rp-cabeza)')];P.reverse().forEach(p=>r.appendChild(p));}})",
  error: "window.__v8runs.push(()=>{if(tab==='progress')console.error('sabotaje')})",
  tope: "window.__v8runs.push(()=>{const g=document.querySelector('#view .rp-todo .rp-gano');if(g&&!g.dataset.sab){g.dataset.sab=1;g.appendChild(g.firstElementChild.cloneNode(true));}})",
  mes: "window.__v8runs.push(()=>{const m=document.querySelector('#view .rp-todo .rp-mes');if(m&&!m.dataset.sab){m.dataset.sab=1;m.textContent='octubre de 2026';}})",
};

(async () => {
  if (RESUMEN) return resumen();
  await h.servir(); const br = await chromium.launch();
  const abrir = async (w, k) => { const [ctx, pg] = await h.nuevo(br, w, 900, 'v8', { reducedMotion: 'reduce' });
    await h.estado(pg, 'base', 'light'); const [prop, vari] = k.split('+');
    await h.capa(pg, k === 'v8' ? null : prop, vari ? VARI[vari] : null);
    if (k !== 'v8' && SABOTAJE[FALLA]) await pg.addStyleTag({ content: SABOTAJE[FALLA] });
    if (k !== 'v8' && SABOTAJE_JS[FALLA]) await pg.addScriptTag({ content: SABOTAJE_JS[FALLA] });
    return pg; };
  // los estados se arman una vez, por los caminos reales, y se reponen como datos
  let CACHE; { const pg = await abrir(440, 'v8'); CACHE = await h.guardarEstados(pg, ESTADOS); await pg.context().close(); }
  for (const w of ANCHOS) {
    const V = {}; { const v8 = await abrir(w, 'v8'); for (const st of ESTADOS) { await h.reponer(v8, CACHE[st], 'light'); const b = await BASE(v8);
        b.pares = (await v8.evaluate(pegados, { raiz: '#view .cr-hoja', min: 8 })).pares.map(p => `${p.clase}|${p.a}|${p.b}`);
        b.toques = await v8.evaluate(() => [...document.querySelectorAll('#view button, #view [data-action]')].filter(e => e.checkVisibility()).map(e => ({ e, r: e.getBoundingClientRect() })).filter(x => x.r.width >= 1 && (x.r.width < 43.5 || x.r.height < 43.5)).map(x => (x.e.id || x.e.dataset.action || x.e.className)));
        V[st] = b; } await v8.context().close(); }
    for (const propV of PROPS) {
      const [prop, vari] = propV.split('+'); const pg = await abrir(w, propV);
      for (const th of TEMAS) for (const st of ESTADOS) {
        if (vari && !VARI_ESTADOS[vari].includes(st)) continue;
        const B = V[st]; const id = `${propV}·${st}·${th}·${w}`; await h.reponer(pg, CACHE[st], th); pg._err.length = 0; await pg.evaluate(() => render()); await pg.waitForTimeout(200);
        // 1 · nada fuera de pantalla ni cortado
        const r1 = await pg.evaluate(() => { const W = innerWidth, o = []; for (const e of document.querySelectorAll('#view *')) { if (!e.checkVisibility()) continue; const r = e.getBoundingClientRect(); if (r.width < 1 || r.height < 1) continue; if (r.right > W + 0.5 || r.left < -0.5) o.push('fuera ' + (e.id || e.className || e.tagName) + ' ' + r.left.toFixed(0) + '→' + r.right.toFixed(0)); const cs = getComputedStyle(e); if ((cs.overflow === 'hidden' || cs.textOverflow === 'ellipsis') && e.children.length === 0 && e.textContent.trim() && (e.scrollWidth > e.clientWidth + 1 || e.scrollHeight > e.clientHeight + 1)) o.push('cortado ' + e.textContent.trim().slice(0, 20)); } return o; });
        ok('fuera-cortado', !r1.length, id + ' ' + r1.slice(0, 3).join(' | '));
        // 2 · «todo con su espacio»: 8 px (4 dentro de un mismo control), sin nada encimado. Se permite solo lo que la v8 de hoy ya trae igual (mismo par)
        const r2 = await pg.evaluate(pegados, { raiz: '#view .cr-hoja', min: 8 });
        const pares = r2.pares.filter(p => !B.pares.includes(`${p.clase}|${p.a}|${p.b}`)).map(p => `${p.clase} ${p.a} / ${p.b} ${p.px}px`);
        ok('espacio-8px', !pares.length, id + ' ' + pares.slice(0, 3).join(' | '));
        // 3 · toques de 44 × 44 (se permite solo lo que la v8 de hoy ya trae igual)
        const r3 = await pg.evaluate(() => [...document.querySelectorAll('#view button, #view [data-action]')].filter(e => e.checkVisibility()).map(e => ({ e, r: e.getBoundingClientRect() })).filter(x => x.r.width >= 1 && (x.r.width < 43.5 || x.r.height < 43.5)).map(x => (x.e.id || x.e.dataset.action || x.e.className) + ' ' + x.r.width.toFixed(1) + '×' + x.r.height.toFixed(1)));
        const t3 = r3.filter(x => !B.toques.includes(x.split(' ')[0]));
        ok('toques-44', !t3.length, id + ' ' + t3.join(' | '));
        // 4 · contraste: foto de la hoja entera (todos los bloques) y sus textos, puntos y línea para contraste-rp.py
        const Hh = await pg.evaluate(() => document.documentElement.scrollHeight); await pg.setViewportSize({ width: w, height: Math.max(900, Hh + 20) }); await pg.evaluate(() => scrollTo(0, 0)); await pg.waitForTimeout(120);
        const info = await pg.evaluate(() => { const e = document.querySelector('#view .cr-hoja'); const R = e.getBoundingClientRect(); const items = [], gr = [];
          const rgb = c => { const m = c.match(/[\d.]+/g).map(Number); return [m[0], m[1], m[2]]; }, al = c => { const m = c.match(/[\d.]+/g).map(Number); return m.length > 3 ? m[3] : 1; };
          const w = document.createTreeWalker(e, NodeFilter.SHOW_TEXT);
          for (let n = w.nextNode(); n; n = w.nextNode()) { const s = n.nodeValue.trim(); if (!s || s === '›') continue; const p = n.parentElement; if (!p.checkVisibility() || p.closest('svg')) continue; const rg = document.createRange(); rg.selectNodeContents(n);
            for (const q of rg.getClientRects()) { if (q.width < 1) continue; const cs = getComputedStyle(p); items.push({ t: s, x: q.left - R.left, y: q.top - R.top, w: q.width, h: q.height, c: rgb(cs.color), a: al(cs.color) * +cs.opacity, fs: parseFloat(cs.fontSize), fw: +cs.fontWeight }); } }
          const pt = (x, y) => [x - R.left, y - R.top];
          document.querySelectorAll('#view .rp-punto').forEach((s, i) => { if (!s.checkVisibility()) return; const q = s.getBoundingClientRect(), cy = q.top + q.height / 2; const hueco = !!s.closest('.rp-sale');
            gr.push({ que: 'punto-' + i + (hueco ? '-hueco' : ''), pts: [{ trazo: pt(hueco ? q.left + 1.5 : q.left + q.width / 2, cy), afuera: pt(q.left - 3, cy), hueco: pt(q.left - 3, cy) }] }); });
          const T3 = document.documentElement.dataset.reac === 'todo-un-camino'; // en «Todo un camino» el punto puede ir más abajo (rótulo del mes): la línea se mira cerca del final de la parada, y además el tramo junto al rótulo
          if (T3) document.querySelectorAll('#view .rp-ruta .rp-conmes:not(.rp-plegada)').forEach((s, i) => { const q = s.getBoundingClientRect(), y = q.top + 26; gr.push({ que: 'linea-mes-' + i, pts: [{ trazo: pt(q.left + 14, y), afuera: pt(q.left + 8, y), hueco: pt(q.left + 20, y) }] }); });
          document.querySelectorAll('#view .rp-ruta .rp-parada:not(.rp-plegada):not(.rp-ultima)').forEach((s, i) => { const q = s.getBoundingClientRect(); const y = T3 ? q.bottom - 6 : q.top + Math.min(q.height - 4, 44); gr.push({ que: 'linea-' + i, pts: [{ trazo: pt(q.left + 14, y), afuera: pt(q.left + 8, y), hueco: pt(q.left + 20, y) }] }); });
          const pm = document.querySelector('#view .rp-pie.rp-mas'); if (pm) { const q = pm.getBoundingClientRect(); gr.push({ que: 'tres-puntos', pts: [{ trazo: pt(q.left - 26, q.top + 8), afuera: pt(q.left - 32, q.top + 8), hueco: pt(q.left - 20, q.top + 8) }] }); }
          return { w: R.width, items, graficos: gr }; });
        const f = `${TMP}/c-${propV}-${st}-${th}-${w}.png`; await pg.locator('#view .cr-hoja').screenshot({ path: f, animations: 'disabled' }); fs.writeFileSync(f + '.json', JSON.stringify({ w: info.w, items: info.items }));
        if (info.graficos.length) { const g = `${TMP}/g-${propV}-${st}-${th}-${w}.png`; fs.copyFileSync(f, g); fs.writeFileSync(g + '.json', JSON.stringify({ w: info.w, graficos: info.graficos })); }
        await pg.setViewportSize({ width: w, height: 900 });
        // 5 · no se pierde nada: lo que sale (antes − después) tiene que ser EXACTAMENTE lo de los nodos que salen, y cada texto con su renglón en la lista
        const despues = await pg.evaluate(TEXTOS, '#view'); const perd = resta(B.antes, despues), nuevos = resta(despues, B.antes);
        const T3 = prop === 'todo-un-camino', quita = T3 ? B.haySn : prop === 'lo-que-llevas' && B.hayFl && B.haySn; const esperado = [], sinRazon = [];
        for (const de of (T3 ? ['tuLista', 'fundBtns', 'intRun', 'intDoor', 'savNext', 'cahDoor'] : ['tuLista', 'fundBtns', 'cahDoor'])) { if (de === 'cahDoor' && !quita) continue; if (de === 'tuLista' && vari === 'lista') continue;
          for (const x of B.salen[de]) { const e = PERMITIDOS_SALEN.find(p => p.de === de && (!p.solo || p.solo === prop) && (p.t === 'NOMBRE' ? B.nombres.includes(x) : p.t === 'TACHADA' ? /^✓ /.test(x) && B.nombres.includes(x.slice(2)) : p.t.test(x))); if (e) esperado.push(x); else sinRazon.push(de + ': ' + x); } }
        const sobra = resta(perd, esperado), falta = resta(esperado, perd);
        if (!T3) ok('no-se-pierde', !sobra.length && !sinRazon.length && !falta.length, id + ' sale sin permiso: ' + JSON.stringify(sobra.concat(sinRazon)) + ' · la lista dice que sale y no salió: ' + JSON.stringify(falta));
        // 6 · nada nuevo: en «Lo que llevás» no entra ningún texto; en el camino, solo el de las filas de las dos hojas (5 paradas), los stickers de esas paradas y la frase de vacío
        let esp = []; let E = null;
        if (prop === 'camino-recorrido') { E = esperadoCamino(B, 5); esp = E.tx.slice(); if (!E.total) esp.push(N(B.vacio)); if (vari === 'otras' && E.total > 5) esp.push('Ver las otras ' + (E.total - 5)); }
        if (T3) { E = esperadoTodo(B); esp = E.tx.slice(); if (!E.total) esp.push(N(B.vacio)); }
        // «Todo un camino»: un mismo texto puede salir de un lado y entrar por otro (el nombre de una deuda sale con «Tu lista» y entra con su pago), así que se compara
        // la pantalla entera: lo de hoy − lo que la lista deja salir + lo que tiene que entrar = lo que hay, texto por texto y con su cuenta
        if (T3) { const teorico = resta(B.antes, esperado).concat(esp), faltan = resta(teorico, despues), sobran = resta(despues, teorico);
          ok('no-se-pierde', !faltan.length && !sinRazon.length, id + ' falta en la pantalla: ' + JSON.stringify(faltan) + ' · sale sin renglón en la lista: ' + JSON.stringify(sinRazon));
          ok('nada-nuevo', !sobran.length, id + ' entra sin permiso: ' + JSON.stringify(sobran)); }
        const deMas = resta(nuevos, esp), deMenos = resta(esp, nuevos);
        if (!T3) ok('nada-nuevo', !deMas.length && !deMenos.length, id + ' entra sin permiso: ' + JSON.stringify(deMas) + ' · tenía que entrar y no está: ' + JSON.stringify(deMenos));
        // 7 · el camino: 5 paradas a la vista como mucho, la más nueva arriba, en el orden armado aquí con los datos
        if (prop === 'camino-recorrido' || T3) { const vis = await pg.evaluate(() => [...document.querySelectorAll('#view .rp-ruta .rp-parada:not(.rp-cabeza):not(.rp-fija):not(.rp-plegada)')].filter(e => e.checkVisibility()).map(e => { const b = e.querySelector('.row-btn'); return b.dataset.p ? (S.payments.find(p => p.id === b.dataset.p) || {}).date : 'mov'; }));
          const soloPagos = E.fechas.filter((f, i) => vis[i] !== 'mov'); const pagosVis = vis.filter(x => x !== 'mov');
          // «Todo un camino», además: cada parada con los stickers que le tocan (los últimos 3 que trajo, ni uno más) y las dos paradas fijas arriba, en su orden
          let stkBien = true, stkQue = ''; if (T3) { const r = await pg.evaluate(() => ({ stk: [...document.querySelectorAll('#view .rp-ruta .rp-parada:not(.rp-cabeza):not(.rp-fija):not(.rp-plegada)')].map(e => [...e.querySelectorAll('.rp-stk')].filter(b => b.checkVisibility()).map(b => b.dataset.id)), orden: [...document.querySelectorAll('#view .rp-ruta .rp-parada:not(.rp-plegada)')].slice(0, 3).map(e => e.matches('.rp-cabeza') ? 'cabeza' : e.id) }));
            stkBien = JSON.stringify(r.stk) === JSON.stringify(E.stk) && JSON.stringify(r.orden.filter(x => x !== 'cabeza')) === JSON.stringify(['intCard', 'fundProg'].filter(x => r.orden.includes(x))) && r.orden.includes('fundProg'); stkQue = ' · stickers ' + JSON.stringify(r.stk) + ' esperado ' + JSON.stringify(E.stk) + ' · arriba ' + JSON.stringify(r.orden); }
          ok('orden-y-tope', stkBien && vis.length === Math.min(5, E.total) && JSON.stringify(pagosVis) === JSON.stringify(soloPagos) && pagosVis.every((f, i) => !i || pagosVis[i - 1] >= f), id + ' a la vista ' + vis.length + ' de ' + E.total + ' · ' + JSON.stringify(vis) + ' · esperado ' + JSON.stringify(E.fechas) + stkQue);
          if (vari === 'otras' && E.total > 5) { await pg.click('#view .rp-pliegue'); await pg.waitForTimeout(250); const d2 = await pg.evaluate(TEXTOS, '#view'); const E2 = esperadoCamino(B, 1e9); const n2 = resta(d2, B.antes); const a = resta(n2, E2.tx), b = resta(E2.tx, n2);
            ok('abrir-las-otras', !a.length && !b.length, id + ' abierto, entra sin permiso: ' + JSON.stringify(a.slice(0, 4)) + ' · falta: ' + JSON.stringify(b.slice(0, 4)));
            const r2b = await pg.evaluate(pegados, { raiz: '#view .cr-hoja', min: 8 }); const p2 = r2b.pares.filter(p => !B.pares.includes(`${p.clase}|${p.a}|${p.b}`)).map(p => `${p.clase} ${p.a} / ${p.b} ${p.px}px`); ok('espacio-8px', !p2.length, id + ' abierto ' + p2.slice(0, 3).join(' | ')); } }
        // 8 · con «reducir movimiento» nada se mueve en la capa
        const anim = await pg.evaluate(() => document.getAnimations().filter(a => a.effect && a.effect.target && a.effect.target.closest && a.effect.target.closest('.rp-camino,.rp-logros')).length);
        ok('reducir-movimiento', anim === 0, id + ' animaciones ' + anim);
        // 9 · consola sin errores
        ok('consola', !pg._err.length, id + ' ' + pg._err.join(' | ')); pg._err.length = 0;
      }
      await pg.context().close();
    }
    process.stderr.write(`ancho ${w} listo\n`);
    if (TANDA) fs.writeFileSync(path.join(TANDAS, `medir-${w}.json`), JSON.stringify({ cuenta: JSON.parse(JSON.stringify(cuenta)), fallas: fallas.slice() }));
    if (TANDA) { for (const k of Object.keys(cuenta)) delete cuenta[k]; fallas.length = 0; }
  }
  await br.close(); h.cerrar();
  if (TANDA) { console.log('tandas guardadas: ' + ANCHOS.join(', ')); process.exit(0); }
  return resumen(true);
})();
function resumen(enLinea) {
  if (!enLinea) { const fs0 = TODOS.map(w => path.join(TANDAS, `medir-${w}.json`)); const no = fs0.filter(f => !fs.existsSync(f)); if (no.length) { console.log('faltan tandas: ' + no.join(', ')); process.exit(1); }
    for (const f of fs0) { const d = JSON.parse(fs.readFileSync(f, 'utf8')); for (const [k, v] of Object.entries(d.cuenta)) { cuenta[k] = cuenta[k] || { si: 0, total: 0 }; cuenta[k].si += v.si; cuenta[k].total += v.total; } fallas.push(...d.fallas); } }
  execFileSync('/usr/local/bin/python3', [path.join(__dirname, 'contraste-rp.py'), TMP], { encoding: 'utf8', maxBuffer: 1 << 28 });
  const C = JSON.parse(fs.readFileSync(TMP + '/contraste8.json', 'utf8'));
  for (const [k, v] of Object.entries(C.texto)) ok('contraste-texto', !v.noPasan.length, k + ' ' + v.noPasan.map(m => `«${m.t}» ${m.ratio} (${m.texto} sobre ${m.fondo})`).join('; '));
  for (const [k, v] of Object.entries(C.graficos)) for (const g of v) if (g.ratio != null) ok('contraste-graficos', g.pasa, `${k} ${g.que} ${g.ratio} (${g.color} sobre ${g.fondo})`);
  console.log('== resultado' + (FALLA ? ' (sabotaje: ' + FALLA + ')' : ''));
  let si = 0, tot = 0; for (const [k, v] of Object.entries(cuenta)) { console.log(`${k.padEnd(20)} ${v.si} de ${v.total}`); si += v.si; tot += v.total; }
  console.log(`${'TOTAL'.padEnd(20)} ${si} de ${tot}`);
  const porRegla = {}; fallas.forEach(f => { const r = f.split(' · ')[0]; (porRegla[r] = porRegla[r] || []).push(f); });
  for (const [r, l] of Object.entries(porRegla)) { console.log(`\n-- ${r}: ${l.length} fallas; las primeras:`); l.slice(0, 6).forEach(x => console.log('  ' + x.slice(0, 500))); }
  fs.writeFileSync(path.join(__dirname, 'datos', 'medir' + (FALLA ? '-falla-' + FALLA : '') + SUF + '.json'), JSON.stringify({ cuenta, total: { si, tot }, fallas }, null, 1));
  process.exit(fallas.length ? 1 : 0);
}
