# Verificación adversarial de v7.50 · lente «uso normal»

Para Wilmer · 2026-10-01 · base: rama `claude/dreamy-faraday-wt46rh` (9666926). `app/` es igual a v7.50 (cb79a7d). Comparé todo contra v7.49 (249e61a).

## Lo corto

Encontré **4 regresiones confirmadas**. Las cuatro las reproduje en la app: v7.49 hace lo correcto y v7.50 falla. Ninguna tumba la app ni toca el motor.

| id | Severidad | Qué pasa |
|---|---|---|
| R1 | media | Los emojis compuestos (👨‍👩‍👧, 👩‍💻, ❤️‍🔥, 🏳️‍🌈) se parten en varios. Pasa en tu nombre, en las deudas, en el calendario y en el CSV. Guardar Ajustes cambia tu nombre aunque no lo hayas tocado. |
| R2 | media | Un respaldo con salario 0 ya no se puede restaurar («Ese archivo no es un respaldo de Homecoming.»). Conectar otro teléfono con v7.50 falla con un mensaje falso: «Ese código no existe o ya venció». Ese salario 0 lo dejaban v7.17–v7.24, y v7.49 lo abre y lo restaura bien. |
| R3 | baja | En dólares, «Ahorro al mes» 25,50 en Ajustes se guarda como 26. Tu plata dice «llegás en julio 2027» cuando la cuenta da agosto. |
| R4 | baja | Un nombre pegado con tabulador («Tarjeta⇥BAC», copiado de dos celdas) queda «TarjetaBAC». |

R1, R3 y R4 se arreglan sin cambiar nada visible: vuelve lo de v7.49. R2 también, pero hay que corregir una línea de la nota v7.50 del spec y un caso de `campostest.py`. Por eso conviene que lo sepás antes (detalle abajo).

Probé los cuatro arreglos en una **copia desechable fuera del worktree**. Ahí pasan `campostest` (sin el caso `salario_0`), `nametest`, `invariantes`, `seguridadtest`, `synctest`, `presupuestotest`, `presupuestocheck` y mis cuatro repros. No dejé parche: el worktree quedó limpio y `uso-normal.patch` está vacío, como pedía la tarea.

Lo que pedía la tarea revisar y salió bien:
- `t()` no cambia ninguna frase con valores reales.
- `okShared` acepta todos los respaldos de v7.49 que generé. La única excepción es R2.
- «¢» no aparece en ningún texto nuevo.
- El día de pago entero queda igual.
- Deshacer del ahorro devuelve el saldo exacto.

---

## R1 · Emojis compuestos partidos (media, CONFIRMADO)

**Causa.** `cleanName` (`app/index.html:1159`) borra el rango `\u200B-\u200F`. Ese rango incluye U+200D, el «pegamento» que une emojis como 👨‍👩‍👧 o 👩‍💻. Pasa lo mismo en `icsEsc` (`app/index.html:1707`) y en `cleanName` de `app/presupuesto.html:145`.

**Cómo reproducirlo** (`un/zwj.py`, 390 px, es-CR, reloj fijo):
1. Bienvenida → «¿Cómo te gustaría que te llame?» → `Vale 👩‍👧` → seguir.
   - v7.49: «Hola, Vale 👩‍👧».
   - v7.50: «Hola, Vale 👩👧» (dos caritas sueltas).
2. Con datos que ya traen el emoji (un respaldo o el otro teléfono): Ajustes → cambiar **solo** el día de pago a 20 → Guardar.
   - v7.50 guarda `S.name` sin U+200D: `U+1F469 U+1F467`.
   - v7.49 lo deja igual: `U+1F469 U+200D U+1F467`.
   - Cambia un dato que la persona no tocó. Pasa porque `settings-save` siempre reescribe el nombre.
3. Armá tu plan → tocar `Préstamo 👨‍👩‍👧` → cambiar solo la cuota → Guardar. El nombre queda `Préstamo 👨👩👧`, y ese nombre viaja al otro teléfono.
4. Deudas → «+ Agregar» con ese nombre: v7.50 lo guarda partido.
5. Calendario (`remindersICS()`) y CSV (`csv()`): v7.50 parte el emoji **aunque el dato venga de antes**.

Resultado (`un/zwj.py`):

| paso | v7.49 | v7.50 |
|---|---|---|
| 1 bienvenida | igual | partido |
| 2 Ajustes, solo el día | igual | partido |
| 4 Armá tu plan, solo la cuota | igual | partido |
| 6 .ics y CSV | entero | partido |
| 7 deuda nueva | igual | partido |

Lo que no cambia: Deudas › Cambiar solo el saldo (3) y gasto del año solo el monto (5). Esos solo reescriben el campo editado.

Capturas: `un/zwj-v749.png` muestra la familia en un solo emoji. `un/zwj-v750.png` muestra tres caritas, y el nombre de la deuda baja a dos líneas en la tarjeta de Hoy.

El recorrido diferencial (`un/recorrido.py`, 390 y 320 px) da el mismo resultado: «Préstamo de la ñaña 👨‍👩‍👧» sale partido en 30 pantallas y hojas.

Lo que **sí** respeta: tildes, ñ, apóstrofo recto y curvo, «comillas», 💳, 🏍️, 🇨🇷, 👍🏽 y el espacio duro (`un/nombres.js`).

**Arreglo propuesto (sin cambio visible, vuelve lo de v7.49):** sacar U+200D de la clase en los tres lugares, o sea `\u200B\u200C\u200E\u200F` en vez de `\u200B-\u200F`. U+202E y los caracteres de control se siguen quitando. `campostest` a7 sigue pasando, porque su caso no lleva U+200D. Probado en la copia.

## R2 · Respaldo o teléfono con salario 0 rechazado (media, CONFIRMADO)

**Causa.** En `okShared` (`app/index.html:1922`), v7.50 pide `salary>0`. El plan a3 decía `salary>=0` y `hours>0`.

El salario 0 es un estado que la app soporta: `hourly()` da 0 y las horas se muestran «—». v7.49 lo abre sin problema. Ese estado lo dejaban v7.17–v7.24:
- `settings-save` hacía `S.salary=num('sSal')`.
- Con el campo vacío, el salario quedaba en 0.
- Con «1.250.000», el `num` viejo daba NaN, que se guardaba como 0.

El teléfono se actualiza y conserva ese 0, porque ninguna versión lo migra.

**Cómo reproducirlo** (`un/salario0.py`, servidor `servidor/local.mjs` en un puerto al azar):
1. v7.20: bienvenida → Ajustes → Salario vacío (o «1.250.000») → Guardar. Queda `S.salary` = 0.
2. El mismo teléfono abre v7.49: la app funciona normal. Ajustes → Respaldo → baja el `.json` con `"salary": 0`.
3. Otro teléfono, Ajustes → Restaurar ese archivo:
   - v7.49: pregunta y dice «Respaldo restaurado.».
   - v7.50: «Ese archivo no es un respaldo de Homecoming.» y no restaura.
4. El teléfono del paso 2 activa el respaldo y da un código. En otro teléfono, desde la bienvenida, «Ya uso Homecoming en otro teléfono»:
   - v7.49 se conecta.
   - v7.50: «Ese código no existe o ya venció. Pedí uno nuevo en el otro teléfono.» El mensaje es falso: el código existe.

Por lectura del código (no lo reproduje): una pareja que ya está conectada con estos datos queda trabada en cuanto un teléfono pasa a v7.50 y el otro sube un cambio. `syncNow` rechaza lo que llega (`index.html:1952`).

En el corpus de versiones viejas (`un/viejas.py`), 238 respaldos generados en v7.17, v7.20, v7.25, v7.29, v7.34, v7.37, v7.41 y v7.45 dan:

| restaurar en | aceptados | rechazados |
|---|---|---|
| v7.49 | 238 | 0 |
| v7.50 | 236 | 2 |

Los dos rechazados son justo `salary:0` de v7.17 y v7.20.

**Arreglo propuesto (sin texto nuevo, vuelve lo de v7.49):** en `okShared`, el salario con `ps(o,['salary'])` (≥ 0). Las horas siguen pidiendo > 0. Con eso hay que tocar dos cosas más:
- en `pruebas/campostest.py` a3, pasar `salario_0` de «malos» a «buenos»;
- en el spec, corregir la nota v7.50 a3, que hoy dice «salario u horas en 0 … no entran».

Como cambia una línea del spec (regla 1), **conviene que lo veás vos**, aunque solo vuelve a lo que aceptaba v7.49 y a lo que decía el plan. Probado en la copia:
- el respaldo se restaura y el teléfono se conecta;
- `seguridadtest` y `synctest` siguen pasando.

## R3 · «Ahorro al mes» redondeado en Ajustes (baja, CONFIRMADO)

**Causa.** `settings-save` (`app/index.html:2051`) hace `S.fund.monthly=Math.round(num('sFund'))` en cualquier moneda. El guarda de a5 (`S.fund.monthly>=1` en `vSavings`) ya evita «undefined NaN». El redondeo sobra.

Además Armá tu plan (paso 3) no redondea, así que los dos caminos dan números distintos.

**Cómo reproducirlo** (`un/dolares.py`): bienvenida → Ajustes → moneda `$` → Lo básico `1.000`, Ahorro al mes `25,50` → Guardar → Tu plata.

| | guardado | campo en Ajustes | Tu plata |
|---|---|---|---|
| v7.49 | 25.5 | «25.5» | «… Guardando $26 al mes, llegás en **agosto 2027**.» |
| v7.50 | 26 | «26» | «… Guardando $26 al mes, llegás en **julio 2027**.» |

La cuenta real es 231 ÷ 25,5 = 9,06, o sea 10 meses: agosto. v7.50 adelanta un mes una promesa sobre plata (regla 10).

**Arreglo propuesto (sin cambio visible):** quitar el `Math.round` de `sFund`. `campostest` a5 sigue pasando: con 0,01 sale la frase sin monto al mes, sin «undefined». Probado en la copia.

## R4 · Tabulador pegado en un nombre (baja, CONFIRMADO)

**Causa.** `cleanName` borra el tabulador (`\u0009`) en vez de cambiarlo por un espacio.

**Cómo reproducirlo** (`un/tab.py`, portapapeles real): Deudas → «+ Agregar» → pegar `Tarjeta⇥BAC` (dos celdas copiadas) → completar → Guardar.

| | se guarda | en pantalla |
|---|---|---|
| v7.49 | `"Tarjeta\tBAC"` | «Tarjeta BAC» |
| v7.50 | `"TarjetaBAC"` | «TarjetaBAC» |

Lo mismo pasa en el .ics. En iPhone es poco común: hay que copiar de una hoja de cálculo.

**Arreglo propuesto (sin cambio visible):** en `cleanName`, primero `.replace(/[\t\n\r]+/g,' ')` y después borrar el resto. En `icsEsc`, cambiar el `\t` por espacio. `campostest` a7 sigue pasando: «Tar\u0000je\u0007ta» se sigue juntando como «Tarjeta». Probado en la copia.

---

## Diferencias que vi y **no** son regresiones

- **a12, a propósito.** Deshacer un ahorro grande quita los stickers de 1, 2 y 3 meses. Se ve en el álbum: «12 de 26» pasa a «9 de 26». En el corpus de 146 estados, todas las diferencias de stickers son `fund0`–`fund3` después de deshacer el ahorro.
- **Consejos del recorrido.** Salían en distinto momento entre versiones (temporizador de 700 ms). A 320 px no hubo diferencia. Ningún código de v7.50 toca el recorrido.
- **`stktest.py` falla (`drop_ok`), y falla igual con v7.49.** La prueba no fija el reloj. Hoy, 1 de octubre, el primer pago gana además `s_early` (4 stickers, no 3). Con reloj 2026-09-30, las dos versiones dan 3. Conviene fijarle el reloj a la prueba, pero eso no es parte de v7.50.
- **`syncfix.py` falló la primera vez por `EADDRINUSE`.** Otro proceso tenía el puerto. En un puerto libre al azar pasa entero: 16 casos, 0 errores.
- **Borrador del presupuesto, campo «día».** Ahora solo acepta un entero del 1 al 31; antes tomaba el primer número de «el 15». Está así en el plan (a13) y el campo usa teclado numérico, así que en iPhone no se pueden escribir letras.
- **«¢» en pantalla.** Solo aparece en las monedas del tarrito (decisión v7.31), igual en las dos versiones. v7.50 solo agregó «¢» dentro de `num()`.

## Qué probé, exactamente

1. **Suite completa de CLAUDE.md** con `CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome`. Leí cada JSON (salidas en `un/out/`). Las pruebas con servidor corrieron en copias con puerto al azar.
   - Pasan todas: invariantes, journey, onbtest, wiztest, v710, achtest, mathcheck (240 + 400 escenarios, 0 diferencias), nametest, hoytest, v725, v727, v729, v734, v740, presupuestocheck (512 escenarios; D2, D7 y D9 aparte), presupuestotest, botonestest, margenestest, campostest, synctest, seguridadtest y syncfix (en la segunda corrida).
   - `stktest` falla, como expliqué arriba.
   - Los `false` que aparecen son los esperados: póliza solo en préstamos, ataques rechazados, `aprUnknown`.
   - Errores de consola: 0, salvo el puerto ocupado.
2. **Recorrido diferencial de persona** (`un/recorrido.py`). Mismos pasos en v7.49 y v7.50, a 390 y 320 px, con reloj fijo y `Math.random` con semilla. Se compara el texto de 68 pantallas y hojas.
   - **Bienvenida:** nombre «María José O'Neil», con montos «4.350.000», «₡185.000» y «650.000».
   - **Armá tu plan, con 3 deudas:**
     - «Tarjeta d'Ángela Muñoz», 36,48 %;
     - «Préstamo de la ñaña 👨‍👩‍👧», con póliza 6.500;
     - «Tienda 💳 O’Hara «Gollo»», sin tasa.
     - Además: editar la cuota, lo de más 25.000, ahorro 15.000 y avalancha.
   - **Pagos:**
     - Ya pagué con intereses;
     - Deshacer (vuelve exacto: 1.222.500 → 1.250.000);
     - pago del préstamo con póliza;
     - Me cayó plata extra 100.000.
   - **Tu plata:**
     - lo básico;
     - meter y sacar ahorro, y Deshacer;
     - un ahorro grande y Deshacer;
     - dos gastos del año («Marchamo» y «Regalo de la ñaña 🎁», una sola vez) y la hoja del gasto;
     - aguinaldo 650.000.
   - **Ajustes:** día 15 y ahorro 20.000, sin tocar el nombre.
   - **Archivos y hojas:** .ics, CSV, las hojas sueltas y recargar.
   - **Inglés:** las 4 pestañas, 6 hojas y Armá tu plan.
   - **Restaurar** el respaldo bajado de v7.49: se restaura idéntico, campo por campo.
   - **Resultado:** solo cambian R1 y a12. Sin desbordes, sin «undefined», «NaN», «₡-0», «⟨», «{clave}» ni «1 horas».
3. **`t()` contra el de v7.49.**
   - En vivo, durante todo el recorrido: 1.288 llamadas, 0 diferencias.
   - Con un barrido de todas las claves en ES y EN, poniendo números donde van números y textos donde van nombres o montos: 14.325 comparaciones, 0 diferencias (`un/tcheck.py`).
   - Solo cambia si a `{n}`, `{months}` u `{hours}` se le pasa un texto que termina en «1». Busqué en el código y ninguna llamada lo hace.
4. **`okShared` y `okFile` con estados reales.**
   - 146 estados hechos con v7.49 por los mismos botones y hojas que usa una persona: monedas ₡, $, €, £ y MX$, 260 pagos, deudas pagadas, gastos del año, ahorro con salidas, deshacer y quitar deudas. Más los 6 ejemplos.
   - 146 más hechos con v7.50.
   - Cruzados en los 4 sentidos: 0 rechazos (`un/corpus.py`).
   - Con la misma semilla, los estados de v7.49 y v7.50 salen iguales en montos. Solo difieren los stickers de a12 y los consejos vistos (`un/comparar_corpus.py`).
   - Versiones viejas: R2.
5. **Pareja con versiones mezcladas** (`un/sync_mixto.py`). v7.49 → v7.50 y v7.50 → v7.49:
   - activar, conectar con código y que los dos queden con el mismo plan;
   - pago, ahorro y deuda nueva en uno, gasto del año en el otro;
   - todo llega en los dos sentidos y ninguno se desconecta.
   - Pegar la clave entera en «Confirmá tu clave» funciona en v7.50 (a10).
6. **Pagos normales.** 2.000.000 de combinaciones de total, intereses, póliza y saldo, con 0 y 2 decimales y pagos mayores que el saldo. La regla nueva de `payConfirm` no rechaza ninguno (`un/pagosfuzz.js`).
7. **Paso 5 con pagos del mes** (`un/paso5.py`). Probé 5 casos: sin pagos, pago igual al plan, pago mayor, solo extra y pago del mes pasado. La frase sale igual en las dos versiones en los 5.
8. **Caracteres invisibles en los textos de la app.** Ninguno; `icsEsc` no cambia ninguna frase propia (`un/invisibles.py`).

Todo está en `/tmp/claude-0/-home-user-Homecoming/a1578a43-80b8-53b9-834a-5835530c6961/scratchpad/v751/verificacion-v750/un/`. La copia con los arreglos está en `un/copia-arreglo/`; las salidas de esa copia, en `un/out-copia/`.

## Skills

- **Usé `code-review`** a nivel bajo, sobre 32c56fc..cb79a7d, mirando solo regresiones de uso normal. Dio tres puntos y los verifiqué uno por uno:
  - el redondeo del ahorro en dólares es R3, confirmado;
  - el ahorro negativo no se alcanza: revisé `fund-save` desde v7.17 y siempre tiene tope;
  - el pago que se descarta callado solo pasa con montos absurdos.
  - Quedó fuera la revisión general de calidad. No era la lente y la hace v7.51.
- **No aplicaban:** `artifact-design` y Docs (no publico página; el informe va en el archivo que pidió la tarea), `dataviz` (no hay gráfico) y los de Office.

## Cómo llegué aquí

- **Qué supuse.**
  - Que «uso normal» incluye datos que vienen de versiones anteriores de la misma app. Una persona que actualiza no borra nada. Por eso cuento R2 aunque v7.49 ya no pueda crear un salario 0.
  - Que los emojis compuestos son uso normal en Costa Rica: la gente los usa a diario en WhatsApp.
- **Qué pesé más.** La pérdida o el cambio silencioso de datos: R1 reescribe el nombre al guardar Ajustes. Después, lo que deja a alguien sin poder restaurar o conectar (R2). Y la regla 10: R3 cambia una fecha prometida.
- **Dónde tengo dudas.**
  - Cuánta gente tiene datos de v7.17–v7.24. Puede ser solo tu teléfono de pruebas. Si es así, R2 baja a «baja».
  - Que una pareja ya conectada quede trabada (R2) lo saqué leyendo el código. No lo reproduje.
  - El render de emojis lo vi en Chromium de Linux, no en iPhone. Lo que sí es seguro es el dato: el U+200D se borra.
  - R4 es raro en iPhone.
- **Sesgos.**
  - Comparé contra v7.49 como si v7.49 fuera lo correcto. En R3, v7.49 también era incoherente: muestra «$26» y cuenta con 25,50.
  - Mis datos generados usan montos «redondos» de persona. Montos con 3 decimales no los probé a fondo, porque `num()` ya los lee mal desde antes.
  - Busqué más donde v7.50 cambió código. Lo que no tocó lo cubrí solo con la suite y el recorrido.
