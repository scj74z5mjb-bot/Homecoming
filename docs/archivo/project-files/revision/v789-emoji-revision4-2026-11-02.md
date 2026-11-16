# Revisión 4 de la v7.89 (fila de emojis) · revisor-entrega

- Agente: general-purpose con las instrucciones de revisor-entrega. Modelo: fable · Esfuerzo: high (escrito en la llamada). Terminó 2026-11-02 03:15Z.
- Revisó: origin/proto/v789 5b14a8b9 → 368f711c (arreglos de la 2.ª revisión, H1–H4).
- Veredicto: se puede subir diciendo dos cosas. H1–H4 de la 2.ª revisión quedan arreglados (comprobado por su cuenta: 144 sí / 65 no, 0 fallos en Node 22 y Chromium 153; carrera.py, foco.py y regla.cjs fallan con la vieja y pasan con la nueva).

## Hallazgos y qué se hizo (proto/v789 @ 13c6ab6a)
- H-A · el campo «Otro emoji» tenía maxlength 16 y la regla dice hasta 32: la familia con tonos (19 unidades) no entraba. Arreglado: maxlength 32 (f2220a6e).
- H-B · con las flechas del teclado la fila no se movía (el foco cortaba el deslizamiento suave; ya pasaba en 5b14a8b9). Arreglado: focus({preventScroll:true}) (0e66b037). No comprobado en Safari.
- H-C · tocar el emoji del centro dejaba r.__to puesto; con un desplazamiento sin dedo, el escogido no seguía. Arreglado: __to solo si hay que moverse (491491d6).
- H-D · la guarda de 600 ms no se puede probar con el reloj fijo del arnés (límite de la prueba, no de la app).
- H-E · la regla llevaba invisibles literales: vuelven los escapes (13c6ab6a); regla.cjs da lo mismo (36/34). 🇦🇦 sigue entrando (cumple el spec).
- Pruebas de H-A, H-B, H-C y H-E: las escribe otro agente (pruebas/v789/rev4.py), deben fallar con 368f711c.

## No visto
iPhone/Safari (imán con scrollTo suave, preventScroll, VoiceOver, tabla Unicode de JavaScriptCore), letra angosta, Android.
