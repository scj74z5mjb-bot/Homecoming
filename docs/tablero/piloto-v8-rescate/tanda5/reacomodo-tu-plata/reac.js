/* Tanda 5 · reacomodo de «Tu plata» y del presupuesto por grupo. Capa de maqueta sobre la v8 real (wv8/app).
   data-reac="una-cuenta"   → propuesta ordenada «Una sola cuenta»
   data-reac="mes-en-barra" → propuesta arriesgada «El mes en una barra» (todo lo de la ordenada, más la barra)
   No reescribe funciones de la app ni calcula cifras nuevas. Cada cifra sale de la función que la app ya usa para esa misma cifra:
     · fila «Lo básico»: bgState().X y bgState().M (las de #bgCard: .big y «te quedan de»); la barra es la de #bgCard (.bar.bg-big), clonada.
     · barra del mes: monthParts() (inc, ess, debt, fund, yr), bgState().G (fila #bgMore) y leftNow() (el número de la franja).
     · grupos: los nodos ya pintados de #bgCard (cajitas #bgC_*), clonados; el toque pasa al original escondido.
   Los bloques que salen de la pantalla siguen en la página, escondidos (.reac-fuera), y las filas nuevas tocan el original. */
(function () {
  if (window.__reacTP) return; window.__reacTP = true;
  const H = document.documentElement, P = () => H.getAttribute('data-reac') || '';
  const BARRA = () => P() === 'mes-en-barra';
  const QUIETO = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
  const $i = id => document.getElementById(id);
  let antes = null; // la pestaña del render anterior: la barra crece solo al ENTRAR a Tu plata

  // ---------------------------------------------------------------- la fila «Lo básico» con su barra
  function filaBasico(po) {
    const fila = po.querySelector(':scope > button.row-btn[data-action="ess"]'), bc = $i('bgCard');
    if (!fila || !bc || fila.querySelector('.reac-ess')) return;
    const B = bgState(); if (!B.card) return;
    // sin nada anotado (X = Y) la fila queda como hoy: una barra vacía sin rótulo no dice nada y el monto ya está a la derecha
    if (money(B.X) === money(B.M)) return;
    const caja = document.createElement('span'); caja.className = 'reac-ess';
    const bar = bc.querySelector('.bar.bg-big'); if (bar) { const b = bar.cloneNode(true); b.classList.add('reac-ess-bar'); caja.appendChild(b); }
    // «₡X · te quedan de ₡Y»: con X = Y no se dice nada (el monto ya está a la derecha); con X ≠ Y la frase entera de la app (bg_left_of);
    // pasado, el número con signo y «te pasaste de» (como shBgGroup arma el suyo)
    let txt = '';
    if (B.X < 0) txt = `<strong>${pfSigned(B.X)}</strong> ${t('bg_over_of', { amount: money(B.M) })}`;
    else txt = t('bg_left_of', { left: money(B.X), amount: money(B.M) });
    if (txt) { const s = document.createElement('small'); s.className = 'reac-ess-t'; s.innerHTML = txt; caja.appendChild(s); }
    fila.appendChild(caja); // un renglón propio, de lado a lado de la fila (hasta el monto): la frase cabe en una línea
    fila.classList.add('reac-ess-fila');
    const ajusta = () => { const a = fila.querySelector('.amt'), n = fila.querySelector('.name'); if (!a || !n) return; const w = a.getBoundingClientRect().right - n.getBoundingClientRect().left; if (w > 0) caja.style.setProperty('--reac-ess-w', w.toFixed(1) + 'px'); };
    ajusta(); requestAnimationFrame(ajusta);
  }

  // ---------------------------------------------------------------- la barra del mes (propuesta arriesgada)
  const COLORES = { ess: 'var(--accent)', debt: 'var(--ring-2)', fund: 'var(--green)', yr: 'var(--g-dorado)', G: 'var(--g-rosado)', left: 'var(--apricot)' };
  // «Una barra con tonos» (idea de Wil, 14 nov 05:10Z; data-reac="mes-en-barra" con data-reac-tonos="1"): un solo color en cuatro brillos; lo que te queda es la parte vacía
  const mix = n => 'color-mix(in srgb, var(--accent) ' + n + '%, var(--cr-track))';
  const TONOS = { ess: 'var(--accent)', debt: mix(64), fund: mix(40), yr: mix(22), G: mix(22), left: 'var(--cr-track)' };
  const COLOR = new Proxy({}, { get: (_, k) => (H.dataset.reacTonos === '1' ? TONOS : COLORES)[k] });
  function tipo(b) {
    const a = b.dataset.action, sc = b.dataset.scroll;
    if (a === 'ess') return 'ess';
    if (a === 'month' || a === 'budget' || a === 'pays') return 'debt';
    if (sc === 'fundProg') return 'fund';
    if (sc === 'yearlyCard') return 'yr';
    if (b.id === 'bgMore') return 'G';
    return null;
  }
  function barraMes(po, entra) {
    if (!(S.essentials > 0)) return;
    const p = monthParts(), BS = bgState(), LN = leftNow();
    const filas = [...po.querySelectorAll(':scope > button.row-btn')];
    const hay = {}; filas.forEach(b => { const k = tipo(b); if (k) hay[k] = (hay[k] || []).concat(b); });
    const monto = { ess: p.ess, debt: p.debt, fund: p.fund, yr: p.yr, G: hay.G ? BS.G : 0, left: LN > 0 ? LN : 0 };
    const seg = ['ess', 'debt', 'fund', 'yr', 'G', 'left'].filter(k => monto[k] > 0.5 && (k === 'left' || hay[k]));
    if (!seg.length) return;
    // puntos: cada fila con segmento lleva el punto de su color (las filas son la leyenda)
    po.classList.add('reac-leyenda');
    filas.forEach(b => { const k = tipo(b); if (!k || !seg.includes(k) || b.querySelector('.reac-dot')) return; const d = document.createElement('span'); d.className = 'reac-dot'; d.setAttribute('aria-hidden', 'true'); d.style.setProperty('--c', COLOR[k]); b.appendChild(d); });
    const w = document.createElement('div'); w.className = 'reac-mes'; w.setAttribute('aria-hidden', 'true');
    const tira = document.createElement('div'); tira.className = 'reac-tira';
    seg.forEach(k => { const s = document.createElement('i'); s.className = 'reac-seg reac-s-' + k; s.dataset.k = k; s.style.setProperty('--c', COLOR[k]); s.style.flexGrow = String(monto[k]); tira.appendChild(s); });
    w.appendChild(tira);
    const capa = document.createElement('div'); capa.className = 'reac-toques';
    seg.forEach(k => { if (k === 'left') return; const b = document.createElement('button'); b.type = 'button'; b.tabIndex = -1; b.className = 'reac-toque'; b.dataset.k = k; capa.appendChild(b); });
    w.appendChild(capa);
    const eb = po.querySelector(':scope > .eyebrow'); (eb ? eb.after(w) : po.prepend(w));
    w.__fila = k => (hay[k] || [])[0];
    toques(w);
    if (entra && !QUIETO()) { w.classList.add('reac-crece'); setTimeout(() => w.classList.remove('reac-crece'), 700); }
  }
  // zona de toque: 44 de alto siempre; de ancho, 44 cuando cabe. Cada zona contiene el centro de su segmento (tocar el segmento
  // lleva a SU fila); dentro de eso, las chicas toman espacio de las vecinas grandes. Las zonas no pasan del centro de «lo que te queda», que no se toca.
  function toques(w) {
    const tira = w.querySelector('.reac-tira'), capa = w.querySelector('.reac-toques'); if (!tira || !capa) return;
    const R0 = tira.getBoundingClientRect(), x0 = R0.left;
    const segs = [...tira.children].filter(s => s.dataset.k !== 'left'), bs = [...capa.children];
    if (!segs.length) return;
    const c = segs.map(s => { const q = s.getBoundingClientRect(); return q.left - x0 + q.width / 2; });
    const lf = tira.querySelector('.reac-s-left'), fin = lf ? (q => q.left - x0 + q.width / 2)(lf.getBoundingClientRect()) : R0.width;
    const n = segs.length, b = [0];
    for (let i = 0; i < n - 1; i++) { const r1 = segs[i].getBoundingClientRect().right - x0, l2 = segs[i + 1].getBoundingClientRect().left - x0; b.push((r1 + l2) / 2); }
    b.push(fin);
    const ancho = i => b[i + 1] - b[i];
    // primero: anchos seguidos (las chicas suben a 44, las grandes ceden en proporción); si así cada zona tiene el centro de su segmento, se usa
    { const nat = segs.map((_, i) => b[i + 1] - b[i]), quiere = nat.map(x => Math.max(44, x)), sobra = quiere.reduce((u, x) => u + x, 0) - fin;
      const grandes = quiere.map(x => Math.max(0, x - 44)), g = grandes.reduce((u, x) => u + x, 0);
      if (sobra <= g) { const a = quiere.map((x, i) => x - (sobra > 0 && g > 0 ? grandes[i] * sobra / g : 0)); const bb = [0]; a.forEach(x => bb.push(bb[bb.length - 1] + x));
        if (c.every((cc, i) => cc > bb[i] && cc < bb[i + 1])) { bs.forEach((x, i) => { x.style.left = bb[i].toFixed(1) + 'px'; x.style.width = a[i].toFixed(1) + 'px'; }); return; } } }
    for (let vuelta = 0; vuelta < 12; vuelta++) for (let i = 0; i < n; i++) {
      let falta = 44 - ancho(i); if (falta <= 0) continue;
      if (i > 0) { const lim = Math.max(c[i - 1] + 1, b[i - 1] + 44), puede = Math.max(0, b[i] - lim), m = Math.min(puede, falta); b[i] -= m; falta -= m; }
      if (falta > 0 && i < n - 1) { const lim = Math.min(c[i + 1] - 1, b[i + 2] - 44), puede = Math.max(0, lim - b[i + 1]), m = Math.min(puede, falta); b[i + 1] += m; falta -= m; }
    }
    bs.forEach((x, i) => { x.style.left = b[i].toFixed(1) + 'px'; x.style.width = ancho(i).toFixed(1) + 'px'; });
  }
  addEventListener('resize', () => document.querySelectorAll('.reac-mes').forEach(toques));

  // ---------------------------------------------------------------- «El mes en escalones» (tercera propuesta, 14 nov; data-reac="escalones")
  // La raya que separa las filas de «Tu mes» pasa a ser una barra del ancho de lo que te llega. «Te llega al mes» va llena. Cada fila pinta
  // SU pedazo, empezando donde terminó la fila de arriba (de izquierda a derecha). Lo que queda sin pintar a la derecha de la última es lo que
  // te queda (el número de arriba). No es una barra de avance: ningún pedazo, salvo el primero, empieza en el borde.
  // No escribe cifras ni frases. Los anchos salen de monthParts(), bgState().G y leftNow(). Una fila partida en dos por la app («Pagado ✓» y
  // «Por pagar»; «Apartado ✓» y «Por apartar») reparte el pedazo de su tipo según los dos montos que la app ya pintó; si no suman el total
  // del tipo, el pedazo entero va en la segunda. Si la suma de los pedazos no da lo que te llega menos leftNow(), no se dibuja nada y avisa.
  function escalones(po, entra) {
    const p = monthParts(), BS = bgState(), LN = leftNow();
    if (!(p.inc > 0) || po.querySelector('.reac-q')) return;
    const filas = [...po.querySelectorAll(':scope > button.row-btn')].filter(b => !b.classList.contains('reac-fuera'));
    const num = b => { const a = b.querySelector('.amt'); const d = a ? a.textContent.replace(/[^\d]/g, '') : ''; return d ? +d : NaN; };
    const grupos = []; let llega = null;
    filas.forEach((b, i) => { const k = tipo(b); if (!k) { if (i === 0) llega = b; return; } const g = grupos.find(x => x.k === k); if (g) g.bs.push(b); else grupos.push({ k, bs: [b], m: k === 'G' ? BS.G : (p[k] || 0) }); });
    // «Barritas simples» (idea de Wil, 14 nov 05:08Z; data-reac="barritas"): cada barrita empieza en cero y mide la parte de lo que te llega que se va en esa fila.
    // Con data-reac-pct="1" lleva el porcentaje escrito a la derecha (Wil eligió «Barritas con porcentaje» el 14 nov 07:01:52Z). La barrita sí topa en el ancho del riel.
    const simple = P() === 'barritas', conPct = simple && H.dataset.reacPct === '1';
    const pasos = []; let q = 0;
    grupos.forEach(g => { let partes = g.bs.map(() => 0); partes[partes.length - 1] = g.m;
      if (g.bs.length > 1) { const ns = g.bs.map(num); if (ns.every(n => n >= 0) && Math.abs(ns.reduce((a, n) => a + n, 0) - g.m) <= 1) partes = ns; }
      g.bs.forEach((b, j) => { const a = q; q += partes[j]; pasos.push(simple ? { b, de: 0, a: partes[j] } : { b, de: a, a: q }); }); });
    if (Math.abs(p.inc - q - LN) > 0.5) { console.error('reac escalones: los pedazos (' + q + ') no dan lo que te llega menos leftNow (' + (p.inc - LN) + ')'); return; }
    po.classList.add('reac-escalones');
    const todos = (llega ? [{ b: llega, de: 0, a: p.inc }] : []).concat(pasos), paso = Math.min(110, 360 / Math.max(1, todos.length - 1)); // el último pedazo arranca a los 480 ms como mucho: todo termina antes de 0,9 s
    todos.forEach((x, i) => {
      // voto de Wil, 14 nov 09:06:10Z («Sin barrita y sin porcentaje»): una fila que no pinta monto no lleva barrita ni porcentaje
      if (conPct && !/\d/.test((x.b.querySelector('.amt') || {}).textContent || '')) { x.b.classList.add('reac-q-nada'); return; }
      const s = document.createElement('span'); s.className = 'reac-q'; s.setAttribute('aria-hidden', 'true');
      const de = Math.min(1, x.de / p.inc), a = Math.min(1, x.a / p.inc); s.dataset.de = de.toFixed(5); s.dataset.a = a.toFixed(5);
      if (a - de > 0) { const r = document.createElement('i'); r.className = 'reac-q-r'; r.style.left = (de * 100).toFixed(3) + '%'; r.style.width = ((a - de) * 100).toFixed(3) + '%';
        if (entra && !QUIETO()) { r.style.transform = 'scaleX(0)'; r.style.transition = 'transform 420ms cubic-bezier(.2,.7,.2,1) ' + Math.round(120 + i * paso) + 'ms'; requestAnimationFrame(() => requestAnimationFrame(() => { r.style.transform = 'scaleX(1)'; })); }
        s.appendChild(r); }
      x.b.appendChild(s);
      // con la frase «Te quedan ₡X de ₡Y» la barra va entre el nombre y la frase: así se lee con «Lo básico −₡800,000» y no con lo que te queda de lo básico
      const fr = x.b.querySelector('.reac-ess small.reac-ess-t');
      if (fr) { x.b.classList.add('reac-q-sobre'); s.style.bottom = Math.round(x.b.offsetHeight - fr.offsetTop + 9) + 'px'; }
      if (conPct) { const pc = document.createElement('b'); pc.className = 'reac-pct'; // votos de Wil, 14 nov: 07:39:47Z «El porcentaje real» (sin tope en 100), 07:39:08Z «<1 %» para una fila con plata que redondea a 0, y 07:42:12Z la forma «<1 % y 36 %».
        // Cuenta con enteros (mitad hacia arriba): 145,000 de 1,000,000 es 15 %, no 14.
        const mto = Math.round(x.a - x.de), ent = Math.floor((200 * mto + p.inc) / (2 * p.inc)); pc.textContent = (mto > 0 && ent === 0 ? '<1' : ent) + (S.lang === 'en' ? '%' : ' %'); /* voto de Wil, 14 nov 09:08:50Z: en inglés sin espacio */ s.classList.add('reac-q-corta'); pc.style.bottom = ((parseFloat(s.style.bottom) || 0) - 6) + 'px';
        // para el lector de pantalla: el porcentaje se lee después del monto y antes de la frase «Te quedan…» (va con position:absolute; a la vista no cambia nada)
        const blo = fr ? fr.closest('.reac-ess') : null; if (blo && blo.parentElement === x.b) x.b.insertBefore(pc, blo); else x.b.appendChild(pc);
        const wpc = pc.getBoundingClientRect().width; if (wpc > 44.5) s.style.right = Math.ceil(wpc + 8) + 'px'; } }); // «1000 %» o más: el riel de esa fila se acorta para dejar 8 px
    // Rótulo de la columna (voto de Wil, 14 nov 09:05:20Z: «Con rótulo "% de lo que te llega"»). TEXTO NUEVO: en construcción va al diccionario en ES y EN.
    if (conPct) { const eb = po.querySelector(':scope > .eyebrow'); // en construcción: el rótulo va como hermano del título, no dentro, para que el lector de pantalla no lea «Tu mes% de lo que te llega» de corrido
      if (eb && !eb.querySelector('.reac-rot')) { eb.classList.add('reac-eb-rot'); const r = document.createElement('span'); r.className = 'reac-rot'; r.textContent = (typeof S !== 'undefined' && S.lang === 'en') ? '% of your income' : '% de lo que te llega'; eb.appendChild(r); } }
  }

  // ---------------------------------------------------------------- la pantalla
  function run() {
    if (!P()) return;
    const enTab = typeof tab !== 'undefined' && tab === 'savings', entra = antes !== 'savings';
    antes = typeof tab !== 'undefined' ? tab : null;
    if (!enTab) return;
    // voto de Wil, 14 nov 09:08:48Z («"No alcanza por" antes del número»): cuando no alcanza, «No alcanza por» va en el lugar de «Lo que te queda este mes.» y el rótulo chico de abajo no sale. Ningún texto nuevo (mn_short).
    if (P() === 'barritas') { const fj = document.querySelector('.cr-franja'), ld = fj && fj.querySelector(':scope > p.lead'), eb2 = fj && fj.querySelector('#moneyCard .eyebrow');
      if (ld && eb2) { const corto = eb2.textContent.trim() === t('mn_short'); if (corto) { ld.textContent = t('mn_short'); eb2.classList.add('reac-oculto'); } } } // render() rehace la franja cada vez: no hace falta restaurar. En construcción: es la misma rama de la plantilla que hoy elige mn_short.
    const po = $i('payOrder'); if (!po) return;
    const bc = $i('bgCard'); if (bc) { bc.classList.add('reac-fuera'); const pe = bc.nextElementSibling; if (pe && pe.classList.contains('pf-paste')) pe.classList.add('reac-fuera'); }
    const yc = $i('yearlyCard'); if (yc && S.yearly.length) yc.classList.add('reac-fuera'); // sin gastos del año no hay fila en «Tu mes»: el bloque se queda (es la única entrada)
    const tot = $i('mnTot'); if (tot) tot.classList.add('reac-fuera');
    filaBasico(po);
    if (BARRA()) barraMes(po, entra);
    if (P() === 'escalones' || P() === 'barritas') escalones(po, entra);
  }
  (window.__v8runs = window.__v8runs || []).push(run);

  // ---------------------------------------------------------------- la hoja de «Lo básico» con el PRO (clonando los nodos ya pintados de #bgCard)
  function fila(src, nombre, debajo, monto, cls, abajo) {
    return `<button class="row-btn ${cls || ''}" data-reac-src="${src}"><div class="name">${nombre}${debajo || ''}</div><div class="amt">${monto}</div><span class="chev" aria-hidden="true">›</span>${abajo ? `<span class="reac-sub">${abajo}</span>` : ''}</button>`;
  }
  function hojaBasico() {
    const bc = $i('bgCard'); if (!bc) return false;
    const B = bgState();
    let h = `<h3>${t('bg_title')}</h3>`;
    const hint = bc.querySelector('.bg-hint');
    if (BARRA() && B.ok) {
      const tot = B.grp.reduce((u, g) => u + g.a, 0);
      if (tot > 0) h += `<div class="reac-mes reac-mes-g" aria-hidden="true"><div class="reac-tira">${B.grp.filter(g => g.a > 0).map(g => `<i class="reac-seg${g.s > g.a ? ' reac-pasado' : ''}" data-g="${g.id}" style="--c:var(--g-${g.c});flex-grow:${g.a}"></i>`).join('')}</div><div class="reac-toques">${B.grp.filter(g => g.a > 0).map(g => `<button type="button" tabindex="-1" class="reac-toque" data-reac-src="#bgC_${g.id}"></button>`).join('')}</div></div>`;
    }
    if (hint) h += hint.outerHTML;
    let filas = '';
    bc.querySelectorAll('.bg-caj > button.cajita').forEach(c => {
      const k = c.cloneNode(true), eb = k.querySelector('.eyebrow'), num = k.querySelector('.num'), sub = k.querySelector('.sub');
      const bar = sub ? sub.querySelector('.bg-b') : null; if (bar) bar.remove();
      const gid = c.dataset.g, g = gid ? B.grp.find(x => x.id === gid) : null;
      let debajo = '';
      if (bar) debajo += bar.outerHTML;
      // regla nueva para el voto de Wil: «de ₡X» solo cuando es distinto de lo que le queda
      const subTxt = sub ? sub.innerHTML.trim() : '';
      const igual = g && g.a > 0 && money(g.r) === money(g.a);
      if (subTxt && !igual) debajo += `<small>${subTxt}</small>`;
      filas += fila('#' + c.id, `<span class="reac-gn">${eb ? eb.innerHTML : ''}</span>`, '', num ? num.innerHTML : '', gid ? 'reac-g' : 'reac-edit', debajo);
    });
    ['#bgOther', '#bgAll'].forEach(sel => { const o = bc.querySelector(sel); if (!o) return; const k = o.cloneNode(true); k.removeAttribute('id'); k.removeAttribute('data-action'); k.setAttribute('data-reac-src', sel); filas += k.outerHTML; });
    if (filas) h += `<div class="reac-rows">${filas}</div>`;
    const dz = bc.querySelector('.doors'); if (dz) { const k = dz.cloneNode(true); k.querySelectorAll('[data-action]').forEach(b => { b.setAttribute('data-reac-src', '#bgCard .doors [data-action="' + b.dataset.action + '"]'); b.removeAttribute('data-action'); }); h += k.outerHTML; }
    openSheet(h, { k: 'reacbg', f: hojaBasico });
    $i('sheetBody').querySelectorAll('.reac-mes').forEach(w => requestAnimationFrame(() => toques(w)));
    return true;
  }

  // ---------------------------------------------------------------- lo que se agrega a hojas de la app que ya existen
  function agregarEnHoja() {
    if (!P()) return;
    const body = $i('sheetBody'); if (!body || !$i('sheet').classList.contains('open')) return;
    const k = typeof SHCUR !== 'undefined' && SHCUR ? SHCUR.k : null;
    // «Gastos del año» (shYrList): arriba, lo de apartar al mes; abajo, «+ Agregar un gasto del año» (el botón de #yearlyCard, que se esconde)
    if (k === 'yrlist' && !body.querySelector('.reac-yr')) {
      const yc = $i('yearlyCard'); if (!yc) return;
      const h3 = body.querySelector('h3'), caj = yc.querySelector('#yearlyCaj'), h2 = yc.querySelector('h2'), add = yc.querySelector('button.add');
      const top = document.createElement('div'); top.className = 'reac-yr';
      if (h2) { const p = document.createElement('p'); p.className = 'hint'; p.textContent = h2.textContent; top.appendChild(p); }
      if (caj) { const c = caj.cloneNode(true); c.removeAttribute('id'); top.appendChild(c); }
      if (h3) h3.after(top);
      if (add) { const b = add.cloneNode(true); b.removeAttribute('data-action'); b.removeAttribute('data-id'); b.setAttribute('data-reac-src', '#yearlyCard button.add'); b.classList.add('reac-yr-add'); body.appendChild(b); }
    }
    // «Lo básico» sin el PRO (shEss): «Lo que anotaste ›» de #bgCard, que se esconde, va debajo de la frase
    if ((k == null) && body.querySelector('#eEss') && !body.querySelector('.reac-all')) {
      const o = document.querySelector('#bgCard #bgAll'); if (!o) return;
      const c = o.cloneNode(true); c.removeAttribute('id'); c.removeAttribute('data-action'); c.setAttribute('data-reac-src', '#bgCard #bgAll'); c.classList.add('reac-all');
      const w = document.createElement('div'); w.className = 'reac-rows reac-all-w'; const eb = document.querySelector('#bgCard > .eyebrow'); if (eb) { const e = eb.cloneNode(true); w.appendChild(e); } w.appendChild(c);
      const b = body.querySelector('p.body'); (b ? b.after(w) : body.querySelector('h3').after(w));
    }
  }
  const mo = new MutationObserver(() => agregarEnHoja());
  const arrancar = () => { const b = $i('sheetBody'); if (b) mo.observe(b, { childList: true }); else setTimeout(arrancar, 200); };
  arrancar();

  // ---------------------------------------------------------------- los toques
  document.addEventListener('click', ev => {
    if (!P()) return;
    const el = ev.target.closest ? ev.target.closest('[data-reac-src],.reac-toque,[data-action="ess"],[data-action="bg-go"],[data-scroll="yearlyCard"],[data-scroll="bgCard"]') : null;
    if (!el) return;
    const para = () => { ev.preventDefault(); ev.stopPropagation(); ev.stopImmediatePropagation(); };
    if (el.matches('.reac-toque') && !el.dataset.reacSrc) { // un segmento de la barra del mes: lo mismo que su fila
      const w = el.closest('.reac-mes'), f = w && w.__fila ? w.__fila(el.dataset.k) : null; para(); if (f) f.click(); return;
    }
    if (el.dataset.reacSrc) { const o = document.querySelector(el.dataset.reacSrc); para(); if (o) o.click(); return; }
    if ((el.dataset.action === 'ess' || el.dataset.action === 'bg-go' || el.dataset.scroll === 'bgCard') && typeof pfReady === 'function' && pfReady()) {
      // hoy: bgGo() lleva a #bgCard dentro de Tu plata; aquí #bgCard ya no se ve, así que abre la hoja con sus nodos
      para(); if (typeof tourI === 'number' && tourI >= 0) endTour(); hojaBasico(); return;
    }
    if (el.dataset.scroll === 'yearlyCard' && S.yearly.length) { para(); if (typeof tourI === 'number' && tourI >= 0) endTour(); if (sheetOpen()) closeSheet(true); shYrList(); return; }
  }, true);
  window.__reac = { hojaBasico, run };
})();
