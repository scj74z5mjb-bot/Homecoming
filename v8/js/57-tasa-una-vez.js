/* spec 6v8.28 (fila 38 d; Wil 16 nov 22:55:46Z, «Una vez arriba y después el paso»): la tasa que no se sabe.
   El primer día, con una deuda con saldo (no compra a cuotas) en tasa supuesta («No la sé» o el 20 % de la bienvenida), sale en Hoy una tarjeta
   de aviso entre la franja y el bloque de las horas: st_rate_b (o apr_note_sh con el 20 %), «Cambiar» (r_change) y «Entendido» (sheet_ok).
   Ese día no sale la nota pequeña (#aprNote). Con «Entendido», o desde el día siguiente, no vuelve; «Revisá una tasa» va de primero en
   «Tus próximos pasos» (después de «under» y «plan»), hasta que se guarde la tasa. Si ese día Hoy ya trae otro aviso, se pasa directo al paso.
   La marca vive en S.tasaUnaVez = { d: el día (AAAA-MM-DD), ok: 1 con «Entendido» }: no en S.nudge, porque cleanNudge() de la base, al abrir la
   app, solo deja sus claves conocidas y la marca se perdía. No está en SH_KEYS (no viaja a la pareja); «Borrar todo» la borra. Sin texto nuevo.
   No sale con los datos de ejemplo, en la bienvenida, en Armá tu plan ni con el recorrido de Hoy (decisión de quien construye, dicha en 6v8.28).
   window.__v8TasaUnaVez = false la apaga (solo pruebas: pruebas/v8/tasaunavez.cjs con MUTANTE=1).
   Revisión de 8b298021 (17 nov): al terminar la bienvenida, onbFinish() pinta Hoy y startTour() lo vuelve a pintar antes de abrir el recorrido
   (tourI todavía es −1), así que la tarjeta salía debajo del recorrido. Ahora el recorrido de Hoy que falta (S.toured en false) también cuenta como
   «recorrido abierto», y al terminarlo («Listo» o «Saltar») Hoy se vuelve a pintar para que la tarjeta salga ahí. window.__v8TasaUnaVezPendiente
   = false apaga solo este arreglo (pruebas: MUTANTE=2); __v8TasaUnaVezSinRedibujar = true, solo el pintar al terminar (MUTANTE=3).
   spec 6v8.33 (Wil 17 nov 05:44:55Z): (4) solo cuenta «No la sé» (aprUnknown): el 20 % de la bienvenida ya no saca la tarjeta
   (window.__v8TasaSoloNoLaSe = false la deja como antes: MUTANTE=4); (5) el recorrido ya no frena la tarjeta: espera solo mientras el recorrido
   está abierto o abriéndose (startTour en curso, o el paso guardado que la app reabre al entrar), y al cerrarse de cualquier forma Hoy se pinta
   otra vez. Un S.toured en falso sin recorrido abierto ya no la esconde. Las reglas 2 y 3 (quitar la tarea, que vuelva cada semana) esperan a Diseño. */
(function () {
  if (typeof stepsList !== 'function' || typeof render !== 'function' || typeof aprAssumed !== 'function' || typeof localISO !== 'function') return;
  window.__v8TasaUnaVez = true;
  const on = () => window.__v8TasaUnaVez !== false;
  const AVISOS = '#cuoCard,#k36Card,#pd30Card,#ypCard,#instCard,#bkCard';
  // la marca, leída con cuidado (un dato roto cuenta como «no hay»)
  const N = () => { const m = S.tasaUnaVez; if (!m || typeof m !== 'object' || Array.isArray(m)) return {};
    const d = typeof isoDay === 'function' ? isoDay(m.d) : (typeof m.d === 'string' && /^\d{4}-\d{2}-\d{2}$/.test(m.d) ? m.d : null);
    return d ? { rate: d, rateOk: m.ok === 1 ? 1 : 0 } : {}; };
  const marcar = o => { const n = Object.assign({}, N(), o); S.tasaUnaVez = n.rateOk ? { d: n.rate, ok: 1 } : { d: n.rate }; save(true); };
  const supuesta = d => (window.__v8TasaSoloNoLaSe === false ? aprAssumed(d) : !!d.aprUnknown);   // 6v8.33 regla 4: solo «No la sé»
  const deuda = () => S.debts.find(d => d.balance > .005 && d.type !== 'cuotas' && supuesta(d)) || null;
  let abriendo = 0;   // startTour() en curso: pinta Hoy antes de que el recorrido esté abierto (tourI todavía es −1)
  const fuera = () => (typeof onb === 'function' && onb()) || (typeof wiz !== 'undefined' && wiz) || S.demo
    || (typeof tourI === 'number' && tourI >= 0) || (!S.toured && S.tourStep && S.tourStep.t === 'today')   // abierto, o el paso guardado que la app reabre al entrar
    || (abriendo > 0 && window.__v8TasaUnaVezPendiente !== false);   // abriéndose (6v8.33 regla 5: ya no espera a que el recorrido se termine)
  // el día de la tarjeta ya pasó: «Entendido», o la fecha guardada es de antes de hoy
  const usada = () => { const n = N(); return typeof n.rate === 'string' && (!!n.rateOk || n.rate !== localISO()); };

  const base = stepsList;
  stepsList = function () {
    const L = base.apply(this, arguments);
    if (!on() || !Array.isArray(L) || !usada()) return L;
    const i = L.findIndex(x => x && x.k === 'rate'); if (i < 0) return L;
    const x = L.splice(i, 1)[0], j = L.findIndex(s => s.k !== 'under' && s.k !== 'plan');
    L.splice(j < 0 ? L.length : j, 0, x);
    return L;
  };

  function redibujar() {
    setTimeout(() => { try { if (tab === 'today' && !(typeof sheetOpen === 'function' && sheetOpen())) render(true); } catch (e) {} }, 0);
  }

  function run() {
    if (!on() || typeof tab === 'undefined' || tab !== 'today') return;
    const v = document.getElementById('view'), hoja = v && v.querySelector('.cr-hoja');
    if (!hoja || v.querySelector('#tasaCard')) return;
    const d = deuda(); if (!d || fuera()) return;
    const n = N(), hoy = localISO();
    if (typeof n.rate === 'string' && (n.rate !== hoy || n.rateOk)) return;
    if (v.querySelector(AVISOS)) {                       // un aviso a la vez: ese día va directo el paso
      if (typeof n.rate !== 'string') { marcar({ rate: hoy, rateOk: 1 }); redibujar(); }
      return;
    }
    const nueva = typeof n.rate !== 'string';
    const frase = d.aprUnknown ? t('st_rate_b', { name: esc(d.name), rate: esc(d.apr) }) : t('apr_note_sh', { rate: esc(d.apr) });
    const s = document.createElement('section');
    s.className = 'card nudge'; s.id = 'tasaCard';
    s.innerHTML = `<p class="nudge-q">${frase}</p><div class="btnrow"><button class="btn small" data-action="edit" data-id="${esc(d.id)}" data-f="dApr">${t('r_change')}</button><button class="btn soft small" id="tasaOk">${t('sheet_ok')}</button></div>`;
    const caj = hoja.querySelector(':scope > #hoyCajitas');
    if (caj) caj.before(s); else hoja.prepend(s);
    s.querySelector('#tasaOk').addEventListener('click', e => { e.stopPropagation(); marcar({ rate: N().rate || hoy, rateOk: 1 }); render(true); });
    const nota = v.querySelector('#aprNote'); if (nota) nota.remove();     // ese día la nota pequeña no repite lo mismo
    try { window.dispatchEvent(new Event('resize')); } catch (e) {}        // el vidrio de los bloques se mide otra vez
    // el día se marca cuando la tarjeta de verdad se queda: onbFinish() pinta Hoy y en la misma tarea abre el recorrido, que vuelve a pintar
    // sin la tarjeta (6v8.33 regla 5); en ese caso no se gasta el día y la tarjeta sale al cerrarse el recorrido
    if (nueva) setTimeout(() => { if (s.isConnected && !fuera() && typeof N().rate !== 'string') marcar({ rate: hoy }); }, 0);
  }
  (window.__v8runs = window.__v8runs || []).push(run);
  // al cerrarse el recorrido (de cualquier forma: «Listo», «Saltar» u otra), Hoy se pinta otra vez: la tarjeta sale entonces (el día que toca)
  if (typeof endTour === 'function') {
    const fin = endTour;
    endTour = function () {
      const abierto = typeof tourI === 'number' && tourI >= 0, r = fin.apply(this, arguments);
      if (on() && abierto && window.__v8TasaUnaVezPendiente !== false && !window.__v8TasaUnaVezSinRedibujar) redibujar();
      return r;
    };
  }
  if (typeof startTour === 'function') {
    const ini = startTour;
    startTour = function () { abriendo++; try { return ini.apply(this, arguments); } finally { abriendo--; } };
  }
  // la app ya pintó Hoy al abrir, antes de que llegara esta capa: con una tasa supuesta se vuelve a pintar una vez (la tarjeta o el paso de primero)
  const alAbrir = () => { try { if (on() && typeof tab !== 'undefined' && tab === 'today' && deuda() && !fuera() && document.querySelector('#view .cr-hoja')
    && !document.querySelector('#view #tasaCard') && !(typeof sheetOpen === 'function' && sheetOpen())) render(true); } catch (e) {} };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', alAbrir); else alAbrir();
})();
