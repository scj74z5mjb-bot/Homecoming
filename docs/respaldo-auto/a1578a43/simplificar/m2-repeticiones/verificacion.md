# Verificación independiente de M2 · repeticiones (v7.50, solo español)

Verificado el 2026-09-30 sobre `app/index.html` (commit 9ae387f). Reloj fijo 2026-09-30 10:00. No toqué el repo.
Mis scripts, datos y capturas están en `scratchpad/simplificar/v2-verif-m2/`.

## Veredicto

**Confiable, con correcciones.**
- El inventario del medidor es bueno. En mis 5 conceptos encontró casi todas las claves: solo se le escaparon 5 menciones sin peso.
- Las frases repetidas palabra por palabra y los choques de nombres están bien. Las revisé una por una.
- Fallan tres cosas:
  1. Cuenta como «explicación» del mínimo y del ahorro textos que no lo explican. El mínimo baja de **7 pantallas a 1**.
  2. Cuenta como «nombres distintos» lo que son variantes de la misma frase. Las horas bajan de **10 a 4** nombres de verdad.
  3. En «primer uso» y en «paso 4 + hojas» suma textos que nunca salen juntos. Por ejemplo, dos recomendaciones de las que el código elige una sola.

## Qué hice

- Leí primero la sesión con la beta tester.
- Saqué `I18N.es` con node, leyendo solo las líneas 383–1087. Nunca abrí ni imprimí la línea 374 (`const WEBP=`). Son 779 claves.
- Busqué con grep cada concepto en el diccionario y armé mi propia lista de claves, sin mirar antes la del medidor.
- Abrí la app con Playwright (390 × 844, es-CR, claro, reloj fijo). Hice 3 recorridos: **91 estados, 39 pantallas distintas**.
  1. **El caso de ella.** Bienvenida con debo ₡300,000, pago ₡30,000 y me llegan ₡450,000. Después el recorrido de Hoy (4 pasos), las 4 pestañas con sus recorridos y 11 hojas.
  2. **Ella en Armá tu plan.** Su préstamo informal como «Préstamo», tasa «No la sé», cuota ₡30,000, día 15, hasta «Empezar mi plan». Después Hoy y Deudas.
  3. **Datos de ejemplo** (lo que Wilmer le mostró). Las 4 pestañas con recorridos, Armá tu plan del paso 0 al 5 con las dos hojas «¿Qué es?», 9 hojas (la de deuda, con las 3 deudas) y Ajustes.
- Crucé el texto de cada clave con el texto visible de cada captura (`cruce.json`).
- Clasifiqué yo cada clave con estas marcas:
  - **E**: dice qué es o para qué sirve.
  - **e**: explicación débil (dónde o cómo, sin decir qué es).
  - **R**: explica la regla del plan usando la palabra.
  - **$**: da el monto sin nombrarlo.
  - **m**: mención.
  - **T**: consejo que rota.

  Está en `mis_conceptos.py`.

Elegí 5 conceptos: **mínimos**, **horas de vida**, **ahorro de emergencia**, **el pago al mes** y **elegir camino** (con bola de nieve y avalancha).

## 1. Los números, lado a lado

| Número del medidor | Lo que medí yo | ¿Quién tiene razón? |
|---|---|---|
| Pago mínimo: se explica en **7 pantallas** | **1 pantalla** lo explica: el paso 1 de Armá tu plan, con «Tarjeta: el banco te pide un pago mínimo cada mes…» y «Lo menos que el banco te pide pagar este mes.». Otras 2 dan el monto sin nombrarlo: paso 2 («cada mes te toca pagar ₡435,500») y «Cambiar mi pago». Las 4 restantes (paso 4, las dos hojas «¿Qué es?», recorrido de Deudas 2) explican **la regla del plan** («A todas les pagás el mínimo…») y dan por sabido qué es el mínimo | Yo. El medidor cuenta esos 4 textos dos veces: en «mínimo» y en «cómo funciona el plan». Su propia sección 5 dice que la explicación «está solo en el paso 1» |
| Mínimos: **8 textos** en el primer uso | Como mucho **7 por persona**: `wz2_fact` (varias deudas) y `wz2_fact_one` (una deuda) nunca salen juntos. **Ella, en su primer recorrido** (bienvenida, Hoy, las 4 pestañas y los recorridos): **0 explicaciones y 2 menciones**, las dos en Deudas: «Pagás ₡30,000 al mes: justo los mínimos.» y «mín. ₡30,000 · 20% · día 15» | Yo |
| Horas: se explican en **6 pantallas** | **6**: bienvenida pregunta 3 y revelación, recorrido de Hoy 1, Hoy, Progreso y la hoja Ya pagué | El medidor. Aclaración: son dos ideas. «La deuda en horas» sale en 4 pantallas y «las horas que vuelven» en otras 4 |
| Horas: **10 nombres** | **4 nombres distintos**: «de tu vida», «de tu trabajo», «de vuelta / a casa» y «tiempo». Los otros 6 son variantes: «horas de vida» es «horas de tu vida» sin «tu» (y solo sale en el consejo 11, que hoy no se ve); «h de trabajo» es la abreviatura; hay 5 formas de «volver a casa» | Yo en los nombres. El medidor tiene razón en que se leen distinto |
| Horas: **9 textos** en el primer uso | **6 textos que explican.** Dos pares de claves dan el mismo texto en pantalla (`ob_reveal_eb` = `eb_hours`, «Tu deuda en horas de tu vida»; y `ob_reveal_body` / `hours_sub`), y los títulos no explican. **Ella ve los 6** en su primer recorrido, repartidos en 5 pantallas | Yo en el número. La repetición es real |
| Ahorro de emergencia: **5 pantallas** | Con criterio estricto (dice para qué sirve), **2**: paso 3 y Hoy. En Hoy sale solo cuando uno de los 3 primeros pasos está listo, así que ella **no lo ve** en su primera visita (captura `B11-hoy`; sí en `X2-hoy-despues-del-plan`). Con criterio amplio también da 5, pero con otra lista: sale Progreso y entra ¿Y si…? | En el número estricto, yo. El medidor contó Progreso por «Tu ahorro cubre un mes de lo básico.» (`achh_fund1`), que es el «cómo se gana» de un sticker; su propia regla dice que eso es mención. Y marcó «no alcanzado» a «… Para eso está el ahorro.» (`wi_surprise_part`), que sí sale en ¿Y si…? → «Gasto sorpresa» con ahorro ₡0, justo el caso de ella |
| El pago al mes: **5 pantallas** | **5** | El medidor |
| El pago al mes: **9 nombres** | **7**, y de esos solo 2 palabras distintas: «pago (al mes / del mes / a deudas)» y «Total al mes». Hay 2 que no son el pago. «La plata del mes» (`wz3_gap`) es lo que te llega menos lo básico y los gastos del año (en el código: `room=inc-ess-yr`). «Lo de más / además de esos {mins}» es otra cantidad: solo lo extra | Yo. El hallazgo de fondo sí está bien: la bienvenida pide el total y el paso 2 y «Cambiar mi pago» piden solo lo de más. La app incluso lo detecta: «¿Escribiste el total? Aquí va solo lo que ponés además de ₡30,000.» |
| El pago al mes: **10 textos** en el primer uso | Como mucho **7 por persona**. `wz2_b` y `wz2_b_one` se excluyen, y también `plan_budget`, `plan_budget_min` y `plan_budget_short`. **Ella: 5**, o 6 si escribe el total en el paso 2 | Yo |
| Elegir camino: paso 4 + hojas «¿Qué es?» explican lo mismo en **9 textos (bola de nieve) y 8 (avalancha)** | **7 y 7 como máximo.** El 9 suma `plan_snow`, que está en Deudas y no en el paso 4 ni en las hojas. También suma `wz_rec_snow` y `wz_rec_equal`, pero el código muestra una sola recomendación (línea `const why=…`). Con los datos de ejemplo que salen primero («Tarjeta, préstamo y carro»; no sé cuál le mostró Wilmer): **7 y 6** | Yo. La idea del medidor sigue en pie: 7 textos para una sola elección es mucho |
| «anotar» en **28 claves** y «registrar» en **14**, «para lo mismo» | Los conteos crudos están bien (28 y 14; 15 si se cuenta `hero_hours_zero`, que está muerta). Pero solo **10** de los 28 «anotar» son para anotar un pago. Los otros 18 son para deudas, gastos, gastos del año y hasta la clave de rescate («Anotala en papel…»). «Registrar» un pago: 13 de 14. **Para lo mismo: 10 contra 13** | Yo. El ejemplo más claro está en Progreso, una línea debajo de la otra: «Primer pago anotado» / «Registraste tu primer pago.» |
| «La hoja ¿Y si…? muestra además el botón «Me cayó plata extra»» | No es un botón. Es la frase «Si te cae esa plata, anotala con «Me cayó plata extra» así, una vez por deuda: …» (`wi_extra_how`). Los botones de esa hoja son solo las 4 opciones | Yo. El choque de nombres sí está bien |
| **23** textos sin uso | Son **23 filas de 17 claves**. **Una está mal**: `wi_extra` («Si me cae plata extra») sí se usa, con `t('wi_'+x)`, y se ve en ¿Y si…?. Además contó como «en código» 2 claves muertas: `stk_empty` (como explicación de logros) y `ms_all` | Yo. Ver sección 3 |
| **15 de 17** conceptos se explican en 3 pantallas o más | De mis 5, con criterio estricto 2 bajan de 3: mínimos (1) y ahorro (2). Queda **13 de 17 o menos**. No revisé los otros 12 | Yo, con esa salvedad |

## 2. Lo que confirmo tal cual

- **«mínimo» aparece 0 veces en la bienvenida.** Revisé las 6 pantallas. La primera vez que ella lo ve es en Deudas, con «justo los mínimos», que se lee sin desplazarse. «mín. ₡30,000» sale más abajo.
- **La explicación del mínimo solo está en el paso 1.** Agrego algo: con tipo «Préstamo», que es el caso de ella (un préstamo informal), la ayuda cambia a «Lo que pagás cada mes por este préstamo.» y el campo pasa a llamarse «Cuota del mes». Si elige «Préstamo», solo alcanza a ver «Lo menos que el banco te pide pagar este mes.» un momento, antes de tocarlo.
- **El mismo préstamo con dos nombres.** Confirmado, y se queda corto. Ella anota «Cuota del mes ₡30,000» en el paso 1. Después el mismo préstamo sale como:
  - «cuota» en el paso 5;
  - «mín. ₡30,000» en Deudas;
  - «Pago mínimo ₡30,000» en su hoja;
  - parte de «justo los mínimos» en Deudas.

  Son 5 formas en 4 pantallas (capturas `W1-paso1-lleno`, `W1-paso5-4`, `X3-deudas-despues-del-plan`, `B57-hoja-deuda`).
- **«Día de pago» choca.** Confirmado. En el caso de ella el recorrido de Hoy 3 usa otra clave (`ct_today3n_b`: «… cuánto te queda hasta el día de pago.»), pero dice lo mismo. Agrego que la fecha en que vence la deuda tiene 4 nombres:
  - «Vence el 15» en Hoy;
  - «día 15» en Deudas;
  - «Día de pago 15» en la hoja;
  - «Día de pago (1–31)» en el paso 1.
- **«plan» con 4 significados.** Confirmado en el diccionario: 43 claves dicen «plan».
- **Tres nombres de horas a la vez en Hoy con el recorrido 1.** Confirmado sin desplazarse (`capturas/B10-hoy-recorrido-1.png`): «Tu deuda en horas de tu vida», «Ya de vuelta en casa» y «horas de tu trabajo». Hay una cuarta forma en la misma tarjeta del recorrido: «horas de vuelta a casa».
- **Horas en el primer minuto.** El medidor cuenta 3 veces. Son 4 si se suma la pregunta 3: «Con esto sabemos cuánto vale una hora de tu trabajo.».
- **Repeticiones palabra por palabra.** Las revisé todas en el diccionario y en pantalla.
  - «evita que un imprevisto se vuelva deuda nueva»: 3 claves. Pero `tip07` es consejo que rota. En la práctica ella la ve 2 veces seguidas: paso 3 y, al terminar el plan, Hoy.
  - La frase de 16 palabras de las hojas «¿Qué es?»: sí son 16.
  - «Cada logro trae un sticker.»: 2 veces seguidas, pero solo cuando todavía no hay pagos (el caso de ella). Con los datos de ejemplo, el recorrido de Progreso 2 cambia a «Si te equivocaste». Con el recorrido 2 abierto, también se ve a la vez «Cada logro te pega un sticker.».
  - El ✓ de Tu plata: las dos frases se ven a la vez, sin desplazarse, con el recorrido 2 abierto.
- **El tarrito lleva monedas con ¢.** Confirmado en el código (`<b>¢</b>`).

## 3. Textos que la persona nunca ve (claves muertas)

- **Son 27, no 26.** R6-07 no vio `sav_hero` («Tenés {fund} guardados: …»). Esa clave aparece 2 veces en el archivo, las dos en el diccionario. Probablemente la búsqueda la encontró dentro de `sav_hero_zero`, que sí se usa. Yo busqué con borde de palabra.
- **Lo que hizo el medidor con las 27:**
  - Las marcó bien casi todas: 22 filas.
  - Dejó vivas `stk_empty` (2 filas) y `ms_all` (1 fila).
  - Marcó muerta `wi_extra`, que está viva.
- **Qué cambia en sus números:**
  - Ninguna cuenta de **pantallas**: las claves muertas no tienen pantalla.
  - Baja la columna **«claves que lo tocan»** en 11 de 17 conceptos. Por ejemplo: horas 68 → 64, ahorro 70 → 67, pago al mes 45 → 43, el plan 50 → 47, logros 55 → 51, lo básico 38 → 35.
  - **«Claves que lo explican»** baja solo en logros: 6 → 5, por `stk_empty`.

## 4. Lo que le faltó (en mis 5 conceptos)

Sobre las claves: en «mínimos» no le faltó ninguna. En «horas» faltaron 3 menciones y en «el pago al mes», 2 (`plan_under_ins`, `wi_surprise_same`). Nada de eso cambia sus cuentas. Lo que sí vale la pena anotar son **tres choques que no vio**:

1. **«casa» significa dos cosas.** En las horas es «horas a casa», lo que ya recuperaste. En Progreso, «Llegaste a casa» y el sticker «EN CASA» significan todas las deudas en cero. Las dos cosas salen en la misma pestaña en el caso de ella: No. 15–21 «… horas de vuelta a casa» y No. 23 «Llegaste a casa».
2. **«ahorrar» también es pagar menos intereses.** Pasa en 12 claves. Sale en las dos hojas «¿Qué es?» («te ahorra una semana de trabajo (40 horas) o más en intereses»), en ¿Y si…? («te ahorrás ₡229,898 de intereses») y en el paso 4. Y el paso 4 viene justo después del paso 3, «Tu ahorro».
3. **«apartar» sirve para dos cosas en la misma pestaña.** En Tu plata sale «Apartá para imprevistos» (el ahorro) y más abajo «Anotalos y te decimos cuánto apartar al mes» (los gastos del año). En total, 19 claves usan «apartar», 7 de ellas para los gastos del año.

Y un hecho de pantalla que importa para ella. **Con una sola deuda, Deudas igual muestra la elección de camino:**
- se ve «ORDEN DE ATAQUE», «La más pequeña primero», «La más cara primero» y «¿Qué es cada camino? Bola de nieve · Avalancha»;
- no hay ninguna frase que diga que con una deuda da igual;
- el paso 4 de Armá tu plan sí se salta.

Captura: `X3-deudas-despues-del-plan.png`.

## 5. Contra la sesión con la beta tester

Lo que ella encuentra en su primer recorrido (bienvenida, Hoy con su recorrido, las 4 pestañas con sus recorridos, sin Armá tu plan ni hojas):

| Concepto | Textos que explican (míos) | Menciones | Lectura |
|---|---:|---:|---|
| Mínimos | 0 | 2 (Deudas) | Para ella el problema **no es que se repita**: la palabra aparece sin explicación. General: le pasa a cualquiera que entre con un solo total, porque la bienvenida crea la deuda como préstamo y le pone el pago como «mínimo» |
| Horas | 6, en 5 pantallas | unas 20 claves más | Aquí la repetición sí es real y se ve en el primer minuto. General |
| Ahorro de emergencia | 0 (1 débil: «En otra cuenta o en un bolsillo de tu banco») | unas 20 claves, 8 de ellas en los stickers de Progreso | Lo mencionan mucho y en ningún lugar le dicen para qué sirve hasta el paso 3. General |
| El pago al mes | 2 (pregunta 2, recorrido de Deudas 1) | 7 claves | Lo de «no sabía qué monto poner» calza con la pregunta 2: pide el total y dice «Tu plan empieza con este número.» antes de que haya plan. General. Lo del salario sí es de su caso: vive de una renta |
| Elegir camino | 0 | 9 textos en 3 lugares: «elegí cómo pagarlas» en Hoy, «a cuál le toca primero» en el recorrido de Hoy 4 y 7 en Deudas («saber cuál pagar primero», «Orden de ataque», las dos opciones, «¿Qué es cada camino?», «Bola de nieve», «Avalancha») | Con una deuda no tiene nada que elegir y la app igual le pone la elección. Es de su caso (una deuda), pero le pasa a cualquiera con una sola deuda |

Un detalle del relato. Wilmer resume elegir camino como «deuda más pequeña o más grande». La app no dice «más grande»: dice «la más cara», y la hoja de avalancha avisa «No siempre es la más grande.». Es un relato de memoria, así que no concluyo nada. Pero es justo la confusión que la hoja trata de evitar, y apareció igual.

## Cómo llegué aquí

- **Qué supuse.**
  - Que «explicar» un concepto es decir qué es o para qué sirve. Si un texto usa la palabra para explicar otra cosa (la regla del plan), para ese concepto es mención. Por eso el mínimo me da 1 y al medidor 7.
  - Que dos claves con el mismo texto en pantalla son un solo texto.
  - Que «nombre distinto» es otra palabra, no otra preposición ni una abreviatura.
- **Qué pesé más.**
  - Lo que ella vio en su primer recorrido, por encima del máximo teórico de todos los estados.
  - La exclusión que hace el código: si el código elige una frase de varias, no las sumo.
- **Dudas.**
  - Mi regla de «explicar» es más estricta que la del medidor. Con la suya, el mínimo sube a 3 o 7 según cuánto se estire, y el ahorro queda en 5. Los dos números son defendibles. Lo que no se sostiene es mezclar las dos reglas en el mismo concepto: Progreso en ahorro, y «la regla del plan» contada en dos conceptos.
  - Mi cruce de textos es por patrón. Se le escaparon «mín. ₡30,000» y «Orden de ataque» (la app le pega «· día 15» al primero y pasa el segundo a mayúsculas). Los revisé a mano en las capturas. Las cuentas de menciones son aproximadas (±2); las de explicaciones las revisé una por una.
  - No verifiqué los otros 12 conceptos. El «13 de 17» es un techo, no una medida.
  - La sesión con ella es un relato de memoria, sin grabación.
- **Sesgos posibles.**
  - Como verificador, busco errores. Eso me empuja a bajar números.
  - Clasifiqué solo, igual que el medidor: somos dos juicios, no una regla.
  - Medí a 390 px, en claro y el 30 de setiembre. El consejo del día y lo que se ve sin desplazarse cambian con la fecha y con el teléfono.
