/* spec 6v8.26 (16 nov; error hallado por Diseño): el paso «Revisá una tasa» (st_rate_t) toma la primera deuda con «No la sé» Y saldo.
   La base (stepsList) tomaba la primera con aprUnknown, aunque estuviera en ₡0. Mismos textos y mismo toque; sin cifra nueva.
   window.__v8TasaPaso = false la apaga (solo pruebas: pruebas/v8/tasapaso.cjs con MUTANTE=1). */
(function(){
  if (typeof stepsList !== 'function' || typeof t !== 'function' || typeof esc !== 'function') return;
  const base = stepsList;
  stepsList = function(){
    const L = base.apply(this, arguments);
    if (window.__v8TasaPaso === false || !Array.isArray(L)) return L;
    const i = L.findIndex(x => x && x.k === 'rate'); if (i < 0) return L;
    const d = S.debts.find(x => x.aprUnknown && x.balance > .005);
    if (!d) { L.splice(i, 1); return L; }
    L[i] = Object.assign({}, L[i], { b: t('st_rate_b', { name: esc(d.name), rate: esc(d.apr) }), a: `data-action="edit" data-id="${esc(d.id)}" data-f="dApr"` });
    return L;
  };
})();
