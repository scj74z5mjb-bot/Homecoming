/* spec 6v8.1 fila 31 (PASE fila 31, P045) · Deudas, «El camino a casa». Port de la maqueta aprobada (tanda5/reacomodo-deudas/reac.js,
   la parte «camino», con lo que Wil votó el 14 nov 03:06Z: orden de «Tu lista» y plegado). No escribe cifras: mueve (o copia) los nodos que la app
   ya dibujó. Frases: plan_split_h y wz5_month_l de la app, y dos claves nuevas: rc_month_amt («Este mes {amt}», el texto que se ve no
   cambia; antes eran dos pedazos) y rc_see_other («Ver las otras {n}», aprobada).
   · paradas en el orden de «Tu lista» de Progreso (tlData().live: la que termina antes, primero); las que ya están en ₡0, arriba;
   · la resaltada es la de moreTo() (la que nombraba «Lo de más va a»); puede no ser la primera;
   · con más de 5 vivas, plegado: hasta la resaltada y las dos que siguen (mínimo tres); una sola por guardar no se pliega;
   · plan que no termina (sin #planOrder): sin línea, sin resaltada, sin orden nuevo, sin marca, sin plegar; sin deudas: como antes;
   · el «?» de Deudas, paso 2, ilumina el camino (antes #planOrder, que ahora solo dice «Terminás…»);
   · K101: en la línea chica el «·» va pegado a lo de antes; si lo que sigue baja de renglón, el «·» no se ve (no queda colgando al final). */
(function(){
  if (typeof render !== 'function') return;
  try { Object.assign(I18N.es, { rc_month_amt: 'Este mes {amt}', rc_see_other: 'Ver las otras {n}' });
        Object.assign(I18N.en, { rc_month_amt: 'This month {amt}', rc_see_other: 'See the other {n}' }); } catch (e) {}
  const q = (s, r) => (r || document).querySelector(s), qa = (s, r) => [...(r || document).querySelectorAll(s)];
  const fuera = n => { if (n) n.classList.add('rc-fuera'); };
  const idDe = f => f.dataset.id || ((q('[data-id]', f) || {}).dataset || {}).id;
  let tabAntes = null, abierto = false;

  // «Pagás ₡520,000 al mes: ₡84,500 más que tus pagos…» sale solo con recibo (#planSum: plan que termina) y lo de más > 0; los avisos se quedan
  function sinRepetidos(pc){
    const sum = q('#planSum', pc); if (!sum) return;
    fuera(q('.brk-row.tot', sum));
    const extra = Math.round(S.budget - mins());
    const p = q('#planHead>p.body', pc); if (p && extra > 0 && !q('.warn', p)) fuera(p);
  }
  // K101: la línea chica ya viene en pedazos enteros (span.pt de 13-partes-enteras.js, cada uno con su «·» pegado al final). El «·» final de cada
  // pedazo va en su span (el texto no cambia: 13-partes-enteras.js lo compara); si el pedazo que sigue baja de renglón, ese «·» no se ve
  function pegarPuntos(el){
    qa('span.pt:not(.rc-este-mes)', el).forEach(pt => { if (q('.rc-sep', pt)) return; const tn = [...pt.childNodes].reverse().find(n => n.nodeType === 3 && n.nodeValue.trim());
      if (!tn || !/·$/.test(tn.nodeValue)) return; const sp = document.createElement('span'); sp.className = 'rc-sep'; sp.textContent = '·'; tn.nodeValue = tn.nodeValue.slice(0, -1); tn.after(sp); });
  }
  function sepFin(sm){ qa('.rc-sep', sm).forEach(sp => { sp.classList.remove('rc-sep-fin'); const pt = sp.closest('span.pt'); let x = pt && pt.nextSibling;
    while (x && !(x.nodeType === 1 || (x.nodeType === 3 && x.nodeValue.trim()))) x = x.nextSibling; if (!x) return;
    const r = document.createRange(); if (x.nodeType === 3) { const i = x.nodeValue.search(/\S/); r.setStart(x, i); r.setEnd(x, i + 1); } else r.selectNodeContents(x);
    const a = sp.getBoundingClientRect(), c = r.getClientRects()[0] || r.getBoundingClientRect(); if (c && c.top > a.top + a.height / 2) sp.classList.add('rc-sep-fin'); }); }

  function camino(v){
    const pc = q('#planCard', v), dl = q('#dList', v), blk = q('#debtsBlk', v); if (!pc || !dl || !blk || pc.dataset.rc) return;
    if (!dl.children.length) { pc.dataset.rc = 'vacio'; return; } // sin deudas: como antes
    pc.dataset.rc = 'camino'; pc.classList.add('rc-camino');
    sinRepetidos(pc);
    // 1 · las paradas
    const porId = {}; [...dl.children].forEach(f => { const id = idDe(f); if (id) porId[id] = f; });
    const hayFin = !!q('#planOrder', pc);
    let ord = []; if (hayFin) { try { ord = tlData().live.map(x => x.d.id); } catch (e) {} }
    const ceros = S.debts.filter(d => !(d.balance > .005)).map(d => d.id);
    const ids = [...ceros, ...ord, ...Object.keys(porId)].filter((id, i, a) => porId[id] && a.indexOf(id) === i);
    ids.forEach(id => dl.appendChild(porId[id]));
    // 2 · lo que va este mes a cada una: la línea de su fila de «Cuánto va a cada deuda este mes», copiada tal cual (el bloque queda en la página,
    //     escondido, con sus filas enteras: las pruebas viejas lo siguen leyendo y nada cambia en lo que se ve)
    const sp = q('#splitCard', v);
    ids.forEach(id => {
      const f = porId[id], rb = f.matches('.row-btn') ? f : q('.row-btn', f); if (!rb) return;
      const d = S.debts.find(z => z.id === id);
      const x = sp && q('.wz-row[data-id="' + CSS.escape(id) + '"]', sp);
      if (x) {
        const nm = q('.name', rb), sm = q('small', nm), sm2 = q('small', x) && q('small', x).cloneNode(true), st = q('strong', x) && q('strong', x).cloneNode(true);
        if (sm && sm2) { fuera(sm); sm2.removeAttribute('style'); sm2.classList.add('rc-linea-chica'); nm.appendChild(sm2); }
        if (st && sm2) { // «Este mes ₡140,000 ·» primero: una sola frase del diccionario con la cifra de la fila, copiada
          const s = document.createElement('span'); s.className = 'pt rc-este-mes'; const [a, b] = t('rc_month_amt', { amt: '\u0001' }).split('\u0001');
          // spec 6v8.71 (K132): sin nada después (la deuda de la bienvenida sin día y sin lo de más: payWord vacío y sin día), sin « ·» suelto
          const nada = window.__v8PuntoSuelto !== false && !sm2.textContent.trim();
          const pt = document.createElement('span'); pt.className = 'rc-pt'; pt.textContent = ' ·';
          if (nada) { s.append(a || '', st, b || ''); sm2.prepend(s); } else { s.append(a || '', st, b || '', pt); sm2.prepend(s, ' '); } }
        if (d && !q('.sw-pay', f) && d.balance > .005) rb.classList.add('rc-pagada'); // pagada este mes: lo dice su línea
      }
      if (d && !(d.balance > .005)) rb.classList.add('rc-cero');
      const nm0 = q('.name', rb); if (nm0 && !q('.rc-nombre', nm0)) { const w = document.createElement('span'); w.className = 'rc-nombre'; [...nm0.childNodes].filter(n => n.nodeType === 3).forEach(n => w.appendChild(n)); nm0.prepend(w); }
      const dot = q('.ring-dot', rb); if (dot && d) dot.style.setProperty('--rc-c', ringColor(d));
    });
    if (sp) fuera(sp);
    // 3 · la parada que recibe lo de más
    const po = q('#planOrder', pc);
    let va = []; if (po && q('strong', po)) { try { va = moreTo(S.debts, S.budget, S.method).map(i => S.debts[i].id); } catch (e) {} }
    let ultima = -1; ids.forEach((id, k) => { if (va.includes(id)) { ultima = k; const f = porId[id]; (f.matches('.row-btn') ? f : q('.row-btn', f)).classList.add('rc-va'); } });
    ids.forEach((id, k) => { const f = porId[id]; f.classList.add('rc-parada'); f.style.setProperty('--i', k); if (ceros.includes(id)) f.classList.add('rc-llena'); });
    plegar(dl, ids, ceros, ultima, hayFin);
    // 4 · el bloque: encabezado, camino, fin
    const ruta = document.createElement('div'); ruta.className = 'rc-ruta'; ruta.style.setProperty('--n', ids.length);
    q('#planHead', pc).after(ruta); ruta.appendChild(dl);
    const cuo = q('.cuo-blk', blk); if (cuo) ruta.appendChild(cuo);
    // spec 6v8.72 (K133, Wil 24 nov 17:12:42Z «Los dos son errores»): una sola compra a cuotas va en .cuo-blk, sin punto del camino. Su nombre era
    // texto suelto en la columna de 28 px del punto («Ref» / «ri») y la línea chica salía corrida: el nombre va en .rc-nombre y la fila sin esa columna
    if (cuo && window.__v8CuoNombre !== false) qa('.row-btn', cuo).forEach(rb => { const nm = q('.name', rb); if (!nm || q('.ring-dot', rb)) return; rb.classList.add('rc-cuo');
      if (!q('.rc-nombre', nm)) { const w = document.createElement('span'); w.className = 'rc-nombre'; [...nm.childNodes].filter(n => n.nodeType === 3).forEach(n => w.appendChild(n)); nm.prepend(w); } });
    const hint = q('#swHint', blk); if (hint) ruta.before(hint);
    if (po) { // «Lo de más va a X.» sale (lo dice la parada resaltada); «Terminás todo en unos N meses.» se queda junto a la marca
      const st = q('strong', po);
      if (st) { let n = po.firstChild; const ocultos = []; while (n && n !== st) { ocultos.push(n); n = n.nextSibling; } ocultos.push(st);
        const sig = st.nextSibling;
        if (sig && sig.nodeType === 3) { const m = sig.nodeValue.match(/^\.\s*/); if (m) { sig.splitText(m[0].length); ocultos.push(sig); } }
        const w = document.createElement('span'); w.className = 'rc-fuera rc-va-a'; po.insertBefore(w, po.firstChild); ocultos.forEach(o => w.appendChild(o)); }
      const fin = document.createElement('div'); fin.className = 'rc-fin'; const m = document.createElement('i'); m.className = 'rc-marca'; m.setAttribute('aria-hidden', 'true');
      fin.append(m, po); ruta.appendChild(fin);
    } else ruta.classList.add('rc-sin-fin');
    // 5 · debajo: las acciones y «+ Agregar una deuda»
    const acc = document.createElement('section'); acc.className = 'card rc-acciones';
    qa(':scope>.btnrow', pc).forEach(b => acc.appendChild(b));
    const add = q('.add', blk); if (add) { const r = document.createElement('div'); r.className = 'btnrow rc-add'; r.appendChild(add); acc.appendChild(r); }
    pc.after(acc);
    fuera(blk);
    apilar();
    if (tabAntes !== 'debts') ruta.classList.add('rc-anima'); // movimiento: solo al entrar a la pestaña
  }

  function plegar(dl, ids, ceros, ultima, hayFin){
    if (!hayFin || abierto) return;
    const vivas = ids.filter(id => !ceros.includes(id)); if (vivas.length <= 5) return;
    const k0 = ids.indexOf(vivas[0]), hasta = Math.max(k0 + 2, ultima + 2), ocultas = ids.slice(hasta + 1); if (ocultas.length < 2) return;
    qa('.rc-parada', dl).forEach(f => { if (ocultas.includes(idDe(f))) f.classList.add('rc-plegada'); });
    const b = document.createElement('button'); b.type = 'button'; b.className = 'rc-parada rc-pliegue';
    const tx = document.createElement('span'); tx.textContent = t('rc_see_other', { n: ocultas.length });
    const pts = document.createElement('i'); pts.className = 'rc-puntos'; pts.setAttribute('aria-hidden', 'true');
    const ch = document.createElement('i'); ch.className = 'rc-abajo'; ch.setAttribute('aria-hidden', 'true');
    b.append(pts, tx, ch);
    b.addEventListener('click', () => { abierto = true; qa('.rc-plegada', dl).forEach(f => f.classList.remove('rc-plegada')); b.remove(); apilar(); });
    dl.appendChild(b);
  }
  // un nombre con una palabra más ancha que su columna, o de más de 3 renglones: el saldo baja; la línea chica que no cabe en un renglón:
  // «Este mes ₡X» queda solo arriba y lo demás baja entero
  function renglones(){ qa('#view .rc-ruta small.rc-linea-chica').forEach(sm => { sm.classList.remove('rc-dos'); if (q('.rc-este-mes', sm) && sm.getBoundingClientRect().height > 18 + 1) sm.classList.add('rc-dos'); pegarPuntos(sm); sepFin(sm); }); }
  function apilar(){ renglones(); qa('#view .rc-ruta .row-btn').forEach(rb => { rb.classList.remove('rc-apilada'); const n = q('.rc-nombre', rb); if (n && (n.scrollWidth > n.clientWidth + 1 || n.getBoundingClientRect().height > 3 * 24 + 1)) rb.classList.add('rc-apilada'); }); }
  addEventListener('resize', () => { if (q('#view .rc-ruta')) apilar(); });
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(() => { if (q('#view .rc-ruta')) apilar(); });

  // el «?» de Deudas, paso 2: el camino
  if (typeof TIPS === 'object' && typeof TIPS.debts === 'function') {
    const orig = TIPS.debts;
    TIPS.debts = function(){ const r = orig.apply(this, arguments); return Array.isArray(r) && document.querySelector('#view .rc-ruta') ? r.map(p => p && p.sel === '#planOrder' ? Object.assign({}, p, { sel: '#view .rc-ruta' }) : p) : r; };
  }

  // El recorrido de Deudas (hallado en la revisión de tourtest, 14 nov): la página de Deudas con el camino es más corta que la de antes. Al pasar
  // al paso siguiente se quita la etiqueta del monto (41 px) y la página encoge con el candado puesto; al tocar «Listo» la página saltaba 41 px.
  // Si al quitar una etiqueta la página queda más abajo de lo que se puede bajar, se pone el relleno de abajo del recorrido (el mismo de tourFit:
  // padBase), y tourPadTrim lo quita sin mover la página. Las pruebas lo apagan con window.__v8TourPad = false.
  if (typeof tourUnmark === 'function' && typeof pgY === 'function' && typeof pgH === 'function') {
    const um = tourUnmark;
    window.__v8TourPad = true;
    tourUnmark = function () {
      const r = um.apply(this, arguments);
      try {
        const v = q('#view'), falta = typeof tourI === 'number' && tourI >= 0 && window.__v8TourPad ? pgY() - (pgH() - innerHeight) : 0;
        if (v && falta > .5) { const pb = parseFloat(getComputedStyle(v).paddingBottom) || 0; if (!v.style.paddingBottom) v.dataset.padBase = pb; v.style.paddingBottom = Math.ceil(pb + falta) + 'px'; }
      } catch (e) {}
      return r;
    };
  }

  function run(){
    const v = q('#view'), t0 = typeof tab !== 'undefined' ? tab : null;
    if (v && t0 === 'debts' && !document.body.classList.contains('onb-mode')) { try { camino(v); } catch (e) { setTimeout(() => { throw e; }); } }
    if (t0 !== 'debts') abierto = false;
    tabAntes = t0;
  }
  (window.__v8runs = window.__v8runs || []).push(run);
  new MutationObserver(() => { const pc = q('#view #planCard'); if (pc && !pc.dataset.rc) run(); }).observe(document.body, { childList: true, subtree: true });
  run();
})();
