// medir.js · prueba de la maqueta «Tu plata» (tanda 5). Sale con 1 si algo falla.
// Uso: node medir.js [--rapido] ; FALLA=<regla> node medir.js  (sabotaje: fuera | encima | toque | contraste | espacio | perdido | error)
// Anchos 320…440, día y noche, los estados de h.ESTADOS, las dos propuestas. Compara contra la v8 de hoy (mismo ancho, tema y estado).
const { chromium } = require('playwright'); const h = require('./h'); const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const TODOS = [320, 360, 375, 390, 393, 402, 414, 430, 440];
const ANCHOS = process.env.ANCHO ? [+process.env.ANCHO] : process.argv.includes('--rapido') ? [320, 390, 440] : TODOS;
const RESUMEN = process.argv.includes('--resumen'), TANDA = !!process.env.ANCHO && !process.env.FALLA; // tanda: un ancho, guarda y sale; --resumen: junta las tandas
const TEMAS = ['light', 'dark'], PROPS = process.env.PROPS ? process.env.PROPS.split(',') : ['una-cuenta', 'mes-en-barra']; // PROPS=escalones mide solo la tercera propuesta (14 nov)
const SUF = process.env.PROPS ? '-' + process.env.PROPS.replace(/,/g, '+') : '';
const ESTADOS = process.env.ESTADOS ? process.env.ESTADOS.split(',') : h.ESTADOS;
const FALLA = process.env.FALLA || '';
const { pegados } = require('/mnt/project-files/diseno/v8-piloto/espacio-lib.js');
const TMP = path.join(__dirname, 'datos', 'contraste' + SUF + (FALLA ? '-falla-' + FALLA : '')); if (FALLA) fs.rmSync(TMP, { recursive: true, force: true }); fs.mkdirSync(TMP, { recursive: true });
const TANDAS = path.join(__dirname, 'datos', 'tandas'); fs.mkdirSync(TANDAS, { recursive: true });

// ---------------------------------------------------------------- «no se pierde nada»: lo que sale de Tu plata, con su cuenta, su porqué y a dónde va
// cuenta(e) = cuántas veces sale ese texto, según el estado (lo cuenta la v8 de hoy; aquí se exige que la lista lo diga EXACTO)
// destino: 'basico' (la hoja que abre la fila «Lo básico») · 'anual' (la pantalla que abre la fila «Gastos del año») · 'franja' (el mismo texto y número siguen en la franja) · 'fila' (sigue en la fila «Lo básico»)
const PERMITIDOS_SALEN = [
  { t: /^Lo básico hasta tu día de pago$/, porque: 'rótulo de #bgCard, que sale de Tu plata; es el título de la hoja de «Lo básico»', destino: 'basico' },
  { t: /^Lo básico hasta tu día de pago$/, porque: 'sin PRO y sin nada anotado, el rótulo de #bgCard no tiene a qué ponerle nombre: la fila no muestra barra ni frase (X = Y)', destino: null, solo: 'bgEbSolo' },
  { t: /^[−-]?₡[\d,]+$/, porque: 'el número grande de #bgCard (lo que te queda de lo básico): con X = Y es el monto de la fila; con X ≠ Y va en la frase de la fila', destino: 'fila', solo: 'bgBig' },
  { t: /^te (quedan|pasaste) de ₡[\d,]+$/, porque: '«te quedan de ₡Y» de #bgCard: con X ≠ Y la fila dice la frase entera (bg_left_of / bg_over_of); con X = Y no se dice (decisión 2)', destino: 'fila', solo: 'bgOf' },
  { t: /^Lo que te queda$/, porque: 'la fila «Lo que te queda» de «Tu mes» (#mnTot) sale: es el número de la franja (decisión 1)', destino: 'franja', solo: 'mnTot' },
  { t: /^No alcanza por$/, porque: 'igual que «Lo que te queda», con la cuenta negativa (#mnTot)', destino: 'franja', solo: 'mnTot' },
  { t: /^₡[\d,]+$/, porque: 'el monto de #mnTot, el mismo número de la franja', destino: 'franja', solo: 'mnTotAmt' },
  { t: /^Gastos del año$/, porque: 'rótulo del bloque «Gastos del año», que sale; la pantalla que abre la fila se titula así', destino: 'anual', solo: 'yearlyEb' },
  { t: /^Los que llegan una vez al año$/, porque: 'título del bloque; va de línea bajo el título de la pantalla de gastos del año', destino: 'anual' },
  { t: /^Apartá al mes$/, porque: 'cajita del bloque; va arriba en la pantalla de gastos del año', destino: 'anual' },
  { t: /^₡[\d,]+$/, porque: 'el monto de «Apartá al mes» (el mismo de la fila «Gastos del año»); va en la cajita de la pantalla de gastos del año', destino: 'anual', solo: 'yearlyAmt' },
  { t: /^y ninguno te agarra desprevenido$/, porque: 'línea de la cajita; va con ella a la pantalla de gastos del año', destino: 'anual' },
  { t: /^Ver (los \d+ gastos|el gasto) del año$/, porque: 'la fila «Ver los N gastos del año» sobra: la fila «Gastos del año» de «Tu mes» abre la misma pantalla', destino: null },
  { t: /^\+ Agregar un gasto del año$/, porque: 'el botón va al final de la pantalla de gastos del año (clon que toca el original escondido)', destino: 'anual' },
  { t: /^Lo que te queda en cada grupo\. Tocá uno para anotar ahí\.$/, porque: 'con el PRO, la frase de #bgCard va a la hoja de «Lo básico»', destino: 'basico' },
  { t: /^(Casa|Comida|Pasajes o gasolina|Familia y salud|Gustitos|Pasajes, gasolina y parqueo|Familia, salud y medicinas)$/, porque: 'con el PRO, cada grupo va a la hoja de «Lo básico» como fila', destino: 'basico', solo: 'grupo' },
  { t: /^[−-]?₡[\d,]+$/, porque: 'con el PRO, lo que le queda a cada grupo va a su fila en la hoja de «Lo básico»', destino: 'basico', solo: 'grupoNum' },
  { t: /^de ₡[\d,]+$/, porque: 'con el PRO, «de ₡X» de cada grupo: en la hoja sale solo si es distinto de lo que le queda (decisión 2)', destino: 'basico-de', solo: 'grupoDe' },
  { t: /^te pasaste$/, porque: 'con el PRO, el grupo pasado; va a su fila en la hoja', destino: 'basico' },
  { t: /^Lo básico al mes$/, porque: 'con el PRO, la cajita de cambiar montos va a la hoja como fila', destino: 'basico' },
  { t: /^₡[\d,]+$/, porque: 'con el PRO, el monto de «Lo básico al mes» va a esa fila en la hoja', destino: 'basico', solo: 'editNum' },
  { t: /^Cambiar montos, colores y emojis$/, porque: 'con el PRO, va con su fila a la hoja', destino: 'basico' },
  { t: /^Lo que anotaste$/, porque: 'fila de #bgCard; va a la hoja de «Lo básico» (con PRO, la nuestra; sin PRO, la de la app, debajo de su frase)', destino: 'basico' },
  { t: /^₡[\d,]+$/, porque: 'el monto de «Lo que anotaste» va con su fila', destino: 'basico', solo: 'allNum' },
];
// cuántas veces sale cada cosa en ESTE estado: se lee de la v8 de hoy por nodo (no por texto), para que la lista sea exacta
const LEER_SALEN = () => {
  const N = s => String(s || '').replace(/[  ]/g, ' ').replace(/\s+/g, ' ').trim(), v = e => !!e && e.checkVisibility();
  const out = []; const add = (e, solo) => { if (v(e)) out.push({ t: N(e.textContent), solo }); };
  const bc = document.getElementById('bgCard');
  if (bc) {
    add(bc.querySelector(':scope > .eyebrow'), (pfReady() || bc.querySelector('#bgAll')) ? null : 'bgEbSolo'); add(bc.querySelector(':scope > .big'), 'bgBig'); add(bc.querySelector(':scope > p.money'), 'bgOf'); add(bc.querySelector('.bg-hint'));
    bc.querySelectorAll('.bg-caj > .cajita[data-g]').forEach(c => { const eb = c.querySelector('.eyebrow'); add(eb, 'grupo'); add(c.querySelector('.num'), 'grupoNum'); const s = c.querySelector('.sub'); if (s && N(s.textContent)) add(s, /^de /.test(N(s.textContent)) ? 'grupoDe' : null); });
    const ed = bc.querySelector('#bgEdit'); if (ed) { add(ed.querySelector('.eyebrow')); add(ed.querySelector('.num'), 'editNum'); add(ed.querySelector('.sub')); }
    const al = bc.querySelector('#bgAll'); if (al) { add(al.querySelector('.name')); add(al.querySelector('.amt'), 'allNum'); }
  }
  const tot = document.getElementById('mnTot'); if (tot) { add(tot.querySelector('.name'), 'mnTot'); add(tot.querySelector('.amt'), 'mnTotAmt'); }
  const yc = document.getElementById('yearlyCard'); if (yc && S.yearly.length) { add(yc.querySelector(':scope > .eyebrow'), 'yearlyEb'); add(yc.querySelector('h2')); const c = yc.querySelector('#yearlyCaj'); if (c) { add(c.querySelector('.eyebrow')); add(c.querySelector('.num'), 'yearlyAmt'); add(c.querySelector('.sub')); } add(yc.querySelector('#yrSee .dl')); add(yc.querySelector('button.add')); }
  return out;
};
const TEXTOS = sel => { const N = s => String(s || '').replace(/[  ]/g, ' ').replace(/\s+/g, ' ').trim(); const out = []; const root = document.querySelector(sel); if (!root) return out;
  // por elemento hoja de texto (como LEER_SALEN): el texto entero de cada elemento sin hijos con texto propio
  for (const e of root.querySelectorAll('*')) { if (!e.checkVisibility() || e.closest('[aria-hidden="true"]')) continue; const own = [...e.childNodes].some(n => n.nodeType === 3 && N(n.nodeValue)); if (!own) continue; const t = N(e.textContent); if (t && t !== '›') out.push(t); }
  return out; };
// lo que se agrega a Tu plata (exacto): la frase de la fila «Lo básico» cuando X ≠ Y
const PERMITIDOS_ENTRAN = [{ t: /^Te quedan ₡[\d,]+ de ₡[\d,]+$/, porque: 'fila «Lo básico», X ≠ Y: bg_left_of, la frase entera de la app (la misma de la hoja de cada grupo)' }, { t: /^[−-]₡[\d,]+ te pasaste de ₡[\d,]+$/, porque: 'fila «Lo básico» pasada: el número con signo y bg_over_of, como shBgGroup' }, { t: /^[−-]₡[\d,]+$/, porque: 'el número pasado de la fila (dentro de <strong>)', solo: 'neg' }, { t: /^te pasaste de ₡[\d,]+$/, porque: 'resto de la frase pasada (nodo de texto suelto)' }];

function multiset(a) { const m = new Map(); a.forEach(x => m.set(x, (m.get(x) || 0) + 1)); return m; }
function resta(a, b) { const A = multiset(a), B = multiset(b), o = []; for (const [k, n] of A) { const d = n - (B.get(k) || 0); for (let i = 0; i < d; i++) o.push(k); } return o; }

const fallas = [], cuenta = {}; const ok = (regla, bien, que) => { cuenta[regla] = cuenta[regla] || { si: 0, total: 0 }; cuenta[regla].total++; if (bien) cuenta[regla].si++; else fallas.push(regla + ' · ' + que); };

const SABOTAJE = {
  fuera: '#payOrder .row-btn .amt{margin-right:-90px!important}',
  encima: '#payOrder .reac-ess,#payOrder .reac-mes{margin-top:-30px!important}',
  toque: '#payOrder .row-btn{min-height:30px!important;padding:2px 0!important}',
  contraste: '#payOrder .row-btn .name small,#payOrder .reac-ess small{color:#C9C3B8!important}',
  espacio: '#payOrder .reac-dot{left:12px!important}',
  perdido: '#payOrder > .row-btn[data-action="settings"]{display:none!important}',
};

(async () => {
  if (RESUMEN) return resumen();
  await h.servir(); const br = await chromium.launch();
  const ctxOpt = { reducedMotion: 'reduce' };
  const abrir = async (w, k) => {
    const ctx = await br.newContext({ viewport: { width: w, height: 900 }, deviceScaleFactor: 2, locale: 'es-CR', timezoneId: 'America/Costa_Rica', serviceWorkers: 'block', ...ctxOpt });
    const pg = await ctx.newPage(); pg._err = []; pg.on('console', m => { if (m.type() === 'error') pg._err.push(m.text()); }); pg.on('pageerror', e => pg._err.push(String(e)));
    await pg.clock.setFixedTime(new Date('2026-11-11T10:00:00-06:00')); await pg.goto('http://127.0.0.1:8141/index.html'); await pg.waitForTimeout(2000);
    await h.estado(pg, 'base', 'light');
    await h.capa(pg, k === 'v8' ? null : k);
    if (k !== 'v8' && FALLA && SABOTAJE[FALLA]) await pg.addStyleTag({ content: SABOTAJE[FALLA] });
    if (k !== 'v8' && FALLA === 'error') await pg.addScriptTag({ content: 'window.__v8runs.push(()=>{if(tab==="savings")console.error("sabotaje")})' });
    return pg;
  };
  for (const w of ANCHOS) {
    // una sola página a la vez: primero la v8 de hoy (lo que hay y lo que sale, por tema y estado), después cada propuesta
    const V = {}; { const v8 = await abrir(w, 'v8'); for (const th of TEMAS) for (const st of ESTADOS) { await h.estado(v8, st, th); V[th + st] = { antes: await v8.evaluate(TEXTOS, '#view'), salen: await v8.evaluate(LEER_SALEN) }; } await v8.context().close(); }
    for (const prop of PROPS) {
      const pg = await abrir(w, prop);
      for (const th of TEMAS) for (const st of ESTADOS) {
        const { antes, salen } = V[th + st]; const id = `${prop}·${st}·${th}·${w}`; await h.estado(pg, st, th); await pg.waitForTimeout(150);
        // 1 · nada fuera de pantalla ni cortado
        const r1 = await pg.evaluate(() => { const W = innerWidth, o = []; for (const e of document.querySelectorAll('#view *')) { if (!e.checkVisibility()) continue; const r = e.getBoundingClientRect(); if (r.width < 1 || r.height < 1) continue; if (r.right > W + 0.5 || r.left < -0.5) o.push('fuera ' + (e.id || e.className || e.tagName) + ' ' + r.left.toFixed(0) + '→' + r.right.toFixed(0)); const cs = getComputedStyle(e); if ((cs.overflow === 'hidden' || cs.textOverflow === 'ellipsis') && e.children.length === 0 && e.textContent.trim() && (e.scrollWidth > e.clientWidth + 1 || e.scrollHeight > e.clientHeight + 1)) o.push('cortado ' + e.textContent.trim().slice(0, 20)); } return o; });
        ok('fuera-cortado', !r1.length, id + ' ' + r1.slice(0, 3).join(' | '));
        // 2 · encimado y «todo con su espacio» (8 px; 4 dentro de un mismo control) en «Tu mes» y en el bloque de vidrio
        const r2 = await pg.evaluate(pegados, { raiz: '#payOrder', min: 8 });
        // permitido (exacto): dos segmentos de la misma barra, a 2 px (el encargo pide 2 px entre segmentos: son un solo dibujo)
        const pares = r2.pares.filter(p => !(/reac-seg/.test(p.a) && /reac-seg/.test(p.b) && p.clase === 'pegado' && Math.abs(p.px - 2) < 0.6)).map(p => `${p.clase} ${p.a} / ${p.b} ${p.px}px`);
        ok('espacio-8px', !pares.length, id + ' ' + pares.slice(0, 3).join(' | '));
        // 3 · toques de 44 × 44: filas, puertas, segmentos de la barra
        const r3 = await pg.evaluate(() => { const o = []; for (const e of document.querySelectorAll('#view button, #view [data-action], #view .reac-toque')) { if (!e.checkVisibility()) continue; const r = e.getBoundingClientRect(); if (r.width < 1) continue; if (r.width < 43.5 || r.height < 43.5) o.push((e.className || e.tagName) + (e.dataset.k ? '[' + e.dataset.k + ']' : '') + ' ' + r.width.toFixed(1) + '×' + r.height.toFixed(1)); } return o; });
        ok('toques-44', !r3.length, id + ' ' + r3.join(' | '));
        // 4 · contraste: fotos del bloque «Tu mes» para contraste8.py (texto 4,5:1 / 3:1 grande; segmentos y puntos 3:1)
        const box = await pg.evaluate(() => { const e = document.getElementById('payOrder'); e.scrollIntoView({ block: 'start' }); const R = e.getBoundingClientRect(); return { x: R.left, y: R.top, w: R.width, h: R.height }; });
        await pg.setViewportSize({ width: w, height: Math.max(900, Math.ceil(box.h + 40)) });
        const info = await pg.evaluate(() => { const e = document.getElementById('payOrder'); e.scrollIntoView({ block: 'start' }); const R = e.getBoundingClientRect(); const items = [], gr = [];
          const rgb = c => { const m = c.match(/[\d.]+/g).map(Number); return [m[0], m[1], m[2]]; }, al = c => { const m = c.match(/[\d.]+/g).map(Number); return m.length > 3 ? m[3] : 1; };
          const w = document.createTreeWalker(e, NodeFilter.SHOW_TEXT);
          for (let n = w.nextNode(); n; n = w.nextNode()) { const s = n.nodeValue.trim(); if (!s || s === '›') continue; const p = n.parentElement; if (!p.checkVisibility()) continue; const rg = document.createRange(); rg.selectNodeContents(n); const q = rg.getBoundingClientRect(); if (q.width < 1) continue; const cs = getComputedStyle(p); items.push({ t: s, x: q.left - R.left, y: q.top - R.top, w: q.width, h: q.height, c: rgb(cs.color), a: al(cs.color) * +cs.opacity, fs: parseFloat(cs.fontSize), fw: +cs.fontWeight }); }
          const pt = (x, y) => [x - R.left, y - R.top];
          document.querySelectorAll('#payOrder .reac-seg, #payOrder .reac-dot').forEach(s => { const q = s.getBoundingClientRect(); if (q.width < 1) return; const cx = q.left + q.width / 2, cy = q.top + q.height / 2; gr.push({ que: (s.className.match(/reac-s-\w+/) || ['punto'])[0] + (s.classList.contains('reac-dot') ? '-punto' : ''), pts: [{ trazo: pt(cx, cy), afuera: pt(cx, q.top - 3), hueco: pt(cx, q.bottom + 3) }] }); });
          const fila = document.querySelector('#payOrder .reac-ess .bar i'); if (fila) { const q = fila.getBoundingClientRect(); if (q.width > 1) gr.push({ que: 'barra-basico', pts: [{ trazo: pt(q.left + q.width / 2, q.top + q.height / 2), afuera: pt(q.left + q.width / 2, q.top - 4), hueco: pt(q.left + q.width / 2, q.bottom + 4) }] }); }
          // «El mes en escalones»: el pedazo de cada fila contra el fondo del bloque (arriba) y contra la raya (a su lado, donde haya lugar)
          document.querySelectorAll('#payOrder .reac-q').forEach((s, i) => { const r = s.querySelector('.reac-q-r'); if (!r) return; const q = r.getBoundingClientRect(), Q = s.getBoundingClientRect(); if (q.width < 3) return; const cx = q.left + q.width / 2, cy = q.top + q.height / 2;
            gr.push({ que: 'pedazo-' + i + '-fondo', pts: [{ trazo: pt(cx, cy), afuera: pt(cx, q.top - 4), hueco: pt(cx, q.bottom + 4) }] });
            const lado = Q.right - q.right > 12 ? q.right + 8 : q.left - Q.left > 12 ? q.left - 8 : null; if (lado != null) gr.push({ que: 'pedazo-' + i + '-raya', pts: [{ trazo: pt(cx, cy), afuera: pt(lado, cy), hueco: pt(lado, cy) }] }); });
          return { w: R.width, items, graficos: gr }; });
        const f = `${TMP}/c-${prop}-${st}-${th}-${w}.png`; await pg.locator('#payOrder').screenshot({ path: f, animations: 'disabled' }); fs.writeFileSync(f + '.json', JSON.stringify({ w: info.w, items: info.items }));
        if (info.graficos.length) { const g = `${TMP}/g-${prop}-${st}-${th}-${w}.png`; fs.copyFileSync(f, g); fs.writeFileSync(g + '.json', JSON.stringify({ w: info.w, graficos: info.graficos })); }
        await pg.setViewportSize({ width: w, height: 900 });
        // 5 · no se pierde nada (contra la v8 de hoy, mismo estado)
        const despues = await pg.evaluate(TEXTOS, '#view');
        const perd = resta(antes, despues), nuevos = resta(despues, antes);
        // cada cosa que sale tiene que estar en la lista y la cuenta tiene que ser la de los nodos que salen (exacta)
        const esperado = []; const sinRazon = [];
        for (const x of salen) { const e = PERMITIDOS_SALEN.find(p => p.t.test(x.t) && (p.solo ? p.solo === x.solo : !x.solo)); if (!e) sinRazon.push(x.t); else esperado.push(x.t); }
        // con X ≠ Y, el número de #bgCard y «te quedan de» no se pierden: la frase de la fila los dice (se cuentan como nuevos y como perdidos en otra forma)
        const sobraP = resta(perd, esperado), faltaP = resta(esperado, perd);
        const nuevosMal = nuevos.filter(t => !PERMITIDOS_ENTRAN.some(p => p.t.test(t)));
        // lo que salió del texto pero sigue a la vista con otra forma (X ≠ Y: el número y «te quedan de» viven en la frase de la fila)
        const enFrase = faltaP.filter(t => nuevos.some(n => n.includes(t.replace(/^te (quedan|pasaste) de /, ''))));
        const faltaReal = faltaP.filter(t => !enFrase.includes(t));
        ok('no-se-pierde', !sobraP.length && !sinRazon.length && !nuevosMal.length && !faltaReal.length, id + ' sale sin permiso: ' + JSON.stringify(sobraP.concat(sinRazon)) + ' · entra sin permiso: ' + JSON.stringify(nuevosMal) + ' · la lista dice que sale y no salió: ' + JSON.stringify(faltaReal));
        // 5b · lo que sale llega a su destino: se abre por la fila (clic real) y se busca el texto
        if (th === 'light' && (w === 440 || w === 320)) {
          const dests = {}; for (const x of salen) { const e = PERMITIDOS_SALEN.find(p => p.t.test(x.t) && (p.solo ? p.solo === x.solo : !x.solo)); if (e && e.destino) (dests[e.destino] = dests[e.destino] || []).push(x.t); }
          for (const [d, lista] of Object.entries(dests)) {
            if (d === 'fila' || d === 'franja') { const aqui = await pg.evaluate(d === 'fila' ? () => document.querySelector('#payOrder [data-action=ess]').textContent : () => document.querySelector('#view .cr-franja').textContent); const N = s => s.replace(/[  ]/g, ' ').replace(/\s+/g, ' ').trim(); const no = lista.filter(t => !N(aqui).includes(t.replace(/^te (quedan|pasaste) de /, '').replace(/^[−-]/, '')) && !(d === 'fila' && /^₡/.test(t))); ok('llega-a-destino', !no.length, id + ' ' + d + ' no tiene ' + JSON.stringify(no)); continue; }
            await pg.click(d === 'anual' ? '#payOrder [data-scroll=yearlyCard]' : '#payOrder [data-action=ess]'); await pg.waitForTimeout(700);
            const hoja = await pg.evaluate(() => document.getElementById('sheetBody').textContent.replace(/[  ]/g, ' ').replace(/\s+/g, ' '));
            const no = lista.filter(t => !hoja.includes(t)).filter(t => !(d === 'basico-de'));
            if (d === 'basico-de') { /* «de ₡X» sale en la hoja solo cuando es distinto: se comprueba en toques.js */ }
            ok('llega-a-destino', !no.length, id + ' ' + d + ' no tiene ' + JSON.stringify(no));
            await pg.evaluate(() => { closeSheet(true); }); await pg.waitForTimeout(400);
          }
        }
        // 6 · consola sin errores
        ok('consola', !pg._err.length, id + ' ' + pg._err.join(' | ')); pg._err.length = 0;
      }
      await pg.context().close();
    }
    process.stderr.write(`ancho ${w} listo\n`);
  }
  await br.close(); h.cerrar();
  if (TANDA) { fs.writeFileSync(path.join(TANDAS, `medir-${ANCHOS[0]}.json`), JSON.stringify({ cuenta, fallas })); console.log(`tanda ${ANCHOS[0]}: ${fallas.length} fallas`); process.exit(0); }
  return resumen(true);
})();
function resumen(enLinea) {
  if (!enLinea) { const fs0 = TODOS.map(w => path.join(TANDAS, `medir-${w}.json`)); const no = fs0.filter(f => !fs.existsSync(f)); if (no.length) { console.log('faltan tandas: ' + no.join(', ')); process.exit(1); }
    for (const f of fs0) { const d = JSON.parse(fs.readFileSync(f, 'utf8')); for (const [k, v] of Object.entries(d.cuenta)) { cuenta[k] = cuenta[k] || { si: 0, total: 0 }; cuenta[k].si += v.si; cuenta[k].total += v.total; } fallas.push(...d.fallas); } }
  // contraste con contraste8.py (peor píxel)
  const salida = execFileSync('/usr/local/bin/python3', [path.join(__dirname, 'contraste-tp.py'), TMP], { encoding: 'utf8' });
  const C = JSON.parse(fs.readFileSync(TMP + '/contraste8.json', 'utf8'));
  for (const [k, v] of Object.entries(C.texto)) ok('contraste-texto', !v.noPasan.length, k + ' ' + v.noPasan.map(m => `«${m.t}» ${m.ratio}`).join('; '));
  for (const [k, v] of Object.entries(C.graficos)) for (const g of v) if (g.ratio != null) ok('contraste-graficos', g.pasa, `${k} ${g.que} ${g.ratio} (${g.color} sobre ${g.fondo})`);
  console.log('== resultado' + (FALLA ? ' (sabotaje: ' + FALLA + ')' : ''));
  for (const [k, v] of Object.entries(cuenta)) console.log(`${k.padEnd(20)} ${v.si} de ${v.total}`);
  const porRegla = {}; fallas.forEach(f => { const r = f.split(' · ')[0]; (porRegla[r] = porRegla[r] || []).push(f); });
  for (const [r, l] of Object.entries(porRegla)) { console.log(`\n-- ${r}: ${l.length} fallas; las primeras:`); l.slice(0, 6).forEach(x => console.log('  ' + x.slice(0, 400))); }
  fs.writeFileSync(path.join(__dirname, 'datos', 'medir' + SUF + (FALLA ? '-falla-' + FALLA : '') + '.json'), JSON.stringify({ cuenta, fallas }, null, 1));
  process.exit(fallas.length ? 1 : 0);
}
