/* spec 6v8.1 fila 35 (PASE fila 35, P045) · Tu plata: «Barritas con porcentaje», sobre la base «Una sola cuenta». Port de la maqueta
   votada (tanda5/reacomodo-tu-plata/reac.js: run(), filaBasico(), escalones() con simple y conPct, hojaBasico(), agregarEnHoja() y los
   toques; reac.css). Va siempre, sin data-reac. Con los cuatro votos del 14 nov (spec fila 35, punto 4: rótulo, fila sin monto, «No alcanza por»,
   inglés sin espacio). Cada mitad de una fila partida se redondea sola (no se vota: matemática congelada).
   · Salen de la pantalla (escondidos, .tp-fuera; las filas nuevas tocan los originales): #bgCard (y el botón de pegar de debajo), #yearlyCard
     si hay gastos del año, y la fila «Lo que te queda» (#mnTot).
   · Cada monto sale de los datos, con las funciones que la app usa para esa misma fila (monthParts, mpSplit, fundLog, bgState); si lo que te
     llega menos las filas no da leftNow(), no se pinta ninguna barrita y avisa en la consola.
   · El porcentaje: Math.floor((200 × monto + ingreso) ÷ (2 × ingreso)), con enteros (la mitad hacia arriba); «<1 %» con plata y entero 0;
     sin tope en 100 (la barrita sí topa en su riel). */
(function(){
  if (typeof render !== 'function' || typeof monthParts !== 'function' || typeof bgState !== 'function' || typeof leftNow !== 'function') return;
  try {
    // spec 6v8.1 fila 35, punto 4 (votos de Wil, 14 nov): a) el rótulo de la columna (09:05:20Z); d) en inglés sin espacio (09:08:50Z)
    Object.assign(I18N.es, { tp_pct: '{pct} %', tp_pct_lt1: '<1 %', tp_rot: '% de lo que te llega' });
    Object.assign(I18N.en, { tp_pct: '{pct}%', tp_pct_lt1: '<1%', tp_rot: '% of your income' });
  } catch (e) {}

  const $i = id => document.getElementById(id);
  const QUIETO = () => window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  let antes = null;   // la pestaña del render anterior: las barritas crecen solo al ENTRAR a Tu plata

  // el porcentaje de la fila (votos de Wil, 14 nov 07:39:08Z, 07:39:47Z y 07:42:12Z)
  function pct(monto, inc){
    const m = Math.max(0, Math.round(monto)), n = Math.floor((200 * m + inc) / (2 * inc));
    return m > 0 && n === 0 ? t('tp_pct_lt1') : t('tp_pct', { pct: n });
  }
  window.TP_PCT = pct;   // lo leen las pruebas

  function tipo(b){
    const a = b.dataset.action, sc = b.dataset.scroll;
    if (a === 'settings' && b.dataset.f === 'sSal') return 'inc';
    if (a === 'ess') return 'ess';
    if (a === 'month' || a === 'budget' || a === 'pays') return 'debt';
    if (sc === 'fundProg') return 'fund';
    if (sc === 'yearlyCard') return 'yr';
    if (b.id === 'bgMore') return 'G';
    return null;
  }

  // la fila «Lo básico»: la frase de lo que te queda de lo básico, solo con un gasto anotado (Wil, 14 nov 07:25:58Z)
  function filaBasico(po){
    const fila = po.querySelector(':scope > button.row-btn[data-action="ess"]');
    if (!fila || fila.querySelector('.tp-ess')) return;
    const B = bgState(); if (!B.card) return;
    if (money(B.X) === money(B.M)) return;   // sin gasto anotado: la fila como hoy
    const caja = document.createElement('span'); caja.className = 'tp-ess';
    const s = document.createElement('small'); s.className = 'tp-ess-t';
    s.innerHTML = B.X < 0 ? `<strong>${pfSigned(B.X)}</strong> ${t('bg_over_of', { amount: money(B.M) })}` : t('bg_left_of', { left: money(B.X), amount: money(B.M) });
    caja.appendChild(s); fila.appendChild(caja); fila.classList.add('tp-ess-fila');
    const ajusta = () => { const a = fila.querySelector('.amt'), n = fila.querySelector('.name'); if (!a || !n) return; const w = a.getBoundingClientRect().right - n.getBoundingClientRect().left; if (w > 0) caja.style.setProperty('--tp-ess-w', w.toFixed(1) + 'px'); };
    ajusta(); requestAnimationFrame(ajusta);
  }

  // lo pagado y lo apartado de las filas partidas, de los datos (moneyTop hace la misma cuenta para pintarlas)
  function partida(k, total){
    if (k === 'debt') { const mp = monthPayments(); const p = Math.round(mpSplit(mp).paid); return [p, total - p]; }
    if (k === 'fund') { const since = localISO(paydays().last), a = fundLog().filter(x => x.amount > 0 && x.date >= since).reduce((u, x) => u + x.amount, 0), r = Math.round(Math.min(a, total)); return [r, total - r]; }
    return null;
  }

  function barritas(po, entra){
    const p = monthParts(), inc = p.inc;
    if (!(inc > 0) || po.querySelector('.tp-q')) return;
    const BS = bgState(), LN = leftNow();
    const filas = [...po.querySelectorAll(':scope > button.row-btn')];
    const monto = { ess: p.ess, debt: p.debt, fund: p.fund, yr: p.yr, G: Math.round(BS.G || 0) };
    const grupos = []; let llega = null;
    filas.forEach(b => { const k = tipo(b); if (!k) return; if (k === 'inc') { llega = b; return; } const g = grupos.find(x => x.k === k); if (g) g.bs.push(b); else grupos.push({ k, bs: [b] }); });
    const pasos = []; let q = 0;
    for (const g of grupos) {
      let partes = g.bs.map(() => 0); partes[partes.length - 1] = monto[g.k] || 0;
      if (g.bs.length === 2) { const pr = partida(g.k, monto[g.k] || 0); if (pr) partes = pr; }
      g.bs.forEach((b, j) => { q += partes[j]; pasos.push({ b, m: partes[j] }); });
    }
    if (Math.abs(inc - q - LN) > 0.5) { console.error('Tu plata, barritas: las filas (' + q + ') no dan lo que te llega menos lo que te queda (' + (inc - LN) + ')'); return; }
    po.classList.add('tp-barras');
    const todos = (llega ? [{ b: llega, m: inc }] : []).concat(pasos), paso = Math.min(110, 360 / Math.max(1, todos.length - 1));   // el último arranca a los 480 ms como mucho: todo termina antes de 0,9 s
    const mover = entra && !QUIETO();
    todos.forEach((x, i) => {
      // punto 4 b (Wil, 14 nov 09:06:10Z, «Sin barrita y sin porcentaje»): una fila que no pinta monto no lleva barrita ni porcentaje
      if (!/\d/.test((x.b.querySelector('.amt') || {}).textContent || '')) { x.b.classList.add('tp-q-nada'); return; }
      const s = document.createElement('span'); s.className = 'tp-q'; s.setAttribute('aria-hidden', 'true');
      const a = Math.min(1, Math.max(0, x.m) / inc); s.dataset.a = a.toFixed(5);
      if (a > 0) { const r = document.createElement('i'); r.className = 'tp-q-r'; r.style.width = (a * 100).toFixed(3) + '%';
        if (mover) { r.style.transform = 'scaleX(0)'; r.style.transition = 'transform 420ms cubic-bezier(.2,.7,.2,1) ' + Math.round(120 + i * paso) + 'ms'; requestAnimationFrame(() => requestAnimationFrame(() => { r.style.transform = 'scaleX(1)'; })); }
        s.appendChild(r); }
      x.b.appendChild(s);
      // con la frase de lo básico, la barrita va entre el nombre y la frase
      const fr = x.b.querySelector('.tp-ess small.tp-ess-t');
      if (fr) { x.b.classList.add('tp-q-sobre'); s.style.bottom = Math.round(x.b.offsetHeight - fr.offsetTop + 9) + 'px'; }
      const pc = document.createElement('b'); pc.className = 'tp-pct'; pc.textContent = pct(x.m, inc); pc.dataset.m = String(Math.round(x.m));
      pc.style.bottom = ((parseFloat(s.style.bottom) || 0) - 6) + 'px';
      // para el lector de pantalla: después del monto y antes de la frase (va con position:absolute; a la vista no cambia nada)
      const blo = fr ? fr.closest('.tp-ess') : null; if (blo && blo.parentElement === x.b) x.b.insertBefore(pc, blo); else x.b.appendChild(pc);
      // «1000 %» o más mide más que los 44 px del lugar: el riel de esa fila se acorta para dejar 8 px (como la maqueta, reac.js, 08:44Z)
      const wpc = pc.getBoundingClientRect().width; if (wpc > 44.5) s.style.right = Math.ceil(wpc + 8) + 'px';
    });
    // punto 4 a (Wil, 14 nov 09:05:20Z): el rótulo de la columna, en el renglón de «Tu mes», a la derecha. Hermano del título (no dentro),
    // para que el lector de pantalla lea «Tu mes» y después «% de lo que te llega»; con la letra del título, alineado a su renglón
    const eb = po.querySelector(':scope > .eyebrow');
    if (eb && !po.querySelector(':scope > .tp-rot')) {
      const r = document.createElement('span'); r.className = 'tp-rot'; r.textContent = t('tp_rot'); eb.after(r);
      const ce = getComputedStyle(eb); ['fontFamily', 'fontSize', 'fontWeight', 'lineHeight', 'letterSpacing', 'textTransform', 'color'].forEach(k => { r.style[k] = ce[k]; });
      r.style.top = (eb.offsetTop + parseFloat(ce.paddingTop || 0)) + 'px';
      // alineado con la columna de porcentajes: su borde derecho es el de los porcentajes (las filas no llegan al borde de #payOrder)
      const pc0 = po.querySelector('.tp-pct'); if (pc0) { const pr = po.getBoundingClientRect().right - (parseFloat(getComputedStyle(po).borderRightWidth) || 0); r.style.right = Math.max(0, pr - pc0.getBoundingClientRect().right).toFixed(1) + 'px'; }
    }
  }

  function run(){
    const enTab = typeof tab !== 'undefined' && tab === 'savings', entra = antes !== 'savings';
    antes = typeof tab !== 'undefined' ? tab : null;
    if (!enTab) return;
    // punto 4 c (Wil, 14 nov 09:08:48Z, «"No alcanza por" antes del número»): cuando no alcanza, «No alcanza por» (mn_short) va en el lugar de
    // «Lo que te queda este mes.» y el renglón de debajo del número no sale. Ningún texto nuevo. render() rehace la franja cada vez
    { const fj = document.querySelector('.cr-franja'), ld = fj && fj.querySelector(':scope > p.lead'), eb2 = fj && fj.querySelector('#moneyCard .eyebrow');
      if (ld && eb2 && eb2.textContent.trim() === t('mn_short')) { ld.textContent = t('mn_short'); eb2.classList.add('tp-oculto'); } }
    const po = $i('payOrder'); if (!po) return;
    // el bloque de los grupos no se ve. Antes se destapaba durante el recorrido del PRO; desde la fila 39 (spec 6v8.29) ese recorrido es un paso en la fila
    // «Lo básico» y nada escondido se enseña. Con la capa 58 apagada (pruebas: MUTANTE=1) vuelve lo de antes
    const tourPro = tourTb === 'pro' && window.__v8Rec39 === false;
    const bc = $i('bgCard'); if (bc) { bc.classList.toggle('tp-fuera', !tourPro); const pe = bc.nextElementSibling; if (pe && pe.classList.contains('pf-paste')) pe.classList.toggle('tp-fuera', !tourPro); }
    // sin gastos del año el bloque se queda: es la única entrada. Tampoco se esconde si «Tu mes» no trae su fila (todos pagados este mes, sin «al mes»)
    const yc = $i('yearlyCard'); if (yc) yc.classList.toggle('tp-fuera', !!S.yearly.length && !!po.querySelector(':scope > .row-btn[data-scroll="yearlyCard"]'));
    // la fila «Lo que te queda» no se ve. Antes se destapaba en el paso «Tu mes» («…es lo que te queda»); desde la fila 39 (spec 6v8.29) la frase es otra
    // (rec_mn2p_b o rec_mn2_b) y nada escondido se enseña. Con la capa 58 apagada vuelve lo de antes
    const tot = $i('mnTot'); if (tot) tot.classList.toggle('tp-fuera', !(tourTb === 'savings' && window.__v8Rec39 === false));
    filaBasico(po);
    barritas(po, entra);
  }
  const correr = () => { try { run(); } catch (e) { setTimeout(() => { throw e; }); } };
  let tourTb = '';
  if (typeof startTour === 'function' && typeof endTour === 'function') {
    const st = startTour, et = endTour;
    startTour = function(tb){ tourTb = tb === 'pro' || tb === 'savings' ? tb : ''; return st.apply(this, arguments); };
    endTour = function(){ const r = et.apply(this, arguments); if (tourTb) { tourTb = ''; correr(); } return r; };
  }
  // al cambiar el ancho de la pantalla (girar el teléfono, pantalla dividida) la frase de lo básico, las barritas y los porcentajes se miden otra vez
  let rzTp = 0;
  addEventListener('resize', () => { cancelAnimationFrame(rzTp); rzTp = requestAnimationFrame(() => { try {
    if (typeof tab === 'undefined' || tab !== 'savings') return; const po = $i('payOrder'); if (!po) return;
    po.querySelectorAll('.tp-q,.tp-pct,.tp-ess,.tp-rot').forEach(e => e.remove()); po.querySelectorAll('.tp-q-sobre,.tp-ess-fila,.tp-q-nada').forEach(e => e.classList.remove('tp-q-sobre', 'tp-ess-fila', 'tp-q-nada')); po.classList.remove('tp-barras');
    filaBasico(po); barritas(po, false); } catch (e) { setTimeout(() => { throw e; }); } }); });
  (window.__v8runs = window.__v8runs || []).push(correr);   // 06-render-al-momento.js lo corre al terminar render()

  // ---- la hoja de «Lo básico» con el PRO: copia de los nodos ya pintados de #bgCard; cada toque pasa al original escondido
  function fila(src, nombre, monto, cls, abajo){
    return `<button class="row-btn ${cls || ''}" data-tp-src="${src}"><div class="name">${nombre}</div><div class="amt">${monto}</div><span class="chev" aria-hidden="true">›</span>${abajo ? `<span class="tp-sub">${abajo}</span>` : ''}</button>`;
  }
  function hojaBasico(){
    const bc = $i('bgCard'); if (!bc) return false;
    const B = bgState();
    let h = `<h3>${t('bg_title')}</h3>`;
    const hint = bc.querySelector('.bg-hint'); if (hint) h += hint.outerHTML;
    let filas = '';
    bc.querySelectorAll('.bg-caj > button.cajita').forEach(c => {
      const k = c.cloneNode(true), eb = k.querySelector('.eyebrow'), num = k.querySelector('.num'), sub = k.querySelector('.sub');
      const bar = sub ? sub.querySelector('.bg-b') : null; if (bar) bar.remove();
      const gid = c.dataset.g, g = gid ? B.grp.find(x => x.id === gid) : null;
      let debajo = bar ? bar.outerHTML : '';
      const subTxt = sub ? sub.innerHTML.trim() : '';
      const igual = g && g.a > 0 && money(g.r) === money(g.a);   // «de ₡X» solo cuando es distinto de lo que le queda
      if (subTxt && !igual) debajo += `<small>${subTxt}</small>`;
      filas += fila('#' + c.id, `<span class="tp-gn">${eb ? eb.innerHTML : ''}</span>`, num ? num.innerHTML : '', gid ? 'tp-g' : 'tp-edit', debajo);
    });
    ['#bgOther', '#bgAll'].forEach(sel => { if (sel === '#bgAll' && typeof window.__v8Otros178Filas === 'function') { const dos = window.__v8Otros178Filas(); if (dos) { filas += dos; return; } } /* 6v8.60: «De lo básico» y «Otros» (capa 88) */ const o = bc.querySelector(sel); if (!o) return; const k = o.cloneNode(true); k.removeAttribute('id'); k.removeAttribute('data-action'); k.setAttribute('data-tp-src', sel); filas += k.outerHTML; });
    if (filas) h += `<div class="tp-rows">${filas}</div>`;
    const dz = bc.querySelector('.doors'); if (dz) { const k = dz.cloneNode(true); k.querySelectorAll('[data-action]').forEach(b => { b.setAttribute('data-tp-src', '#bgCard .doors [data-action="' + b.dataset.action + '"]'); b.removeAttribute('data-action'); }); h += k.outerHTML; }
    openSheet(h, { k: 'tpbg', f: hojaBasico });
    return true;
  }

  // ---- lo que se agrega a hojas de la app que ya existen
  function agregarEnHoja(){
    const body = $i('sheetBody'), sh = $i('sheet'); if (!body || !sh || !sh.classList.contains('open')) return;
    const k = typeof SHCUR !== 'undefined' && SHCUR ? SHCUR.k : null;
    // «Gastos del año» (shYrList): arriba, lo de apartar al mes; abajo, «+ Agregar un gasto del año» (el botón de #yearlyCard, que se esconde)
    if (k === 'yrlist' && !body.querySelector('.tp-yr')) {
      const yc = $i('yearlyCard'); if (!yc) return;
      const h3 = body.querySelector('h3'), caj = yc.querySelector('#yearlyCaj'), h2 = yc.querySelector('h2'), add = yc.querySelector('button.add');
      const top = document.createElement('div'); top.className = 'tp-yr';
      if (h2) { const pp = document.createElement('p'); pp.className = 'hint'; pp.textContent = h2.textContent; top.appendChild(pp); }
      if (caj) { const c = caj.cloneNode(true); c.removeAttribute('id'); top.appendChild(c); }
      if (h3) h3.after(top);
      if (add) { const b = add.cloneNode(true); b.removeAttribute('data-action'); b.removeAttribute('data-id'); b.setAttribute('data-tp-src', '#yearlyCard button.add'); b.classList.add('tp-yr-add'); body.appendChild(b); }
    }
    // «Lo básico» sin el PRO (shEss): «Lo que anotaste ›» de #bgCard, que se esconde, va debajo de la frase
    if (k == null && body.querySelector('#eEss') && !body.querySelector('.tp-all')) {
      const o = document.querySelector('#bgCard #bgAll'); if (!o) return;
      const c = o.cloneNode(true); c.removeAttribute('id'); c.removeAttribute('data-action'); c.setAttribute('data-tp-src', '#bgCard #bgAll'); c.classList.add('tp-all');
      const w = document.createElement('div'); w.className = 'tp-rows tp-all-w'; const eb = document.querySelector('#bgCard > .eyebrow'); if (eb) w.appendChild(eb.cloneNode(true)); w.appendChild(c);
      const b = body.querySelector('p.body'); (b ? b.after(w) : body.querySelector('h3').after(w));
    }
  }
  const mo = new MutationObserver(() => { try { agregarEnHoja(); } catch (e) { setTimeout(() => { throw e; }); } });
  const arrancar = () => { const b = $i('sheetBody'); if (b) mo.observe(b, { childList: true }); else setTimeout(arrancar, 200); };
  arrancar();

  // ---- los toques (en captura, antes del manejador de la app)
  document.addEventListener('click', ev => {
    const el = ev.target.closest ? ev.target.closest('[data-tp-src],[data-action="ess"],[data-action="bg-go"],[data-scroll="yearlyCard"],[data-scroll="bgCard"]') : null;
    if (!el) return;
    const para = () => { ev.preventDefault(); ev.stopPropagation(); ev.stopImmediatePropagation(); };
    if (el.dataset.tpSrc) { const o = document.querySelector(el.dataset.tpSrc); para(); if (o) o.click(); return; }
    if ((el.dataset.action === 'ess' || el.dataset.action === 'bg-go' || el.dataset.scroll === 'bgCard') && typeof pfReady === 'function' && pfReady()) {
      // la app baja a #bgCard dentro de Tu plata (bgGo); aquí #bgCard ya no se ve: abre la hoja con sus nodos
      para(); if (typeof tourLitV8 === 'function') tourLitV8(el); /* spec 6v8.29: la fila «Lo básico» iluminada (el del PRO) cuenta como hecha */ if (typeof tourI === 'number' && tourI >= 0) endTour(); if (tab !== 'savings') { tab = 'savings'; render(); } hojaBasico(); return;
    }
    // sin el PRO listo, «Otros» y «Lo que te pasaste» (data-scroll=bgCard) bajaban a #bgCard, que ya no se ve: abren la hoja de lo básico de la app (shEss, con «Lo que anotaste ›»)
    if (el.dataset.scroll === 'bgCard' && typeof shEss === 'function') { para(); if (typeof tourI === 'number' && tourI >= 0) endTour(); if (tab !== 'savings') { tab = 'savings'; render(); } shEss(); return; }
    // «Gastos del año» abre su lista, salvo en Tu plata con el bloque a la vista (sin la fila en «Tu mes» el bloque se queda y la app baja a él)
    const ycv = $i('yearlyCard'), ycVe = tab === 'savings' && ycv && !ycv.classList.contains('tp-fuera');
    if (el.dataset.scroll === 'yearlyCard' && S.yearly.length && !ycVe) { para(); if (typeof tourI === 'number' && tourI >= 0) endTour(); if (sheetOpen()) closeSheet(true); if (tab !== 'savings') { tab = 'savings'; render(); } shYrList(); return; }
  }, true);
  window.__tuPlata = { hojaBasico, run };
  correr();
})();
