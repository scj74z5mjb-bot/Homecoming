# Revisión de la cuenta · borrador «El presupuesto del PRO (v7.80)» · 28 oct 2026

Solo lectura. Esfuerzo xhigh, visto en la sesión a las 07:38Z.
- **Borrador:** `docs/investigacion/2026-10-28/pro-presupuesto/spec-borrador.md` en `claude/dreamy-faraday-wt46rh` @ **fbfd895** (con los 10 arreglos del revisor anterior).
- **Contra:** el spec 6q (y 6t) de `proto/v7702-codigo` @ 6e516f59, y el `app/index.html` de esa rama (la v7.70.2).
- **Revisión anterior:** `/mnt/project-files/app/pro-presupuesto/revision-borrador-2026-10-28.md`. No la repito.
- **Pruebas y salidas:** `v780-pruebas/presupuesto/` (ver «Lo que corrí»).

## Veredicto

**La cuenta de la tarjeta está bien.** B4, B5 y B6 cuadran. El invariante `X = Σ r_i − O` vale siempre: 0 fallas en 3,500 estados al azar. La maqueta da exacto: ₡279,100 de ₡800,000 y Gustitos −₡8,900. «Arranca limpio» también da: el 1 de noviembre todo vuelve a su monto.

**No está listo para la tanda a Wil.** Hay dos cosas que bloquean:
1. **Puede haber dos números de lo básico** (B2), aunque el borrador dice que no.
2. **Tres de las B no se pueden construir como están escritas** (P1 B, P3 B, P4 B). Si Wil elige una de esas, quien construye tiene que adivinar la cuenta.

Además, cada pregunta tiene un caso que falta (abajo), y la quincena da un «no alcanza» falso cuando el alquiler se paga entero en la segunda mitad.

No hay pregunta nueva para Wil en este informe. Lo que pido es que App complete las opciones antes de mandarle la tanda.

## Bloquea

### 1 · Dos números de lo básico (B2 y B1)

El borrador dice: «Hay un solo número de lo básico». Eso vale solo si nada cambia `S.essentials` sin pasar por «Cuánto va a cada grupo». En el código de la v7.70.2 hay cuatro caminos que lo cambian:
- **Ajustes o la hoja «Lo básico» con el PRO apagado.** Al prender, se abre «Cuánto va a cada grupo». Pero si la persona la cierra sin guardar, `S.essentials ≠ Σ a`.
- **Restaurar un archivo** (`restoreFromFile`, sinarte 2412). Trae `essentials` y `S.pro` por separado. B1 valida cada grupo, pero no que `Σ a` dé lo básico ni que `Σ a > 0`.
- **El respaldo entre teléfonos.** `essentials` está en `SH_KEYS` (sinarte 3505) y `S.pro` no (70-Q14). Si el otro teléfono cambia lo básico, este queda con los grupos viejos. El respaldo está apagado en la beta (T056), pero el código existe.
- **Un archivo con todos los montos en 0.** Entonces `M = 0` y B6 divide entre 0. La pantalla 3 no deja guardar una suma de 0, pero un archivo sí la puede traer.

En ese estado la tarjeta dice `M` y Hoy dice `ess`, y son números distintos. La prueba «`ess = M` con el PRO» fallaría.

**Arreglo propuesto (no es regla de cálculo nueva; es decir en qué estado está la app):**
- `M = Σ a` solo si `Σ a > 0` y `Σ a = round(S.essentials)`.
- Si no, la tarjeta está en el estado de B0: «Repartí lo básico en grupos ›», con los montos guardados ya escritos en los campos, y la cuenta usa `round(S.essentials)`.
- B1 descarta un `S.pro.grp` con `Σ a = 0`.

### 2 · P1 B, P3 B y P4 B no tienen cuenta

Las cuatro preguntas no son independientes. La combinación recomendada (A, A, A) está bien y se puede construir. Pero Wil puede elegir una B, y estas no tienen fórmula:

- **P1 B (se queda todo).** «Por semana», «Gastaste {G}» y «No alcanza por» usaban el `G` de la v7.70 (Gustitos y Sin grupo enteros, más lo de más de lo básico). Con B7, `G` es solo lo que te pasaste de todo lo básico.
  - Ejemplo (modelo, caso `p1b_gastaste_G`): ₡50,000 en Gustitos dentro de su monto da `G = 0`. La línea diría «Gastaste ₡0».
  - Además, con P2 A, «Por semana» restaría lo gastado desde el 1 y dividiría entre los días al pago.
- **P3 B (lo básico aparte, «Otros» sale de lo que te queda).** Con P1 A ya no hay «Por semana». Con P4 A, «Lo que te queda» no se mueve. Entonces «Otros» no sale de ningún lado: solo aparece en su fila. Tampoco está escrita la quincena con P3 B (B7 solo trae la de P3 A).
- **P4 B (lo que te pasaste baja «Lo que te queda»).** Falta decir qué números se mueven: «Lo que te queda» de Tu plata y de Hoy, «Por día», el total de «Tu mes» y el paso 5. También falta decir que la quincena no resta dos veces, porque ya resta `Gh`. Y cambia R6 y R17 (PRO-2 A: «Hoy no cambia con el PRO»).

**Arreglo:** cada B lleva su fórmula en el borrador, o la pregunta dice qué B no se puede combinar con qué A. Si no, Wil aprueba algo que no está definido.

## Conviene arreglar

### 3 · P2 «¿Qué es este mes?»: bien planteada, le falta un caso

- **Falta el caso fuerte.** El borrador nombra el riesgo de A con el pago del 30, pero ese caso es el más leve: dura 1 o 2 días. El caso fuerte es a quien le pagan **una vez al mes a mitad de mes**. Los datos de ejemplo de la app ya traen ese caso: «cards» y «tight» pagan el 15, «base» el 24 y «house» el 25 (sinarte 1576–1619).
  - Ejemplo (modelo, `p2_pago_el_15_hoy_20`): le pagan el 15, hoy es 20 oct, y pagó el alquiler el 3 con la plata de setiembre. Con A, la tarjeta dice **₡190,000**; con B, **₡770,000**. Durante medio mes, A mezcla dos salarios.
- **A tiene dos razones que no están escritas:**
  - No depende de un día de pago que la persona quizá nunca escribió: la bienvenida guarda el 30 (70-Q23).
  - Es la misma ventana que Wil eligió para las deudas en 6t.1 («Mes», 06:47:31Z).
- **B necesita su texto.** Con B, «Lo básico este mes», «Otros este mes» y «Lo último» del mes dejan de ser ciertos, y arranca limpio el día de pago, no el 1. La B tiene que decir «desde tu día de pago».

### 4 · P3 «¿Lo básico es la suma, y Otros sale de ahí?»: junta dos reglas

- **Son dos preguntas en una.** (1) ¿Lo básico es la suma de los grupos? (2) ¿«Otros» sale de lo básico? Falta la opción que el revisor anterior escribió en H2: **la suma sí, y «Otros» aparte** (`X = M − Σ s_i`, `G = máx(0, Σ s_i − M) + O`). Esa opción es coherente con P4 B, no con P4 A.
- **Falta el caso de una compra planeada con lo que te queda**, por ejemplo una tele de ₡300,000. Con A, la tarjeta dice «te pasaste» aunque la persona la pagó con su plata libre.
  - Ejemplo (modelo, `otros_300mil`): la maqueta más ₡300,000 en «Otros» da **−₡20,900**. Sin embargo, el único grupo pasado es Gustitos.
- **Falta decir lo que mueve A.** El revisor anterior pidió en H3 «nombrar lo de los stickers en P3», y P3 todavía no lo dice. Con A, Gustitos queda dentro de lo básico. Al guardar los montos, si la suma da más que antes, se mueven:
  - la meta del ahorro (3 meses de lo básico) y los stickers de 1, 2 y 3 meses (`fundStep`, sinarte 3221);
  - lo del aguinaldo que va al ahorro (`aguiParts`, sinarte 2297);
  - «Lo que te queda», «Por día» y «Siguiente paso».

### 5 · P4 «¿Baja Lo que te queda?»: la A no es «como hoy»

- **Lo comprobé en la v7.70.2.** Usé los datos de ejemplo «base» (lo básico ₡800,000), con ₡100,000 de más en lo básico y ₡30,000 de Gustitos. Hoy la app muestra:
  - en la cajita al lado de «Hasta tu día de pago»: «**No alcanza por ₡88,708** con lo anotado»;
  - en la fila de lo básico de «Tu mes»: «Gastaste ₡900,000»;
  - en Hoy: nada cambia.
  - Fuente: `sonda_pasado7702.json`.
- **Con P1 A y P4 A, nada de eso queda.** Lo único que se ve es el número negativo de la tarjeta, y la quincena si está prendida. La pregunta tiene que decirlo así. Por ejemplo: «A: lo que te pasaste solo se ve en la tarjeta; «Lo que te queda», Hoy y «Tu mes» no lo restan».
- **Falta el caso de pasarse por más de lo que te queda.** Con A, ningún texto dice «no alcanza». Con B, «Lo que te queda» sale negativo en Hoy.

### 6 · La quincena con el alquiler entero en la segunda mitad (B7)

La fórmula del borrador, `Gh = máx(0, Sh − eh)`, compara cada mitad con la mitad de lo básico. La otra cajita sigue con el plan. Casa es ahora un grupo, y el alquiler se paga casi siempre entero un solo día. Por eso el caso va a ser común.

**Ejemplo** (modelo, `alquiler_el_30`):
- Datos: ₡1,300,000 al mes, con ₡650,000 del 1 al 15. Lo básico es la maqueta (₡800,000). Una deuda de ₡200,000 vence el 20, y el ahorro es de ₡50,000.
- Gastos: del 1 al 15, ₡150,000. Del 16 al 30, ₡590,000, con el alquiler de ₡380,000 el 30.
- La tarjeta dice «te quedan **₡60,000**» de lo básico. En total le quedan **₡310,000**: lo que te queda (₡250,000) más lo que sobró de lo básico.
- La quincena dice «**Esta quincena no alcanza por ₡190,000.**»

En la v7.70 pasaba lo mismo con Recibos (N7). No es nuevo, pero ahora va a pasar seguido.

**Arreglo propuesto: que las dos cajitas sumen `free − G`, lo mismo que dice la tarjeta.**
- Hasta el 15: la de hoy es `q1 − máx(0, Sh − e1)`, y la otra es `q2 + mín(e2, máx(0, Sh − e1))`.
- Desde el 16: la de hoy es `q2 − máx(0, S − M)`, y la otra es `q1` (la del plan, como hoy).
- En el modelo, esta regla da 0 «no alcanza» falsos en 2,558 estados donde el plan alcanza. La del borrador da 26 (21 en la primera mitad y 5 en la segunda).

Esto cambia N7, que está aprobado, así que necesita el sí de Wil. Puede ir después de esta tanda, porque la quincena es una opción del PRO que se prende aparte. Pero el borrador tiene que nombrar el caso, y la prueba tiene que tenerlo.

### 7 · El número grande negativo dice «te quedan»

B6 deja `X < 0` como «−{x}» con «te quedan de {M}» debajo. El resultado es «−₡50,000 te quedan de ₡800,000», que se contradice. Las cajitas ya cambian a «te pasaste»; el número grande necesita lo mismo (por ejemplo «te pasaste de {M}», un texto nuevo para Wil).

## Notas

- **`G = máx(0, −X)`.** Lo de B7 es la parte negativa del número grande; lo comprobé con 0 fallas. Con P1 A y P4 A, `G` no se usa en ninguna pantalla: solo la quincena usa `Gh`. Sirve para P4 B.
- **B0 con céntimos.** «`M = S.essentials`» tiene que ser `round(S.essentials)`, como `monthParts().ess`. La comparación «`S.essentials ≠ M`» de B2 también va con `round`, para que ₡400,000.40 no abra la hoja por nada.
- **Otra moneda.** Con `a` entero (B1), «Guardar» le quita los céntimos a lo básico; por ejemplo, $850.50 queda en $851. Eso mueve un poco los escalones del ahorro. Es menos de 2.5 unidades.
- **Cargar un ejemplo.** `loadDemo` cambia `S.pro` por uno nuevo sin grupos (sinarte 1631), así que se pierden los nombres y colores. Hay que decir si eso es lo que se quiere.
- **R13** (sin salario o sin lo básico) no está para la tarjeta nueva. Hay que decir si con `inc = 0` la tarjeta sale.
- **Al subir a la v7.80,** los gastos viejos de Gustitos y Sin grupo, que salían de lo que te queda, pasan a contar dentro de lo básico (B3). La tarjeta del mes en curso de Wil va a cambiar ese día.
- **D6 contra P1 A.** «Tu mes» tiene una sola barra para todas las deudas, así que no hay dónde poner el color de cada deuda. Va en el borrador aparte de D6. No es cuenta.
- **`simulate` y `mathcheck.py` no se mueven.** `simulate` no lee lo básico. Armá tu plan sí cambia al guardar los montos, porque cambia lo básico, pero no cambia al anotar (B8).
- **«Cómo se prueba» debería sumar estos casos:**
  - las dos cifras de lo básico (punto 1) y un archivo con `Σ a = 0`;
  - el alquiler entero en cada mitad;
  - P2 con el pago el 15;
  - `X < 0`;
  - «Otros» grande;
  - el antes y después de «Lo que te queda» al pasarse.

## Lo que corrí y lo que no

**Corrí:**
- `r3_presupuesto.py`: mi modelo, escrito desde el texto de B4–B7 y de 6q N6–N10, sin leer el JS.
  - 500 estados (semilla 728) y 3,000 estados (semilla 4).
  - Casos fijos: la maqueta, arranca limpio, «Otros» ₡300,000, el alquiler el 30 y el 1, P1 B, y P2 con el pago el 30 y el 15.
  - Resultado: `X = Σ r_i − O`, `G = máx(0, −X)` y las barras entre 0 y 1 dan 0 fallas. El invariante de la quincena propuesta también da 0 fallas.
- `sonda_pasado7702.py`: la v7.70.2 de `proto/v7702-codigo` en Chromium, hoy fijo el 28 oct 2026 a las 12:00 en Costa Rica, con 3 casos. Hubo 0 errores de consola.

**No corrí:**
- La v7.80, porque no existe.
- Las pantallas nuevas.
- El iPhone.
- El respaldo entre dos teléfonos: lo del punto 1 sale de leer el código.

## Fuentes

- El borrador @ fbfd895. Es fuente primaria, escrita por App.
- El spec 6q y 6t de `proto/v7702-codigo` @ 6e516f59. Es fuente primaria.
- `app/index.html` de esa rama. Leí `monthParts`, `proQuin`, `proSpent`, `loadDemo`, `restoreFromFile`, `SH_KEYS`, `okFile`, `fundStep`, `aguiParts` y `onbFinish`. Lo leí en una copia sin el arte; los números de línea son los mismos.
- `/mnt/project-files/diseno/pro-presupuesto/PARA-APP.md` y `opcion-B-colores.jpg`, de Diseño. De ahí saqué los números de la maqueta.
- La revisión anterior del borrador. La usé para no repetir hallazgos. Uno suyo (H3, «nombrar lo de los stickers en P3») no quedó aplicado.
- No consulté nada externo.

## Cómo llegué aquí

- **Primero, la cuenta de la tarjeta.** Es álgebra corta. La confirmé con el modelo y con la maqueta.
- **Después busqué quién más escribe lo básico.** El borrador promete un solo número, así que eso decide si la promesa vale.
- **Después crucé las preguntas entre sí.** Cada B cambia qué significa `G` o qué número resta, y ahí aparecieron los huecos.
- **Para «como hoy» de P4,** preferí mirar la v7.70.2 corriendo antes que confiar en el texto.
- **Dónde tengo menos certeza:**
  - La quincena propuesta. Es una regla mía, probada solo en mi modelo.
  - Cuánto pesa el caso del pago a mitad de mes. No sé cuántas personas cobran así; lo infiero de los ejemplos de la app.
- **Posible sesgo:** tiendo a pedir más precisión en las opciones. Eso puede alargar una tanda que Wil quiere corta (máximo 4 preguntas). Por eso no propongo preguntas nuevas: propongo completar las que ya están.
