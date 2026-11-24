/* v8 · spec 6v8.62 (P196, «Con lo que queda»; Wil 24 nov 01:56:40Z, tarjeta cmsg_0133ZathTTJuAGqCPyYETvPGLDZDJL7sJumziW4vSjyFCR):
   la barrita de cada grupo llena con lo que le queda, r ÷ a, en la hoja «Lo básico hasta tu día de pago» con grupos y en la hoja de un grupo.
   Sin gastos, llena. En cero, vacía sin borde. Pasado (r < 0), vacía con el borde fino de .over (2B). Sin monto (a = 0), como antes.
   La muestra de «Color y emoji» va llena: a un grupo nuevo le queda todo. Ninguna cifra cambia.
   window.__v8Barras196 === false la apaga (MUTANTE=1 de pruebas/v8/barras196.cjs). */
(function () {
  if (typeof bgBq !== 'function' || typeof bgB !== 'function' || typeof bgPct !== 'function') return;
  const base = bgBq, muestraBase = bgMuestra;
  const apagada = () => window.__v8Barras196 === false;
  bgBq = function (g) {
    if (apagada() || !(g.a > 0)) return base(g);
    return g.r < 0 ? bgB(g.c, 0, true) : bgB(g.c, bgPct(g.r, g.a));
  };
  bgMuestra = function () { return apagada() ? muestraBase() : 100; };
})();
