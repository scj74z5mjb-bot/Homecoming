/* v8 · spec 6v8.60 (P178 H4; Wil 23 nov 21:36:29Z, «A. Dos filas»): en la hoja «Lo básico hasta tu día de pago» sin grupos
   (k:'tpbg'), con «Otros» en el período, la fila «Lo que anotaste {Sg + O}» se cambia por dos: «De lo básico {Sg}» y «Otros {O}»
   con la línea «No sale de lo básico; baja lo que te queda.». Así 800,000 − 90,000 = 710,000 se lee sin cuentas.
   «De lo básico» abre la lista de lo anotado que no es de «Otros» (bgList('basico'), las claves de BG_IDS, las que suman Sg).
   Ninguna cifra cambia. window.__v8Otros178 === false apaga la capa (MUTANTE=1 de pruebas/v8/otros178.cjs). */
(function () {
  if (typeof bgState !== 'function' || typeof bgList !== 'function' || typeof shBgList !== 'function') return;
  Object.assign(I18N.es, { bg_basic_row: 'De lo básico', bg_other_note: 'No sale de lo básico; baja lo que te queda.' });
  Object.assign(I18N.en, { bg_basic_row: 'From the basics', bg_other_note: 'Not part of the basics; it lowers what you have left.' });
  const apagada = () => window.__v8Otros178 === false;

  const listaBase = bgList;
  bgList = function (k) { return k === 'basico' ? listaBase('all').filter(x => BG_IDS.includes(x.k)) : listaBase(k); };
  const nombreBase = bgKName;
  bgKName = function (k) { return k === 'basico' ? t('bg_basic_row') : nombreBase(k); };
  const hojaBase = shBgList;
  shBgList = function (k) {
    if (k !== 'basico') return hojaBase(k);
    // la hoja de la app solo acepta las claves de PF_K o 'all': 'basico' entra solo mientras se arma
    PF_K.push('basico');
    try { return hojaBase(k); } finally { const i = PF_K.indexOf('basico'); if (i >= 0) PF_K.splice(i, 1); }
  };

  function fila(l, nombre, monto) {
    return `<button class="row-btn ot178" data-action="bg-list" data-l="${l}"><div class="name">${nombre}</div><div class="amt">${money(monto)}</div><span class="chev">›</span></button>`;
  }
  // 6v8.60 punto 4 (Revisión 23 nov, H4-1; opción A recomendada, espera el voto de Wil): con Sg = 0 «De lo básico» no tiene lista
  // (shBgList cerraría la hoja); va sin «›» y sin toque (botón apagado, para que la raya entre filas sea la de siempre)
  function filaCero() {
    return `<button class="row-btn ot178 ot178-cero" disabled><div class="name">${t('bg_basic_row')}</div><div class="amt">${money(0)}</div><span class="chev" aria-hidden="true">›</span></button>`;
  }
  // las filas van dentro del armado de la hoja (52-tu-plata.js, hojaBasico), no después con un observador: así closeSheet()
  // encuentra la fila que abrió la lista para devolverle el foco (Revisión 23 nov, H4-3)
  window.__v8Otros178Filas = function () {
    if (apagada()) return null;
    const B = bgState(); if (B.ok || !(B.O > 0)) return null;
    return (B.Sg > 0 ? fila('basico', t('bg_basic_row'), B.Sg) : filaCero()) + fila('otros', `${t('bg_other')}<small>${t('bg_other_note')}</small>`, B.O);
  };
})();
