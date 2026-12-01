/* Tanda 5 · reacomodo de «Revisar mi plan paso a paso» (Armá tu plan) · maqueta (14 nov 2026). Se inyecta encima de la v8 real.
   No escribe cifras: mueve nodos que la app ya dibujó. Las frases que pone salen del diccionario: t('wz5_k_debts') o t('wz5_k_debt_one'), t('add_debt'), t('r_change'), t('wz_back_plan') (en la pregunta del ahorro y en el formulario de una deuda abierta desde el resumen), t('tour_done'), t('wz_save_edit'), t('f_fundm'), y la pregunta t('set_leave_q') con t('set_leave') y t('set_stay').
   Corrección del 14 nov 08:00Z (segunda revisión): el atrás del teléfono en «El plan primero» (navLevels y navBackOne envueltos), foto() que no cuenta un campo vacío como cambio, y «Volver a tu plan» en el formulario de la deuda.
   También: «Seguir aquí» vuelve a dibujar el resumen; foto() cuenta la respuesta a «¿A qué deuda fue?» y esa pantalla no lleva «+ Agregar una deuda»; con un plan que no termina o con todas las deudas en cero la capa no actúa;
   lo abierto desde el resumen no dice «Paso N de 4 · …»; elegir camino arranca con el camino del borrador; dos toques seguidos a «Listo» no dan error.
   <html data-reac="deudas-primero"> → «Tus deudas primero»: los mismos pasos; en el paso 1, al revisar, la lista de deudas va primero y el formulario vacío queda detrás de «+ Agregar una deuda».
   <html data-reac="plan-primero">   → «El plan primero»: al revisar, se abre en el resumen (paso 5); cada parte se cambia desde ahí y vuelve ahí.
   Sin data-reac: la v8 de hoy, intacta. «Revisar» = Armá tu plan abierto con un plan ya hecho (S.planDone) y al menos una deuda anotada. */
(function () {
  const H = document.documentElement, q = (s, r) => (r || document).querySelector(s), qa = (s, r) => [...(r || document).querySelectorAll(s)];
  const P = () => H.dataset.reac;
  const hayWiz = () => typeof wiz !== 'undefined' && wiz && Array.isArray(wiz.debts);
  const revisa = () => hayWiz() && wiz.debts.length > 0 && typeof S !== 'undefined' && S.planDone === true;
  const boton = (cls, txt, fn) => { const b = document.createElement('button'); b.type = 'button'; b.className = cls; b.textContent = txt; b.addEventListener('click', fn); return b; };

  // ---------- «Tus deudas primero» (y el paso 1 de «El plan primero» cuando se entra a ver las deudas)
  function lista(sec) {
    if (!revisa() || wiz.step !== 1 || wiz.edit != null || wiz.ret === 5 || sec.dataset.rv) return; // solo al revisar: la primera vez el paso 1 queda como hoy
    const wl = q('.wz-list', sec), h1 = q('h1', sec), sig = q('[data-action=wiz-next]', sec); if (!wl || !h1 || !sig) return;
    sec.dataset.rv = 'lista'; sec.classList.add('rv-lista');
    const titulo = h1.textContent, nd = wiz.debts.length; h1.textContent = nd === 1 ? t('wz5_k_debt_one') : t('wz5_k_debts', { n: nd }); // «3 deudas»: la frase del resumen. «Tus deudas» ya está en el renglón de arriba («Paso 1 de 4 · Tus deudas»)
    // «Tarjeta · ₡620,000» pasa a nombre a la izquierda y saldo a la derecha: el mismo texto, partido en dos
    qa('.wz-ed', wl).forEach(b => { const sp = q('span', b); if (!sp || q('.rv-n', sp)) return; const tx = sp.textContent, i = tx.lastIndexOf(' · '); if (i < 0) return;
      const n = document.createElement('span'), m = document.createElement('span'), pt = document.createElement('span'); n.className = 'rv-n'; n.textContent = tx.slice(0, i); pt.className = 'rv-pt'; pt.textContent = ' · '; m.className = 'rv-m'; m.textContent = tx.slice(i + 3); sp.textContent = ''; sp.append(n, pt, m); });
    sig.classList.add('rv-principal'); sig.classList.remove('soft', 'onb-2nd'); // con el formulario guardado, «Ya anoté todas» es el botón de la pantalla
    const add = boton('add rv-add', '+ ' + t('add_debt'), () => { // abre el formulario de siempre, en el mismo lugar
      sec.classList.remove('rv-lista'); sec.classList.add('rv-agrega'); h1.textContent = titulo; sig.classList.remove('rv-principal'); sig.classList.add('soft', 'onb-2nd'); add.remove();
      qa('.wz-ed > span', wl).forEach(sp => { if (q('.rv-n', sp)) sp.textContent = sp.textContent; }); // la fila vuelve a ser un solo texto, como la pinta la app
      const f = q('#wName', sec); if (f) { f.scrollIntoView({ block: 'center', behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' }); } });
    wl.after(add);
  }

  // ---------- «El plan primero»
  // Lo que «Empezar mi plan» guardaría. Un campo que falta y uno en false, null, undefined o '' cuentan igual: el formulario de la app agrega onb:false y aprUnknown:false
  // aunque no se toque nada. Un cambio de verdad (nombre, saldo, tasa, pago, «No la sé» de marcado a sin marcar) sí cuenta. Las llaves van ordenadas.
  const vacio = v => v === false || v == null || v === '';
  const limpio = o => Array.isArray(o) ? o.map(limpio) : o && typeof o === 'object' ? Object.keys(o).sort().reduce((r, k) => { if (!vacio(o[k])) r[k] = limpio(o[k]); return r; }, {}) : o;
  const foto = () => JSON.stringify(limpio([wiz.debts, wiz.budget, wiz.fund, wiz.method, wiz.preTo])); // preTo: la respuesta a «¿A qué deuda fue?», que «Empezar mi plan» también guarda
  const salir = () => { if (!wiz) return;                                  // dos toques seguidos: el segundo ya no tiene de dónde salir
    const ir = () => { wiz = null; render(); };                              // lo mismo que «Ahora no» (wiz-exit)
    wizMore5(true, false);                                                   // como wizBack: lo escrito en «Lo de más» entra aunque el campo siga abierto
    if (!wiz._rvF || wiz._rvF === foto()) { ir(); return; }
    ask(t('set_leave_q'), t('set_leave'), false, t('set_stay')).then(y => { if (y) ir(); else if (wiz) { const y0 = pgY(); wizDir = 'none'; render(); pgTo(y0); } }); }; // con «Seguir aquí» el resumen se dibuja otra vez, en el mismo lugar: si «Lo de más» estaba abierto, lo escrito ya entró y el botón de abajo pasa a «Guardar cambios»
  // // con un cambio sin guardar pregunta «¿Salir sin guardar?» con «Salir» y «Seguir aquí»: la pregunta de Ajustes, sin texto nuevo
  const alResumen = () => { const f = document.getElementById('wFund'); if (wiz.step === 3 && f && String(f.value).trim() !== '') wiz.fund = numK('wFund'); // como wizBack: lo escrito no se bota
    delete wiz._rv3; delete wiz._rv4; wiz.step = 5; wizDir = 'fwd'; render(); };
  function atras(sec, fn) { const b = q('.onb-back', sec); if (!b || b.dataset.rv) return; b.dataset.rv = '1'; b.removeAttribute('data-action'); b.addEventListener('click', fn); }
  // ¿Hay dos caminos para elegir? Se le pregunta a la app: pinta el paso 4, cuenta sus botones y vuelve al resumen en el mismo instante (no llega a verse).
  // Así «Cambiar» de «Empezás por» sale solo cuando hay algo que cambiar. Al construirlo de verdad, el resumen ya tiene ese dato: no hace falta pintar dos veces.
  const llave = () => JSON.stringify([wiz.debts, wiz.budget, wiz.method, wiz.fund]);
  function dosCaminos(sec) {
    if (!wizChoice()) return false;
    if (wiz._rvK === llave()) return wiz._rvV;
    const dir = sec.dataset.dir || 'none'; let n = 0; wiz._rvP = 1;
    try { wiz.step = 4; wizDir = 'none'; render(); n = qa('#view [data-action=wiz-choose]').length; } finally { wiz.step = 5; delete wiz._rvP; }
    wiz._rvK = llave(); wiz._rvV = n > 1; wizDir = dir; render(); // este render corre la capa otra vez (ya con la respuesta) y guarda el borrador sin la marca _rvP
    return wiz._rvV;
  }
  function plan(sec) {
    const st = wiz.step;
    if (st === 0 && revisa() && !wiz._rv0 && !wiz._rvX) {                    // al revisar no pasa por «Vamos paso a paso»
      // Antes de saltar se le pregunta a la app si el resumen va a traer «Empezar mi plan» (o «¿A qué deuda fue?»). Con un plan que no termina o con todas las deudas en cero no lo trae:
      // ahí la capa no actúa (_rvX) y queda el recorrido de hoy, con el borrador tal como estaba. Al construirlo de verdad no hace falta pintar para saberlo.
      const como = JSON.stringify(wiz); let hay = false; wiz._rv0 = 1; wiz._rvP = 1; wiz._rvF = foto(); /* la foto se toma ANTES de pintar el resumen: si la app sube el pago al dibujarlo (pago guardado por debajo de los pagos del mes), eso ya es un cambio y el botón dice «Guardar cambios». Ningún número difiere entre pantallas */
      try { wiz.step = 5; wizDir = 'none'; render(); hay = !!q('#view [data-action=wiz-finish], #view [data-action=wiz-pre]'); } finally { delete wiz._rvP; }
      if (!hay) { wiz = JSON.parse(como); wiz._rvX = 1; }
      wizDir = 'fade'; render(); return; }
    if (wiz._rv0 && st === 1 && wiz.ret === 5 && wiz.edit != null) { const ga = q('[data-action=wiz-add]', sec), vp = t('wz_back_plan'); if (ga && ga.textContent !== vp) ga.textContent = vp; } // una deuda abierta desde el resumen: este botón solo vuelve al resumen, así que dice «Volver a tu plan». «Guardar cambios» queda para el botón del resumen, que es el que guarda
    if (!wiz._rv0) return;                                                   // quien arma su plan por primera vez sigue como hoy
    if (st !== 5 && (wiz.ret === 5 || st === 4 || (st === 3 && wiz._rv3))) { const eb = q('.eyebrow', sec); if (eb) eb.classList.add('rv-fuera'); } // lo que se abre desde el resumen no dice «Paso N de 4 · …»: quien revisa no viene pasando por pasos. No se pone otra frase en su lugar
    if (st === 3 && wiz._rv3) { atras(sec, alResumen); const sg = q('[data-action=wiz-next]', sec), vp = t('wz_back_plan'); if (sg && sg.textContent !== vp) sg.textContent = vp; } // «Volver a tu plan», la frase que la app ya usa cuando se vuelve al resumen
    if (st === 4) { if (wiz._rv3) { alResumen(); return; } atras(sec, alResumen); } // al revisar, elegir camino siempre vuelve al resumen: con «Cambiar» o cuando la elección aparece sola después de cambiar una deuda
    if (st !== 5 || sec.dataset.rv) return;
    const dos = dosCaminos(sec); sec = q('#view > section.wiz'); if (!sec || sec.dataset.rv) return; // la consulta vuelve a pintar el resumen: se sigue con la sección nueva
    if (!wiz._rvF) wiz._rvF = foto();                                        // cómo estaba el plan al abrir el resumen
    delete wiz._rv3; delete wiz._rv4; sec.dataset.rv = 'plan'; sec.classList.add('rv-plan');
    wiz.picked = 1; wiz.pick = wiz.method;                                   // si después se abre elegir camino, la pantalla arranca con el camino de este borrador (la app pone el guardado)
    atras(sec, salir);
    const cambiar = fn => boton('rc-edit rv-cambiar', t('r_change'), fn);
    const em = q('.wz-starts', sec); if (em && dos) { const v = q('.wz-v', em); if (v) v.before(cambiar(() => { wizMore5(true, false); wiz._rv4 = 1; wiz.step = 4; wizDir = 'back'; render(); })); em.classList.add('rv-fila'); }
    const pista = qa('p.hint', sec).find(p => p.textContent === t('wz5_change')); let fu = q('.wz-fund', sec);
    if (!fu && pista) { fu = document.createElement('div'); fu.className = 'wz-card wz-fund'; const k = document.createElement('p'), v = document.createElement('p'); k.className = 'wz-k'; k.textContent = t('f_fundm'); v.className = 'wz-v'; v.textContent = money(0); fu.append(k, v); pista.before(fu); } // sin ahorro la app no pinta la fila: aquí va en ₡0 para poder cambiarlo
    if (fu) { const v = q('.wz-v', fu); if (v) v.before(cambiar(() => { wizMore5(true, false); wiz._rv3 = 1; wiz.step = 3; wizDir = 'back'; render(); }));
      const hint = fu.nextElementSibling; if (hint && hint.matches('p.hint')) hint.classList.add('rv-fuera'); } // «Podés cambiarlo en Deudas.» sale: ahora se cambia aquí
    // el botón de abajo dice lo que hace al revisar: «Listo» si no cambiaste nada (sale); «Guardar cambios» si cambiaste algo (lo mismo que «Empezar mi plan»). Frases que ya existen: tour_done y wz_save_edit
    const fin = q('[data-action=wiz-finish]', sec); if (fin) { if (wiz._rvF === foto()) { fin.classList.add('rv-fuera'); fin.after(boton('btn wide rv-listo', t('tour_done'), salir)); } else fin.textContent = t('wz_save_edit'); }
    const rows = q('.wz-rows', sec); if (rows && !q('[data-action=wiz-pre]', sec)) rows.after(boton('add rv-add', '+ ' + t('add_debt'), () => { wizMore5(true, false); wiz.ret = 5; wiz.ch0 = wizChoice(); wiz.step = 1; wiz.edit = null; wizDir = 'back'; render(); }));
  }

  // ---------- «El plan primero»: el atrás del teléfono (historial)
  // El resumen abierto al revisar es UN nivel. Lo que se abre desde ahí (el ahorro, elegir camino, una deuda, agregar una deuda, cambiar el pago) es un nivel más.
  // El gesto de atrás hace lo mismo que el «‹ Atrás» que se ve: en el resumen, salir (con un cambio sin guardar pregunta «¿Salir sin guardar?» y corta el ciclo de popstate
  // devolviendo false, como hace Ajustes); en el ahorro y en elegir camino, alResumen (guarda lo escrito). La consulta dosCaminos (wiz._rvP) cuenta como el resumen: no deja entradas.
  // navLevels y navBackOne son funciones de la app; navSync y popstate las buscan por nombre al llamar. Al construirlo de verdad esto va dentro de esas dos funciones.
  const enRev = () => P() === 'plan-primero' && hayWiz() && !!wiz._rv0 && !onb();
  const nl0 = window.navLevels, nb0 = window.navBackOne;
  if (typeof nl0 === 'function' && typeof nb0 === 'function') {
    window.navLevels = function () {
      if (!enRev()) return nl0.apply(this, arguments);
      const enResumen = !!wiz._rvP || (wiz.step === 5 && wiz.ret !== 5), abierto = wiz.ret === 5 || wiz.step === 4 || (wiz.step === 3 && !!wiz._rv3);
      if (!enResumen && !abierto) return nl0.apply(this, arguments);         // un paso suelto (sin deudas en el borrador): la cuenta de la app
      const w = wiz; let n; wiz = null; try { n = nl0.apply(this, arguments); } finally { wiz = w; } // la pestaña, la hoja y la pregunta las cuenta la app
      return n + (enResumen ? 1 : 2);
    };
    window.navBackOne = function () {
      if (!enRev() || askOpen() || sheetOpen() || tourI >= 0 || setScr || wiz.ret === 5) return nb0.apply(this, arguments); // una deuda o el formulario abiertos desde el resumen: como la app (wizRet)
      if (wiz.step === 5) { salir(); return askOpen() ? false : undefined; }
      if (wiz.step === 4 || (wiz.step === 3 && wiz._rv3)) { alResumen(); return; }
      return nb0.apply(this, arguments);
    };
  }

  function run() {
    const modo = P(); if (!modo || !hayWiz() || wiz._rvP) return;
    const sec = q('#view > section.wiz'); if (!sec) return;
    try { if (modo === 'deudas-primero') lista(sec); else if (modo === 'plan-primero') plan(sec); } catch (e) { setTimeout(() => { throw e; }); }
  }
  (window.__v8runs = window.__v8runs || []).push(run);
  new MutationObserver(() => { const s = q('#view > section.wiz'); if (s && !s.dataset.rv && P()) run(); }).observe(document.body, { childList: true, subtree: true });
  run();
  try { if (enRev()) navSync(); } catch (e) {} // si la capa se inyecta con el resumen ya abierto (después de recargar), el historial se acomoda a los niveles de arriba; al construirlo de verdad no hace falta
})();
