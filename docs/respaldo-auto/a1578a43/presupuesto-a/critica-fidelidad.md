# Crítica de fidelidad: diseño v1 contra 6l R y la ronda 2

Fecha: 2026-10-03. Crítico adversarial. Leí `diseno-v1.md`, `SINTESIS-R2.md` (recomendación 3, secciones b, d, e), `u2-diseno-A-y-D.md`, `u3-fallas-comunes.md`, el spec (6e9 B, 6l M, 6l R) y los informes R2 que se citan (T1 entero; T2, P2, P4, P5, P6, P10, P11, P12, P18, P21, P23, P26, P28, P29 y P33 en las partes de T4, T7, «Tu mes» y la fila «Lo que te queda»). Miré las capturas 01, 02, 03, 04, 06, 08, 09 y 11 de `diseno-v1/`.
Comprobé en la app (`actual/app/index.html` @ 241cbc7): los textos del recibo, de la fila del ahorro y del recorrido, y la cuenta con decimales (`trabajo-critica-fidelidad/deci.py`, Chromium, `money()` y `freeCash()` de la app).
No comprobé nada en iPhone. No construí la maqueta del diseño: lo que digo de ella sale de sus capturas y de `maqueta.py`.

---

## En corto

| # | Hallazgo | Gravedad |
|---|---|---|
| B1 | «Ver de dónde sale ›» al final de la tarjeta repite la cuenta, como «Ver tu mes ›» en A, y con otros nombres | bloquea |
| B2 | La pregunta 2 no da opciones reales, y «TU MES» encima del número le quita su nombre | bloquea |
| I1 | La fila del ahorro sigue abriendo «Agregué». Se pierde el camino con el que T1 encontró el ahorro en A | importante |
| I2 | Juntar las dos tarjetas no lo pide la decisión, y el dato que lo justifica no es de esa tarjeta | importante |
| I3 | La fila «Lo que te queda» sigue con forma de fila. 4 de los 10 toques perdidos no fueron por el cuadrito | importante |
| I4 | La cuenta a la vista puede no cuadrar por ₡1, y el caso de r04 no lo detecta | importante |
| I5 | Con la regla 9b y la prueba r10, una persona sin deudas ve «Tus deudas ₡520,000», y la prueba lo deja fijo | importante |
| I6 | Las fallas (b) y (c) entran sin preguntarle a Wilmer, y 6l R no las pide | importante |
| M1 | «Te llega al mes» va bajo «en este orden». El diseño mismo dice que no es un paso, y lo probado fue «Adónde va» | menor |
| M2 | Se quita la línea de la semana sin preguntar | menor |
| M3 | El consejo del día sigue entre la lista y el ahorro | menor |
| M4 | (c): «Al mes, en total» no dice qué es, la hoja sigue sin total y T3 no se mide | menor |
| M5 | Capturas: el aviso tapa la fila nueva, y en inglés a 320 el monto ocupa tres líneas, no dos como dice el diseño | menor |
| M6 | «32 de 36» exagera la queja del aguinaldo | menor |

---

## Bloquean

### B1. «Ver de dónde sale ›» al final de la tarjeta: es el «Ver tu mes ›» de A, con nombres distintos

- **Qué.** El diseño pasa la puerta al final de la tarjeta, justo debajo de una lista que ya es la cuenta entera: «Te llega al mes», cuatro filas y «Lo que te queda». La puerta abre el recibo, que muestra las mismas seis líneas con otros nombres:
  - «Lo básico (tu cálculo)» (`r_ess`);
  - «Pago a deudas» (`brk_debts`);
  - «Ahorro» (`brk_fund`);
  - «Gastos del año (una parte cada mes)» (`r_yearly`);
  - «Te quedan hasta el 24» (`r_left`).

  Es el mismo lugar y la misma función que tenía «Ver tu mes ›» en A.
- **Dónde.** 1.2, fila 4 («la misma puerta, al final de la tarjeta»). Sección 5, «Unir los nombres del recibo». Sección 6, «Toque perdido en Ver de dónde sale».
- **Evidencia.**
  - Toques perdidos en «Ver tu mes ›» porque repetía la lista:
    - T2: «¿Para qué, si es lo mismo?»
    - P26: «es la misma lista otra vez… ¿Para qué dos veces?»
    - P28: «Es la misma pantalla dos veces… ¿Cuál es la buena?»
    - P23: «abrió lo mismo que ya veía»
    - P6: «abre otra pantalla “Tu mes” con lo mismo»
  - Dos listas parecidas, pero no iguales:
    - T1 (D): «otra pantalla parecida pero no igual… ¿Cuál es el Tu mes de verdad?»
    - P5: «con las mismas cosas en otro orden».
  - El diseño lo anota como riesgo («hay que medirlo»), pero la medida ya existe: son seis personas.
  - La razón para dejar los nombres del recibo como están no se sostiene. 6l R solo dice que el recibo «conserva «Te quedan…»», es decir, el título; las filas no las fija.
- **Arreglo.** Preguntarle a Wilmer:
  - (a) Quitar la puerta de Tu plata. Cada fila ya abre lo suyo, y el recibo sigue a un toque desde Hoy. Son menos palabras. Se pierden en Tu plata el período, el «por día» y la frase honesta (6e9 B, v7.34).
  - (b) Dejar la puerta y que las filas del recibo usen los nombres de la lista, con claves que ya existen.

  Con cualquiera de las dos, sacar de la sección 6 este punto como «riesgo por medir».
- **Gravedad.** Bloquea: vuelve a poner lo que 35 de 36 marcaron en A, en el mismo lugar.

### B2. La pregunta 2 no da opciones reales, y «TU MES» encima del número le quita su nombre

- **Qué.** La pregunta 2 ofrece «(a) Así» y «(b) This month en inglés». No pregunta dónde va «Tu mes», que es la duda que u2 dejó abierta («¿rótulo de la tarjeta o en ningún lado?»). Además, con «TU MES» encima, el número grande se queda sin su nombre arriba:
  - el recorrido lo sigue llamando «Lo que te queda» (`ct_mn1_t`, captura 11: la burbuja dice «Lo que te queda» y la tarjeta dice «TU MES»);
  - cuando no alcanza, el número grande se cambió por una frase («No alcanza por ₡108,708» arriba y otra vez abajo, captura 04). Ese cambio nadie lo pidió.
- **Dónde.** 1.2, filas 1, 2 y 2b; 1.4, paso 1; 2.2; sección 8, pregunta 2.
- **Evidencia.**
  - En A, la tarjeta era «TU MES» con el número, y se leyó como el nombre del número:
    - P10: «Arriba dice “Tu mes ₡21,292”»
    - P18: «TU MES ₡21,292 … ¿otra vez Tu mes?»
    - P29: «ve «Tu mes ₡41,292»».
  - En D, el número decía «LO QUE TE QUEDA» y «Tu mes» era el nombre de todo (u2 §2, fila 3). T1 eligió D por esas dos palabras: «‹Tu mes› y ‹Lo que te queda› los entiendo sin pensar».
  - Pestaña y tarjeta con nombres distintos ya se criticaron en A:
    - P8: «“Tu plata” afuera, “Tu mes” adentro»
    - P4: «¿Tu plata, Tu mes, Te quedan… cuál es cuál?»
    - P21, P28 y P30: «tres nombres».

    Quitar la hoja saca un nombre, pero la pestaña y la tarjeta siguen distintas.
  - u2 §3, cosa 2: que «Tu mes» funcione como rótulo de una tarjeta dentro de «Tu plata» «no se probó».
- **Arreglo.** Reescribir la pregunta 2 con tres opciones:
  - (a) «TU MES» encima del número, como está.
  - (b) «Lo que te queda» sigue encima del número y «Tu mes» pasa a ser el rótulo de la lista. Es lo más parecido a D, que se probó: «Tu mes» envolvía la lista y el número se llamaba «Lo que te queda». Además arregla M1. Cuesta el rótulo «Cuando te pagan, en este orden», que P4 valoró («Eso sí me sirve»).
  - (c) Ningún «Tu mes»: cero textos nuevos, pero no cumple 6l R al pie de la letra.

  Decir que ninguna se probó como rótulo dentro de «Tu plata». El inglés va aparte.
- **Gravedad.** Bloquea: con la pregunta como está, Wilmer no puede elegir lo que 6l R deja abierto.

---

## Importantes

### I1. La fila del ahorro sigue abriendo «Agregué»: se pierde el camino de T1 en A

- **Qué.** La fila «Apartá tu ahorro de emergencia · Apartado ✓ · ₡60,000 al mes» abre `shFund('add')`. Es una hoja «Agregué a mi ahorro» con un campo «Monto» vacío y «Guardar», sin el saldo (`trabajo-critica-fidelidad/src.html`, línea 2455). En el A que se probó, esa fila abría la hoja del ahorro con ₡1,800,000.
- **Dónde.** 1.2, fila 10; 3 (b); 5, «Que la fila del ahorro abra una hoja».
- **Evidencia.**
  - T1 en A: «No bajé la pantalla; no sabía que seguía. Toqué la fila por el flechita y salió AHORRO DE EMERGENCIA ₡1,800,000».
  - En D, 12 se corrigieron tocando esa misma fila (SINTESIS d).
  - T4 es la única tarea que separa A de D (SINTESIS e).
  - Con el diseño, quien no baja y toca la fila cae en un formulario. El «A» que se va a construir no es el A que se midió en T4, y el diseño no lo dice.
- **Arreglo.** Pregunta para Wilmer:
  - (a) Que la fila baje a la tarjeta del ahorro, con el mismo mecanismo de «Gastos del año» (`data-scroll="fundCard"`). Así «Agregué» queda a un toque y no hace falta texto nuevo. Choca con 6e9 B («→ Agregué»), por eso decide él.
  - (b) Dejarla así y decir que T4 de A se midió con otro destino.
- **Gravedad.** Importante.

### I2. Juntar las tarjetas no lo pide la decisión, y el dato que lo justifica es de otra pantalla

- **Qué.** El diseño junta `#moneyCard` y `#payOrder` en una sola tarjeta y no lo pone entre las preguntas.
- **Dónde.** 1.2 (intro); 2.2, «Por qué hay que juntar las tarjetas… así se probó (T1: 0 fallas)».
- **Evidencia.**
  - La tarea T1 tuvo 0 fallas en A y en D porque «Todos la ven en Hoy» (SINTESIS d). No dice nada de la tarjeta de Tu plata.
  - u2 §4 pone «Una sola tarjeta» entre lo de A que «no entra sin decisión», y en §6.4 recomienda «nada de esto en esta tanda».
  - El mismo diseño reconoce que puede subestimar el costo en el recorrido de iPhone (6l G). Rompe a propósito 3 pruebas de `v734test` y 1 de `tourtest`.
- **Arreglo.** Quitar «T1: 0 fallas» como prueba de que funciona. Agregar la pregunta: una tarjeta o dos. Con la opción (b) de B2, las dos tarjetas pueden quedar como hoy.
- **Gravedad.** Importante.

### I3. La fila «Lo que te queda» sin cuadrito sigue con forma de fila

- **Qué.** El diseño quita el cuadrito. Pero la fila sigue en la misma columna que las otras, con la flecha escondida, igual que en A (u2, fila 13: «la flecha está escondida»).
- **Dónde.** 1.2, fila 13; 2.3.
- **Evidencia.** De los 10 toques perdidos en esa fila, cuatro no fueron por el cuadrito:
  - P10: «Las otras tienen flechita y esta no. Pensé que estaba trabado.»
  - P4 la tocó «porque las otras tenían flechita y creyó que abría algo».
  - P12 la tocó «pensando que ahí estaba el ahorro».
  - P29: «para ver detalle».
- **Arreglo.** Que se lea como el total del recibo y no como una fila más. Por ejemplo, el estilo `brkRow(…,'tot')`, que ya existe, fuera de la serie de `.row-btn`. Medir los toques perdidos ahí en la prueba con agentes, como ya planea el diseño.
- **Gravedad.** Importante.

### I4. La cuenta a la vista puede no cuadrar por ₡1, y el caso de r04 no lo detecta

- **Qué.** El diseño convierte la tarjeta en una resta a la vista: ingreso − filas = total. Cada monto se redondea por su lado (`money()` usa `Math.round`), y el total es `money(freeCash())`. Con decimales, que 6l M permite en los campos, no cuadra.
- **Dónde.** 6, «Decimales»; 7, r04 («decimales»); `maqueta.py`, línea 75 (salario 1,450,000.6, lo básico 800,000.6 y ahorro 60,000.6).
- **Evidencia.** Lo medí en la app (`deci.py`) con el ejemplo «base», salario 1,450,000.4 y lo básico 800,000.6:
  - las filas dicen ₡1,450,000 − ₡800,001 − ₡520,000 − ₡60,000 − ₡28,708 = **₡41,291**;
  - el total dice **₡41,292**.

  El caso del diseño cuadra de casualidad, así que r04, como está escrita, no puede fallar: rompe la regla 12. En dólares (`$`), el redondeo es a $1. La SINTESIS (d) pone como condición para usar la app «que un número no deje de cuadrar».
- **Arreglo.**
  - Usar 1,450,000.4 / 800,000.6 como control de r04 y verla fallar.
  - Decidir antes de construir:
    - (a) aceptarlo;
    - (b) redondear cada parte una sola vez dentro de `freeCash()`. Eso toca Hoy, el recibo y `mathcheck.py`, regla 10.

    Decide Wilmer.
- **Gravedad.** Importante (regla 10).

### I5. Con la regla 9b y r10, una persona sin deudas ve «Tus deudas ₡520,000»

- **Qué.** Para que la lista cuadre, la regla 9b muestra la fila «Tus deudas · Al mes, en total · ₡520,000» aunque todas las deudas estén en 0. La prueba r10 lo deja como comportamiento correcto. El diseño manda la causa (`S.budget` no baja a 0) a «otra tanda».
- **Dónde.** 1.2, fila 9b; 6, «Sin deudas»; 7, r10.
- **Evidencia.** Captura 06-sin-deudas (`maqueta.py`, línea 72: `S.debts.forEach(d=>d.balance=0)`): sale «Tus deudas · Al mes, en total · ₡520,000». Mostrar eso es nuevo. Hoy la fila se oculta sin deudas (`live.length?`).
- **Arreglo.** Hacer la pregunta ahora, como pregunta 5: al terminar las deudas, ¿el pago a deudas pasa a 0, o al ahorro? Mientras tanto, r10 no debería afirmar que la fila sale con ₡520,000.
- **Gravedad.** Importante.

### I6. Las fallas (b) y (c) entran sin preguntarle a Wilmer

- **Qué.** Solo la (d) espera el sí de Wilmer. La (b), «₡60,000 al mes», y la (c), que la fila no saque a Hoy y cambie de subtítulo, entran como decididas. Las dos se ven en pantalla y la (c) además cambia lo que hace la fila.
- **Dónde.** En corto; 3; 7, pasos 5 y 6; 8.
- **Evidencia.** 6l R toma solo la recomendación 3. La SINTESIS dice de la 2: «Son hallazgos del spec, no de esta decisión». La regla 1 de CLAUDE.md dice que todo cambio visual o de comportamiento se propone y Wilmer lo aprueba.
- **Arreglo.** Agregar las dos a la sección 8, con sus opciones.
- **Gravedad.** Importante.

---

## Menores

- **M1. «Te llega al mes» bajo «Cuando te pagan, en este orden».**
  - El diseño se contradice. En 1.4 dice «la primera fila sería «Te llega al mes», que no es un paso». En 2.1 dice que el rótulo con esa fila «se lee como lo que pasa cuando te pagan». El paso 2 del recorrido sigue diciendo «Seguí este orden.» (`ct_mn2_b`).
  - Los elogios a la fila se hicieron con el rótulo «Adónde va»: P22 («lo que entra, adónde va»), P29 («entra tanto, va a tanto») y P33 («debajo adónde va… se lee como una cuenta»).
  - u2 dejó esta duda como pregunta, y el diseño la contestó solo.
  - Arreglo: pregunta a Wilmer. La opción (b) de B2 la resuelve.
- **M2. La línea «Lo que te queda: unos ₡9,000 por semana.» se quita sin preguntar.** u2 §6.3 la dejó como pregunta, y 6e9 B la nombra en la lista. Va de acuerdo con la regla de menos palabras, pero tiene que ir en la sección 8.
- **M3. El consejo del día sigue entre la lista y el ahorro.**
  - Cinco personas tropezaron con el consejo puesto ahí, antes del ahorro: P6 («¿y esto qué tiene que ver aquí?»), P10 («¿por qué me lo ponen aquí en medio?»), P11 («¿Esto es para gente de oficina?»), P19 («raro, pero sigo») y T2 («parece un anuncio»).
  - El diseño descarta subir el ahorro porque «ya está a la vista». Pero T1 no bajó la pantalla.
  - Arreglo: preguntar si el ahorro va antes del consejo. Cuesta cero texto.
- **M4. (c) arregla el salto, no el porqué de T3.**
  - «Al mes, en total» no dice qué incluye (los pagos más lo de más). La causa de T3, 11 de 36 en A y D, es «no saben qué es».
  - La hoja sigue sin total. T1: «Tendría que sumarlos para ver si da 520».
  - Ninguna de las dos salidas de la recomendación 2(c) se construye: ni una línea que diga qué es, ni abrir el plan.
  - Arreglo: decirlo así y medir también T3 en la prueba con agentes.
- **M5. Capturas.**
  - El aviso «Logro nuevo» tapa la fila «Lo que te queda» en 02, 03 y 06, que es justo lo nuevo que Wilmer tiene que aprobar.
  - En 03 (inglés, 320 px, noche) se lee «₡60,000 / a / month» en tres líneas. La sección 6 dice dos. r07 solo mira palabras partidas, así que no lo atrapa.
  - Arreglo: capturas sin el aviso, y que r07 cuente las líneas del monto.
- **M6. «32 de 36» exagera la queja del aguinaldo.** Ese número junta el aguinaldo y los datos ajenos. El monto del aguinaldo puesto lo nombran 23 informes (u2 §5). Corregir el número en la pregunta 4.

---

## Las quejas que la ronda 2 repitió en A y en D, con este diseño

| Queja (R2) | Qué hace el diseño | ¿Queda resuelta? |
|---|---|---|
| Dos «Tu mes» (35 de 36) | Saca la hoja y queda un solo rótulo | **En parte.** Siguen «Tu plata» afuera y «Tu mes» adentro (P8, P28), y la misma cuenta a un toque, con otros nombres (B1, B2) |
| El ahorro con dos nombres (30) | No lo toca. G0 ya unificó la fila y la tarjeta (u3 b) | **Sin probar.** El recibo dice «Ahorro» y la hoja «Agregué a mi ahorro». u2 y u3 no coinciden en si eso es un segundo nombre |
| ₡60,000 leído como lo ahorrado (19; T4: 9 en A y 14 en D) | Agrega «al mes» | **En parte.** «Apartado ✓» en verde sigue, y el toque cae en un formulario (I1) |
| La fila con cuadrito (10) | La deja en texto plano | **En parte.** La forma de fila sigue (I3) |
| «Según el plan» / «mínimos» (15; T3: 11 y 11) | G0 cambió las palabras. El diseño pone «Al mes, en total» | **No medido.** No dice qué incluye (M4) |
| «Tus deudas» saca a Hoy (29 informes) | La hoja abre encima | **Sí**, si Wilmer aprueba (c) (I6) |
| Sumar a mano 140 + 165 + 215 (parte de los 16) | No agrega total | **No** |
| Aguinaldo del ejemplo (23 nombran el monto) | Aguinaldo 0 en los 7 ejemplos | **Sí**, con el sí de Wilmer |
| «Vence el 20» (36 de 36) | Lo deja para una tanda aparte | **No** en esta tanda. Va de acuerdo con la recomendación 2, pero la prueba con agentes del paso 8 lo va a volver a marcar |
| Ingreso «el 24» / «al mes» (32) | Pone el ingreso como primera fila. La hoja que abre trae la frase de quincena | **No.** Queda más a la vista (T1: «otra vez ese millón que no es mío»), y «₡1,450,000 el 24» sigue en los ejemplos |
| «Tu plata» no dice qué hay (13) | Fuera de alcance (recomendación 4) | Pregunta abierta, de acuerdo con 6l R |
| «Por semana» contra «por día» (T1: 709 × 7) | Sin cambio. «Por día» queda a un toque (B1) | **No** |

---

## Cómo llegué aquí

- **Supuse** que «A» en 6l R es la Tu plata de la app más las tres cosas, como el diseño. No discuto esa base. Cuando hablo del «A que se probó», es el prototipo r2d descrito en u2.
- **Lo que más pesé:** las citas textuales de los informes y lo que se mide en la app. Por encima, los conteos de la síntesis. Cada hallazgo tiene un archivo y una línea. Lo que no pude sostener lo dejé fuera, por ejemplo que «al mes» en verde compita como la letra gris del Marchamo: en la captura 02 va del mismo color y tamaño que el monto.
- **Dudas.**
  - La gravedad de B1 y B2 es criterio mío. Las marqué «bloquea» porque repiten lo que la decisión quería quitar, y porque la pregunta 2, como está, no deja elegir.
  - La opción (b) de B2 es propuesta mía. Se parece a D, pero tampoco se probó como rótulo dentro de «Tu plata».
  - Leí solo partes de 15 informes, no los 36 enteros.
- **Sesgos posibles.** Mi papel era buscar fallas, así que pude leer con más dureza que una persona. Las personas son simuladas: las citas valen como «el prototipo provocó esto», no como dato de gente real. La síntesis, u2, el diseño y esta crítica salen del mismo tipo de modelo.
- **Skills:** revisé la lista. `artifact-design`, `docs` y `dataviz` no aplican: el orquestador pidió un `.md` en una ruta fija, sin gráficos.
- **No toqué nada en `/home/user/Homecoming`.** Escribí este archivo y `trabajo-critica-fidelidad/` (`deci.py`, y `src.html`, que es la app sin la línea WEBP, para leer).
