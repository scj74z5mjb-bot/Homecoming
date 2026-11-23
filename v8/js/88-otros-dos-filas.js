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
  function enHoja() {
    if (apagada()) return;
    const body = document.getElementById('sheetBody'), sh = document.getElementById('sheet');
    if (!body || !sh || !sh.classList.contains('open')) return;
    const k = typeof SHCUR !== 'undefined' && SHCUR ? SHCUR.k : null;
    if (k !== 'tpbg' || body.querySelector('.ot178')) return;
    const B = bgState(); if (B.ok || !(B.O > 0)) return;
    const todo = body.querySelector('.tp-rows [data-tp-src="#bgAll"]'); if (!todo) return;
    todo.insertAdjacentHTML('beforebegin', fila('basico', t('bg_basic_row'), B.Sg) + fila('otros', `${t('bg_other')}<small>${t('bg_other_note')}</small>`, B.O));
    todo.remove();
  }
  const mo = new MutationObserver(() => { try { enHoja(); } catch (e) { setTimeout(() => { throw e; }); } });
  const arrancar = () => { const b = document.getElementById('sheetBody'); if (b) mo.observe(b, { childList: true }); else setTimeout(arrancar, 200); };
  arrancar();
})();
