/* spec 6v8.1 fila 38 (PASE fila 38; tarjetas de Wil del 16 nov; port de semana-16nov/hoy/maqueta/reac.js «Hoy ordenado», atraso() y toque.js).
   (1) «Hoy ordenado» (21:33:40Z): el acceso «Ver los N pagos del mes» (.door[data-action=month]) pasa a ser la primera fila del bloque de
       las horas (#hoyCajitas) y el bloque va donde estaba el acceso: debajo de la franja y antes de los avisos. Es el mismo botón, movido:
       abre la misma hoja. Sin ese acceso (un solo pago en el mes) no se toca nada. La forma está en v8/css/54-hoy.css.
   (2) «Tocaba pagar» (21:33:54Z): en la franja, si el día del pago que muestra (el primero sin anotar de monthPayments()) ya pasó, la
       frase focus_body («Toca pagar el {date}.») pasa a focus_body_late («Tocaba pagar el {date}.»), con el mismo {date} (6ak.3).
   (3) «Arriba del todo» (21:35:36Z): «Hasta tu día de pago» lleva a Tu plata arriba del todo: se quitan data-scroll="payOrder" y
       data-block de #untilCard (queda data-tab="savings"). Sin lo básico la cajita abre la hoja «Lo básico», como antes.
   Ninguna cifra cambia. window.__v8Hoy38 = false la apaga (solo pruebas: pruebas/v8/hoy38.cjs con MUTANTE=1). */
(function(){
  if (typeof render !== 'function' || typeof t !== 'function' || typeof monthPayments !== 'function') return;
  try {
    Object.assign(I18N.es, { focus_body_late: 'Tocaba pagar el {date}.' });   // Wil 16 nov 21:33:54Z
    Object.assign(I18N.en, { focus_body_late: 'It was due on {date}.' });
  } catch (e) {}
  const apagada = () => window.__v8Hoy38 === false;
  if (!apagada()) document.documentElement.classList.add('v8-fila38');

  // (1) el acceso del mes, primera fila del bloque de las horas
  function ordenado(v){
    const caj = v.querySelector('#hoyCajitas'); if (!caj || caj.dataset.h38) return; caj.dataset.h38 = '1';
    const A = v.querySelector('.cr-accesos'), door = A && A.querySelector('.door[data-action="month"]');
    if (!door) return;
    const dl = door.querySelector('.dl');
    if (dl && !dl.querySelector('.h38-t')) { const w = document.createElement('span'); w.className = 'h38-t'; [...dl.childNodes].filter(n => n.nodeType === 3).forEach(n => w.appendChild(n)); dl.prepend(w); }
    door.classList.add('h38-mes'); caj.prepend(door);
    A.after(caj); A.classList.add('h38-fuera');   // en el acceso solo queda «Anotar un pago extra», que ya estaba escondido (fila 26)
  }
  // (2) «Tocaba pagar el {date}.»: solo si la frase es la de ese pago y su día ya pasó
  function tocaba(v){
    let next = null, dia = 0, hoy = 0;
    try { next = monthPayments().filter(x => !x.paid)[0]; if (!next) return; dia = dueThisMonth(next.d); hoy = today().getDate(); } catch (e) { return; }
    if (!(dia < hoy)) return;
    const date = t('date_dm', { day: ordDay(dia), month: monthName(today().getMonth()) }), antes = t('focus_body', { date }), ahora = t('focus_body_late', { date });
    v.querySelectorAll('.focus-card .linea').forEach(p => { [...p.childNodes].forEach(n => { if (n.nodeType === 3 && n.nodeValue === antes) n.nodeValue = ahora; }); });
  }
  // (3) el toque de «Hasta tu día de pago», arriba del todo
  function toque(v){
    const b = v.querySelector('#untilCard[data-scroll="payOrder"]'); if (!b) return;
    delete b.dataset.scroll; delete b.dataset.block;
  }
  function correr(){
    if (apagada()) return;
    const v = document.getElementById('view'); if (!v || typeof tab === 'undefined' || tab !== 'today') return;
    try { ordenado(v); tocaba(v); toque(v); } catch (e) { setTimeout(() => { throw e; }); }
  }
  (window.__v8runs = window.__v8runs || []).push(correr);   // 06-render-al-momento.js lo corre al terminar render()
  // si Hoy se dibuja sin pasar por render() (otra capa que redibuja el bloque), se vuelve a poner
  new MutationObserver(() => { if (apagada()) return; const c = document.querySelector('#view #hoyCajitas'); if (c && !c.dataset.h38) correr(); })
    .observe(document.body, { childList: true, subtree: true });
})();
