/* spec 6v8.27 (16 nov; Wil 22:40:21Z, tarjeta «Como en Armá tu plan»): en la hoja de una deuda con «No la sé» (aprUnknown) la tasa sale vacía,
   como en Armá tu plan. Lo que la persona escriba, aunque sea la misma cifra del máximo legal (36.48), queda como su tasa real (aprUnknown y
   aprAssumed en false). Vacía sigue siendo «No la sé» (6v8.14, capa 24). Abrir y guardar sin tocar no cambia nada. Compras a cuotas: sin tasa.
   Antes: el campo traía 36.48 y escribir 36.48 no contaba como cambio (edited() compara con lo que la app escribió), así que «No la sé» no se iba.
   Sin texto nuevo; ninguna cifra cambia. window.__v8TasaReal = false la apaga (solo pruebas: pruebas/v8/tasareal.cjs con MUTANTE=1).
   Revisión de 8b298021 (17 nov): «sin tocar» también es el campo vacío que esta capa puso. Antes, la capa 24 (6v8.14) lo leía como tasa en blanco
   y guardaba el máximo de hoy: una deuda guardada con 30 pasaba a 36.48, y una de 36.48 a 30.11 después de cambiar a dólares. Ahora, si el campo
   quedó vacío, la hoja guarda como si trajera la tasa guardada sin cambios (edited('dApr') da false). window.__v8TasaRealSinTocar = false apaga
   solo este arreglo (pruebas: MUTANTE=2). */
(function(){
  if (typeof shDebt !== 'function' || typeof debtSave !== 'function' || typeof save !== 'function') return;
  const on = () => window.__v8TasaReal !== false;
  const abrir = shDebt;
  shDebt = function(id){
    const r = abrir.apply(this, arguments);
    try {
      const d = on() && id ? S.debts.find(x => x.id === id) : null, f = document.getElementById('dApr');
      if (d && d.aprUnknown && d.type !== 'cuotas' && f) { f.value = ''; f.defaultValue = ''; delete f.dataset.n; delete f.dataset.nt; }
    } catch (e) {}
    return r;
  };
  const guardar = debtSave;
  debtSave = function(id){
    const f = document.getElementById('dApr'), tipo = (document.querySelector('#dType .on') || { dataset: { v: 'loan' } }).dataset.v, d = on() && id ? S.debts.find(x => x.id === id) : null;
    if (d && d.aprUnknown && f && !f.disabled && tipo !== 'cuotas' && f.value.trim() === '' && f.defaultValue === '' && window.__v8TasaRealSinTocar !== false) {
      const v = String(d.apr); f.value = v; f.defaultValue = v;   // la tasa guardada, sin cambios: la capa 24 no ve un campo en blanco
      try { return guardar.apply(this, arguments); }
      finally { if (f.isConnected && f.value === v) { f.value = ''; f.defaultValue = ''; } }   // si la hoja no se cerró (un error), vuelve a quedar vacía
    }
    if (!d || !d.aprUnknown || !f || f.disabled || tipo === 'cuotas' || f.value.trim() === '' || !isFinite(num('dApr'))) return guardar.apply(this, arguments);
    const g = save; let hecho = false;
    save = function(){   // se quita la marca justo antes del primer guardado, para que lo que se dibuja después ya la tenga como real
      if (!hecho) { hecho = true; const o = S.debts.find(x => x.id === id); if (o && o.type !== 'cuotas') { o.aprUnknown = false; o.aprAssumed = false; } }
      return g.apply(this, arguments);
    };
    try { return guardar.apply(this, arguments); } finally { save = g; }
  };
})();
