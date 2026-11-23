/* v8 · spec 6v8.56 (P141, persona nueva punto 5): la deuda de la bienvenida «sin día». onbFinish() guarda «Todas mis deudas» con
   due:15 fijo y la bienvenida nunca pregunta ese día; la app decía «Tocaba pagar el 15» con un día que nadie escribió.
   Una deuda es «sin día» si es la de la bienvenida (isOnbDebt, también como «Faltan de anotar») y no tiene dueOk === true.
   Los lugares que la miran están en el código de base con sinDia(d): Hoy (la tarjeta del próximo pago), la fila de Deudas,
   «Pagos de este mes», «Cuánto va a cada deuda este mes», el .ics y el campo del día en su hoja (vacío). «pagado el …» sigue.
   Guardar un día en su hoja pone dueOk: true. La matemática no cambia: due:15 se sigue guardando. Sin texto nuevo.
   window.__v8SinDia === false apaga la capa (MUTANTE=1 de pruebas/v8/dia15.cjs). */
(function () {
  if (typeof isOnbDebt !== 'function') return;
  sinDia = function (d) {
    if (window.__v8SinDia === false || !d || typeof d !== 'object' || !d.id || d.dueOk === true) return false;
    try { return !!isOnbDebt(d); } catch (e) { return false; }
  };
})();
