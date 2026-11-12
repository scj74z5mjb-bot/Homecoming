# Prototipo 6l contra la sesión de la tester: síntesis

2026-10-02 · prototipo `proto/union` @ `17ec9cb` (caché `homecoming-v7.52`) contra v7.51.
Fuentes: 10 personas (`personas/*/informe.md`; T1 y T2 leídos completos), 8 frentes adversariales (`adv/*/informe.md`), recorrido (`../tour/`), `MEDICION.md`, `SUITE.md`, `UNION-v751.md`, maquetas B.3–B.5 (`../maquetas/`) y la sesión real (`docs/investigacion/2026-09-30/simplificar/00-sesion-beta-tester.md`). Datos en `datos.json`.

**En una frase:** la pantalla quedó más corta, más grande y más clara (letra, Progreso, elegir camino, idioma). Pero el camino que hace toda persona nueva (pagar en Hoy y después armar el plan) termina en un número que asusta: 10 de 10 personas vieron «Este mes pagás» con el pago contado dos veces. No está listo para mostrarlo a gente sin arreglar eso, «Más abajo» encima de la fecha y los 11 bloqueantes de los adversarios.

---

## (a) Los 8 golpes de la sesión, uno por uno

| # | Lo que le pasó a la tester | Ahora | Estado |
|---|---|---|---|
| 1 | Bienvenida en inglés; no encontró el español | Arranca en español siempre; píldora «English» arriba. 10/10 la vieron en español | **Resuelto** (queda la fecha 10/15/2026 del campo nativo, 9/10) |
| 2 | Las 3 preguntas: mucho texto, «salario» no le calzaba | 276 → 231 palabras; la pregunta 3 nombra pensión, alquileres y negocio. T0 «sí» 10/10 | **A medias**: después todo dice «hora de trabajo», «salario», «hasta que te paguen el 30» |
| 3 | No vio Saltar/Siguiente; tocó Hoy y se perdió; no sabía bajar | Botones grandes (10/10 los vieron); tocar pestañas no lo cierra; «Más abajo» avisa | **A medias**: tocar una pestaña no hace nada y no dice por qué (10/10 perdieron ese toque); «Más abajo» tapa la fecha del pago (9/10); 2 bloqueantes nuevos del recorrido |
| 4 | No entendió los tutoriales de cada pestaña | 143 → 144 palabras: no se tocaron. El consejo «Tu plan» promete «el mes en que terminás» y no se ve (6 personas) | **No** |
| 5 | Armá tu plan: «muchas cajas» | Paso 1 creció (125 → 140 palabras); ningún paso con el botón a la vista a 320; T5 «a medias» 9/10 | **No**, y se siente peor: 10/10 ven el doble conteo al terminar |
| 6 | Letra pequeña que compite | Bajo 14 px: 44 % → 0 %; bajo 16 px: 89 % → 15 %; gris: 77 % → 25 %; 17 → 7 tamaños | **Resuelto** en medición (falta iPhone y anteojos) |
| 7 | Elegir camino: abrumador (lo que Wilmer más quiere quitar) | 178 → 59 palabras (441 → 138 con la hoja); «Te sugiero… Dale, por esa». Nadie se trabó con palabras | **A medias**: «la que cobra más intereses» con tasas iguales o «No la sé» (4 personas); no se puede elegir la otra cuando dan igual; «Seguir con X» falso (F4 B1) |
| 8 | Progreso: tabla enorme, mucho desplazar | 3,42 → 1,95 pantallas; 467 → 71 palabras. T10 «sí» 8/10 | **Resuelto** («15 %» sin decir de qué; frase del primer sticker falsa, F4 B2) |

Segunda ronda de la sesión: el ícono de Tu plata (medusa/campana) quedó **resuelto** (bolsa con ¢; 10/10 la reconocieron; P18: «¢ es céntimo»). Ajustes **mejoró** (2.513 → 1.085 px), pero «Más» abruma (T1: siete ejemplos y mucho texto). Las minicuotas ya se pueden anotar: 9/10 lo lograron con tres cajas, y el adversario encontró 3 bloqueantes.

**Lo que no esperábamos:** el peor golpe de esta ronda no estaba entre los 8. Es el doble conteo de «Todas mis deudas», y **ya estaba en la v7.51**: `monthPayments` es idéntica en las dos versiones. Suma los pagos del mes de una deuda quitada (decisión 6e5 de v7.25) y además reparte el plan completo entre las deudas nuevas. Antes casi nadie llegaba ahí. Ahora el camino natural (pagar en Hoy y después armar el plan) pasa por ahí siempre. Ningún adversario lo vio; lo vieron las 10 personas.

---

## (b) Tareas por persona

Logrado: ✓ sí · ½ a medias. Entre paréntesis, toques / perdidos.

| Persona | T0 | T1 | T2 | T3 | T4 | T5 | T6 | T7 | T8 | T9 | T10 | T11 | Intuitivo | ¿La usaría? |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 Doña (62, renta) | ✓ 8/0 | ✓ 5/1 | ½ 0/0 | ✓ 2/0 | ½ 3/0 | ½ 17/0 | ✓ 3/0 | ✓ 7/0 | ✓ 6/0 | ✓ 5/1 | ½ 3/0 | ✓ 6/0 | 3 | quizá |
| T2 la hija (30) | ✓ 8/0 | ½ 3/1 | ✓ 0/0 | ✓ 2/0 | ✓ 3/0 | ✓ 37/2 | ½ 4/0 | ✓ 10/0 | ✓ 9/2 | ✓ 5/0 | ✓ 3/0 | ✓ 29/2 | 3 | quizá |
| P5 Ligia (61, pensión) | ✓ 7/0 | ✓ 6/1 | ½ 0/0 | ✓ 2/0 | ✓ 3/0 | ½ 23/2 | ½ 2/0 | ½ 15/5 | ✓ 6/1 | ✓ 9/0 | ✓ 5/0 | ✓ 3/0 | 3 | quizá |
| P12 Carmen (72, pensión, 320) | ✓ 8/0 | ✓ 5/1 | ½ 0/0 | ✓ 2/0 | ½ 3/0 | ½ 27/0 | ✓ 0/0 | ✓ 7/0 | ✓ 6/0 | ½ 3/0 | ½ 3/0 | ✓ 11/0 | 3 | quizá |
| P14 Rosa (56, pulpería) | ✓ 7/0 | ✓ 6/1 | ½ 0/0 | ✓ 2/0 | ½ 3/0 | ½ 27/3 | ½ 3/2 | ✓ 7/0 | ✓ 6/0 | ✓ 5/1 | ✓ 4/0 | ✓ 0/0 | 3 | quizá |
| P6 Josué (22) | ✓ 8/0 | ✓ 5/1 | ½ 0/0 | ✓ 2/0 | ✓ 3/0 | ½ 28/4 | ½ 3/0 | ✓ 10/0 | ✓ 7/0 | ✓ 13/2 | ✓ 5/0 | ✓ 19/0 | 3 | quizá |
| P7 Valeria (24) | ✓ 8/0 | ✓ 4/2 | ✓ 0/0 | ✓ 2/0 | ½ 3/0 | ½ 20/0 | ½ 6/1 | ✓ 8/0 | ✓ 6/0 | ✓ 4/0 | ✓ 2/0 | ✓ 14/0 | 3 | quizá |
| P9 Sofía (26) | ✓ 8/0 | ✓ 7/1 | ½ 1/0 | ✓ 2/0 | ✓ 3/0 | ½ 27/1 | ½ 1/1 | ✓ 7/0 | ✓ 6/0 | ✓ 5/0 | ✓ 3/0 | ✓ 7/2 | 4 | quizá |
| P18 Carlos (45, contador) | ✓ 11/0 | ✓ 5/1 | ✓ 0/0 | ✓ 6/0 | ✓ 4/0 | ½ 41/0 | ½ 8/0 | ✓ 16/0 | ✓ 10/0 | ✓ 16/2 | ✓ 5/0 | ✓ 7/0 | 4 | quizá |
| P22 Andrés (41, TI) | ✓ 8/0 | ✓ 5/1 | ½ 0/0 | ✓ 3/0 | ✓ 3/0 | ½ 51/0 | ½ 8/0 | ✓ 9/0 | ✓ 8/0 | ✓ 13/2 | ✓ 5/0 | ✓ 3/0 | 4 | quizá |
| **Logrado del todo** | **10** | **9** | **3** | **10** | **6** | **1** | **2** | **9** | **10** | **9** | **8** | **10** | 3,3 | 10 «quizá» |

Lo que se lee de la tabla:
- **Bien:** primer uso (T0), «Ya pagué» (T3, 2–3 toques), día de pago e idioma (T8), compra a cuotas (T7) y el ícono (T9).
- **Mal:** Armá tu plan (T5: 1/10, con 30 toques de promedio y hasta 51), cuota y mínimo (T6: 2/10; se explica solo dentro del formulario) y Hoy sin tocar (T2: 3/10, porque «Más abajo» tapa la fecha).
- **A medias:** plata extra (T4: 6/10). La pregunta dice «te cayó plata» y la hoja dice «un pago que ya hiciste».
- **Ninguna persona dijo «sí, la usaría».** Las 10 dicen «quizá». Las de 4 en intuitivo son las que leen más (P9, P18, P22).

---

## (c) Lo que rompieron los adversarios

Pasaron sin bloqueantes: **F1 letra, F2 primer uso, F5 Ajustes, F6 Tu plata.** No pasaron: **F3 nombres, F4 una cosa, G recorrido, B5 cuotas.**

### Bloquea (13: 10 del prototipo y 1 que ya pasaba, de los adversarios, más 2 de las personas)

**Del prototipo**
1. **F3** La deuda de la bienvenida («Todas mis deudas») se llama «Tu cuota» / «Your installment». Pasa en el camino de toda persona nueva.
2. **F3** Día 31 en un mes de 30: la misma tarjeta dice «toca pagar el 30» y «toca pagar el 31».
3. **F3** Solo compras a cuotas: Hoy dice «Tu deuda… 0 h · ₡0» y Deudas dice ₡150,000. Sale de 6l D2; decide Wilmer (D9).
4. **F4** Camino C: después de tocar la fila-puerta dice «Tu plan empieza por X / Seguir con X», aunque el plan guardado empieza por otra.
5. **F4** Progreso B sin nada ganado: los que siguen son «Tu plan armado» y «Tus gastos en orden», y la frase dice «Tu primer sticker llega con tu primer pago».
6. **G** Si el dedo ya estaba apoyado cuando abre el consejo, la página baja y el consejo se va de la pantalla. Queda sin salida (solo atrás o Escape). En iPhone no está confirmado.
7. **G** Al volver el recorrido después de tocar lo iluminado, la página salta arriba en un cuadro (hasta 1.063 px).
8. **Cuotas** «Desde noviembre te quedan ₡15,000 más al mes» es falso: el plan manda esa plata a otra deuda.
9. **Cuotas** «Termina en», «faltan N» y el .ics cuentan solo la cuota; el motor les suma lo de más. Ejemplo: septiembre de 2028 contra 11 meses.
10. **Cuotas** Un pago de más en una compra a cuotas se guarda como «Intereses», y la misma hoja dice «no cobra intereses».

**Ya pasaba en la v7.51**
11. **F4** «Nada más que hacer hasta que te paguen el 24» con pagos que vencen antes. Hoy A ahora lo deja siempre a la vista.

**Traídos de las personas** (los adversarios no los marcaron)
- **P1** Doble conteo de «Todas mis deudas» al terminar Armá tu plan (10/10). Ya pasaba en la v7.51; ahora es el camino de todos.
- **P2** «Más abajo» tapa la deuda y la fecha del pago en Hoy (9/10) y, a 320, a medias el botón «Empezar» en Deudas (P12). F2 dijo que «nunca queda encima de un botón»: P12 lo contradice.

Además, las personas encontraron estas fallas, que no bloquean pero pesan:
- **Día de una compra a cuotas:** el campo viene con «1». Al escribir 20 queda 120 y se guarda en silencio como el 31 (P5). Si el día ya pasó, la compra sale como «próximo pago el 1» cuando hoy es 15 (T2).
- **«La que cobra más intereses»:** lo dice con tasas iguales o «No la sé» (P5, P6, P9, P14).
- **Guardar en Ajustes:** cierra sin decir que guardó (P5, P12, P18).
- **Agregar una deuda:** lo de más baja en silencio (P6, P7, P18, P22, T2).

### Menor (del prototipo)
- **Letra:**
  - un gris de 17 px que ya no está bajo el número grande;
  - la nota del interés supuesto muestra una sola tasa;
  - «20 %» y «20%».
- **Primer uso:**
  - a 320, «Más abajo» tapa el aviso de la pregunta 3;
  - la tarjeta del nombre empuja «Ya pagué» fuera de la pantalla a 320, 375×667 y 390×664;
  - la píldora no es «siempre visible»;
  - el recorrido que se cierra a medias solo vuelve al recargar;
  - el nombre se pierde si recargás antes de «Listo».
- **Nombres:**
  - «semana de tu trabajo» en el paso 4;
  - el mismo dato con cinco nombres;
  - «Tu mínimo es ₡0» con un préstamo;
  - «Cuál va primero» con una sola deuda;
  - el inglés del ingreso quedó viejo;
  - el spec se contradice en la tercera fila.
- **Una cosa:**
  - un pago vencido dice «Toca pagar el 5» el 26;
  - con todo pagado, «Tu próximo pago / ₡0»;
  - la fila-puerta no dice cuál es la tuya;
  - la puerta del calendario descarga un archivo.
- **Ajustes:**
  - el error del respaldo ya no se ve;
  - lo escrito sin guardar se pierde al pasar por las puertas;
  - el spec da una razón que no calza;
  - una clave quedó sin usar.
- **Tu plata:** las monedas raras que llegan por archivo; ¥ está en el spec pero no se puede elegir.
- **Recorrido:**
  - el nombre a medio escribir se pierde;
  - «Tu plan» se corta a media frase a 375×553;
  - una franja oscura a 430/440.
- **Cuotas:**
  - «0 h» con solo cuotas;
  - «Ver deuda por deuda» abre un número distinto;
  - la ayuda nombra a Credix y el ejemplo lo pone al 36 %;
  - la ayuda va debajo del día;
  - el .ics de la última cuota pagada a medias trae el monto entero;
  - los nombres van sin «y»;
  - la lista va en el orden en que se anotaron;
  - con el respaldo, la v7.51 recibe cuotas y calcula distinto;
  - un archivo viejo deja la compra como préstamo al 0 %.

### Ya pasaba en la v7.51
- Palabras partidas a 320.
- Texto de los stickers de código a 3–5 px.
- Salario 0 por archivo.
- Un aviso de logro encima de la confirmación de borrar.
- Sin ingreso no se puede seguir.
- Con el teclado, el foco se sale del recorrido.
- Con todo pagado, «₡135,000 más que tus pagos».
- Aguinaldo «₡0 a —».
- El día 15 que la bienvenida inventa ahora es el titular de Hoy.
- Horas en la hoja de la deuda y en «Ya pagué».
- «Pago a deudas» en el recibo.
- El recorrido promete el mes en que terminás.
- Cargar un ejemplo con el respaldo encendido pisa el otro teléfono.
- «Pago anotado» tapado por el aviso de logro.
- «Primero Tele, la más pequeña».
- Agregar una deuda se come lo de más.
- Lo que pasa del saldo se guarda como intereses.

**Suite:** 27 de 27 pruebas pasan y no hay errores de consola. Ninguna prueba ve el doble conteo, «Más abajo» encima del texto ni los bloqueantes de arriba. Que la suite pase no alcanza.

---

## (d) Medición antes y después (v7.51 → prototipo)

| Qué | v7.51 | Prototipo |
|---|---|---|
| Palabras antes de hacer nada (tester, 390) | 553 | **458** (−17 %) |
| Hasta el primer pago con Armá tu plan: pantallas / palabras / decisiones | 22 / 1.327 / 22 | 20 / 1.121 / 21 |
| Camino corto con «Ya pagué»: pantallas / palabras | 13 / 650 | 11 / 496 |
| Palabras bajo 14 px / bajo 16 px / en gris | 44 % / 89 % / 77 % | **0 % / 15 % / 25 %** |
| Tamaños de letra | 17 | 7 |
| Cifras que compiten al abrir Hoy (390) | 10 | 2–6 |
| Hoy a 320, pantallas (tester) | 3,70 | 2,91–3,31 |
| Progreso a 320 (persona nueva): pantallas / palabras | 3,42 / 467 | **1,95 / 71** |
| Elegir camino: palabras (con hojas) | 178 (441) | **59 (138)** |
| Consejos de las otras pestañas | 143 | 144 (igual) |
| Paso 1 de Armá tu plan (préstamo) | 125 | 140 (peor) |
| Pantallas con el botón para seguir escondido | 10 de 21 | 9 de 19 |
| Nombres del pago de una deuda | 6 | 5 |
| Ajustes, alto | 2.513 px | 1.085 px |

Lo que salió peor o igual:
- La tarjeta del nombre esconde el pago y «Ya pagué» la primera vez a 320.
- Armá tu plan sigue igual de largo.
- Las decisiones casi no bajan (22 → 21).
- Los consejos de las pestañas no cambiaron.

---

## (e) Lo que decidís ahora

Primero, lo que no necesita decisión, porque es arreglar lo que miente:
- F3 B1 y B2.
- F4 B1, B2 y B3.
- Los dos bloqueantes del recorrido.
- Cuotas B2 y B3.
- El campo del día que viene en «1».
- «La que cobra más intereses» cuando las tasas son iguales.

Lo que cambie un texto va al spec y a vos antes que al código (reglas 1 y 7).

| | Pregunta | Recomiendo | Confianza |
|---|---|---|---|
| **D1** | Pagos anotados a «Todas mis deudas» al armar el plan (10/10 vieron el doble conteo) | **(b)** Lo ya pagado este mes cuenta como el pago del mes del plan nuevo. Si alcanza, Hoy dice «todo pagado». Si no, pide solo lo que falta. Los saldos no se tocan | Alta en que hay que cambiarlo; media en la forma |
| **D2** | «Más abajo» encima de la fecha del pago | Que esquive también el texto de la tarjeta principal y los avisos, y que se vaya sola a los 3 s o al primer movimiento | Alta |
| **D3** | Palabras para quien no tiene salario | Palabras neutras: «el día en que te llega la plata», «hasta que te llegue». Las horas se quedan | Media |
| **D4** | Forma de resaltar el monto | **D** («Esto pagás al mes»), quitando «al mes, a tus deudas» que va justo debajo. Es texto nuevo ES/EN | Media-alta (8/10) |
| **D5** | Camino C (B.3) | **(b) frase y dos botones**, con la otra opción nombrada por lo que es y el paso 5 diciendo primero por cuál empieza | Media |
| **D6** | Ajustes (B.4) | **(b) una fila por dato**, más un aviso corto al guardar | Media |
| **D7** | Compra a cuotas (B.5) | **(b)+(c)** y la frase **(ii)** «Zapatos: última cuota este mes». La (i) hay que quitarla igual | Media-alta |
| **D8** | Lo de más al agregar una deuda | Mantener lo de más y decir antes de guardar «Tu pago al mes pasa a ₡X» | Media |
| **D9** | Solo compras a cuotas: «₡0» en Hoy | Si no hay deudas con interés, las horas cuentan las cuotas | Media |
| **D10** | «¿Te cayó plata extra?» contra «un pago que ya hiciste» | Que el botón diga lo que hace («Le metí plata extra a una deuda»). Lo de repartir solo sigue pendiente | Media |
| **D11** | Píldora del idioma «siempre visible» | Dejarla como está: nadie la necesitó | Media |

**Mi recomendación aparte:**
1. No mostrar este prototipo a personas reales todavía.
2. Primero, una tanda de arreglos sin decisión más D1 y D2. Son los que atacan el golpe 3 y lo que más sintieron las 10 personas.
3. Después, una prueba con 5 personas reales que incluya a la tester y a su hija. La tarea central: «pagá en Hoy y después armá tu plan».
4. Elegí D5, D6 y D7 viendo las maquetas, pero sin cerrarlas hasta esa prueba.

Confianza: alta en el orden y media en que eso solo alcance para el golpe 5 («muchas cajas»). Armá tu plan no se simplificó, y ninguna opción de este abanico lo ataca de frente.

---

## (f) Qué sigue siendo simulación

- **Las 10 personas son el mismo modelo** que escribió el prototipo y las opciones. Las citas son inventadas a partir del perfil, y «intuitivo 3–4» y «quizá» son juicios del agente. **T1 no es la tester:** es una simulación de su perfil.
- **Todo corrió en Chromium, no en un iPhone.** No hubo Safari, letra del sistema, teclado del teléfono ni gesto de atrás de verdad. Tampoco la app instalada ni el visor de Claude. El bloqueante 6 del recorrido depende de cómo trata Safari un gesto ya empezado.
- **Reloj fijo y teléfono en en-US.** La fecha 10/15/2026 sale del campo nativo con ese idioma. En un iPhone con región Costa Rica puede salir distinta.
- **Nadie leyó con anteojos.** La letra se midió en píxeles y contraste, no con una persona de 60 años.
- **Resalte:** la forma C no la vio nadie, probablemente por el método (capturas cada 150–250 ms con el reloj instalado). La E no se mostró a las personas. Que 8 de 10 elijan D lo dicen agentes que leen todo.
- **Los toques los contó cada agente a su manera.** Algunos cuentan como toque escribir en un campo o deslizar. Algunos toques son de preparación (T2: 29 en T11). Sirven para comparar tareas, no personas.
- **Las maquetas B.3–B.5 no las vio ninguna persona.** Sus recomendaciones son del mismo modelo que las dibujó.
- **No se midió** si se entienden los consejos de las pestañas (golpe 4), cuánto pesa la app en 4G, ni la memoria en un iPhone viejo.

## Cómo llegué aquí

- **Supuestos:**
  - Tomé «los 8 de la sesión» como los 8 puntos de «Qué pasó, en orden».
  - Para saber si el doble conteo ya pasaba en la v7.51 comparé `monthPayments` y el texto `wz5_month_diff` en las dos versiones. Son idénticos, pero no lo corrí en la v7.51 con Playwright.
- **Qué pesé más:**
  - Lo que vieron muchas personas por encima de lo que vio un solo adversario.
  - Lo que dice algo falso sobre la plata por encima de lo visual.
- **Dudas:**
  - El orden de D3, D8 y D9 es criterio mío.
  - El conteo de «Más abajo» (9/10) salió de las citas y las trabas de cada informe, no de una medición.
- **Sesgos:**
  - Soy el mismo modelo que construyó y probó todo, y eso me empuja a ver mejoras. Por eso puse arriba lo que no mejoró: los golpes 4 y 5, el doble conteo y que nadie dijo «sí».
