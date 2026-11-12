# Informe P7: Valeria (24, cajera, lee poco)

Capturas: `p7-D-00` a `p7-D-10`, `p7-A-00` a `p7-A-11`. Toques contados con los `.log.json` (los scroll no quedan en el log, los conté a mano).

Ojo antes de todo: el prototipo trae datos de ejemplo (salario ₡1,450,000, deuda ₡16 millones, carro). No son los de Valeria (₡450,000, una tarjeta de ₡900,000). Lo simulé igual, pero una Valeria real diría «¿y esta plata de quién es?».

## Versión D (pestaña «Tu mes»)

| Tarea | Logró | Toques | Primer toque | Respuesta |
|---|---|---|---|---|
| T1 Plata hasta que te paguen | sí | 0 | ninguno, está en Hoy | ₡41,292 (correcta) |
| T2 +₡20,000 en comida | sí | 4 + escribir | pestaña «Tu mes» | Comida 250,000 → 270,000. Le queda ₡21,292 |
| T3 Cuánto a deudas y de dónde sale | a medias | 1 | fila «Tus deudas» | ₡520,000. «Sale de tu plan»; el desglose (mínimos + más) está en un párrafo de 3 líneas que no leyó |
| T4 Ahorro de emergencia | a medias | 1 | fila «Ahorro de emergencia» | Primero dijo **₡60,000** (el número grande de la fila, que es lo apartado este mes). Al tocar: ₡1,800,000 (correcta) |
| T5 Revisar gastos del mes | sí | 1 | pestaña «Tu mes» | «Tu mes», el nombre calza con la pregunta |
| T6 Qué hacer ahora | a medias | 0 | tarjeta «Lo que sigue» | «Pagar el carro, ₡215,000». La seguiría, pero no es una instrucción |

En voz alta:
- T1: «Ah, ₡41 mil. Listo, fácil.»
- T2: «Tu mes… comida está en lo básico, ¿verdad? Ahí. Mae, ¿tengo que sacar la cuenta yo? 250 más 20… 270.» Le gustó el «Listo. Lo cambiamos.». Se asustó un toque: «¿Qué? ¿Ahora me quedan 21 mil?»
- T3: «₡520 mil a deudas. ¿De dónde sale? “Sale de tu plan”… ¿cuál plan? Qué pereza leer eso.»
- T4: «Ahorro de emergencia… ₡60 mil.» Después de tocar: «Ah no, ₡1,800,000. ¿Entonces qué eran los 60?»
- T5: «Tu mes, obvio.»
- T6: «Lo que sigue: carro, ₡215 mil. ¿Lo pago? Pero me quedan 21 mil…» No vio que no le alcanza; no hay nada que se lo diga en grande.

Lo que la aburrió o confundió: que el ahorro tenga dos números (₡60,000 en la fila y ₡1,800,000 adentro); el párrafo gris de la hoja de deudas; tener que sumar 250 + 20 ella misma. El aviso «Listo. Lo cambiamos.» se queda pegado encima de otras pantallas un rato.

## Versión A (pestaña «Tu plata»)

| Tarea | Logró | Toques | Primer toque | Respuesta |
|---|---|---|---|---|
| T1 | sí | 0 | ninguno | ₡41,292 (correcta) |
| T2 | sí | 5 + escribir (1 perdido) | fila «Lo básico», que no hace nada | Encontró «Ver tu mes ›», Comida → 270,000 |
| T3 | sí | 0 (ya estaba en la hoja «Tu mes») | ninguno | ₡520,000, «Sale de tu plan: mínimos ₡435,500 + ₡84,500 más», en negrita al lado. Lo leyó a medias, pero lo vio |
| T4 | sí, con un tropiezo | 2 (1 perdido + bajar) | fila «Apartá para imprevistos» (no hace nada) | Primero dijo **₡60,000** («imprevistos es lo mismo, ¿no?»). Bajó y encontró «Ahorro de emergencia ₡1,800,000» |
| T5 | sí | 2 | pestaña «Tu plata» → «Ver tu mes ›» | Dijo «Tu plata» |
| T6 | a medias | 0 | tarjeta «Lo que sigue» | Igual que D: «pagar el carro, ₡215,000» |

En voz alta:
- T2: «Toco lo básico… ¿y? No pasa nada. ¿Esto está pegado?» Después: «Ah, “Ver tu mes”, era ahí.»
- T3: «Ahí dice: sale de tu plan, mínimos y algo más. Bueno, ya.»
- T4: «Apartá para imprevistos, ₡60 mil… tocalo… nada. Qué pereza.» Bajó: «Ahh, ahí abajo está el chanchito. ₡1,800,000.»
- T5: «Tu plata. Y después “ver tu mes”. ¿Por qué no está de una?»
- T6: igual que en D.

Lo que la aburrió o confundió: filas que parecen botones y no hacen nada (2 toques perdidos); «imprevistos» arriba y «emergencia» abajo para lo mismo; tener que bajar para cerrar la hoja «Tu mes» (el botón «Cerrar» queda al fondo).

## ¿A o D? (Valeria)

«La D. Toco y pasa algo. En la otra toqué dos veces y nada, pensé que estaba pegada. Y dice “Tu mes”, que es lo que quiero ver. Aunque en la otra lo de las deudas se veía de una, sin tocar.»

## Los 3 problemas más graves

**D**
1. En la fila «Ahorro de emergencia», el número grande es ₡60,000 (lo de este mes), no lo ahorrado. Valeria contestó mal.
2. «De dónde sale» lo de las deudas está en un párrafo gris de 3 líneas, dentro de una hoja. No lo leyó.
3. Ninguna instrucción clara en Hoy: «Lo que sigue: Carro ₡215,000» con solo ₡21,292 libres, y nadie le dice si le alcanza.

**A**
1. Filas que no se pueden tocar: 2 toques perdidos, y casi abandona.
2. «Apartá para imprevistos ₡60,000» arriba y «Ahorro de emergencia ₡1,800,000» abajo: dos nombres y dos números. Contestó ₡60,000.
3. El detalle del mes queda escondido detrás de «Ver tu mes ›» (link chiquito) y el «Cerrar» de esa hoja queda al fondo.

## ¿Qué le falta para decirle qué hacer?

Una sola frase arriba, en grande, con verbo y monto: «Hoy: pagá ₡55,500 a la tarjeta» o «No gastés más de ₡4,000 esta semana». «Lo que sigue» es un dato, no una orden. Valeria no ve el «Ya pagué» como «hacé esto». Además debería avisarle si no le alcanza (₡215,000 del carro vs ₡21,292 libres). Y para su tarjeta de «tasa cero» haría falta un aviso tipo «Tu tasa cero se acaba en X». Hoy no existe.

## Nota fuera del personaje

- Simular a alguien que lee poco con reglas («solo títulos y números grandes») es mecánico. Una persona real a veces lee lo gris por casualidad, o se rinde antes de 3 toques. Los resultados de T3 y T4 dependen mucho de esa regla.
- Yo ya sé qué es un plan de deudas y un fondo de emergencia. Valeria quizá no conecte «imprevistos» con «emergencia», o al revés sí. Lo decidí yo.
- Probé D primero. En A ya sabía dónde estaba todo (por ejemplo, que «Comida» cuelga de «Lo básico»). Eso favorece a A en velocidad.
- Los datos de ejemplo no son los de Valeria. Una persona real reaccionaría a «₡1,450,000 de salario» y perdería confianza.
- En T6 marqué «a medias» en las dos: la instrucción no existe en ninguna versión, así que esa tarea no distingue A de D.
- Para bajar en las hojas usé scroll. En un iPhone, cerrar arrastrando sería más natural; eso no lo pude probar.
