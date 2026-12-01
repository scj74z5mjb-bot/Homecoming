# K251 · ¿«Lo de más va a» D0 o la deuda del plan? Cruce con los votos (1 dic, 1:2x a. m. CR)

Pregunta de la directora (07:22Z): la Revisión de siempre dice que lo cubren F6 A, H1 regla B, H3 y 6bv.2 si la convención 2 de 6v8.108 (Wil 29 nov 18:46:15Z) vale también para «Lo de más va a». ¿Se sostiene, o hay una lectura votada donde D0 sea lo correcto?

Leído en el spec de lni42k (a60f1de9) y en revision/2026-12-01-k251/INFORME.md.

## Las reglas, con su letra
- **F6, F5 A** (Wil 15 oct 04:35Z, «A · Misma deuda»): «Lo de más va a» «sale de la misma base que «Terminás»». Lo mismo ¿Y si…?, el paso 5, «Me cayó plata extra» y «¿Por qué este orden?».
- **8e.1 H1 regla B** (Wil 15 oct 18:39:18Z, «BBBBBBaby»): el mes 1 de «Lo de más va a» sale de la base; «los meses siguientes … salen del mismo plan que «Terminás»». Y la excepción: «Donde F2 usa el arreglo de antes (D1 «covered» o pagos de la bienvenida asignados), también sigue igual, y «Lo de más va a» también».
- **8e.3 H3** (15 oct, con el sí de Wil): con `more0`, las cuatro pantallas nombran la de F6.
- **6bv.2** (Wil 13 nov 07:29:08Z): con `more0`, `targetDebt` y el paso 5 usan la misma `moreTo`.
- **6v8.108 convención 2** (Wil 29 nov 18:46:15Z, «Sí, ya lo tiene restado»): con el pago asignado (respuesta), `planEnd` y `planEndQ` «no usan el arreglo de antes de F2». Cita «6bo.7 punto 10 a, línea «Donde F2 usa el arreglo de antes»»; esa frase solo está en H1 (8e.1). La referencia está cruzada, como dice la revisora.
- **6v8.114 puntos 7 y 8** (Wil 1 dic 00:46:48Z, «El mes suma el plan»): el exceso «Viene de las filas (`monthEnd`)»; `f5Base` es «la base de «Terminás», F6, 17c y el paso 5».

## Lectura de Tablero
1. **La lectura de la revisora se sostiene, y con más letra de la que ella usa.** La excepción de H1 está atada a F2: dice «donde F2 usa el arreglo de antes». Desde la convención 2, con un pago asignado F2 ya no lo usa. La condición deja de cumplirse, así que la excepción no aplica a «Lo de más va a», sin extender nada. Lo que se aplica es la regla principal de H1 B: mes 2 en adelante del mismo plan que «Terminás». Eso es justo el arreglo propuesto (el mes 1 sigue de la base).
2. **6v8.114 punto 8, votado hoy, nombra a F6 y al paso 5** como usuarios de la misma base que «Terminás», y el punto 7 dice que el exceso se cuenta en las filas. `moreTo` sin las filas pierde ese exceso (₡121,630 en el estado 133). Va contra los dos puntos.
3. **¿Hay una lectura votada con D0?** Solo una: leer el paréntesis de H1 como lista fija de casos («pagos de la bienvenida asignados»), sin importar F2. Choca con F6 A, H3, 6bv.2 y 6v8.114 punto 8. Y la convención 2 cita esa misma línea para sacar ese caso. No la tomo como lectura votada.
4. **Conclusión:** es un error cubierto por reglas votadas. No choca, y no hace falta tarjeta por la regla 8. Se avisa a Wil en una línea: cambia qué deuda nombran ¿Y si…?, «Te sugiero», «¿Por qué este orden?» y el paso 5 en esos casos; las cifras, «Terminás» y los intereses no cambian (300 de 300 medidos por la revisora; no comprobado en iPhone).
5. **Regla 1 (spec antes que código):** el Constructor agrega en 6v8.114 (o en la convención 2) una línea: con el pago asignado, los meses 2 en adelante de «Lo de más va a» salen del plan de «Terminás», con el mes 1 de las filas. De paso, corrige la referencia de la convención 2 (H1, 8e.1, no 6bo.7 punto 10 a).

## Fuera de K251
- El título del paso 4 (`wizTarget`, con los saldos de hoy) y el paso 5 pueden nombrar deudas distintas, también antes de K242 (caso k97). F6 nombra el paso 5, no el título del paso 4; no encontré una regla votada que lo cubra. Fila nueva K262, para la lista «después de la beta» si Wil la aprueba.
