// spec 6v8.1 fila 33 (PASE fila 33, P045) · «¿Y si…?», «Deslizar y ver» (reacomodo de la hoja shWhatIf). Prueba independiente: sale del spec, no del código. Sale con 1 si algo falla.
//  D. mismos datos (contra la misma hoja SIN la capa y contra las cajitas escondidas): en 7 ejemplos + 7 casos armados (tres preguntas, sin salario, sin ahorro,
//     sin gastos, pago corto, sin deudas, salario alto), las preguntas que salgan y varios montos (0, chicos, grandes, más del tope, más de lo que se debe), ES y EN:
//     rótulo/número/línea chica de cada cajita = la grande + las filas (como conjunto); la grande = «Terminás antes/después» o la primera; sin cajitas no hay .ys-res;
//     las cajitas de la app siguen en #wRes, escondidas, con lo mismo que la hoja sin capa; los textos visibles de la hoja son los mismos (multiconjunto) y las frases
//     de #wRes van en su lugar; con V7 (v7.114) las cajitas sin capa = las de la v7.114.
//  S. deslizador: en extra, raise y surprise, no en job; tope y salto según el punto (5) de la fila (calculados aquí desde S.salary y S.debts.filter(liveName));
//     mover el deslizador = escribir el monto (campo y #wRes); escribir mueve la perilla (o al final si pasa del tope); el nombre accesible = rótulo del campo;
//     aria-valuetext con el valor en el formato del campo; las flechas del teclado mueven el monto; casos de una deuda con saldo no múltiplo del salto y sin salario.
//  L. pantalla: 9 anchos (+390×600), día y noche, ES (EN a 320, 390, 440), ejemplo base y el de tres preguntas: orden (≥620: preguntas, respuesta, campo y deslizador;
//     <620: pregunta, monto, respuesta); preguntas en 2 columnas parejas ≥52 px con 8 px, la tercera a lo ancho; elegida en color del botón, las demás en color del texto;
//     grande: rótulo, número, línea chica; filas: rótulo a la izquierda y número a la derecha; tamaño del número; nada fuera; toques ≥44; 8 px entre bloques; deslizador 44 px.
//  P. píxeles (390, día y noche): riel de 6 px, perilla de 28 px, la parte llena en el color del botón; el foco del teclado se ve en la perilla.
//  A. movimiento: al cambiar de pregunta la respuesta entra con fundido de ~220 ms que sube ≤8 px; al mover el monto, sin fundido; con «Reducir movimiento», quieta.
//  E. sin errores de consola.
// Uso (desde pruebas/): NODE_PATH=$(npm root -g) node v8/ysi.cjs
//   APP=ruta (por defecto ../app/index.html)  SIN=ruta de la misma app sin la capa (por defecto: APP quitándole los bloques v8/js/50-y-si.js y v8/css/50-y-si.css)
//   V7=ruta de la v7.114 (por defecto /tmp/w114/app/index.html si existe; git worktree add /tmp/w114 b7c29897)
//   RAPIDO=1 (menos casos, para mutantes)  MUTANTE=1..26 (sabotajes en tiempo de ejecución; cada uno tiene que hacer fallar la prueba)
//   MAQUETA=carpeta (solo para probar la prueba: inyecta reac.css/reac.js de la maqueta con data-reac=respuesta-arriba en vez de usar la capa armada)
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs'); const os = require('os');
const APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html');
const MAQ = process.env.MAQUETA || '', RAPIDO = !!process.env.RAPIDO, MUT = +(process.env.MUTANTE || 0);
const V7 = process.env.V7 || (fs.existsSync('/tmp/w114/app/index.html') ? '/tmp/w114/app/index.html' : '');
const TMP = fs.mkdtempSync(path.join(os.tmpdir(), 'ysi-')); process.on('exit', () => { try { fs.rmSync(TMP, { recursive: true, force: true }); } catch (e) {} });
// la hoja SIN la capa: la misma app armada, sin los bloques de 50-y-si (armar_v8.py los pone como «/* v8 · v8/js/50-y-si.js */ …» hasta el siguiente «/* v8 · » o el fin de la capa)
let SIN = process.env.SIN || '';
if (!SIN) { let s = fs.readFileSync(APP, 'utf8'), quitados = 0;
  for (const [ini, fin] of [['/* v8 · v8/js/50-y-si.js */', '/*v8:js:fin*/'], ['/* v8 · v8/css/50-y-si.css */', '/*v8:css:fin*/']]) { const a = s.indexOf(ini); if (a < 0) continue;
    if (s.indexOf(ini, a + 1) >= 0) throw new Error('el bloque ' + ini + ' aparece dos veces');
    const rest = s.slice(a + ini.length), n1 = rest.indexOf('/* v8 · '), n2 = rest.indexOf(fin), b = a + ini.length + (n1 >= 0 && n1 < n2 ? n1 : n2); if (n2 < 0) throw new Error('sin fin de capa para ' + ini);
    s = s.slice(0, a) + s.slice(b); quitados++; }
  SIN = path.join(TMP, 'sin.html'); fs.writeFileSync(SIN, s); console.log('SIN = APP sin los bloques de 50-y-si (' + quitados + ' quitados)'); }
const ALTO = { 320: 568, 360: 780, 375: 812, 390: 844, 393: 852, 402: 874, 414: 896, 430: 932, 440: 956 };
const res = {}, fallas = []; const ok = (k, c, d) => { res[k] = res[k] || { bien: 0, de: 0, n: 0 }; res[k].de++; if (c) res[k].bien++; else if (res[k].n++ < 3) fallas.push(k + ': ' + JSON.stringify(d).slice(0, 600)); return c; };
const ESP = +(process.env.ESPERA || 160);
const SOLO = (process.env.SOLO || '').split(',').filter(Boolean), corre = x => !SOLO.length || SOLO.includes(x); // SOLO=D,L,P,A (D lleva el deslizador S)

// ---------- los mutantes (sabotajes en tiempo de ejecución, sobre la página CON la capa) ----------
const X = '#sheet#sheet#sheet[data-n="whatif"]'; // especificidad alta para ganarle al CSS de la capa
const MCSS = { 4: `${X} .chips .chip{min-height:0!important;height:40px!important;padding-top:0!important;padding-bottom:0!important}`,
  8: `${X} .chips.ys-preg{display:grid!important;grid-template-columns:1fr!important}`,
  9: `${X} .ys-n{font-size:20px!important}`,
  10: `${X} .ys-res{transition:opacity 1s,transform 1s!important;transform:translateY(3px)!important}`,
  12: `${X} .ys-rango{width:130%!important;max-width:none!important}`,
  15: `${X} .chips.ys-preg .chip{grid-column:auto!important}`,
  16: `${X} .chips .chip.on{color:var(--text)!important}`,
  17: `${X} .ys-rango,${X} .ys-rango:focus,${X} .ys-rango:focus-visible{outline:none!important;box-shadow:none!important}${X} .ys-rango::-webkit-slider-thumb,${X} .ys-rango:focus::-webkit-slider-thumb,${X} .ys-rango:focus-visible::-webkit-slider-thumb{box-shadow:none!important;outline:none!important;border:0!important}`,
  22: `${X} .ys-rango::-webkit-slider-runnable-track,${X} .ys-rango:focus::-webkit-slider-runnable-track,${X} .ys-rango:focus-visible::-webkit-slider-runnable-track{background:#8a8a8a!important}`,
  23: `${X} .ys-rango{height:30px!important;min-height:0!important}`,
  24: `${X} .cajitas{display:grid!important;visibility:visible!important;position:static!important;height:auto!important;width:auto!important;clip:auto!important;clip-path:none!important;opacity:1!important;overflow:visible!important}`,
  25: `${X} .ys-res,${X} #wRes{transition:none!important;animation:none!important}` }[MUT] || '';
const MDESC = { 1: 'el max del deslizador sube un salto', 2: 'el salto del deslizador se duplica', 3: 'la respuesta se mueve antes de las preguntas (DOM)', 4: 'preguntas de 40 px de alto (CSS)',
  5: 'se borra la última fila .ys-f', 6: 'el número grande cambia (se le agrega un 0)', 7: 'el deslizador escribe 10 % de más (listener)', 8: 'preguntas en una columna (CSS)', 9: 'número grande de 20 px (CSS)',
  10: 'la respuesta con transición de 1 s y transform fijo (CSS)', 11: 'el deslizador sin aria-label/labelledby ni aria-valuetext', 12: 'el deslizador más ancho que la pantalla (CSS)',
  13: 'la grande se lleva el rótulo de la primera fila (DOM)', 14: 'un texto nuevo en #wRes (DOM)', 15: 'la tercera pregunta no ocupa las dos columnas (CSS)', 16: 'la elegida en el color del texto (CSS)',
  17: 'sin foco visible en la perilla (CSS)', 18: 'sin deslizador en «surprise» (DOM)', 19: 'la respuesta siempre antes del monto: orden de arriba aunque no quepa (DOM)', 20: 'una .ys-res inventada sin cajitas (DOM)',
  21: 'escribir en el campo no mueve la perilla (listener)', 22: 'la parte llena del riel en gris (CSS)', 23: 'deslizador de 30 px de alto (CSS)', 24: 'las cajitas de la app a la vista (CSS)', 25: 'sin fundido al cambiar de pregunta (CSS)',
  26: 'deslizador también en «job» (DOM)' };
if (MUT) console.log('MUTANTE ' + MUT + ': ' + (MDESC[MUT] || '¿?'));
// se corre en la página justo después de abrir la hoja
const despues = (mut) => { const r = document.querySelector('#sheet .ys-rango'), inp = document.getElementById('wAmt'), k = (document.querySelector('#sheet .chips .chip.on') || { dataset: {} }).dataset.k;
  if (mut === 1 && r) r.max = String(+r.max + +r.step);
  if (mut === 2 && r) r.step = String(+r.step * 2);
  if (mut === 7 && r && inp) r.addEventListener('input', () => { inp.value = String(Math.round(+r.value * 1.1)); inp.dispatchEvent(new Event('input', { bubbles: true })); });
  if (mut === 11 && r) { r.removeAttribute('aria-label'); r.removeAttribute('aria-labelledby'); r.removeAttribute('aria-valuetext'); r.removeAttribute('id'); r.setAttribute('aria-hidden', 'false');
    new MutationObserver(() => { if (r.hasAttribute('aria-valuetext')) r.removeAttribute('aria-valuetext'); if (r.hasAttribute('aria-label')) r.removeAttribute('aria-label'); }).observe(r, { attributes: true }); }
  if (mut === 21 && r && inp) inp.addEventListener('input', () => { r.value = '0'; });
  if (mut === 26 && k === 'job' && !r) { const x = document.createElement('input'); x.type = 'range'; x.className = 'ys-rango'; document.getElementById('sheetBody').appendChild(x); } };
// se corre justo antes de leer
const antes = (mut) => { const wr = document.getElementById('wRes'); if (!wr) return; const sb = document.getElementById('sheetBody');
  if (mut === 3) { const ch = sb.querySelector('.chips'); if (ch && wr.parentNode === sb) sb.insertBefore(wr, ch); }
  if (mut === 5) { const f = wr.querySelectorAll('.ys-f .runway'); if (f.length) f[f.length - 1].remove(); }
  if (mut === 6) { const n = wr.querySelector('.ys-g .ys-n'); if (n) n.textContent = n.textContent + '0'; }
  if (mut === 13) { const e = wr.querySelector('.ys-g .eyebrow'), f = wr.querySelector('.ys-f .runway span'); if (e && f && f.firstChild) { const a = e.textContent; e.textContent = f.firstChild.textContent; f.firstChild.textContent = a; } }
  if (mut === 14) { const p = document.createElement('p'); p.className = 'hint'; p.textContent = 'Texto que no estaba'; wr.appendChild(p); }
  if (mut === 19) { const inp = document.getElementById('wAmt'); if (inp && wr.parentNode === sb) sb.insertBefore(wr, inp.closest('#sheetBody > *')); }
  if (mut === 18) { const k = (sb.querySelector('.chips .chip.on') || { dataset: {} }).dataset.k, r = document.querySelector('#sheet .ys-rango'); if (r && k === 'surprise') r.remove(); } // al leer: la capa vuelve a poner el deslizador si se lo quitan antes
  if (mut === 20 && !wr.querySelector('.cajitas') && !wr.querySelector('.ys-res')) { const d = document.createElement('div'); d.className = 'ys-res'; wr.prepend(d); } };

// ---------- lectura (en la página) ----------
const leer = (mut) => { (new Function('mut', 'return (' + window.__antes + ')(mut)'))(mut);
  const sh = document.getElementById('sheet'), wr = document.getElementById('wRes'), sb = document.getElementById('sheetBody'), T = e => e ? e.textContent.replace(/\s+/g, ' ').trim() : '';
  const vis = e => { if (!e || !e.isConnected) return false; if (e.checkVisibility && !e.checkVisibility({ opacityProperty: false, visibilityProperty: true })) return false; const r = e.getBoundingClientRect(); return r.width > 0 && r.height > 0; };
  const caj = wr ? [...wr.querySelectorAll('.cajitas .cajita')].map(c => [T(c.querySelector('.eyebrow')), T(c.querySelector('.num')), T(c.querySelector('.sub'))]) : [];
  const cajVis = wr ? [...wr.querySelectorAll('.cajitas')].some(vis) : false;
  const R = wr ? wr.querySelector('.ys-res') : null, g = R ? R.querySelector('.ys-g') : null;
  const filas = R ? [...R.querySelectorAll('.ys-f .runway')].map(r => { const sp = r.querySelector('span'), sub = sp ? sp.querySelector('.mx-sub') : null; const lab = sp ? [...sp.childNodes].filter(n => n !== sub).map(n => n.textContent).join('').replace(/\s+/g, ' ').trim() : ''; return [lab, T(r.querySelector('strong')), T(sub)]; }) : [];
  const grande = g ? [T(g.querySelector('.eyebrow')), T(g.querySelector('.ys-n')), T(g.querySelector('.ys-s'))] : null;
  const falta = !R ? [] : [!g && '.ys-g', g && !g.querySelector('.eyebrow') && '.ys-g .eyebrow', g && !g.querySelector('.ys-n') && '.ys-g .ys-n'].filter(Boolean);
  // textos visibles de la hoja, y la secuencia de #wRes con la respuesta como «[R]»
  const textos = [], seq = []; const tw = document.createTreeWalker(sh, NodeFilter.SHOW_TEXT); let n;
  while ((n = tw.nextNode())) { const s = n.textContent.replace(/\s+/g, ' ').trim(); if (!s || !n.parentElement || !vis(n.parentElement)) continue; textos.push(s);
    if (wr && wr.contains(n)) { const enR = n.parentElement.closest('.ys-res, .cajitas'); if (enR) { if (seq[seq.length - 1] !== '[R]') seq.push('[R]'); } else seq.push(s); } }
  const r = sh.querySelector('.ys-rango'), inp = document.getElementById('wAmt'), lab = sb.querySelector('label[for=wAmt]');
  const k = (sb.querySelector('.chips .chip.on') || { dataset: {} }).dataset.k || null;
  const topeE = (() => { if (k === 'raise') return { max: 30, paso: 1 }; const sal = +S.salary || 0, debe = S.debts.filter(liveName).reduce((a, d) => a + (+d.balance || 0), 0); let max = sal > 0 ? sal * 2 : (k === 'extra' && debe > 0 ? debe : 1000000); // sin salario: en «extra» lo que se debe; ₡1,000,000 sin salario ni deuda, o en «surprise»
    if (k === 'extra' && debe > 0 && debe < max) max = debe; const paso = max >= 2000000 ? 10000 : max >= 400000 ? 5000 : max >= 40000 ? 1000 : 100; return { max: Math.floor(max / paso) * paso, paso, debe, sal }; })();
  const fmt = v => inp && inp.hasAttribute('data-amt') ? amtIn(v) : plainIn(v);
  return { k, chips: [...sb.querySelectorAll('.chips .chip')].map(c => c.dataset.k), caj, cajVis, hayR: !!R, grande, filas, falta, textos, seq, sooner: t('wi_sooner'), later: t('wi_later'),
    wrTxt: wr ? [...wr.children].filter(vis).map(e => e.innerText.replace(/\s+/g, ' ').trim()).join(' | ') : '',
    campo: inp ? { v: inp.value, n: num('wAmt'), lab: lab ? T(lab) : null } : null, fmtSlider: r ? fmt(+r.value) : null,
    rango: r ? { min: +r.min, max: +r.max, step: +r.step, v: +r.value, type: r.type, vt: r.getAttribute('aria-valuetext'), hermano: !!inp && r.parentNode === inp.parentNode, hidden: !vis(r) } : null, topeE, nobody: moreNobody() }; };

// el orden en la hoja (en la página); «scroll»: cuánto está deslizado lo que contiene al deslizador
const ORDEN = (mut) => { (new Function('m', 'return (' + window.__antes + ')(m)'))(mut); const sb = document.getElementById('sheetBody'), wr = document.getElementById('wRes'), inp = document.getElementById('wAmt'), r = document.querySelector('#sheet .ys-rango'), ch = sb.querySelector('.chips');
  const R = wr.querySelector('.ys-res'), vis = e => e && e.getBoundingClientRect().height > 0, res = (R && vis(R) ? R : wr).getBoundingClientRect().top;
  let scroll = 0; for (let e = (r || inp || wr).parentElement; e; e = e.parentElement) scroll += e.scrollTop || 0; scroll += document.scrollingElement.scrollTop || 0;
  const bi = inp && inp.getBoundingClientRect(), br = r && r.getBoundingClientRect();
  return { H: innerHeight, ch: ch.getBoundingClientRect().top, res, inp: !!inp, inpT: bi && bi.top, inpB: bi && bi.bottom, r: !!r, rT: br && br.top, rB: br && br.bottom, scroll, arriba: !!inp && res < bi.top }; };
const arribaVisto = [];
// ---------- la página ----------
const MQ = MAQ ? { css: fs.readFileSync(path.join(MAQ, 'reac.css'), 'utf8'), js: fs.readFileSync(path.join(MAQ, 'reac.js'), 'utf8') } : null;
let br; const paginas = [];
const nueva = async (file, w, h, th, lang, { reduce = false, con = true } = {}) => { const ctx = await br.newContext({ viewport: { width: w, height: h }, serviceWorkers: 'block', reducedMotion: reduce ? 'reduce' : 'no-preference' });
  const pg = await ctx.newPage(); pg.__err = []; pg.__con = con; paginas.push(pg);
  pg.on('pageerror', e => pg.__err.push(String(e.message).slice(0, 200))); pg.on('console', m => { if (m.type() === 'error' && !/favicon|ERR_FILE_NOT_FOUND/.test(m.text())) pg.__err.push(m.text().slice(0, 200)); });
  await pg.goto('file://' + file); await pg.waitForFunction(() => typeof render === 'function' && typeof shWhatIf === 'function', null, { timeout: 30000 });
  await pg.addStyleTag({ content: '#toast{display:none!important}' });
  await pg.evaluate(([a, d]) => { window.__antes = a; window.__despues = d; }, [antes.toString(), despues.toString()]);
  if (con && MQ) { await pg.evaluate(() => document.documentElement.setAttribute('data-reac', 'respuesta-arriba')); await pg.addStyleTag({ content: MQ.css }); await pg.addScriptTag({ content: MQ.js }); }
  if (con && MCSS) await pg.addStyleTag({ content: MCSS });
  await pg.evaluate(([th, lang]) => { S.theme = th; S.lang = lang; applyTheme(); }, [th, lang]); return pg; };
const ESC = {
  base: "loadDemo('base');", cards: "loadDemo('cards');", small: "loadDemo('small');", house: "loadDemo('house');", tight: "loadDemo('tight');", split: "loadDemo('split');", cuotas: "loadDemo('cuotas');",
  tres: "loadDemo('base'); S.debts = [{ id: 't1', name: 'Tarjeta chica', type: 'card', balance: 50000, apr: 30, min: 10000, due: 15, ins: 0 }]; S.payments = []; S.budget = 120000; fixCols(S);",
  sinSalario: "loadDemo('base'); S.salary = 0;", sinAhorro: "loadDemo('base'); S.fund.balance = 0;", sinGastos: "loadDemo('base'); S.essentials = 0;",
  corto: "loadDemo('base'); S.budget = S.debts.reduce((a, d) => a + d.min, 0) - 1000;", sinDeudas: "loadDemo('base'); S.debts = []; S.payments = [];",
  salarioAlto: "loadDemo('base'); S.salary = 4000000;" };
const una = (bal, sal) => `loadDemo('base'); S.debts = S.debts.slice(0, 1); S.debts[0].balance = ${bal}; S.payments = []; S.debts[0].min = Math.max(1000, Math.round(${bal} * 0.03 / 100) * 100); S.budget = S.debts[0].min; ${sal != null ? 'S.salary = ' + sal + ';' : ''} fixCols(S);` // pago al mes = el mínimo, para que haya «Pongo un pago extra»;
const poner = async (pg, f) => { await pg.evaluate(f => { try { closeSheet(true); } catch (e) {} (new Function(f))(); S.toured = true; S.tips = { today: true, debts: true, savings: true, progress: true }; S.swHint = true; save(true); tab = 'debts'; render(); }, f); await pg.waitForTimeout(250); };
const abrir = async (pg, k, fresca) => { if (fresca) { await pg.evaluate(() => { try { closeSheet(true); } catch (e) {} }); await pg.waitForTimeout(350); }
  await pg.evaluate(k => shWhatIf(k), k); await pg.waitForTimeout(fresca ? 650 : ESP); if (pg.__con) await pg.evaluate(m => (new Function('m', 'return (' + window.__despues + ')(m)'))(m), MUT); };
const escribir = async (pg, v) => { if (v == null || !(await pg.$('#wAmt'))) return; await pg.fill('#wAmt', String(v)); await pg.waitForTimeout(ESP); };
const deslizar = async (pg, v) => { await pg.evaluate(v => { const r = document.querySelector('#sheet .ys-rango'); r.value = String(v); r.dispatchEvent(new Event('input', { bubbles: true })); }, v); await pg.waitForTimeout(ESP); };
const L = pg => pg.evaluate(m => (new Function('m', 'return (' + window.__leer + ')(m)'))(m), pg.__con ? MUT : 0);
const prep = async pg => pg.evaluate(l => { window.__leer = l; }, leer.toString());
const ms = a => { const m = {}; a.forEach(x => { m[x] = (m[x] || 0) + 1; }); return m; };
const difMs = (a, b) => { const A = ms(a), B = ms(b), nuevos = [], faltan = []; for (const x in A) if ((A[x] || 0) > (B[x] || 0)) nuevos.push(x); for (const x in B) if ((B[x] || 0) > (A[x] || 0)) faltan.push(x); return { nuevos, faltan }; };
const J = x => JSON.stringify(x), ord = a => J([...a].map(J).sort());

(async () => { br = await chromium.launch({ executablePath: process.env.CHROME || undefined }); let casos = 0;
  console.log('APP=' + APP + (MAQ ? '  (MAQUETA ' + MAQ + ')' : '') + '\nV7=' + (V7 || '(no)'));

  // ---------- D y S: datos y deslizador (390×844, ES y EN) ----------
  const MONTOS = { extra: [0, 1, 5000, 50000, 300000, 1250000, 'tope+', 'debe+', 99000000], raise: [0, 1, 10, 30, 45, 150], surprise: [0, 1000, 100000, 450000, 2900000, 99000000], job: [null] };
  const escD = RAPIDO ? ['base', 'tres', 'sinSalario', 'sinGastos', 'cards'] : Object.keys(ESC);
  if (corre('D')) for (const lang of RAPIDO ? ['es'] : ['es', 'en']) {
    const pc = await nueva(APP, 390, 844, 'light', lang), ps = await nueva(SIN, 390, 844, 'light', lang, { con: false }), p7 = V7 && lang === 'es' && !RAPIDO ? await nueva(V7, 390, 844, 'light', lang, { con: false }) : null;
    for (const p of [pc, ps, p7].filter(Boolean)) await prep(p);
    for (const e of escD) { for (const p of [pc, ps, p7].filter(Boolean)) await poner(p, ESC[e]);
      const qs = await ps.evaluate(() => moreNobody() ? ['raise', 'surprise', 'job'] : ['extra', 'raise', 'surprise', 'job']);
      if (e === 'tres') ok('D el caso de tres preguntas se armó (sin «Pongo un pago extra»)', qs.length === 3, { qs });
      for (const q of qs) {
        await abrir(pc, q); await abrir(ps, q); if (p7) await abrir(p7, q);
        const c0 = await L(pc);
        const montos = MONTOS[q].map(v => v === 'tope+' ? (c0.topeE.max + 3 * c0.topeE.paso) : v === 'debe+' ? Math.round(c0.topeE.debe + 100000) : v).filter((v, i, a) => a.indexOf(v) === i);
        for (const v of (RAPIDO ? montos.filter((x, i) => i % 2 === 0) : montos)) { casos++; const id = `${lang} ${e} ${q} ${v}`;
          await escribir(pc, v); await escribir(ps, v); if (p7) await escribir(p7, v);
          const C = await L(pc), Sn = await L(ps);
          ok('D la hoja SIN capa y CON capa están en la misma pregunta y campo', C.k === Sn.k && J(C.chips) === J(Sn.chips) && (C.campo && C.campo.v) === (Sn.campo && Sn.campo.v), { id, con: [C.k, C.campo], sin: [Sn.k, Sn.campo] });
          ok('D las cajitas de la app siguen en #wRes con lo mismo que sin la capa', J(C.caj) === J(Sn.caj), { id, con: C.caj, sin: Sn.caj });
          if (Sn.caj.length) {
            ok('D hay .ys-res con .ys-g (.eyebrow, .ys-n) cuando la app pinta cajitas', C.hayR && !C.falta.length, { id, hayR: C.hayR, falta: C.falta });
            ok('D mismos datos: cajitas = la grande + las filas (como conjunto)', C.grande && ord([C.grande, ...C.filas]) === ord(Sn.caj), { id, sin: Sn.caj, grande: C.grande, filas: C.filas });
            const esp = Sn.caj.find(x => x[0] === Sn.sooner || x[0] === Sn.later) || Sn.caj[0];
            ok('D la grande es «Terminás antes/después» si sale; si no, la primera', C.grande && J(C.grande) === J(esp), { id, esp, grande: C.grande });
            ok('D las cajitas de la app, escondidas', !C.cajVis, { id }); }
          else ok('D sin cajitas en la app, no hay .ys-res', !C.hayR, { id });
          const d = difMs(C.textos, Sn.textos); ok('D ningún texto visible nuevo en la hoja', !d.nuevos.length, { id, nuevos: d.nuevos.slice(0, 5) }); ok('D ningún texto visible perdido', !d.faltan.length, { id, faltan: d.faltan.slice(0, 5) });
          ok('D las frases de #wRes fuera de las cajitas, iguales y en su lugar', J(C.seq) === J(Sn.seq), { id, con: C.seq, sin: Sn.seq });
          // K344 (2 dic): desde la v7.116, con 0 o fuera de rango ¿Y si…? no responde: pide el dato (6bu.21 «Sí, pedir el monto» y 6bu.22 «Sí, de 1 a 100»,
          // Wil 13 nov 07:26:52Z y 07:26:55Z; también num_bad, 116-Q22). La v7.114 sí respondía. En esos casos se pide el aviso, no las cajitas de la v7.114
          if (p7) { const S7 = await L(p7); const aviso = await ps.evaluate(() => { const w = document.getElementById('wRes'), x = w ? w.textContent.replace(/\s+/g, ' ').trim() : ''; return ['wi_amt_hint', 'wi_raise_hint', 'num_bad'].find(k => x === t(k)) || null; });
            if (aviso) ok('D con 0 o fuera de rango, sin capa: solo el aviso de 6bu.21/6bu.22 y sin cajitas', !Sn.caj.length, { id, aviso, v8: Sn.caj });
            else ok('D las cajitas sin capa = las de la v7.114', J(S7.caj) === J(Sn.caj), { id, v7: S7.caj, v8: Sn.caj }); } }
        // S. el deslizador en esta pregunta (solo en la página CON)
        await abrir(pc, q); const r0 = await L(pc);
        if (q === 'job') { ok('S «Sin ingreso» (job) sin campo ni deslizador', !r0.rango && !r0.campo, { id: `${lang} ${e} job`, rango: r0.rango }); continue; }
        if (!ok('S el deslizador existe (input[type=range].ys-rango, hermano de #wAmt)', r0.rango && r0.rango.type === 'range' && r0.rango.hermano && !r0.rango.hidden, { id: `${lang} ${e} ${q}`, rango: r0.rango })) continue;
        ok('S tope y salto según la fila 33 (5)', r0.rango.min === 0 && r0.rango.max === r0.topeE.max && r0.rango.step === r0.topeE.paso, { id: `${lang} ${e} ${q}`, hay: r0.rango, esp: r0.topeE });
        if (q === 'extra') ok('S en «Pongo un pago extra» el tope no pasa de lo que se debe', r0.rango.max <= r0.topeE.debe + 0.005, { id: `${lang} ${e}`, max: r0.rango.max, debe: r0.topeE.debe });
        { const nm = await pc.getByRole('slider', { name: r0.campo.lab, exact: true }).count(); ok('S nombre accesible del deslizador = rótulo del campo', nm === 1, { id: `${lang} ${e} ${q}`, lab: r0.campo.lab, nm }); }
        const T0 = r0.topeE, pos = [0, T0.paso, 7 * T0.paso, Math.round(T0.max / 2 / T0.paso) * T0.paso, T0.max - T0.paso, T0.max].filter((v, i, a) => v >= 0 && v <= T0.max && a.indexOf(v) === i);
        for (const v of (RAPIDO ? pos.filter((x, i) => i % 2 === 1 || i === pos.length - 1) : pos)) { casos++; const id = `${lang} ${e} ${q} deslizador ${v}`;
          await deslizar(pc, v); const A = await L(pc);
          ok('S mover el deslizador escribe el monto en el campo, en su formato', A.campo.n === v && A.campo.v === A.fmtSlider && A.rango.v === v, { id, campo: A.campo, fmt: A.fmtSlider, rango: A.rango && A.rango.v });
          ok('S aria-valuetext con el valor en el formato del campo', !!A.rango.vt && A.rango.vt.includes(A.campo.v), { id, vt: A.rango.vt, campo: A.campo.v });
          await escribir(pc, v); const B = await L(pc);
          ok('S el deslizador da lo mismo que escribir el monto (#wRes y cajitas)', J(A.caj) === J(B.caj) && A.wrTxt === B.wrTxt && J(A.grande) === J(B.grande) && J(A.filas) === J(B.filas), { id, desl: [A.caj, A.wrTxt], esc: [B.caj, B.wrTxt] }); }
        // escribir mueve la perilla
        const esc = q === 'raise' ? [0, 7, 30, 31, 80] : [0, 1234, Math.round(T0.max / 3) + 37, T0.max, T0.max + T0.paso * 5 + 13, 99000000];
        for (const v of (RAPIDO ? esc.filter((x, i) => i % 2 === 0) : esc)) { casos++; const id = `${lang} ${e} ${q} escribo ${v}`;
          await escribir(pc, v); const A = await L(pc), esp = Math.min(T0.max, v);
          ok('S escribir en el campo mueve la perilla (o al final si pasa del tope)', A.rango && Math.abs(A.rango.v - esp) <= T0.paso / 2 + 1e-9 && (v < T0.max || A.rango.v === T0.max), { id, v: A.rango && A.rango.v, esp });
          ok('S aria-valuetext presente con el valor', !!A.rango.vt && (A.rango.vt.includes(A.campo.v) || A.rango.vt.includes(A.fmtSlider)), { id, vt: A.rango.vt, campo: A.campo.v, fmt: A.fmtSlider });
          if (v > T0.max) { await abrir(ps, q); await escribir(ps, v); const Sn = await L(ps); ok('S si pasa del tope, la respuesta es la del monto escrito', J(A.caj) === J(Sn.caj) && J(A.seq) === J(Sn.seq), { id, con: A.caj, sin: Sn.caj }); } }
        // flechas del teclado
        if (!RAPIDO) { await abrir(pc, q); await deslizar(pc, T0.paso * 2 <= T0.max ? T0.paso * 2 : 0); await pc.focus('#sheet .ys-rango'); await pc.keyboard.press('ArrowRight'); await pc.waitForTimeout(ESP); const A = await L(pc);
          const esp = Math.min(T0.max, (T0.paso * 2 <= T0.max ? T0.paso * 2 : 0) + T0.paso); ok('S la flecha del teclado mueve el monto un salto', A.campo.n === esp && A.rango.v === esp, { id: `${lang} ${e} ${q}`, campo: A.campo, esp }); } }
      for (const p of [pc, ps, p7].filter(Boolean)) await p.evaluate(() => { try { closeSheet(true); } catch (e) {} }); }
    // el tope con una deuda que no es múltiplo del salto, y sin salario
    const TOPES = [[1015920], [2899999], [333333], [61234], [5000000, 0], [333333, 0], [2899999, 1200000]];
    for (const [bal, sal] of (RAPIDO ? TOPES.slice(0, 2).concat([TOPES[4]]) : TOPES)) { casos++; await poner(pc, una(bal, sal));
      const id = `${lang} una deuda de ${bal}${sal != null ? ', salario ' + sal : ''}`; if (await pc.evaluate(() => moreNobody())) { ok('S casos de tope con una deuda: hay «Pongo un pago extra»', false, { id }); continue; }
      await abrir(pc, 'extra'); const A = await L(pc);
      if (ok('S el deslizador existe (input[type=range].ys-rango, hermano de #wAmt)', !!A.rango, { id })) {
        ok('S tope y salto según la fila 33 (5)', A.rango.max === A.topeE.max && A.rango.step === A.topeE.paso, { id, hay: A.rango, esp: A.topeE });
        ok('S en «Pongo un pago extra» el tope no pasa de lo que se debe', A.rango.max <= A.topeE.debe + 0.005, { id, max: A.rango.max, debe: A.topeE.debe }); }
      for (const q of ['raise', 'surprise']) { await abrir(pc, q); const B = await L(pc); if (B.rango) ok('S tope y salto según la fila 33 (5)', B.rango.max === B.topeE.max && B.rango.step === B.topeE.paso, { id: id + ' ' + q, hay: B.rango, esp: B.topeE }); }
      await pc.evaluate(() => closeSheet(true)); }
    for (const p of [pc, ps, p7].filter(Boolean)) await p.context().close(); }

  // ---------- L. la pantalla ----------
  const ANCHOS = RAPIDO ? [[320, 568], [375, 667], [390, 844], [390, 600]] : Object.entries(ALTO).map(([w, h]) => [+w, h]).concat([[375, 667], [390, 700], [390, 600]]);
  if (corre('L')) for (const [w, h] of ANCHOS) for (const th of RAPIDO ? ['light'] : ['light', 'dark']) for (const lang of ['es', 'en']) { if (lang === 'en' && (RAPIDO || ![320, 390, 440].includes(w))) continue;
    const pg = await nueva(APP, w, h, th, lang);
    await pg.evaluate(l => { window.__leer = l; }, leer.toString());
    for (const e of ['base', 'tres']) { await poner(pg, ESC[e]); const qs = await pg.evaluate(() => moreNobody() ? ['raise', 'surprise', 'job'] : ['extra', 'raise', 'surprise', 'job']);
      for (const q of qs) { casos++; const id = `${w}×${h} ${th} ${lang} ${e} ${q}`; await abrir(pg, q, true);
        const x = await pg.evaluate(m => { (new Function('m', 'return (' + window.__antes + ')(m)'))(m);
          const sh = document.getElementById('sheet'), sb = document.getElementById('sheetBody'), wr = document.getElementById('wRes'), inp = document.getElementById('wAmt'), r = sh.querySelector('.ys-rango'), ch = sb.querySelector('.chips');
          const vis = e => { if (!e || !e.isConnected) return false; if (e.checkVisibility && !e.checkVisibility({ visibilityProperty: true })) return false; const b = e.getBoundingClientRect(); return b.width > 0 && b.height > 0; };
          const B = e => { const b = e.getBoundingClientRect(); return { l: b.left, r: b.right, t: b.top, b: b.bottom, w: b.width, h: b.height }; };
          const W = innerWidth, fuera = [...sh.querySelectorAll('*')].filter(e => vis(e)).filter(e => { const b = e.getBoundingClientRect(); return b.width > 0 && (b.left < -0.5 || b.right > W + 0.5); }).map(e => (e.className && e.className.baseVal == null ? e.className : e.tagName) + '').slice(0, 4);
          const chips = [...ch.querySelectorAll('.chip')].map(c => ({ ...B(c), on: c.classList.contains('on'), color: getComputedStyle(c).color }));
          const tok = v => { const s = document.createElement('span'); s.style.color = `var(${v})`; sb.appendChild(s); const c = getComputedStyle(s).color; s.remove(); return c; };
          const blo = [...sb.children].filter(e => vis(e) && !e.classList.contains('card-art')).map(e => { const b = e.getBoundingClientRect(), cs = getComputedStyle(e); return { n: e.id || e.className || e.tagName, top: b.top + parseFloat(cs.paddingTop), bot: b.bottom - parseFloat(cs.paddingBottom) }; }).sort((a, b) => a.top - b.top);
          const pegados = []; for (let i = 1; i < blo.length; i++) if (blo[i].top - blo[i - 1].bot < 7.5) pegados.push([blo[i - 1].n, blo[i].n, Math.round((blo[i].top - blo[i - 1].bot) * 10) / 10]);
          const R = wr.querySelector('.ys-res'), g = R && R.querySelector('.ys-g'), n = g && g.querySelector('.ys-n'), eb = g && g.querySelector('.eyebrow'), s = g && g.querySelector('.ys-s');
          const filas = R ? [...R.querySelectorAll('.ys-f .runway')].map(f => { const a = f.querySelector('span'), b = f.querySelector('strong'); return a && b ? { a: B(a), b: B(b) } : null; }) : [];
          const resTop = R ? B(R).t : vis(wr) ? B(wr).t : null;
          return { W, H: innerHeight, sx: document.documentElement.scrollWidth, fuera, chips, cta: tok('--cta'), text: tok('--text'), pegados,
            ch: B(ch), res: resTop, inp: inp ? B(inp) : null, r: r ? B(r) : null, gN: n ? { L: n.textContent.replace(/<[^>]*>/g, '').trim().length, raw: n.textContent.trim(), fs: parseFloat(getComputedStyle(n).fontSize), ...B(n) } : null,
            eb: eb ? B(eb) : null, s: s ? B(s) : null, filas, hayCaj: !!wr.querySelector('.cajitas .cajita') }; }, MUT);
        // orden
        // orden (punto 4): «arriba» (preguntas, respuesta, monto) solo si el monto con su deslizador queda entero en la pantalla sin deslizar la hoja, con cualquier monto
        // del deslizador; si no, y siempre con menos de 620 px de alto, pregunta, monto con su deslizador, respuesta. La decisión no cambia mientras se arrastra.
        { const o0 = await pg.evaluate(ORDEN, MUT); const okO = o => o.arriba ? (o.H >= 620 && o.ch < o.res && o.res < o.inpT && o.rT >= o.inpB - 0.5 && o.rB <= o.H + 0.5 && o.scroll === 0) : (o.ch < (o.inp ? o.inpT : o.res) && (!o.inp || (o.r && o.inpT < o.rT && o.rB <= o.res + 0.5)));
          ok('L orden: arriba solo si el monto y el deslizador caben sin deslizar (y nunca bajo 620 px); si no, pregunta, monto, respuesta', okO(o0), { id, o: o0 });
          if (o0.arriba) arribaVisto.push(id);
          if (o0.r && !RAPIDO || (o0.r && w === 375)) { const vs = await pg.evaluate(() => { const r = document.querySelector('#sheet .ys-rango'); const mx = +r.max, st = +r.step, f = x => Math.round(mx * x / st) * st; return [0, mx, f(0.25), f(0.5), f(0.75)]; });
            const malos = []; for (const v of vs) { await deslizar(pg, v); const o = await pg.evaluate(ORDEN, MUT); if (o.arriba !== o0.arriba || !okO(o)) malos.push({ v, arriba: o.arriba, rB: o.rB, H: o.H, scroll: o.scroll }); }
            ok('L al arrastrar (0, tope y tres en medio) el orden no cambia y, arriba, el deslizador sigue entero en la pantalla', !malos.length, { id, antes: o0.arriba, malos: malos.slice(0, 3) }); } }
        // preguntas
        const c = x.chips, w0 = c[0].w, h0 = c[0].h;
        const pares = c.length % 2 ? c.slice(0, -1) : c, lefts = [...new Set(pares.map(z => Math.round(z.l)))];
        ok('L preguntas en dos columnas del mismo ancho y alto, ≥52 px', lefts.length === 2 && pares.every(z => Math.abs(z.w - w0) <= 1 && Math.abs(z.h - h0) <= 1) && c.every(z => z.h >= 52 && Math.abs(z.h - h0) <= 1), { id, chips: c.map(z => [Math.round(z.l), Math.round(z.w), Math.round(z.h)]) });
        ok('L 8 px entre las preguntas', Math.abs(c[1].l - c[0].r - 8) <= 1 && (c.length < 3 || Math.abs(c[2].t - c[0].b - 8) <= 1), { id, gx: c[1].l - c[0].r, gy: c[2] && c[2].t - c[0].b });
        if (c.length === 3) ok('L con tres preguntas, la tercera ocupa las dos columnas', Math.abs(c[2].l - c[0].l) <= 1 && Math.abs(c[2].r - c[1].r) <= 1, { id, c3: [c[2].l, c[2].r], de: [c[0].l, c[1].r] });
        ok('L la elegida en el color del botón; las demás en el color del texto', c.filter(z => z.on).length === 1 && c.every(z => z.on ? z.color === x.cta : z.color === x.text), { id, cta: x.cta, text: x.text, chips: c.map(z => [z.on, z.color]) });
        ok('L nada fuera de la pantalla', !x.fuera.length && x.sx <= x.W, { id, fuera: x.fuera, sx: x.sx });
        ok('L toques de 44 px o más (preguntas, campo, deslizador)', c.every(z => z.w >= 44 && z.h >= 44) && (!x.inp || (x.inp.w >= 44 && x.inp.h >= 44)) && (!x.r || (x.r.w >= 44 && x.r.h >= 44)), { id, inp: x.inp && [x.inp.w, x.inp.h], r: x.r && [x.r.w, x.r.h] });
        ok('L 8 px o más entre bloques (y entre el campo y el deslizador)', !x.pegados.length && (!x.r || !x.inp || x.r.t - x.inp.b >= 7.5), { id, pegados: x.pegados, campoDesl: x.r && x.inp && x.r.t - x.inp.b });
        if (q !== 'job') ok('L el deslizador de 44 px de alto', x.r && Math.abs(x.r.h - 44) <= 1, { id, h: x.r && x.r.h });
        if (x.hayCaj) { if (ok('L la grande: rótulo arriba, número, línea chica debajo', x.gN && x.eb && x.eb.b <= x.gN.t + 1 && (!x.s || x.s.t >= x.gN.b - 1), { id, eb: x.eb, n: x.gN, s: x.s })) {
            const big = x.W < 360 ? [44, 36, 26] : [56, 48, 36], esp = x.gN.L >= 13 ? big[2] : x.gN.L >= 9 ? big[1] : big[0];
            ok('L tamaño del número grande (56/48/36; bajo 360 px: 44/36/26)', Math.abs(x.gN.fs - esp) <= 0.5, { id, num: x.gN.raw, L: x.gN.L, fs: x.gN.fs, esp }); }
          ok('L las filas: rótulo a la izquierda, número a la derecha', x.filas.every(f => f && f.a.l < f.b.l && f.b.r > x.W / 2), { id, filas: x.filas }); } } }
    await pg.context().close(); }

  if (corre('L')) ok('L el orden de arriba sale (al menos una vez con 844 px de alto o más)', arribaVisto.some(id => +id.split(' ')[0].split('×')[1] >= 844), { arriba: arribaVisto.slice(0, 5), n: arribaVisto.length });
  // al cambiar el tamaño de la pantalla, la app vuelve a decidir
  if (corre('L')) { const pg = await nueva(APP, 390, 844, 'light', 'es'); await prep(pg); await poner(pg, ESC.base); casos++;
    const okO = o => o.arriba ? (o.H >= 620 && o.ch < o.res && o.res < o.inpT && o.rB <= o.H + 0.5 && o.scroll === 0) : (o.ch < o.inpT && o.inpT < o.rT && o.rB <= o.res + 0.5);
    // la hoja pone el foco en el campo al abrir; sin foco (nadie escribe) el cambio de tamaño se decide enseguida
    for (const q of ['surprise', 'extra']) { await abrir(pg, q, true); await pg.evaluate(() => document.activeElement && document.activeElement.blur()); const seq = [];
      for (const [w, h] of [[390, 844], [390, 600], [375, 667], [440, 956], [390, 844]]) { await pg.setViewportSize({ width: w, height: h }); await pg.waitForTimeout(500); const o = await pg.evaluate(ORDEN, MUT); seq.push({ w, h, arriba: o.arriba, rB: Math.round(o.rB), ok: okO(o) }); }
      ok('L al cambiar el tamaño de la pantalla el orden se vuelve a decidir (bajo 620 abajo; arriba solo si cabe)', seq.every(x => x.ok) && !seq[1].arriba, { q, seq }); }
    // la hoja abre con el foco en el campo: si la persona todavía no escribió, un cambio de tamaño se decide enseguida (no espera al blur)
    for (const q of ['surprise', 'extra']) { await pg.setViewportSize({ width: 390, height: 956 }); await pg.waitForTimeout(300); await abrir(pg, q, true); const o1 = await pg.evaluate(ORDEN, MUT);
      const foco0 = await pg.evaluate(() => document.activeElement && document.activeElement.id);
      if (!o1.arriba || foco0 !== 'wAmt') { ok('L con el foco de la hoja y sin escribir, el cambio de tamaño se decide (arriba a 390×956 con foco en el campo)', false, { q, arriba: o1.arriba, foco0 }); continue; }
      await pg.setViewportSize({ width: 390, height: 667 }); await pg.waitForTimeout(500); const o2 = await pg.evaluate(ORDEN, MUT);
      ok('L con el foco de la hoja y sin escribir, el cambio de tamaño se decide enseguida', !o2.arriba && okO(o2), { q, despues: o2.arriba, rB: Math.round(o2.rB), H: o2.H }); }
    // mientras se escribe en el campo, un cambio de tamaño espera a que se salga del campo
    for (const q of ['surprise', 'extra']) { await pg.setViewportSize({ width: 390, height: 956 }); await pg.waitForTimeout(300); await abrir(pg, q, true); const o1 = await pg.evaluate(ORDEN, MUT);
      if (!o1.arriba) { ok('L mientras se escribe, el cambio de tamaño espera (caso con el orden de arriba a 390×956, luego 390×667)', false, { q, o1 }); continue; }
      await pg.focus('#wAmt'); await pg.keyboard.type('5'); await pg.setViewportSize({ width: 390, height: 667 }); await pg.waitForTimeout(500); const o2 = await pg.evaluate(ORDEN, MUT);
      const foco = await pg.evaluate(() => document.activeElement && document.activeElement.id);
      await pg.evaluate(() => document.activeElement.blur()); await pg.waitForTimeout(500); const o3 = await pg.evaluate(ORDEN, MUT);
      ok('L mientras se escribe, el cambio de tamaño espera; al salir del campo, se decide', o2.arriba && foco === 'wAmt' && !o3.arriba && okO(o3), { q, durante: o2.arriba, foco, despues: o3.arriba }); }
    await pg.context().close(); }

  // ---------- P. píxeles: riel, perilla, parte llena, foco ----------
  if (corre('P')) for (const th of RAPIDO ? ['light'] : ['light', 'dark']) { const pg = await nueva(APP, 390, 844, th, 'es'); await pg.evaluate(l => { window.__leer = l; }, leer.toString()); await poner(pg, ESC.base); casos++;
    await abrir(pg, 'surprise', true); const r0 = await L(pg);
    if (!ok('P hay deslizador para medir', !!r0.rango, { th })) { await pg.context().close(); continue; }
    const mitad = Math.round(r0.rango.max / 2 / r0.rango.step) * r0.rango.step; await deslizar(pg, mitad); await pg.evaluate(() => { document.activeElement && document.activeElement.blur(); }); await pg.waitForTimeout(150);
    const el = await pg.$('#sheet .ys-rango'); const shot = async () => (await el.screenshot({ animations: 'disabled' })).toString('base64');
    const px = (b64) => pg.evaluate(async b64 => { const im = new Image(); im.src = 'data:image/png;base64,' + b64; await im.decode(); const c = document.createElement('canvas'); c.width = im.width; c.height = im.height; const x = c.getContext('2d'); x.drawImage(im, 0, 0); return { w: im.width, h: im.height, d: Array.from(x.getImageData(0, 0, im.width, im.height).data) }; }, b64);
    const A = await px(await shot()), dpr = 1, cta = await pg.evaluate(() => { const s = document.createElement('span'); s.style.color = 'var(--cta)'; document.getElementById('sheetBody').appendChild(s); const c = getComputedStyle(s).color; s.remove(); return c.match(/\d+/g).slice(0, 3).map(Number); });
    const at = (I, x, y) => { const i = (y * I.w + x) * 4; return [I.d[i], I.d[i + 1], I.d[i + 2]]; }, dist = (a, b) => Math.hypot(a[0] - b[0], a[1] - b[1], a[2] - b[2]);
    const cy = Math.round(A.h / 2), xL = Math.round(A.w * 0.12), xR = Math.round(A.w * 0.9), bg = at(A, 1, 1);
    const filas = x => { let n = 0; for (let y = 0; y < A.h; y++) if (dist(at(A, x, y), cta) < 60) n++; return n; };
    ok('P la parte llena del riel en el color del botón (y la vacía no)', dist(at(A, xL, cy), cta) < 60 && dist(at(A, xR, cy), cta) >= 60, { th, llena: at(A, xL, cy), vacia: at(A, xR, cy), cta });
    { const n = filas(xL); ok('P el riel de 6 px', Math.abs(n - 6) <= 1, { th, alto: n }); }
    { const xm = Math.round(14 + 0.5 * (A.w - 28)); let n = 0; for (let y = 0; y < A.h; y++) if (dist(at(A, xm, y), bg) > 90) n++; ok('P la perilla de 28 px', Math.abs(n - 28) <= 2, { th, alto: n, x: xm }); }
    // el foco del teclado: Tab desde el campo hasta el deslizador
    await pg.focus('#wAmt'); let en = false; for (let i = 0; i < 6 && !en; i++) { await pg.keyboard.press('Tab'); en = await pg.evaluate(() => document.activeElement && document.activeElement.classList.contains('ys-rango')); }
    if (ok('P con Tab se llega al deslizador', en, { th })) { const fv = await pg.evaluate(() => document.activeElement.matches(':focus-visible')); await pg.waitForTimeout(150);
      const F = await px(await shot()); let difs = 0; const xm = Math.round(14 + 0.5 * (A.w - 28)); for (let y = 0; y < A.h; y++) for (let x = Math.max(0, xm - 30); x < Math.min(A.w, xm + 30); x++) if (dist(at(A, x, y), at(F, x, y)) > 40) difs++;
      ok('P el foco del teclado se ve en la perilla', fv && difs >= 40, { th, focusVisible: fv, pixelesDistintos: difs }); }
    await pg.context().close(); }

  // ---------- A. movimiento ----------
  if (corre('A')) for (const red of [false, true]) { const pg = await nueva(APP, 390, 844, 'light', 'es', { reduce: red }); await pg.evaluate(l => { window.__leer = l; }, leer.toString()); await poner(pg, ESC.base); casos++;
    await abrir(pg, 'extra', true);
    const cuadros = (accion) => pg.evaluate(async accion => { const fr = []; (new Function(accion))(); const t0 = performance.now();
      await new Promise(ok => { const f = () => { const R = document.querySelector('#wRes .ys-res'), wr = document.getElementById('wRes');
        if (R) { const cs = getComputedStyle(R), cw = getComputedStyle(wr), m = new DOMMatrixReadOnly(cs.transform === 'none' ? undefined : cs.transform), mw = new DOMMatrixReadOnly(cw.transform === 'none' ? undefined : cw.transform);
          fr.push({ t: Math.round(performance.now() - t0), op: Math.min(+cs.opacity, +cw.opacity), ty: m.m42 + mw.m42, tf: cs.transform, td: cs.transitionDuration, tp: cs.transitionProperty,
            an: [...R.getAnimations(), ...wr.getAnimations()].map(a => { const tm = a.effect && a.effect.getTiming(); return { d: tm && tm.duration, s: a.playState }; }) }); }
        if (performance.now() - t0 < 500) requestAnimationFrame(f); else ok(); }; f(); }); return fr; }, accion);
    await pg.evaluate(() => closeSheet(true)); await pg.waitForTimeout(500);
    const q0 = await cuadros("shWhatIf('surprise');"); await pg.waitForTimeout(300);
    const mov0 = q0.filter(f => f.op < 0.99 || Math.abs(f.ty) > 0.5);
    if (!red) ok('A al abrir la hoja la respuesta entra con un fundido que sube ≤8 px', q0.length > 0 && q0.some(f => f.op < 0.9) && q0.some(f => f.ty > 0.5) && q0.every(f => f.ty <= 8.5) && q0[q0.length - 1].op > 0.99 && Math.abs(q0[q0.length - 1].ty) < 0.5, { n: q0.length, minOp: Math.min(...q0.map(f => f.op)), maxTy: Math.max(...q0.map(f => f.ty)) });
    else ok('A con «Reducir movimiento», al abrir la hoja la respuesta quieta', q0.length > 0 && !mov0.length && q0.every(f => f.tf === 'none'), { mov: mov0.slice(0, 3) });
    const q1 = await cuadros("document.querySelector('#sheet .chips .chip[data-k=raise]').click();");
    const mov = q1.filter(f => f.op < 0.99 || Math.abs(f.ty) > 0.5), durs = [...new Set(q1.flatMap(f => f.an.map(a => a.d)))], fin = q1[q1.length - 1];
    if (!red) {
      ok('A al cambiar de pregunta la respuesta entra con un fundido que sube ≤8 px', q1.length > 0 && q1.some(f => f.op < 0.9) && q1.some(f => f.ty > 0.5) && q1.every(f => f.ty <= 8.5) && fin && fin.op > 0.99 && Math.abs(fin.ty) < 0.5, { n: q1.length, minOp: Math.min(...q1.map(f => f.op)), maxTy: Math.max(...q1.map(f => f.ty)), fin });
      ok('A el fundido dura ~220 ms', (durs.some(d => typeof d === 'number' && Math.abs(d - 220) <= 20) || q1.some(f => /0\.22s|220ms/.test(f.td))) && (!mov.length || mov[mov.length - 1].t <= 330), { durs, td: q1[0] && q1[0].td, ultimo: mov.length && mov[mov.length - 1].t });
      await pg.waitForTimeout(300);
      const q2 = await cuadros("const i = document.getElementById('wAmt'); i.value = '15'; i.dispatchEvent(new Event('input', { bubbles: true }));");
      ok('A al escribir el monto, sin fundido', q2.length > 0 && q2.every(f => f.op > 0.99 && Math.abs(f.ty) < 0.5), { mov: q2.filter(f => f.op <= 0.99 || Math.abs(f.ty) >= 0.5).slice(0, 3) });
      const q3 = await cuadros("const r = document.querySelector('#sheet .ys-rango'); if (r) { r.value = String(+r.step * 3); r.dispatchEvent(new Event('input', { bubbles: true })); }");
      ok('A al mover el deslizador, sin fundido', q3.length > 0 && q3.every(f => f.op > 0.99 && Math.abs(f.ty) < 0.5), { mov: q3.filter(f => f.op <= 0.99 || Math.abs(f.ty) >= 0.5).slice(0, 3) });
    } else ok('A con «Reducir movimiento», la respuesta quieta: sin transición ni transform', q1.length > 0 && !mov.length && q1.every(f => f.tf === 'none' && (f.tp === 'none' || f.td.split(',').every(d => parseFloat(d) === 0)) && !f.an.some(a => a.s === 'running')), { mov: mov.slice(0, 3), f0: q1[0] });
    await pg.context().close(); }

  // ---------- E. consola ----------
  for (const p of paginas) if (p.__con) ok('E sin errores de consola (app con la capa)', !p.__err.length, p.__err.slice(0, 3));
  const errSin = paginas.filter(p => !p.__con).flatMap(p => p.__err); if (errSin.length) console.log('(aviso) errores en la hoja de referencia: ' + errSin.slice(0, 3).join(' | '));
  await br.close();
  let mal = 0, bien = 0, de = 0; for (const k of Object.keys(res).sort()) { const x = res[k]; bien += x.bien; de += x.de; if (x.bien !== x.de) mal++; console.log((x.bien === x.de ? 'OK    ' : 'FALLA ') + k + ': ' + x.bien + ' de ' + x.de); }
  fallas.forEach(f => console.log('  · ' + f));
  console.log(`${casos} casos · ${Object.keys(res).length} comprobaciones · ${bien} de ${de} · ${mal} con fallas`); process.exit(mal ? 1 : 0); })().catch(e => { console.error(e); process.exit(1); });
