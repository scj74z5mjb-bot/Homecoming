# Informe P8: Bryan (20, UTN, tienda de celulares, lee poco, toca rápido)

Capturas: `p8-A-00…12.png` y `p8-D-00…09.png`. Las `p8-*-chk-*.png` son revisiones mías fuera del personaje (para saber cuál era la respuesta correcta); no cuentan como toques de Bryan.

Ojo de entrada: el prototipo trae datos de ejemplo (salario ₡1,450,000, carro, BAC, Popular, ₡16,2 M de deuda). No son los de Bryan (₡380,000 y una tarjeta de ₡700,000). Él lo notaría enseguida: «mae, yo no tengo carro».

## Versión A (pestaña «Tu plata»)

| Tarea | Logró | Toques (perdidos) | Dónde tocó primero | Respuesta |
|---|---|---|---|---|
| T1 Plata hasta que te paguen | Sí | 0 | Nada; lo leyó en Hoy | ₡41,292 ✔ |
| T2 Comida +₡20,000 | Sí, a la cuarta | 6 (2) | Pestaña «Tu plata» | Comida 250,000 → 270,000 ✔ |
| T3 Cuánto a deudas y de dónde sale | A medias | 2 (2) | Fila «Tus deudas» (no hace nada) | ₡520,000 ✔; el origen lo leyó solo después de fallar 2 veces |
| T4 Ahorro de emergencia | No (número equivocado) | 0 | Nada; contestó con lo que vio | ₡60,000 ✘ (el correcto es ₡1,800,000, más abajo en Tu plata) |
| T5 Revisar cada gasto del mes | Sí | 1 (0) | «Ver de dónde sale ›» en Hoy | Abre «Tu mes» con el desglose ✔ |
| T6 Qué me dice que haga | A medias | 0 | Tarjeta «Lo que sigue» | «Pagar el carro, ₡215,000» |

Total A: 9 toques más el tecleo, **4 toques que no hicieron nada** (log: «toque sin nada» ×4).

**Bryan en voz alta, A:**
- T1: «Ya, ₡41 mil. Fácil.»
- T2: «Tu plata, jale… Lo básico. …¿Qué? No hace nada. Toco el número… nada. Mae, qué varas, ¿esto está pegado?» Casi abandona. Toca «Ver tu mes ›» porque es lo único azul. «Ahí está, comida. Listo.»
- T3: «₡520 mil. ¿De dónde sale? Toco… nada. Otra vez nada.» Hasta ahí lee lo chiquitito: «mínimos más ₡84,500 más… diay, del plan, supongo.»
- T4: «Apartá para imprevistos, ₡60 mil, apartado ✓. Eso es el ahorro, ¿verdad?» No. El ahorro de ₡1,8 M está abajo y él no bajó.
- T5: «Ver de dónde sale. Ese.» Bien.
- T6: «Lo que sigue: carro, ₡215 mil. Toco "Ya pagué" y listo. …¿Vence el 20? Si hoy es 30, ¿ya se me pasó?»

**Lo que lo desesperó en A:** las filas de «Cuando te pagan» parecen botones y no responden (4 toques muertos entre T2 y T3). Para editar comida hay que adivinar que la puerta es «Ver tu mes ›».

## Versión D (pestaña «Tu mes»)

| Tarea | Logró | Toques (perdidos) | Dónde tocó primero | Respuesta |
|---|---|---|---|---|
| T1 | Sí | 0 | Nada; lo leyó en Hoy | ₡41,292 ✔ |
| T2 | Sí | 4 (0) | Pestaña «Tu mes» → «Lo básico ›» → Comida → Listo | 270,000 ✔ |
| T3 | A medias | 2 (0) | «Cerrar» y fila «Tus deudas ›» | ₡520,000 ✔; «sale de tu plan» (título de la hoja). No leyó la frase de «Cambiar mi pago» |
| T4 | No (número equivocado) | 0 | Nada | ₡60,000 ✘. La fila dice «Ahorro de emergencia ₡60,000»; el «llevás ₡1,800,000» va en letra chiquita. Tocando la fila salía ₡1,800,000 grande, pero no la tocó |
| T5 | Sí | 1 (0) | Pestaña «Tu mes» | ✔ |
| T6 | A medias | 0 | Tarjeta «Lo que sigue» | «Pagar el carro, ₡215,000» (Hoy es igual en A y D) |

Total D: 9 toques más el tecleo, **0 toques muertos**.

**Bryan en voz alta, D:**
- T2: «Tu mes. Lo básico, tiene flechita. Comida. 270. Listo. Tuanis, rapidito.»
- T3: «Tus deudas, flechita. ₡520 mil al mes. Sale de tu plan. Ya.» (Solo leyó el título y la primera línea.)
- T4: «Ahorro de emergencia: ₡60 mil. Ahí dice clarito.» Error. Está peor que en A, porque aquí el título dice justo «Ahorro de emergencia» al lado del número del mes.
- T5: «Cada cosa del mes → Tu mes. Obvio.»
- T6: igual que en A.

**Lo que lo desesperó en D:** nada lo trabó. Lo malo es que la fila del ahorro lo engaña sin que se dé cuenta.

## Veredicto de Bryan

**D.** «Mae, la D. Todo lo que tiene flechita abre algo y no me quedé pegado tocando cosas que no hacen nada. "Tu mes" dice lo que es. En la A toqué y toqué y nada, casi la cierro.»

## Los 3 problemas más graves

**A**
1. Las filas «Lo básico», «Tus deudas», etc. parecen tocables y no hacen nada. Fueron 4 toques muertos: eso hace abandonar a un usuario impaciente.
2. Para cambiar un gasto hay que adivinar que se entra por «Ver tu mes ›», un enlace pequeño.
3. El ahorro real (₡1,8 M) está abajo del todo. Arriba, «Apartá para imprevistos ₡60,000 ✓» parece la respuesta. Resultado: número equivocado.

**D**
1. «Ahorro de emergencia ₡60,000» en la fila: el número grande es lo del mes y lo que llevás va en letra chiquita. Engaña más que en A.
2. Nombres que no calzan: la fila dice «Ahorro de emergencia», pero la hoja que abre «Ver de dónde sale» (desde Hoy) sigue diciendo «Apartá para imprevistos». Además, la pestaña «Tu mes» y la hoja «Tu mes» son cosas distintas con el mismo nombre.
3. «De dónde sale» el pago a deudas se entiende solo a medias. «Sale de tu plan: mínimos + más» no le dice nada a alguien que no sabe qué es un mínimo. La instrucción para cambiarlo manda a otra pestaña y él no la leyó.

**Comunes (Hoy es igual en A y D)**
- «Lo que sigue: Carro · Vence el 20», con hoy 30 de setiembre. ¿Ya se venció? ¿Es el 20 de octubre? No queda claro.
- Hoy no da una orden de qué hacer con la plata. Dice qué pago viene, nada más.

## ¿Qué le falta para decirle qué hacer?
- Una sola frase-orden arriba en Hoy, con verbo y monto: «Hoy: no gastés más de ₡4,000 esta semana» o «El 24: pagá ₡X a la tarjeta, apartá ₡Y». Y un botón que la cumpla.
- Que el número grande de cada fila sea lo que la persona pregunta. En el ahorro, lo que llevás (₡1,8 M) debería ir grande y lo del mes chiquito.
- Todo lo que parece fila tiene que responder al toque, o no parecer botón.
- Fechas relativas: «en 20 días», «atrasado 10 días».
- Arrancar con los datos de Bryan, no con los de ejemplo. Si no, no se siente suya.

## Nota fuera del personaje
- Simular a alguien que lee poco con un modelo que lee todo es artificial. Yo **vi** el «llevás ₡1,800,000» y tuve que obligarme a ignorarlo por la regla. Una persona real a veces lo pesca de reojo y a veces no lee ni el título. El error de T4 es plausible, pero no está asegurado.
- «Lo primero y más grande» es una regla rígida. Bryan real podría haber tocado «Ya pagué» por reflejo en T6, o haber ido a Deudas en T3. Mis caminos son una muestra, no una distribución.
- No hay tiempo ni frustración real. Los 250 ms entre pasos no simulan que algo «tarda». Tampoco hay dedo gordo: toco el centro exacto de cada fila.
- En A, la pestaña «Tu plata» del primer toque la conté como avance. Si Bryan hubiera empezado por Deudas, habría abandonado T2.
- Los datos de ejemplo no calzan con la persona. Eso cambia cómo se leen los montos (₡16 M de deuda no es lo suyo).
- Probé una sola persona, una vez por versión y en orden fijo (A antes que D). En D ya sabía dónde estaba comida; eso puede favorecer a D. De todos modos, la diferencia de toques muertos (4 contra 0) sale del log y no depende del orden.
- Conteo exacto sacado de los `.log.json` (`p8-A-12.png.log.json`, `p8-D-09.png.log.json`). A: 12 eventos, 4 «toque sin nada». D: 9 eventos, 0 «toque sin nada».
