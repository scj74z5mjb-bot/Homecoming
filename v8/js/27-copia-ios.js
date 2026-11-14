/* spec 6v8.21 (pruebas adversariales de la v8, H5; Wil eligió «Cuando ya toca copia» en la tarjeta C2, 14 nov 16:14:33Z):
   en iPhone con Safari sin instalar, «Ponela en tu inicio» le ganaba siempre a «Guardar copia», y la de copia no salía nunca.
   Ahora, si ya toca hacer copia (bkDue(), la misma regla de siempre), sale «Guardar copia» primero; los demás días, «Ponela en
   tu inicio». Solo cambia el orden de las dos tarjetas que ya existen: sin texto nuevo, ninguna cifra cambia.
   window.__v8CopiaIOS = false lo apaga (MUTANTE de la prueba). */
(function () {
  if (typeof nudgeCard !== 'function' || typeof bkDue !== 'function') return;
  window.__v8CopiaIOS = true;
  const original = nudgeCard;
  nudgeCard = function () {
    const r = original.apply(this, arguments);
    return window.__v8CopiaIOS && r === 'inst' && bkDue() ? 'bk' : r;
  };
  // si la app ya pintó Hoy antes de que llegara esta capa, se vuelve a pintar una vez con el orden nuevo
  const corregir = () => { if (window.__v8CopiaIOS && document.getElementById('instCard') && nudgeCard() === 'bk' && typeof render === 'function') render(true); };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', corregir); else corregir();
})();
