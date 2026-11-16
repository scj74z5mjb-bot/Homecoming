# Revisión de la matemática v7.62 · ronda 7 (17 oct)

- **Qué revisé:** `proto/v762` @ `9d6ad5e`, lo que se sube a beta-prueba. La matemática viene de `proto/v761` @ `9afa13b`: H9 en `1a9f9c3` y «pasan a» en `0cce85a`. Control: `7ebd3dd`, lo que revisó la ronda 6. Reglas: el spec de `9d6ad5e`, que es igual al de la rama App @ `01701c7` (17c con la nota de H9 y la aclaración de N12; línea 166 con la aclaración de «pasan a»). La nota de App `/mnt/project-files/app/v762-ronda7-para-el-revisor.md`, entera.
- **Quién:** el hilo «Revisión de la matemática v7.61». Solo leí: no cambié nada en git.
- **Modelo y esfuerzo:** `get_session` de esta sesión a las 01:06 UTC del 17 oct: modelo `claude-opus-5-5`, esfuerzo `xhigh`. Otra vez a las 02:25 UTC: `last_served_model` `claude-opus-5-5`, `effort_level` `xhigh` (lo que dice la sesión, no un reporte de otro hilo). **Sin subagentes.** No consulté a Fable.
- **La regla de «pasan a»:** la tarjeta del hilo de App «¿Apruebo que «pasan a» del paso 5 diga lo que esa deuda recibía?» (21:54:11Z) tiene la elección de Wil: opción 0, «Aprobar», a las 22:45:57Z del 16 oct. Lo leí yo con `fetch_thread`.
- **Pruebas y salidas:** `/mnt/project-files/revision/v761-pruebas/ronda7/` (salidas en `salidas/`). Corrí todo yo, en esta sesión. No usé los números de App. Los archivos de prueba no nombran modelos (regla W53).
- **Horas:** empecé a las 00:47 UTC del 17 oct (6:47 p. m. CR del 16 oct), con el pedido de la ronda 7. Terminé a las 02:25 UTC del 17 oct (8:25 p. m. CR del 16 oct).

## 1. Veredicto

**Los dos arreglos están bien y hacen lo que dice el spec, nada más. Desde la matemática, nada bloquea la subida de `9d6ad5e`.** No hace falta regla nueva ni tarjeta nueva para Wil.

- **H9 (sección 2):** cerrado. Con sesgo, 0 de 300 en dos semillas (el control `7ebd3dd` falla 65 y 63). Sin sesgo, `nombres.py` da lo mismo que en la ronda 6: solo 511 y 885, la clase 511 conocida.
- **«Pasan a» (sección 3):** el código hace lo que Wil aprobó. Con la lectura del spec, 0 casos mal en 838 cajitas (sin sesgo y con sesgo, dos semillas). El control falla en 257 de esas 838.
- **Los 7 casos que App me preguntó:** el error es de mi modelo, no de la app. Mi modelo restaba el mínimo de las otras deudas con el saldo de hoy. El spec dice que el número del plan no cambia por lo que se pagó distinto este mes; `planPay` lo resta sobre la base del plan de «Terminás», y así lo aprobó Wil.
- **Lo demás de la ronda 6:** N12, 5042 y `ysi_modelo` de `v761rev` quedaron bien (sección 4). H8 y las esquinas de H6 siguen cerrados. Las pruebas que repetí dan lo mismo que en la ronda 6 (sección 6).
- **Lo que H9 cambia en la pantalla (sección 2.1, nota):** en los mismos estados sin sesgo de la ronda 6, cambia solo el texto de ¿Y si…?, en 3 de 2,150. La plata que sobra va ahora a la deuda que sigue en el orden del mes de 8e.9, aunque hoy sea más grande. Es la regla aprobada; no pide regla nueva.
- **Una nota nueva, sin arreglo (sección 3.3):** cuando otra deuda termina el mismo mes que la primera en caer, con un último pago menor que su mínimo, «pasan a» cuenta el mínimo entero de esa otra deuda. Pasa en 7 de 372 cajitas sin sesgo. Lo que recibe la siguiente deuda después de ese mes es el mismo con cualquier lectura; solo cambia cuánto se le atribuye a cada una. No recomiendo cambiarlo.

No me toca aprobar la subida. Wil decide.

## 2. H9: ¿Y si…? y «Me cayó plata extra» siguen el orden del mes

**Qué cambió (`1a9f9c3`):**
- `simulate` (línea 1509) acepta `opts.ord1`. En el mes 1, después del interés, las pólizas, los mínimos y el orden de 8e.9, guarda el orden en que reparte lo de más y termina ahí. No cambia ningún número del motor: sin `ord1` el código es el mismo.
- `wiOrder` (línea 2819) arma el recorrido así: primero la deuda que nombra «Esa plata va a» (`targetDebt`), después el orden del mes 1 del motor desde la base del mes (`f5Base`, con `firstLess` de 8d.1 y el interés de 8e.5), después las que el mes 1 no reparte, en el orden de la base, y al final las compras a cuotas con los saldos de hoy (17b).
- `extraTarget` (línea 2824, «Me cayó plata extra») y el recorrido de ¿Y si…? (línea 2839) usan `wiOrder`. Nadie más lo usa. «¿Por qué este orden?» no cambia.

**Contra el spec:** 17c dice ahora que «el orden del mes» es el del mes 1 del motor desde la base, con 8e.9 y después del interés y el mínimo del mes. El código hace eso. Es lo que pedí en la ronda 6 §4.

**Pruebas (todas sobre `9d6ad5e`):**

| Prueba | Lo que se sube | Control `7ebd3dd` |
|---|---|---|
| `recorrido_azar.py` semilla 1 (150), contra mi modelo | 0 fallas | 65 (ronda 6, `b1df720`) |
| `recorrido_azar.py` semilla 2 (150), contra mi modelo | 0 fallas | 63 fallas |
| `coherencia.py` (sin modelo) sobre las dos | 0 y 1 | 63/65 y 63/64 |
| `h9pasan.py` de App (tail1, tail2, pasan26, sobre1) | pasa | falla en los 4 |
| `nombres.py` semillas 1 y 20261015 enteras (2,000) | semilla 1: 0 de 1,000; semilla 20261015: 2 de 1,000 (511 y 885, clase 511, igual que en la ronda 6) | |

El 1 de `coherencia.py` en la semilla 2 (caso 45) no es error. Tu plan dice «Lo de más va a Visa Roja». Ese mes el plan también le da lo de más a Moto Verde y a Casa Gris, que ya están en ₡0 hoy. El plan deja a Visa Roja en cero este mes, así que ¿Y si…? pasa a la siguiente, Banco Azul, como dice 17c. Mi modelo dice lo mismo que la app. `coherencia.py` solo compara con la última que nombra Tu plan, y aquí la siguiente no la nombra nadie.

**Lo que App preguntó de tail1:** «Pagás ₡1,041 menos de intereses» no cambió porque las tres deudas cobran 24 %. Con la misma tasa, ₡10,000 bajan el interés igual en cualquiera: mi modelo da ₡1,040.81 para Visa Roja, Banco Azul y Moto Verde. En tail2 las tasas son distintas: mi modelo da ₡1,592.74 en Banco Azul (36 %) y ₡930.46 en Moto Verde (12 %), lo mismo que la app antes y ahora. Que la plata vaya a la de 12 % es la bola de nieve, no un error.

**Lo que vio la revisión independiente de App (punto 1):** con `first`, `simulate` se salta el mes 1 y `ord1` queda vacío. `wiOrder` no pasa `first`, así que no le toca. Con el pago por debajo de los mínimos (`short`) o todo en cero, `ord1` queda vacío y el recorrido usa el orden de la base, como antes. `targetDebt` reparte con `bud1` y `wiOrder` con `firstLess`: el orden solo puede salir distinto si el pago no alcanza para todos los mínimos del mes 1, y ahí ¿Y si…? no sale. Lo leí en el código; no armé ese caso.

### 2.1 Lo que cambia en la pantalla (nota)

En los mismos estados de la ronda 6, sin sesgo, H9 cambia el texto de ¿Y si…? en 3 estados: `nombres.py` 691 y 409, y `quitadas_azar.py` 65. No cambia nada más en esas pruebas, ni en `ysi_azar`, `medias_extra`, `extras_azar` y `centimos_azar`. En los tres, mi modelo da el mismo nombre y los mismos números que la app nueva.

| Caso (bola de nieve) | Ronda 6 (`b1df720`) | Ahora (`9d6ad5e`) |
|---|---|---|
| `nombres.py` 691 | Moto Verde queda pagada; los otros ₡128,461 van a Banco Azul; ₡63,628 menos de intereses | van a Visa Roja; ₡91,328 menos |
| `nombres.py` 409 (en inglés) | Banco Azul is paid off; the other ₡121,817 goes to Casa Gris; ₡2,398 less | goes to Moto Verde; ₡30,452 less |
| `quitadas_azar.py` 65 | Visa Roja queda pagada; los otros ₡239,841 van a Banco Azul; ₡42,346 menos | van a Moto Verde; ₡5,933 menos |

**El caso 65, explicado.** Hoy Banco Azul debe ₡409,220 (36 %) y Moto Verde ₡480,000 (0 %). Este mes Banco Azul pagó de más con «Ya pagué» (₡132,000). Con 8e.9, el orden del mes 1 sale de los saldos con que empezó el mes: Banco Azul empezó con ₡524,000 y Moto Verde con ₡505,000. Por eso el mes 1 del motor pone a Moto Verde antes que Banco Azul, y ¿Y si…? le manda lo que sobra. Desde el mes 2, el plan sigue con Banco Azul, que ya es la más chica. Lo que dice ¿Y si…? es cierto: si la persona anota ₡239,841 a Moto Verde, ahorra ₡5,933.

**Por qué es nota y no pide regla nueva:**
- 8e.9, que Wil aprobó, dice que el orden del mes 1 («cuál es la deuda del mes y a cuál pasa lo de más después») sale de los saldos con que empezó el mes. La nota de H9 en 17c dice que el recorrido sigue ese orden. El código hace eso.
- Usar los saldos de hoy para lo que sobra sería una regla nueva y traería de vuelta H9: cuando Tu plan dice «Lo de más va a A y B», ¿Y si…? nombraría otra deuda que B.
- No siempre ahorra menos: en 409 y 691 ahorra más.
- Viene de lo que recomendé en la ronda 6 (H9 con 8e.9). Debí mostrar este efecto con un ejemplo en ese informe.

**Cuántas veces** (`cola_mes1.py`, solo mi modelo): la clave de 8e.9 cambia la primera deuda de la cola en 12 de 2,000 estados de `nombres.py`, 2 de 269 de `quitadas_azar.py` y 30 de 300 de `recorrido_azar.py` (armado con sesgo para esto). Solo se ve cuando el monto de ¿Y si…? pasa de lo que debe la deuda nombrada: con los montos de las pruebas, 3 de 2,150 estados sin sesgo.

## 3. «Pasan a» del paso 5

### 3.1 El código contra la regla aprobada

La regla (línea 166, decidida por Wil a las 22:45:57Z): «{min} pasan a {next}» es `planPay` cuando la primera en caer recibe lo de más en el plan de «Terminás» antes de caer o el mes en que cae; si no lo recibe nunca, es su parte de este mes.

El código (`0cce85a`, línea 2634): `fPay5 = fz===tgz || wizGotMore(Z,RZ,fz) ? planPay(Z,…) : spz.amount[…]`.
- `wizGotMore` (línea 2535) mira los `hits` del plan de «Terminás» desde el mes 1 hasta el mes en que cae `fz` (`R.payoff`). Es «antes de caer o el mes en que cae».
- Los `hits` son del mismo plan: con la base del mes, `planEndQ` los guarda (`Q.hits`); por el camino viejo, `wizGotMore` corre `simulate` con los mismos argumentos que `R`.
- `fz===tgz` (la deuda de este mes) ya daba `planPay`. La aclaración dice «no solo la deuda de este mes», así que la incluye.
- `planPay` no cambió. Solo se llama aquí: «libera» ya no sale en Tu plan (spec 6l, la lista de frases que se van), y «Cambiar mi pago» usa otra cuenta.

**No hace nada más que la regla.**

**Punto 2 de la revisión de App** (`fz` de W con `Z.indexOf(fz)` = −1): no lo pude armar. Leyendo el código, no puede pasar con la cajita a la vista. Con la base del mes, `firstToFall` sobre las de Z que tienen nombre solo da null si no hay ninguna con saldo, y entonces la cajita no sale (`ok5` pide dos o más con nombre). Es mi lectura del código, no una prueba.

### 3.2 Los números

`pasan_azar.py` arma los estados al azar; `pasan_check2.py` (nuevo) dice con mi modelo qué monto corresponde. Tolerancia: ₡1.

| Estados | Cajitas | Lo que se sube, lectura del spec | Lo que se sube, mi lectura de la ronda 6 | Control `7ebd3dd` |
|---|---|---|---|---|
| sin sesgo, semilla 1 (300) | 191 | 0 mal | 1 mal (289) | 22 mal |
| sin sesgo, semilla 2 (300) | 181 | 0 mal | 2 mal (97, 285) | 21 mal |
| sobre, semilla 1 (120) | 114 | 0 mal | 3 mal (40, 57, 77) | 55 mal |
| extra, semilla 1 (120) | 114 | 0 mal | 3 mal (40, 57, 77) | 55 mal |
| sobre, semilla 2 (120) | 119 | 0 mal | 4 mal | 52 mal |
| extra, semilla 2 (120) | 119 | 0 mal | 4 mal | 52 mal |

Los números de la semilla 1 son los mismos que dio App. La semilla 2 es nueva: no la había corrido nadie.

**Los 7 que App preguntó son error de mi modelo.** Mi modelo de la ronda 6 restaba el mínimo de cada otra deuda con su saldo de hoy. `planPay` lo resta con el saldo de la base del plan de «Terminás». Lo correcto es la base:
- **El spec lo dice.** Línea 157: el monto «es lo que el plan le da cada mes, no lo que se pagó este mes (si este mes se pagó distinto, el número del plan no cambia)». Y 8e.1 B: «salen del mismo plan que «Terminás»», que arranca de la base del mes. La aclaración aprobada nombra `planPay` con su definición.
- **El ejemplo de App lo muestra.** En sobre 40, Visa Roja cae en octubre. Moto Verde pagó de más este mes y hoy debe ₡17,340, con mínimo de ₡18,000. Pero su fila de octubre es ₡18,000, ya pagada. En octubre Visa Roja recibe ₡73,000 − ₡18,000 − ₡10,000 = **₡45,000**, lo que dice la app. Los ₡45,313 de mi modelo no pasan en ningún mes.
- **Los otros cuatro de la semilla 2 (97 y 285 sin sesgo) son la misma clase:** la primera en caer cae en octubre y otra deuda ya pagó de más este mes.

Con la lectura de la base, mi modelo y la app coinciden en las 838 cajitas.

### 3.3 Nota: otra deuda que termina el mismo mes con menos que su mínimo

Probé también una tercera lectura: el mínimo de cada otra deuda tal como se cobra el mes en que cae `fz`. Da distinto de la app en 7 de 372 cajitas sin sesgo (32, 79 y 289 de la semilla 1; 102, 142, 191 y 240 de la semilla 2) y en 2 de 114 con sesgo. En todos, otra deuda termina el mismo mes que `fz` con un último pago menor que su mínimo: una compra a cuotas con la última cuota a medias, o una deuda con céntimos.

Ejemplo, caso 32 (semilla 1, bola de nieve, ₡126,001 al mes): Moto Verde cae en julio de 2027. Ese mismo mes, la compra a cuotas Banco Azul paga su última cuota, de ₡5,000 en vez de ₡25,000. La app dice «₡47,001 pasan a Visa Roja»: es lo que Moto Verde recibía cada mes hasta junio (₡126,001 − ₡54,000 de Visa Roja − ₡25,000 de la cuota). En julio, Moto Verde podía recibir hasta ₡67,001.

**Por qué no lo recomiendo cambiar:**
- Lo que recibe la siguiente deuda después de ese mes es el mismo con las dos lecturas. En el caso 32, Visa Roja recibe ₡126,001 desde agosto: sus ₡54,000, más ₡47,001 de Moto Verde, más ₡25,000 de la cuota. Solo cambia cuánto se le atribuye a cada deuda. La app le deja a la compra a cuotas su cuota entera, que es lo que la persona le pagaba.
- Es lo que dice el spec: «el pago del mes menos los mínimos de las otras deudas con saldo que no quedan en cero antes que ella», con el mínimo de la base.
- El caso más flojo es el 289: Banco Azul cae en noviembre, Casa Gris queda con ₡0.20 y póliza, y la app resta los ₡6,000 de Casa Gris. Ahí Banco Azul no recibió ₡163,000 en ningún mes; los ₡169,000 que llegan a Visa Roja en diciembre sí cuadran (₡163,000 + ₡6,000).
- Cambiarlo sería una regla nueva sobre cómo se reparte el mes en que terminan dos deudas. No la recomiendo antes de la beta. Si Wil la quisiera, va primero al spec y él la aprueba.

**Clasificación: nota.** Viene de siempre: `planPay` siempre usó el mínimo de la base, y antes del arreglo esta cajita casi no lo usaba.

## 4. Lo demás que pidió la ronda 6

- **N12 (17c):** la aclaración dice lo que pedí: si «Esa plata va a» nombra la siguiente porque la deuda del mes ya quedó en ₡0 hoy, el recorrido empieza por esa. `ysi_modelo` de `v761rev` empieza por la nombrada (`nombrada_f6`). `v761rev`: 214 de 214 en español y en inglés (en la ronda 6: 212 de 214).
- **5042 (`fechaquieta_ref.py`):** con el piso de 8d.1, las filas son los mínimos de C4. El código nuevo (`partes_del_mes`, `piso1`) hace eso y trae el caso en dólares de cazatest con la cuenta a mano. Pasa. `cazatest` 5042 sobre `9d6ad5e`: 0 diferencias.
- **cazatest 5026 (punto 3 de la revisión de App):** no lo reproduzco. La semilla sola, sin banderas, con `NEEDY` y con `REVISAR_IGUAL`, da 0 diferencias sobre `9d6ad5e` y sobre `7ebd3dd`. La tanda de 50 desde 5000 (como la corrió App, con 2 hilos): 0 escenarios con diferencias en 487 comparaciones. El guion de 5026 es el que describe App (Tarjeta 2 corregida a mano, ₡200 de interés anotado). No sé por qué a App le salió. Puede depender de la hora o del orden de los hilos; no lo comprobé. **Le pido a App la salida de su corrida (`CAZA_OUT`) para mirarla en la ronda que sigue.**
  - **Cerrado (17 oct, 02:33 UTC), con la salida de App** (`/mnt/project-files/app/caza5026/`): la app está bien. La diferencia es del `cazamodelo.py` de `proto/v761`, que no tenía 8e.5 (el interés ya anotado este mes) en las filas del mes. Tarjeta 2 (0 %) tiene un pago de ₡1,000 con ₡200 de interés anotado. Con 8e.5, su parte del mes es ₡2,000 y la fila dice ₡1,000; sin 8e.5, ₡1,800 y ₡800. Mi modelo da con 8e.5 lo mismo que la app (₡1,000 y ₡1,500; «Este mes pagás» ₡198,283 y ₡198,738) y sin 8e.5 lo mismo que el modelo viejo (₡800 y ₡1,300; ₡198,083 y ₡198,538): `caza5026_modelo.py`. App pensaba que era 8e.9; es 8e.5, que entró en el mismo cambio del `cazamodelo.py` de `proto/v762`. El Traceback del `.out` es el `assert` de la prueba al encontrar la diferencia, no un fallo de la prueba. No queda nada para App.
- **4016:** 0 diferencias sobre `9d6ad5e`.

## 5. Lo que no es matemática (1A, 2A, 3A)

Entre `7ebd3dd` y `9d6ad5e`, en `app/index.html`, cambian 14 líneas. Además de H9 y «pasan a», son tres:
- `accept` del selector de respaldo (2A);
- `restoreFromFile` deja el `nudge` del teléfono (3A);
- `cueCheck` esquiva `.nudge-q` (1A).

Ninguna toca el motor, los saldos ni los pagos. `restoreFromFile` borra solo `d.nudge` del archivo antes de restaurar; deudas, pagos y `bkAt` entran como antes. No revisé si cumplen sus reglas: no es matemática.

El caché queda en `homecoming-v7.62`, igual que en `7ebd3dd`. Está bien si `7ebd3dd` nunca subió a beta-prueba, que es lo que dice la memoria del project (Wil eligió «Antes de subir»). No lo comprobé en Netlify.

## 6. Qué corrí

Todo sobre `9d6ad5e` salvo que diga otra cosa. Semilla y tamaño en cada fila. Salidas en `salidas/`.

| Prueba | Qué mira | Resultado | Lectura |
|---|---|---|---|
| Suite de App (`invariantes`, `mathcheck`, `fechaquieta_ref`, `quitada`, `sueltos`, `segunda_opinion`, `esconder`, `banco`, `ronda2test`, `v761rev` es y en) | lo que dice la nota de App | todas pasan; `banco` 1 de 9 por ₡0.01, igual que en las rondas 5 y 6; `v761rev` 214 de 214 | bien |
| `h9pasan.py` de App, sobre `9d6ad5e` y `7ebd3dd` | que la prueba nueva pueda fallar | pasa; falla en los 4 casos con el control | bien |
| `cazatest` 4016, 5026 (sola, `NEEDY`, `REVISAR_IGUAL`) y 5042; 5026 también sobre `7ebd3dd`; tanda de 50 desde 5000 | las de App | 0 diferencias en todas | 5026 no se reproduce (sección 4) |
| `recorrido_azar.py` semillas 1 y 2 (150 y 150); la 2 también sobre `7ebd3dd` | H9, con sesgo | 0 y 0; control 63 | cerrado |
| `coherencia.py` sobre esas salidas | H9 sin modelo | 0 y 1 (falsa alarma, sección 2); control 63 | cerrado |
| `pasan_azar.py` + `pasan_check2.py`, sin sesgo (300 + 300) y con sesgo (120 × 4), contra `7ebd3dd` | monto de «pasan a» | 0 de 838 con la lectura del spec; control 257 | bien |
| `nombres.py` semillas 1 y 20261015 enteras (2,000) | Tu plan, paso 5, ¿Y si…? y «Me cayó plata extra» contra mi modelo | semilla 1: 0 de 1,000; semilla 20261015: 2 de 1,000 (511 y 885). `coherencia.py`: 1/2, 5/6, 5/10 y 6/10, la misma lista de casos que con `b1df720` (`coherencia_lista.py`) | clase 511, nota conocida |
| `extra_cambia.py` semillas 1 y 2 (3,952 y 3,943) | H8 | 0 y 0 | sigue cerrado |
| `ysi_azar.py` semilla 11 (150) | números de ¿Y si…? | 0 de 136 | bien |
| `medias_extra.py` semilla 21 (120) | pago a medias y después plata extra | 0 de 120 | bien |
| `inv1_azar.py` semilla 1 (200) | invariante 1 después de cada pago | (a) 0, (b) 0, (c) 4: los mismos 4 avisos de la ronda 6, errores de mi prueba (la plata extra va a la deuda del mes, que cae este mes) | bien |
| `quitadas_azar.py` semilla 2 (150) | deudas quitadas (8d) | 1 de 150: el caso 92, error de mi modelo, igual que en la ronda 6. El 65 cambia de texto por H9 (sección 2) | bien |
| `centimos_azar.py` ₡0, semilla 1 (145) | esquinas de H6 | 0 de 145 | sigue cerrado |
| `extras_azar.py` semilla 1 (150) | «Terminás», F3, F4, pólizas | 1 de 149 (caso 14: N4, igual que en las rondas 5 y 6) | nota conocida |
| Las pantallas de las rondas 6 y 7 en los mismos estados | qué cambió de verdad | solo ¿Y si…?, en 3: `nombres.py` 691 y 409 y `quitadas_azar.py` 65. Nada en `ysi_azar`, `medias_extra`, `extras_azar` ni `centimos_azar` | bien (sección 2) |
| `cola_mes1.py` (nueva, solo mi modelo, sin la app) | cuántas veces la clave de 8e.9 cambia la primera deuda de la cola del recorrido | 12 de 2,000 (`nombres.py`), 2 de 269 (`quitadas_azar.py`), 30 de 300 (`recorrido_azar.py`, con sesgo) | nota (sección 2) |

## 7. Errores míos

- **El monto de «pasan a» de mi modelo de la ronda 6 estaba mal en una esquina.** Restaba el mínimo de las otras deudas con el saldo de hoy, no con la base del plan. Por eso conté como malos 3 casos con sesgo y 1 sin sesgo que estaban bien, y en la ronda 6 dije que App debía usar «planPay» sin decir sobre qué saldos. Lo corregí en `pasan_check2.py` (lectura `base`) y dejé las otras dos lecturas para comparar.
- **La ronda 6 dijo que «pasan a» debía decir lo mismo que «libera» y {pay}.** Lo copió la aclaración del spec («Así dicen lo mismo esta línea, «libera»…»). Hoy esas dos frases no salen en la app: «libera» no está en el diccionario, y la frase de {pay} (`wz5_first`) está en el diccionario, pero no la encontré en uso; la cajita usa `wz5_moves`. `planPay` solo alimenta la cajita. La regla sigue bien; esa frase del spec promete una igualdad que hoy no se puede ver. No cambia ningún número.
- **Primero leí mal el caso 65 de `quitadas_azar.py`.** Creí que venía de un mes 1 sin lo de más. No: el mes 1 sí reparte lo de más (a Visa Roja), y la cola sigue la clave de 8e.9, como manda la regla. Lo vi al armar el caso paso a paso (`ver_cola.py`).
- **Una corrida de más.** La primera vez que corrí `cola_mes1.py`, por un error mío al cargar `recorrido_azar.py`, se abrió la app y corrió `nombres.py` sobre una copia local. La paré. No cambió nada ni entra en ningún número de este informe.

## 8. No comprobado

- Nada en iPhone ni en Safari.
- El punto 2 de la revisión de App y el `bud1` contra `firstLess` del punto 1: los leí en el código, no armé esos casos.
- 1A, 2A y 3A: no los revisé (no es matemática).
- Las cuentas de «cuántos casos» salen de estados al azar armados por mí, con sesgo donde lo digo. No dicen cuántas personas reales lo van a ver.

## 9. Qué le toca a quién

- **Wil:** nada nuevo de la matemática. La subida la decide en la tarjeta de App. Si la nota 2.1 le parece rara, cambiarla sería una regla nueva; no la recomiendo.
- **App:** nada de 5026 (cerrado, sección 4). Si quiere, cambiar en la línea 166 la frase «así dicen lo mismo esta línea, «libera»…» por una que no prometa lo que no se ve; no es urgente y no cambia números.
- **Revisión:** arreglar mi modelo en `quitadas_azar.py` caso 92 (pendiente de la ronda 6). No lo hice en esta ronda.

## Cómo llegué aquí

- Supuse que la regla aprobada es la de la línea 166 del spec, con `planPay` y su definición. Lo comparé con la tarjeta que vio Wil: decía «lo que esa deuda recibía» y daba el ejemplo de ₡182,000; la regla y el código dan eso.
- Cambié mi modelo para «pasan a» porque el spec lo dice (líneas 157 y 166, 8e.1 B), no porque da lo mismo que la app. Para no caer en eso, probé tres lecturas y conté dónde da distinto cada una. La de la base es la única que no choca con «si este mes se pagó distinto, el número del plan no cambia».
- Corrí semillas nuevas (la 2 de `recorrido_azar.py` y de `pasan_azar.py`) además de las de la ronda 6. Las de la ronda 6 ya las había usado App para afinar, así que solas no bastaban. Cada prueba nueva la corrí también sobre el control, para ver que encuentra el error cuando está.
- Dudas: la nota 3.3 es una decisión de criterio; otra persona podría decir que el caso 289 es un número mal. Las frecuencias salen de estados al azar que armé yo. Mi modelo comparte mis lecturas del spec: si leo mal una regla, el modelo también. Por eso conté también sin modelo (`coherencia.py`, y control contra versión nueva).
- Sesgo posible: después de seis rondas, un revisor tiende a querer cerrar. Lo frené corriendo todo yo, con semillas nuevas, y escribiendo como error mío lo que era mío.

## Fuentes

- Spec de `9d6ad5e` (`docs/HOMECOMING-v7-SPEC.md`, igual al de la rama App @ `01701c7`): líneas 157, 166 y 474; 17c; 8e.1, 8e.7 y 8e.9; C4; 8d.1. Es la fuente del producto; la escribe App y la aprueba Wil.
- Código: `app/index.html` de `9d6ad5e` y de `7ebd3dd` (sin la línea 521, la del arte).
- La tarjeta de «pasan a» y la elección de Wil: hilo de App, 16 oct 21:54:11Z y 22:45:57Z (leído con `fetch_thread`).
- La nota de App para la ronda 7. Sus números los comprobé corriendo yo las pruebas; donde no, lo digo.
- No consulté fuentes externas.
