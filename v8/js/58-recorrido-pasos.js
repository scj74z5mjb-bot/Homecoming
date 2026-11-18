/* spec 6v8.29 (fila 39; Wil 16 nov, tarjetas de 23:06:29Z, 23:07:26Z, 23:08:06Z y 23:08:07Z): el recorrido «con Anotar». Sale de la maqueta de Diseño
   (semana-16nov/recorrido/maqueta/rehecho.js) con lo que DECISIONES.md §5 pide para la app.
   (1) Hoy, 5 pasos: «Anotar» de la barra es el 4.º, antes de «Tu plan está en Deudas». Título an_door; frase rec_an_b, o rec_ann_b si la hoja
       «¿Qué querés anotar?» no trae «Anotar un gasto» (la misma condición de 11-anotar.js: bgState().card).
   (2) Tu plata, 3 pasos: «Tu mes» con rec_mn2p_b o rec_mn2_b (la que lleva el ✓, con la condición de antes, 70-Q1), y al final el mismo «Anotar».
   (3) El del PRO, 1 paso: la fila «Lo básico» de «Tu mes», con el puntito; frase rec_pro_b. Sin grupos guardados no hay recorrido.
   (4) Sin el globo «Esto pagás / al mes» (ct_debts1_tag) en «Tu plan»: el renglón de al lado ya dice «al mes, a tus deudas».
   (5) Lo iluminado responde: el toque de «Anotar» (11-anotar.js) y el de «Lo básico» (52-tu-plata.js) ponen tourLit (tourLitV8); una fila de
       «¿Qué querés anotar?» que lleva a otra pestaña deja visto el recorrido que venía del paso «Anotar» (rec39Fila), y al cerrar la hoja que abrió
       salen los consejos de esa pestaña (tourBack).
   (6) (arreglo del 17 nov, regla 10 de la capa 59) «Tu ahorro de emergencia» de Progreso dice qué parte suya no se puede cortar (keep): la barrita con
       sus marcas y los botones «Agregué» y «Usé», que es lo que su frase nombra. Si el bloque no cabe, el marco se corta por arriba y no por abajo.
       También dice cuál es su monto (monto: la cifra del ahorro): si hay que cortar, el corte lo deja adentro cuando cabe (Wil, 17 nov 20:33:57Z).
   window.__v8Rec39 = false apaga esta capa y la 59 (pruebas: MUTANTE=1). __v8Rec39Sordo, __v8Rec39NoFila y __v8Rec39SinConsejos apagan un toque cada uno. */
(function(){
  if (typeof TIPS !== 'object' || typeof tourBack !== 'function' || typeof tourMark !== 'function') return;
  window.__v8Rec39 = true;
  const on = () => window.__v8Rec39 !== false;
  try {
    Object.assign(I18N.es, {
      rec_an_b: 'Lo que pagás, ahorrás o gastás se anota aquí.',
      rec_ann_b: 'Lo que pagás o ahorrás se anota aquí.',
      rec_mn2p_b: 'Lo que te llega y lo que sale cada mes.',
      rec_mn2_b: 'Lo que te llega y lo que sale cada mes. El ✓ aparece solo cuando anotás el pago o lo que apartaste.',
      rec_pro_b: 'Tus grupos están en «Lo básico». Tocá para verlos y anotar un gasto.' });
    Object.assign(I18N.en, {
      rec_an_b: 'What you pay, save or spend gets logged here.',
      rec_ann_b: 'What you pay or save gets logged here.',
      rec_mn2p_b: 'What comes in and what goes out each month.',
      rec_mn2_b: 'What comes in and what goes out each month. The ✓ appears only when you record the payment or what you set aside.',
      rec_pro_b: 'Your groups are in “Essentials”. Tap to see them and log an expense.' });
  } catch (e) {}

  const ANOTAR = '#nav [data-lg-anotar]';
  const hayGasto = () => { try { return typeof bgState === 'function' && !!bgState().card; } catch (e) { return false; } };
  const pasoAnotar = () => ({ sel: ANOTAR, t: 'an_door', b: hayGasto() ? 'rec_an_b' : 'rec_ann_b', anotar: true });
  const O = { today: TIPS.today, savings: TIPS.savings, pro: TIPS.pro, progress: TIPS.progress };
  TIPS.today = function () { const L = O.today.apply(this, arguments); if (!on()) return L;
    const k = L.findIndex(x => x && x.t === 'ct_today4_t'); return k < 0 ? L.concat([pasoAnotar()]) : L.slice(0, k).concat([pasoAnotar()], L.slice(k)); };
  TIPS.savings = function () { const L = O.savings.apply(this, arguments); if (!on()) return L;
    return L.map(x => x && x.t === 'ct_mn2_t' ? Object.assign({}, x, { b: x.b === 'ct_mn2p_b' ? 'rec_mn2p_b' : 'rec_mn2_b' }) : x).concat([pasoAnotar()]); };
  if (typeof O.progress === 'function') TIPS.progress = function () { const L = O.progress.apply(this, arguments); if (!on()) return L;
    return L.map(x => x && x.t === 'ct_prog_fd_t' ? Object.assign({}, x, { keep: '.fundbar,.fundmarks,[data-action=fund]', monto: '.big' }) : x); };
  TIPS.pro = function () { const L = O.pro.apply(this, arguments); if (!on() || !L.length) return L;
    const f = '#view #payOrder .row-btn[data-action="ess"]'; return [{ sel: f, tap: f, t: 'pro_t1_t', b: 'rec_pro_b', responde: true }]; };

  // (4) el globo: tourMark lo pone (forma D); aquí se quita y el número vuelve a su tamaño (tourMark lo achicaba para que el globo cupiera)
  const mk = tourMark;
  tourMark = function () { const r = mk.apply(this, arguments); if (!on() || document.documentElement.dataset.rec39off === 'globo') return r;
    document.querySelectorAll('#view .tour-tag').forEach(g => { const m = g.previousElementSibling; g.remove(); if (m && m.classList.contains('tour-mark')) m.style.fontSize = ''; });
    return r; };

  // (5) el toque de lo iluminado: 11-anotar.js y 52-tu-plata.js lo llaman antes de abrir su hoja. Cuenta como «hice lo que pide la tarjeta» (6l A, F2):
  // endTour (que corre al abrir la hoja) guarda el paso que sigue y la hoja, al cerrarse, vuelve ahí; si era el último, queda visto
  let pend = null, debe = null;
  window.tourLitV8 = function (el) {
    if (!on() || window.__v8Rec39Sordo || typeof tourI !== 'number' || tourI < 0) return;
    const x = tourL[tourI], e = tourEl(); if (!x || !(x.anotar || x.responde) || !e || !e.contains(el)) return;
    tourLit = { tb: tourTab, i: tourI }; const lit = tourLit; setTimeout(() => { if (tourLit === lit) tourLit = null; }, 0);
    pend = x.anotar && tourI + 1 < tourL.length ? { tb: tourTab, i: tourI + 1 } : null;
  };
  // una fila de «¿Qué querés anotar?» tocada después del paso «Anotar»: si lleva a otra pestaña, ese recorrido queda visto (como tocar la pestaña que
  // pide el último paso) y no queda un paso guardado colgado. La llama ir() de 11-anotar.js con la pestaña de la fila, antes de cambiar de pestaña
  window.rec39Fila = function (dest) {
    if (!on() || window.__v8Rec39NoFila || !pend) return;
    const p = pend; pend = null;
    const k = tipKey(p.tb), s = S.tourStep; if (tourI >= 0 || !s || s.t !== k || s.i !== p.i || dest === tourTabOf(p.tb)) return;
    if (p.tb === 'today') { S.toured = true; S.tips = {}; } else { S.tips = S.tips || {}; S.tips[k] = true; }
    delete S.tourStep; tourAfter = null; debe = dest; save();
  };
  // los consejos de la pestaña de destino: la app los pide al entrar (tipsMaybe) y no insiste si hay una hoja abierta; aquí siempre la hay (la que abrió la fila).
  // Al cerrarla (tourBack corre en cada cierre) se piden otra vez
  const tb0 = tourBack;
  tourBack = function () { const r = tb0.apply(this, arguments);
    if (debe && !window.__v8Rec39SinConsejos) { const d = debe; setTimeout(() => { if (debe !== d) return; if (tab !== d) { debe = null; return; } if (sheetOpen() || askOpen()) return; debe = null; tipsMaybe(); }, 450); }
    return r; };
})();
