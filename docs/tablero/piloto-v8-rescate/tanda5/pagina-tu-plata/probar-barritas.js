// Prueba de «Barritas con porcentaje» (Tu plata; elegida por Wil el 14 nov 07:01Z). <html data-reac="barritas" data-reac-pct="1">.
// El porcentaje es una cifra nueva: aquí se compara con los montos que la app pinta en cada fila (leídos del texto de la pantalla,
// no de las funciones que usa la capa). Lo mismo el ancho de cada barrita. Casos: los 11 de h.js, los de EXTRA (montos raros, pagos anotados, inglés, filas sin monto) y dos con PRO.
// Anchos 440, 390 y 320; día y noche.
// Reglas votadas por Wil el 14 nov: «El porcentaje real» (07:39:47Z, sin tope en 100), «<1 %» (07:39:08Z) y la forma «<1 % y 36 %» (07:42:12Z).
// Lo esperado se calcula aquí con enteros y con otra cuenta que la de la capa; el número de arriba se lee de la pantalla (#moneyCard .big).
// FALLA=6 vuelve el tope en 100 %; FALLA=7 una fila con plata vuelve a decir «0 %»; FALLA=8 vuelve el redondeo con decimales (14,5 baja a 14).
// FALLA=9 el porcentaje vuelve a una caja fija de 44 px (desde «1000 %» baja de renglón).
// FALLA=1 el porcentaje se redondea hacia abajo; FALLA=2 la barrita se pinta 20 % más ancha; FALLA=3 el porcentaje sale de lo acumulado
// (como los escalones) y no de su fila; FALLA=4 el porcentaje se pinta casi sin contraste; FALLA=5 el porcentaje se sale 80 px a la derecha (con 30 px seguía dentro de la pantalla y la regla no fallaba).
// FALLA=15 «No alcanza por» sale también cuando sí alcanza; FALLA=16 el rótulo casi no se ve; FALLA=17 la fila sin monto desaparece entera.
// FALLA=13 el inglés vuelve a llevar espacio; FALLA=14 «No alcanza por» vuelve a ir debajo del número.
// FALLA=12 una fila sin monto vuelve a llevar barrita vacía y «0 %».
// FALLA=10 el rótulo «% de lo que te llega» no sale; FALLA=11 el rótulo se pega al título y deja de estar alineado con los porcentajes.
// Uso: node probar-barritas.js   Sale con 1 si algo falla. ANCHOS=440 TEMAS=light ESTADOS=base,negativo para una corrida corta.
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const R = path.join(__dirname, '..', 'reacomodo-tu-plata'); const h = require(R + '/h');
let JS = fs.readFileSync(R + '/reac.js', 'utf8'), CSS = fs.readFileSync(R + '/reac.css', 'utf8');
const sab = (s, a, b) => { if (s.split(a).length !== 2) throw new Error('sabotaje sin ancla única: ' + a); return s.replace(a, b); };
const ENT = "ent = Math.floor((200 * mto + p.inc) / (2 * p.inc))";
if (process.env.FALLA === '1') JS = sab(JS, ENT, "ent = Math.floor(100 * mto / p.inc)");
if (process.env.FALLA === '6') JS = sab(JS, ENT, "ent = Math.min(100, Math.floor((200 * mto + p.inc) / (2 * p.inc)))");
if (process.env.FALLA === '7') JS = sab(JS, "(mto > 0 && ent === 0 ? '<1' : ent)", "(ent)");
if (process.env.FALLA === '8') JS = sab(JS, ENT, "ent = Math.round(mto / p.inc * 100)");
if (process.env.FALLA === '2') JS = sab(JS, "r.style.width = ((a - de) * 100).toFixed(3)", "r.style.width = ((a - de) * 120).toFixed(3)");
if (process.env.FALLA === '3') JS = sab(JS, "pasos.push(simple ? { b, de: 0, a: partes[j] } : { b, de: a, a: q })", "pasos.push(simple ? { b, de: 0, a: q } : { b, de: a, a: q })");
if (process.env.FALLA === '4') CSS += '\nhtml[data-reac="barritas"] #payOrder .reac-pct{opacity:.35}';
if (process.env.FALLA === '9') CSS += '\nhtml[data-reac="barritas"] #payOrder .reac-pct{width:44px!important;white-space:normal!important}';
if (process.env.FALLA === '13') JS = sab(JS, "(S.lang === 'en' ? '%' : ' %')", "' %'");
if (process.env.FALLA === '14') JS = sab(JS, "const corto = eb2.textContent.trim() === t('mn_short');", "const corto = false;");
if (process.env.FALLA === '12') JS = sab(JS, "if (conPct && !/\\d/.test((x.b.querySelector('.amt') || {}).textContent || '')) { x.b.classList.add('reac-q-nada'); return; }", "");
if (process.env.FALLA === '10') CSS += '\nhtml[data-reac="barritas"] .reac-rot{display:none!important}';
if (process.env.FALLA === '11') CSS += '\nhtml[data-reac="barritas"][data-reac-pct="1"] .eyebrow.reac-eb-rot{display:block!important}';
if (process.env.FALLA === '15') JS = sab(JS, "const corto = eb2.textContent.trim() === t('mn_short');", "const corto = true;");
if (process.env.FALLA === '16') CSS += '\nhtml[data-reac="barritas"] .reac-rot{opacity:.2}';
if (process.env.FALLA === '17') CSS += '\nhtml[data-reac="barritas"] #payOrder .row-btn.reac-q-nada{display:none!important}';
if (process.env.FALLA === '5') CSS += '\nhtml[data-reac="barritas"] #payOrder .reac-pct{right:-80px!important}';
const res = {}; const ok = (k, c, d) => { res[k] = res[k] || { bien: 0, de: 0, fallas: [] }; res[k].de++; if (c) res[k].bien++; else if (res[k].fallas.length < 3) res[k].fallas.push(d); };
const EXTRA = { 'pasado': () => { S.salary = 400000; save(true); }, 'ingreso-bajo': () => { S.salary = 380000; S.essentials = 250000; save(true); },
  'ingreso-alto': () => { S.salary = 87654321; save(true); }, 'mil-por-ciento': () => { S.salary = 80000; save(true); }, 'partida-no-justa': () => { const r = monthPayments().filter(x => !x.paid); payCommit(r[0].d.id, Math.round(r[0].amount), 0, 0, localISO(), false); }, 'ahorro-chico': () => { S.fund.monthly = 3000; save(true); }, 'ingles': () => { S.lang = 'en'; save(true); if (typeof applyLang === 'function') applyLang(); render(); }, 'ingles-chico': () => { S.lang = 'en'; S.fund.monthly = 5000; save(true); if (typeof applyLang === 'function') applyLang(); render(); }, 'ingles-no-alcanza': () => { S.lang = 'en'; S.salary = 400000; save(true); if (typeof applyLang === 'function') applyLang(); render(); },
  'basico-sin-anotar': () => { S.essentials = 0; save(true); }, 'apartado-sin-monto': () => { S.fund.monthly = 0; S.fund.log.push({ id: 'zz', date: localISO(), amount: 20000 }); save(true); },
  'mitad-14-5': () => { S.salary = 1000000; S.essentials = 145000; save(true); }, 'mitad-57-5': () => { S.salary = 1000000; S.essentials = 575000; save(true); },
  'una-pagada': () => { const r = monthPayments().find(x => !x.paid); payCommit(r.d.id, Math.round(r.amount), 0, 0, localISO(), false); },
  'todas-pagadas': async () => { for (let i = 0; i < 9; i++) { const r = monthPayments().find(x => !x.paid); if (!r) break; payCommit(r.d.id, Math.round(r.amount), 0, 0, localISO(), false); await new Promise(z => setTimeout(z, 700)); if (typeof sheetOpen === 'function' && sheetOpen()) { closeSheet(true); await new Promise(z => setTimeout(z, 500)); } } },
  'medio-ahorro': () => { S.fund.log.push({ id: 'zz', date: localISO(), amount: Math.round(S.fund.monthly / 2) }); save(true); },
  'pagada-y-medio-ahorro': () => { const r = monthPayments().find(x => !x.paid); payCommit(r.d.id, Math.round(r.amount), 0, 0, localISO(), false); S.fund.log.push({ id: 'zz', date: localISO(), amount: Math.round(S.fund.monthly / 2) }); save(true); } };
// lo que se ve en «Tu mes»: por fila, el monto pintado, la barrita, el porcentaje escrito, y con qué se toca o se pega el porcentaje
const leer = () => { const po = document.getElementById('payOrder'); const dig = s => { const d = (s || '').replace(/[^\d]/g, ''); return d ? +d : null; };
  const lum = c => { const m = c.match(/[\d.]+/g).map(Number); const f = v => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); }; return { L: 0.2126 * f(m[0]) + 0.7152 * f(m[1]) + 0.0722 * f(m[2]), a: m.length > 3 ? m[3] : 1, rgb: m.slice(0, 3) }; };
  const fondo = e => { for (let x = e; x; x = x.parentElement) { const c = getComputedStyle(x).backgroundColor, l = lum(c); if (l.a >= 0.99) return c; } return 'rgb(255,255,255)'; };
  const W = innerWidth;
  const filas = [...po.querySelectorAll(':scope > button.row-btn')].filter(b => b.checkVisibility()).map(b => { const q = b.querySelector('.reac-q'), i = q && q.querySelector('.reac-q-r'), Q = q && q.getBoundingClientRect(), I = i && i.getBoundingClientRect(), pc = b.querySelector('.reac-pct'), PC = pc && pc.getBoundingClientRect();
    let toca = [], cerca = null, contraste = null, opac = 1;
    if (pc) { const cs = getComputedStyle(pc); opac = +cs.opacity; const fg = lum(cs.color), bg = lum(fondo(b)); const mez = fg.rgb.map((v, k) => v * opac * fg.a + bg.rgb[k] * (1 - opac * fg.a)); const lf = lum('rgb(' + mez.join(',') + ')').L; contraste = (Math.max(lf, bg.L) + 0.05) / (Math.min(lf, bg.L) + 0.05);
      // el texto del porcentaje, medido por sus letras (no por su caja de 44 px)
      const rg = document.createRange(); rg.selectNodeContents(pc); const T = rg.getBoundingClientRect();
      const tw = document.createTreeWalker(b, NodeFilter.SHOW_TEXT); let n; while ((n = tw.nextNode())) { if (pc.contains(n) || !n.textContent.trim() || !n.parentElement.checkVisibility()) continue; const r2 = document.createRange(); r2.selectNodeContents(n); for (const c of r2.getClientRects()) { if (c.width < 1) continue; const dx = Math.max(0, Math.max(c.left - T.right, T.left - c.right)), dy = Math.max(0, Math.max(c.top - T.bottom, T.top - c.bottom)); if (dx === 0 && dy === 0) toca.push(n.textContent.trim().slice(0, 20)); } }
      if (I) cerca = T.left - I.right;
      PC.tl = T.left; PC.tr = T.right; PC.th = T.height; }
    return { nombre: (b.querySelector('.name') || b).innerText.replace(/\s+/g, ' ').slice(0, 30), largoNombre: (b.querySelector('.name') || b).innerText.replace(/\s+/g, ' ').trim().length, monto: dig((b.querySelector('.amt') || {}).textContent), barra: !!q, W: Q ? Q.width : 0, x0: I ? I.left - Q.left : null, x1: I ? I.right - Q.left : null, pct: pc ? pc.textContent : null, fuera: PC ? (PC.tl < -0.5 || PC.tr > W + 0.5) : false, alto: PC && PC.th != null ? Math.round(PC.th) : null, toca, cerca, contraste: contraste ? +contraste.toFixed(2) : null }; });
  // el rótulo de la columna: cuántos hay, qué dice, en qué renglón va y a cuánto queda del título
  let cc = po; while (cc && !cc.querySelector(':scope > .eyebrow')) cc = cc.parentElement; const eb = cc && cc.querySelector(':scope > .eyebrow'); const rots = [...document.querySelectorAll('.reac-rot')].filter(e => e.checkVisibility({ visibilityProperty: true, opacityProperty: true }));
  let rot = { n: rots.length };
  if (eb && rots.length === 1 && eb.contains(rots[0])) { const tn = [...eb.childNodes].find(n => n.nodeType === 3 && n.textContent.trim()); const r1 = document.createRange(); if (tn) r1.selectNodeContents(tn); const A = tn ? r1.getBoundingClientRect() : null; const r2 = document.createRange(); r2.selectNodeContents(rots[0]); const B = r2.getBoundingClientRect(); const pc0 = po.querySelector('.reac-pct'); const r3 = document.createRange(); if (pc0) r3.selectNodeContents(pc0); const C = pc0 ? r3.getBoundingClientRect() : null;
    rot = { n: 1, txt: rots[0].textContent, titulo: tn ? tn.textContent.trim() : null, dy: A ? Math.abs(A.top - B.top) : null, hueco: A ? B.left - A.right : null, alto: Math.round(B.height), fuera: B.left < -0.5 || B.right > W + 0.5, borde: C ? Math.abs(B.right - C.right) : null, lang: S.lang,
      contraste: (() => { const cs = getComputedStyle(rots[0]), op = +cs.opacity, fg = lum(cs.color), bg = lum(fondo(eb)); const mez = fg.rgb.map((v, k) => v * op * fg.a + bg.rgb[k] * (1 - op * fg.a)); const lf = lum('rgb(' + mez.join(',') + ')').L; return +((Math.max(lf, bg.L) + 0.05) / (Math.min(lf, bg.L) + 0.05)).toFixed(2); })() }; }
  const big = document.querySelector('#moneyCard .big'); return { filas, LN: leftNow(), arriba: big && big.checkVisibility() ? dig(big.textContent) : null, scroll: document.documentElement.scrollWidth - W, rot, lang: S.lang, franja: (() => { const fj = document.querySelector('.cr-franja'), ld = fj && fj.querySelector(':scope > p.lead'); const vis = e => e && e.checkVisibility();
      return { lead: vis(ld) ? ld.textContent.trim() : null, leadBajo: vis(ld) ? ld.getBoundingClientRect().bottom : null, numArriba: vis(big) ? big.getBoundingClientRect().top : null, chicos: fj ? [...fj.querySelectorAll('#moneyCard .eyebrow')].filter(vis).map(e => e.textContent.trim()) : [], savLead: t('sav_lead'), mnShort: t('mn_short'), mnLeft: t('mn_left_eb') }; })() }; };
(async () => { await h.servir(); const br = await chromium.launch(); let errores = 0; const raros = {};
  const ANCHOS = (process.env.ANCHOS || '440,390,320').split(',').map(Number), TEMAS = (process.env.TEMAS || 'light,dark').split(',');
  let casos = h.ESTADOS.map(s => [s, s, null]).concat(Object.keys(EXTRA).map(k => [k, 'base', k]), [['pro-pagada-y-medio-ahorro', 'pro-gastos', 'pagada-y-medio-ahorro'], ['pro-no-alcanza', 'pro-gastos', 'pasado']]);
  if (process.env.ESTADOS) { const q = process.env.ESTADOS.split(','); casos = casos.filter(c => q.includes(c[0])); }
  for (const w of ANCHOS) for (const th of TEMAS) { const [ctx, pg] = await h.nuevo(br, w, 956, 'v8');
    await pg.addStyleTag({ content: CSS }); await pg.addScriptTag({ content: JS });
    for (const [nombre, st, extra] of casos) {
      await h.estado(pg, st, th);
      // un caso en inglés no debe dejar el idioma puesto para el caso que sigue
      await pg.evaluate(() => { if (S.lang !== 'es') { S.lang = 'es'; save(true); if (typeof applyLang === 'function') applyLang(); render(); } });
      if (extra) { await pg.evaluate('(' + EXTRA[extra].toString() + ')()'); await pg.waitForTimeout(500); if (await pg.evaluate(() => typeof sheetOpen === 'function' && sheetOpen())) await pg.evaluate(() => closeSheet(true)); }
      await pg.evaluate(() => { const H = document.documentElement; H.setAttribute('data-reac', 'barritas'); H.setAttribute('data-reac-pct', '1'); tab = 'today'; render(); }); await pg.waitForTimeout(450);
      await pg.evaluate(() => { tab = 'savings'; render(); scrollTo(0, 0); }); await pg.waitForTimeout(1300);
      // La barrita crece con una transición. Con la máquina cargada, 1300 ms no siempre alcanzan (14 nov 08:45Z: el sabotaje 4 midió una barrita a medio crecer). Se espera a que terminen, con tope de 6 s.
      await pg.evaluate(async () => { const t0 = performance.now(); for (;;) { const a = [...document.querySelectorAll('#payOrder .reac-q i')].flatMap(e => e.getAnimations()).filter(x => x.playState === 'running' || x.playState === 'pending'); if (!a.length || performance.now() - t0 > 6000) break; await new Promise(r => setTimeout(r, 100)); } });
      const r = await pg.evaluate('(' + leer.toString() + ')()'); const F = r.filas, id = `${nombre}·${w}·${th === 'light' ? 'día' : 'noche'}`;
      const conM = F.filter(f => f.monto !== null), sinM = F.filter(f => f.monto === null);
      ok('cada fila de «Tu mes» con monto lleva su barrita y su porcentaje', F.length > 0 && conM.every(f => f.barra && f.pct !== null), { id, mal: conM.filter(f => !f.barra || f.pct === null).map(f => f.nombre) });
      // voto de Wil, 14 nov 09:06:10Z: una fila que no pinta monto no lleva barrita ni porcentaje, y sigue a la vista con su nombre y su frase
      sinM.forEach(f => ok('una fila sin monto no lleva barrita ni porcentaje', !f.barra && f.pct === null, { id, fila: f.nombre, barra: f.barra, dice: f.pct }));
      { const toca = { 'sin-ahorro': 'Ahorro de emergencia', 'apartado-sin-monto': 'Ahorro de emergencia', 'basico-sin-anotar': 'Lo básico' }[nombre];
        ok('la fila sin monto sigue a la vista con su nombre y su frase, y solo sale en los casos donde toca', toca ? (sinM.length === 1 && sinM[0].nombre.indexOf(toca) === 0 && sinM[0].largoNombre > toca.length + 3) : sinM.length === 0, { id, toca: toca || null, sin: sinM.map(f => f.nombre) }); }
      if (!(F.length > 0 && F[0].barra && F[0].pct !== null)) continue;
      const inc = F[0].monto, W = F[0].W, sp = r.lang === 'en' ? '%' : ' %';
      // voto de Wil, 14 nov 09:08:50Z: en inglés el porcentaje va sin espacio («<1%», «36%»); en español, con espacio
      ok('el porcentaje va con espacio en español y sin espacio en inglés', F.filter(f => f.pct !== null).every(f => r.lang === 'en' ? /^(<1|\d+)%$/.test(f.pct) : /^(<1|\d+) %$/.test(f.pct)), { id, lang: r.lang, dicen: F.map(f => f.pct) });
      // voto de Wil, 14 nov 09:08:48Z: cuando no alcanza, «No alcanza por» va bajo el título, antes del número, y el rótulo chico no sale
      { const fq = r.franja, L = r.lang === 'en' ? { sav: 'What you have left this month.', corto: 'Short by', queda: 'What you have left', mes: 'Your month' } : { sav: 'Lo que te queda este mes.', corto: 'No alcanza por', queda: 'Lo que te queda', mes: 'Tu mes' };
        ok('el diccionario dice las frases que Wil vio al votar', fq.savLead === L.sav && fq.mnShort === L.corto && fq.mnLeft === L.queda, { id, fq });
        if (/^ingles/.test(nombre)) ok('los casos en inglés corren en inglés', r.lang === 'en' && r.rot.titulo === 'Your month', { id, lang: r.lang, titulo: r.rot.titulo });
        if (r.arriba !== null && r.LN < 0) ok('cuando no alcanza, «No alcanza por» va bajo el título, antes del número, y el rótulo chico no sale', fq.lead === L.corto && fq.leadBajo <= fq.numArriba && fq.chicos.length === 0, { id, fq });
        else if (r.arriba !== null) ok('cuando alcanza, la franja queda como antes: «Lo que te queda este mes.» arriba y «Lo que te queda» bajo el número', fq.lead === L.sav && fq.chicos.length === 1 && fq.chicos[0] === L.queda, { id, fq });
        else ok('sin número arriba, la franja dice «Lo que te queda este mes.»', fq.lead === L.sav, { id, fq }); }
      // voto de Wil, 14 nov 09:05:20Z: el renglón de «Tu mes» lleva el rótulo «% de lo que te llega», una sola vez, alineado con la columna de porcentajes
      { const o = r.rot, esp = o.lang === 'en' ? '% of your income' : '% de lo que te llega';
        ok('el rótulo «% de lo que te llega» sale una vez, en el renglón del título, a 8 px o más de él, en un renglón, dentro de la pantalla y alineado con los porcentajes', o.n === 1 && o.txt === esp && o.titulo === (o.lang === 'en' ? 'Your month' : 'Tu mes') && o.dy !== null && o.dy <= 2 && o.hueco >= 8 && o.alto <= 20 && !o.fuera && o.borde !== null && o.borde <= 1.5, { id, rot: o });
        ok('el rótulo se lee: contraste de 4,5 o más', o.n === 1 && o.contraste >= 4.5, { id, contraste: o.contraste }); }
      ok('«Te llega al mes» va llena y dice «100 %»', Math.abs(F[0].x0) <= 1 && Math.abs(F[0].x1 - W) <= 1 && F[0].pct === '100' + sp, { id, f: F[0] });
      let q = 0;
      F.slice(1).forEach(f => { const m = f.monto || 0, parte = m / inc, ancho = Math.min(1, parte) * f.W; q += m;
        // voto de Wil, 14 nov 09:06:10Z: una fila que no pinta monto no lleva barrita ni porcentaje
        if (f.monto === null) { (raros['filas sin monto'] = raros['filas sin monto'] || []).push(id + ' ' + f.nombre); return; }
        if (!f.barra || f.pct === null) return; // ya contada arriba como falla
        ok('el riel mide lo mismo en todas las filas (salvo con un porcentaje de cuatro cifras, que lo acorta)', m >= 10 * inc ? f.W < W : Math.abs(f.W - W) <= 0.5, { id, fila: f.nombre, riel: f.W, primero: W });
        // entero más cercano a m × 100 ÷ inc, con la mitad hacia arriba, sin decimales
        let n = 0; while ((n + 1) * inc * 2 <= m * 200 + inc) n++; const espera = (m > 0 && n === 0 ? '<1' : n) + sp;
        // el porcentaje escrito es el del monto de SU fila sobre lo que te llega, redondeado al entero
        ok('el porcentaje sale del monto de su fila y de lo que te llega', f.pct === espera, { id, fila: f.nombre, monto: m, inc, dice: f.pct, espera });
        if (m >= 10 * inc) ok('un porcentaje de cuatro cifras va en un solo renglón', f.alto !== null && f.alto <= 20, { id, fila: f.nombre, dice: f.pct, alto: f.alto });
        if (m > inc) ok('una fila mayor que lo que te llega dice su porcentaje real (más de 100)', parseInt(f.pct, 10) > 100 && f.pct === espera, { id, fila: f.nombre, monto: m, inc, dice: f.pct, espera });
        if (m > 0 && n === 0) ok('una fila con plata que redondea a cero dice «<1 %»', f.pct === '<1' + sp, { id, fila: f.nombre, monto: m, inc, dice: f.pct });
        if (f.pct === '0' + sp) ok('«0 %» solo sale en una fila sin plata', m === 0, { id, fila: f.nombre, monto: m });
        if (parte > 1) (raros['fila que pasa de 100 %'] = raros['fila que pasa de 100 %'] || []).push(id + ' ' + f.nombre + ' ' + m + ' de ' + inc + ' dice ' + f.pct);
        if (ancho <= 0) { ok('una fila sin plata no pinta barrita', f.x0 === null, { id, f }); }
        else { ok('la barrita empieza en cero (±1 px)', f.x0 !== null && Math.abs(f.x0) <= 1, { id, f });
          ok('el ancho de la barrita sale del monto de su fila (±1 px; mínimo 4)', f.x0 !== null && Math.abs((f.x1 - f.x0) - Math.max(4, ancho)) <= 1, { id, f, ancho }); }
        ok('el porcentaje no toca otro texto de la fila', f.toca.length === 0, { id, fila: f.nombre, toca: f.toca });
        ok('el porcentaje queda a 8 px o más de su barrita', f.cerca === null || f.cerca >= 7.5, { id, fila: f.nombre, cerca: f.cerca });
        ok('el porcentaje se lee: contraste de 4,5 o más', f.contraste !== null && f.contraste >= 4.5, { id, fila: f.nombre, contraste: f.contraste }); });
      ok('nada del porcentaje fuera de la pantalla', F.every(f => !f.fuera) && r.scroll <= 0, { id, fuera: F.filter(f => f.fuera).map(f => f.nombre), scroll: r.scroll });
      if (r.arriba !== null) ok('lo que te llega menos las filas da el número pintado arriba', Math.abs(Math.abs(inc - q) - r.arriba) <= 1, { id, inc, q, arriba: r.arriba });
      else (raros['sin número arriba (no se compara)'] = raros['sin número arriba (no se compara)'] || []).push(id);
      // informe, no regla: cuánto se alejan de 100 los porcentajes sumados con lo que te queda
      const suma = F.slice(1).reduce((a, f) => a + (parseInt(f.pct, 10) || 0), 0) + Math.round(Math.max(0, inc - q) / inc * 100); if (suma !== 100) (raros['los porcentajes más lo que te queda no suman 100'] = raros['los porcentajes más lo que te queda no suman 100'] || []).push(id + ' suma ' + suma);
    }
    errores += pg._err.length; if (pg._err.length) console.log('ERRORES', w, th, JSON.stringify(pg._err.slice(0, 3)).slice(0, 400)); await ctx.close(); }
  await br.close(); h.cerrar && h.cerrar();
  let mal = 0; for (const k in res) { const x = res[k]; if (x.bien !== x.de) mal++; console.log((x.bien === x.de ? 'OK   ' : 'FALLA') + ' ' + k + ': ' + x.bien + ' de ' + x.de + (x.fallas.length ? ' ' + JSON.stringify(x.fallas).slice(0, 700) : '')); }
  for (const k in raros) console.log('OJO   ' + k + ': ' + raros[k].length + ' · ' + [...new Set(raros[k].map(x => x.replace(/·\d+·(día|noche)/, '')))].slice(0, 8).join(' | '));
  console.log('errores de consola: ' + errores); process.exit(mal || errores ? 1 : 0); })();
