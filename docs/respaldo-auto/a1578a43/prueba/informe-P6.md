# Informe P6 — Josué (22, call center, Heredia)

Persona: gana ~₡550,000, debe ~₡1,200,000 en dos tarjetas, lee poco, se aburre rápido, «decime qué hago y ya».
Regla aplicada: solo números grandes, títulos, primera línea de tarjeta y botones. Nada de párrafos grises.

Ojo: el prototipo trae datos de ejemplo (salario ₡1,450,000, deuda ₡16,220,000, un carro). No son los números de Josué. Él lo notaría: «diay, yo no tengo carro».

Toques contados con los `.log.json` al final. Escribir el monto no cuenta como toque. Los desplazamientos que hice para verificar respuestas quedaron fuera del personaje y no cuentan.

---

## Versión A (pestaña «Tu plata»)

| Tarea | Logró | Toques | Primer toque | Respuesta |
|---|---|---|---|---|
| T1 Lo que queda | Sí | 0 | — | ₡41,292 (correcto) |
| T2 Comida +₡20,000 | Sí | 5 (1 perdido) | Pestaña «Tu plata» | Comida ₡250,000 → ₡270,000 |
| T3 Deudas del mes | A medias | 0 | — | ₡520,000; «sale de tu plan», no sabe más |
| T4 Ahorro emergencia | **No (número equivocado)** | 0 | — | Dijo **₡60,000**. El real: ₡1,800,000 |
| T5 Revisar gastos | Sí | 1 | «Ver de dónde sale ›» | Llega al desglose |
| T6 Qué hago ahora | A medias | 0 | — | «¿Pagar el carro, ₡215,000?» |

**T1.** Abre y ahí está: «Hasta que te paguen ₡41,292».
Josué: «Tuanis, eso es lo que me queda. Fácil.»

**T2.** Toca «Tu plata» (p6-A-01). Ve «Lo básico ₡800,000» y lo toca: no pasa nada (p6-A-02; el log dice «toque sin nada»).
Josué: «Diay, ¿y esto? ¿No se toca?»
Toca «Ver tu mes ›», el único texto azul (p6-A-03). Sale la hoja con Casa, Comida, Transporte. Toca «Comida ₡250,000 ›», escribe 270000 y toca «Listo» (p6-A-05). Sale «Listo. Lo cambiamos.»
Josué: «Ah, ahí estaba. Casi me aburro.»
Lo confundió: la fila «Lo básico» parece tocable (con monto y color) pero no hace nada. Las filas de verdad están escondidas detrás de «Ver tu mes».

**T3.** En esa misma hoja: «Tus deudas ₡520,000». Debajo, en letra chiquita: «Sale de tu plan: mínimos ₡435,500 + ₡84,500 más». Josué lee «Sale de tu plan» y nada más.
Josué: «Quinientos veinte. ¿De dónde? Del plan, ¿no? Qué pereza leer lo demás.»
A medias: tiene el número, pero no sabe que son mínimos más lo de más.

**T4.** Lo primero que ve con cara de ahorro: «Apartá para imprevistos ₡60,000 · Apartado ✓».
Josué: «Sesenta mil llevo. Algo es algo.»
**Equivocado.** ₡60,000 es lo que aparta al mes. Lo ahorrado (₡1,800,000) está más abajo, en la tarjeta «Ahorro de emergencia» de Tu plata (p6-A-07). Josué no baja porque arriba ya vio algo que le pareció la respuesta.

**T5.** En Hoy toca «Ver de dónde sale ›» (p6-A-09). Sale el desglose con Casa, Comida, etc.
Josué: «Esto. Aquí veo todo.»

**T6.** En Hoy, arriba: «LO QUE SIGUE · Carro · ₡215,000», con los botones «Ya pagué» y «Me cayó plata extra».
Josué: «¿Lo que sigue es pagar el carro? Pero el botón dice "Ya pagué"… ¿ya lo pagué o qué? Si me dice "pagá esto", lo pago.»
A medias: encontró algo parecido a una instrucción, pero es un nombre y un monto, no un verbo. «Ya pagué» suena a algo que ya pasó, no a algo que hay que hacer. ¿Lo seguiría? Probablemente sí, si fuera su tarjeta. No sabe si está atrasado: «Vence el 20» y hoy es 30.

---

## Versión D (pestaña «Tu mes»)

| Tarea | Logró | Toques | Primer toque | Respuesta |
|---|---|---|---|---|
| T1 Lo que queda | Sí | 0 | — | ₡41,292 (correcto) |
| T2 Comida +₡20,000 | Sí | 4 (0 perdidos) | Pestaña «Tu mes» | Comida → ₡270,000 |
| T3 Deudas del mes | A medias | 1 | Fila «Tus deudas ›» | ₡520,000; «sale de tu plan» |
| T4 Ahorro emergencia | **No (número equivocado)** | 0 | — | Dijo **₡60,000**. «llevás ₡1,800,000» estaba en la línea gris de abajo |
| T5 Revisar gastos | Sí | 1 | Pestaña «Tu mes» | Ve las filas con › |
| T6 Qué hago ahora | A medias | 0 | — | Igual que en A |

**T1.** Igual que A. «Fácil.»

**T2.** «Tu mes» (p6-D-01), luego «Lo básico ₡800,000 ›» (p6-D-02), luego «Comida» (p6-D-03), escribe 270000 y toca «Listo» (p6-D-04). Sin toques perdidos.
Josué: «Tuanis, rapidito. Las flechitas dicen "tocame".»
Arriba ahora dice «Te queda ₡21,292» (p6-D-05). Josué: «Uy, se me bajó. Diay, sí, comí más.»

**T3.** Fila «Tus deudas ₡520,000 · Sale de tu plan ›». Josué la toca porque la pregunta es «de dónde» (p6-D-06). Sale una hoja con un párrafo de 3 líneas.
Josué: «Mucho texto. Quinientos veinte, del plan. Listo.»
A medias. La hoja dice «andá a Deudas y tocá Cambiar mi pago», pero él no lo leyó.

**T4.** Fila «Ahorro de emergencia ₡60,000». El título calza exacto con la pregunta.
Josué: «Sesenta mil.»
**Equivocado.** Justo debajo, en gris: «Apartado ✓ · llevás ₡1,800,000». El título correcto con el número grande equivocado lo empuja al error, peor que en A.

**T5.** Toca «Tu mes». La pestaña se llama igual que la pregunta.
Josué: «Del mes → Tu mes. Obvio.»
Fuera del personaje: «Ver de dónde sale ›» desde Hoy en D abre la hoja vieja de A (p6-D-09), que dice «Apartá para imprevistos» en vez de «Ahorro de emergencia». Son dos caminos con nombres distintos para lo mismo.

**T6.** Igual que en A (p6-D-07): «Lo que sigue: Carro ₡215,000». La misma duda con «Ya pagué».

---

## ¿A o D?

**D.** En voz de Josué:
«La D. Toco una cosa, sale otra con flechita, cambio y listo. En la A toqué "Lo básico" y no hizo nada, y ahí casi la cierro. Además "Tu mes" dice lo que es. "Tu plata" puede ser cualquier cosa.»

## Los 3 problemas más graves

**Versión A**
1. «Lo básico» y las demás filas de Tu plata parecen botones pero no hacen nada. El desglose está escondido detrás de «Ver tu mes ›».
2. El ahorro: «Apartá para imprevistos ₡60,000» sale primero y parece lo ahorrado. Lo real (₡1,800,000) queda abajo, fuera de vista.
3. «Lo que sigue» no dice qué hacer. Da un nombre y un monto, y el botón «Ya pagué» suena a pasado.

**Versión D**
1. El ahorro: el título «Ahorro de emergencia» con el número grande ₡60,000 (lo del mes) hace que conteste mal. Lo ahorrado está en letra gris chiquita.
2. «De dónde sale» lo de las deudas está en un párrafo de 3 líneas. Josué no lo lee.
3. Dos caminos al mismo desglose con nombres distintos: la pestaña «Tu mes» dice «Ahorro de emergencia» y la hoja de «Ver de dónde sale» dice «Apartá para imprevistos».

Compartido: T6 queda a medias en las dos. Los datos de ejemplo (carro, ₡16 millones) no se parecen a Josué.

## ¿Qué le falta a la app para decirle qué hacer?

- Arriba en Hoy, una sola frase con verbo y fecha: «Pagá ₡X a la tarjeta Y antes del 20» y un botón «Listo, lo pagué». Nada de «Lo que sigue» con un nombre.
- En el ahorro, el número grande tiene que ser lo que llevás (₡1,800,000). Lo del mes va en letra chica: «+₡60,000 este mes».
- En «Tus deudas», en vez del párrafo: dos números en línea: «Mínimos ₡435,500 · Extra ₡84,500».
- Con plata que sobra, decirle a dónde va: «Te sobran ₡21,292. Metele ₡10,000 a la tarjeta cara.» Josué quiere una orden, no un resumen.
- Todo lo que tenga monto y color se tiene que poder tocar, o no parecer botón.

---

## Nota fuera del personaje: límites de esta simulación

- **Soy un modelo que lee todo.** Aunque me obligué a leer solo títulos y números, igual vi los párrafos. Eso pudo influir en adónde toqué (por ejemplo, tocar «Tus deudas» en D para buscar «de dónde»). Una persona real que lee poco quizá ni toca.
- **Sin cansancio real.** La regla de 3 toques es mecánica. A Josué de verdad lo puede sacar una animación lenta, una notificación de TikTok o un solo toque que no responde (T2 en A).
- **Sin pulgar ni teléfono.** Toqué coordenadas exactas en capturas de 390×844. No hay dedo gordo ni zonas difíciles de alcanzar, y no hay reflejos de la pantalla ni prisa.
- **Aprendizaje entre versiones.** Hice A antes que D. En D ya sabía que Comida estaba dentro de «Lo básico», y eso favorece a D. Con personas reales hay que alternar el orden.
- **Datos que no son de Josué.** El ejemplo (carro, ₡1,450,000 de salario, ₡16 millones de deuda) le quita identificación. Una persona real se desconecta cuando «no soy yo».
- **Qué es un «error»** lo decidí yo desde la tarea. En T4 las dos versiones fallan por la misma regla de «no leer gris». Eso es justo lo que se quería probar, pero depende de cuán estricta sea la regla.
- Fuera de la tarea noté que en D, con ₡21,292 hasta el 24, dice «Unos ₡4,000 por semana». Si divide entre ~4,3 semanas, da ~₡4,900 y parece redondeado hacia abajo a miles. No lo verifiqué contra el spec.

Capturas: p6-A-00 a p6-A-10, p6-D-00 a p6-D-09 en esta carpeta.
