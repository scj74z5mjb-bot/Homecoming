# Revisión de 6bo.7 en el código (proto/v7114-p006, 4391d9f6) · 11 nov 2026

Pedido de la directora (04:40:21Z): revisar «¿Ya pagaste?» con la regla de la cuenta (spec 6bo.7, regla 10 en da2e2951), las decisiones a–f de App, sobre todo b y f, y comprobar si las 28 rojas de p006test son culpa de la prueba. Decir si algo cambia una cifra o algo aprobado.

## Lo corto

1. **La cuenta de 6bo.7 está bien.** La regla 8 (el 1 da lo mismo con adelanto o sin él) se cumple en 83 de 83 casos donde aplica. La cuenta interna de la regla 9 («Terminás», meses, fecha de fin de cada deuda en el plan y el crédito F5 A) no se mueve el día del adelanto en 85 de 85 estados con adelanto.
2. **La pantalla no cumple la regla 9 en tres sitios.** Tres cifras cambian el día del adelanto y el 1 vuelven a lo de antes (K1, K2b) o piden un pago que no se debe (K3). Las tres son de App y se arreglan antes de subir. Ninguna necesita a Wil: la regla ya dice que no se mueven.
3. **Decisiones a–f:** a y b son correctas y hacen falta (sin ellas el control falla). c, e y f están bien. d está bien, pero choca con la prueba t18 y con el contrato: hay que alinear una de las dos. Ninguna cambia un texto ni una regla aprobada.
4. **p006test: 56 de 84, igual que el constructor.** Las 28 rojas no son fallas de la app: 27 son de la prueba o de nombres del contrato, y 1 es la decisión d. Pero así no prueban nada: hoy no se comprueba el invariante (t07), el día del adelanto (t08), el ejemplo de la regla 8 c (t19), la racha (t17) ni la deuda de la bienvenida (t20). Hay que arreglarlas y correrlas antes de subir. Arreglé t07, t19 y t10 en una copia, con un renglón cada una, y pasan. Aparte: t15 corre las pruebas viejas contra otra app (ver abajo; con la app correcta, una prueba vieja queda roja por 6bo.9 punto 3: `v793/ak.py`, `tarjetas`).
5. **Para Wil:** (1) el spec todavía dice «Falta su sí a 6bo.7 (la regla del mes, F1)». 6bo.7 no sube sin ese sí. (2) Una pregunta nueva para el mismo sí: «faltan N» de las cuotas (K2a).

## Hallazgos

Todos medidos en 4391d9f6 con reloj fijo, comparando tres momentos: antes del adelanto (F1), después del adelanto el mismo día (F2) y el 1 del mes (FA). FB es el 1 del mes sin adelanto, pagando lo mismo con «Ya pagué».

### K1 · Alta · En modo «cubierto» o con pago de la bienvenida asignado, «Con tu plan te ahorrás» y la fecha de cada deuda cambian el día del adelanto y el 1 vuelven

Pasa en 8 de 13 estados de ese modo con adelanto. Es el modo del primer mes de quien anota en la bienvenida lo que ya pagó este mes (`d1State` lo arma con los pagos `pre`), así que lo va a ver la beta.

| Caso | Cifra | Antes | Día del adelanto | El 1 |
|---|---|---|---|---|
| a56 | Progreso, «Con tu plan te ahorrás» | ₡153,878 | ₡5,673 | ₡153,878 |
| cub_300000 | Progreso, «Con tu plan te ahorrás» | ₡256,874 | ₡180,738 | ₡256,874 |
| cub_300000 | Hoy, «Se va primero» | jul. 2027 | jun. 2027 | jul. 2027 |
| cub_300000 | Progreso, la última deuda | mar. 2028 | feb. 2028 | mar. 2028 |
| cub_una | Hoy, «Se va primero» | jun. 2028 | may. 2028 | jun. 2028 |

Ese mismo día Deudas sigue diciendo «Terminás todo en unos 17 meses» (bien). Entonces dos pantallas dan cuentas distintas el mismo día.

**Causa.** La decisión a pasó `planEndQ` a `balAdv` en este modo, pero dos lectores siguen con el saldo de hoy:
- `tlData()` (línea 2730 del archivo): en este modo `Q.q` es falso y la fecha sale de `plan()`, con el saldo de hoy.
- `minVsPlan()` (línea 3455): `E=Q.q?f5Base(…):ds`. Compara el plan con `balAdv` contra «solo el mínimo» con el saldo de hoy. Por eso el ahorro casi desaparece en a56.

**Arreglo sugerido.** Cuando hay adelantos y `Q.q` es falso, que los dos usen la misma base que `planEndQ` (`Q.R` y `ds` con `balAdv`). La prueba: este control (clas.py, `K1_*` en 0) y una prueba en p006 que mire «te ahorrás» y «Se va primero» antes, el mismo día y el 1, en modo cubierto.

### K2b · Media · «La próxima termina en …» de las cuotas dice un mes menos el día del adelanto

Caso a19, día de pago 30 de noviembre. La cuota de ₡290,667 tiene saldo ₡1,393,333 (5 cuotas: dic. a abr.). Se adelanta la de diciembre.
- Antes: «La próxima termina en abril de 2027».
- El mismo día: «marzo de 2027». Es falso: quedan ene., feb., mar. y abr.
- El 1 de diciembre: «abril de 2027» otra vez.

Progreso, en cambio, dice abril todo el tiempo. Dos pantallas no coinciden ese día.

**Causa.** `cuoEndOf` (línea 2307) usa `cuoLeft(d)` con el saldo de hoy (ya sin la cuota de diciembre) y cuenta desde el mes que viene como si diciembre faltara. **Arreglo:** `cuoEndOf` con `balAdv`.

### K3 · Alta · Modo «cubierto» y un adelanto que deja una deuda en ₡0: Hoy pide otra vez la fila de este mes

Caso cub_cero. El pago de la bienvenida (₡300,000) cubre octubre. El 30 de octubre se adelanta noviembre y la Tarjeta A queda en ₡0. Después del adelanto:
- Hoy: «Tu próximo pago ₡20,000 · Tarjeta A · Toca pagar el 10 de octubre», «Ver los 2 pagos del mes, 1 ya pagado». Antes decía «Todo lo de este mes está pagado».
- «Hasta tu día de pago» baja de ₡800,000 a ₡780,000.
- Tu plata pierde «Pagadas este mes ✓».
- El 1 se arregla solo.

Es una cifra mala: esa fila ya estaba cubierta y la deuda ya está en cero.

**Causa.** `d1State` (línea 2045): `r.A` filtra con `d.balance>.005`, el saldo de hoy. La deuda en ₡0 sale de las cubiertas, pero `monthPayments` sigue armando su fila desde la base con `advP`. **Arreglo:** el filtro con `balAdv(d,ym)` o con `st[i].balance`, que ya trae los adelantos.

### K2a · Para Wil, con el sí a 6bo.7 · «faltan N» de las cuotas baja el día del adelanto

Pasa en 22 de 85 estados. Ejemplo: «₡44,715 al mes · faltan 5» pasa a «faltan 4» el día que se adelanta la cuota del mes que viene. No rebota: el 1 sigue en 4. Y es cierto: ya pagó una cuota más.

La regla 9 dice «los meses que faltan». No queda claro si eso incluye las cuotas que faltan. **Recomiendo que «faltan N» sí baje (es la verdad) y que el spec lo diga.** Con K2b arreglado, «faltan 4» y «termina en abril» coinciden.

### Notas (no bloquean)

- **Adelanto que deja una deuda en ₡0 (7 estados).** Ese mismo día cambia el texto del plan en Deudas. Ejemplo: «₡35,000 más que tus pagos… Lo de más va a Préstamo B» pasa a «₡55,000 más que tu cuota». También cambia «Se va primero» a la deuda siguiente. Es cierto y no rebota: el 1 dice lo mismo. Pero la regla 9 no nombra esta excepción. Sugiero una línea en el spec.
- **cub_15.** En modo cubierto con día de pago 15, el 1 de diciembre «Se va primero» pasa de abr. 2027 a may. 2027 **también sin adelanto** (FA = FB). No es de 6bo.7. No comprobé si pasa en la v7.113.
- **N1 ya conocido:** el interés de un adelanto cuenta en «Intereses en {año}» por su fecha (regla 6).
- **Textos 2 a 7:** el spec no los trae escritos. Solo dice que Wil les dijo sí a las 01:51:11Z. No pude comparar palabra por palabra lo que muestra la app, por ejemplo «Te pregunto de nuevo en 3 días.». Que App los copie al spec junto a la hora del sí.

## Las decisiones a–f

| | Qué hace | Veredicto | Cómo lo comprobé |
|---|---|---|---|
| a | `planEndQ` en modo cubierto o asignado parte de `balAdv` | **Correcta, hace falta** | Con el mutante Ma (sin a), «Terminás» baja un mes el día del adelanto en 4 de 8 casos (11→10, 10→9, 20→19, 13→12). Con a: 0 de 8. Pero le faltan los dos lectores de K1. |
| b | El piso de F5 A en `f5Base` es `balAdv`, no el saldo de hoy | **Correcta, hace falta** | El piso solo actúa si la parte del plan de una deuda este mes es menor que su interés más póliza. En los casos piso_*, B paga ₡10,000 de parte con ₡18,000 de interés. Con el mutante Mb, el crédito F5 A de B sube de ₡7,000 a ₡15,000 (y de ₡32,000 a ₡40,000) el día del adelanto. Con b no se mueve en 85 de 85. En estos casos ningún mes cambió en pantalla: la diferencia es de un interés de un mes y solo mueve una fecha cerca del borde. Sin adelantos `balAdv` es el saldo de hoy: nada cambia para quien no adelanta. |
| c | Desde la hoja de «¿Ya pagaste?», la fecha mínima es el 1 del mes de hoy | Bien | Fila de este mes: el campo va del 1 al 30 de octubre. Con 28 de septiembre se guarda el 30 de octubre, sin `mes`. La hoja de siempre no tiene mínimo. |
| d | Fecha fuera de rango en un adelanto: `okDate` guarda la fecha de hoy | Bien, pero **choca con t18 y con el contrato §7**, que piden «no se guarda» | Con 15 de septiembre se guarda el 30 de octubre con `mes` 2026-11. Hay que alinear prueba o código. Recomiendo dejar el código: perder un pago es peor que cambiarle la fecha. No comprobado en iPhone si el selector de fecha respeta mínimo y máximo. |
| e | «¿Pagaste todo?» de un adelanto usa la fila y la base del mes adelantado | Bien | ₡30,000 a una fila de ₡45,000: no pregunta (la regla 6t.4 pide al menos el mínimo) y la fila queda «Faltan ₡15,000». |
| f | `cleanPays` borra `mes` de pagos extra, de pagos de la bienvenida y de los que no son del mes siguiente a su fecha | **Bien** | Ningún camino de la app crea un extra o un pago de la bienvenida con `mes` (`payCommit` solo lo pone con M y sin `pre`). Sin `mes`, ese pago cuenta por su fecha, como antes de P006. Los extra no entran en `advP`, así que ningún saldo ni «Terminás» cambia. Al cargar: x1 (extra) y pr (bienvenida) pierden `mes`, n1 lo conserva, n2 (dos meses adelante) lo pierde. El mutante Mf los conserva: la prueba puede fallar. |

## p006test (84 casos)

Mi corrida en 4391d9f6: 56 de 84 en verde y las mismas 28 rojas que dijo el constructor. Las miré una por una, con el detalle de cada caso y una sonda en la página.

| Archivo y caso | Rojas | Por qué falla | Arreglo |
|---|---|---|---|
| t07 (los 3) | 3 | `foto()` abre y cierra «Pagos de este mes» y cambia de pestaña entre «Sí» y anotar. La hoja de «Sí» ya no está y el mundo A no anota nada. | Tomar la foto antes de tocar «Sí». **Con ese renglón, los 3 pasan** (lo corrí). |
| t19 cambio_de_meta (2) | 2 | Lo mismo: `foto()` cierra la hoja y el clic espera una fila que ya no está (excepción). | Igual. **Con el cambio, los 2 pasan.** El ejemplo de la regla 8 c da A ₡1,000 y B ₡10,000 si B no paga, y A pagada y B ₡11,000 si paga. |
| t08 (4) | 4 | `textos_pestanas` lee `innerText` de una copia fuera de la página. Sale sin renglones y `lineas_plan` no encuentra nada en Hoy ni en Progreso. El control de la misma prueba («hay líneas que comparar») la frena. | Leer el texto en la página. Ojo: `foto()` usa el mismo lector, así que t07 y t19 tampoco comparan Hoy ni Progreso. Y t08 no tiene ningún caso en modo cubierto: K1 a K3 se le escapan aunque se arregle. |
| t17 (3) y t20 (3) | 6 | El estado deja una fila ya vencida sin completar: paga ₡40,000 donde la fila es de ₡65,000, ₡60,000 o ₡70,000 (la app le suma lo de más). La regla 3 d («si algo quedó atrás, la tarjeta espera») la esconde. Medido con `ypRows().behind`. | Pagar la fila completa. En t20 el estado además trae `planDone: true`. La regla 7 habla de la deuda de la bienvenida «sin plan armado», y con plan la app sí muestra su fila. |
| t12 deuda_en_cero | 1 | El gemelo de control (Visa sin pagos en octubre) tiene la fila del 20 vencida. Por la regla 3 d no sale, y el modelo de la prueba también dice que no sale. | Gemelo con octubre pagado. |
| t12 recorrido | 1 | Falla el control de la misma prueba: con `toured: false` y sin `tourStep` el recorrido no se abre. El caso «a medias», que sí trae `tourStep`, pasa. | Armar el estado con `tourStep`. |
| t03b cierra_sin_anotar | 1 | El modelo de la prueba espera «Anotar» otra vez el 1, el 3 y el 29 nov. El spec (6bo.6 punto 5) dice que, cerrada otra vez, no vuelve en el período, y la app no la muestra. | Que el modelo sepa que «Anotar» ya se usó. |
| t03 ciclo y t14 diccionario | 2 | Buscan las claves `yp_ok` y `yp_d30`. La app usa `yp_toast` («Te pregunto de nuevo en 3 días.», que sale al tocar «Recordame») y `pd30_q` («¿Te pagan el 30?»). | Alinear los nombres. |
| t11 (6) | 6 | Busca `#diaOkCard`. La app usa `#pd30Card` (el contrato decía «acordar»). Con PRO prendido y sin `diaOk` la tarjeta sale con «¿Te pagan el 30?», «Sí» y «Cambiar», y «¿Ya pagaste?» espera. Un `diaOk` raro (`'sí'`, 1) se borra y la tarjeta sale. | Alinear el id y la clave. |
| t10 borrador_raro | 1 | Busca el día del borrador como el número 15. La app lo guarda como texto, `'15'`, así que la prueba no cambia nada. | Buscar `'15'`. **Con ese cambio, el caso pasa** (12 de 12 comprobaciones; lo corrí). |
| t18 fecha_en_la_hoja | 1 | Decisión d: la app guarda el pago con la fecha de hoy. La prueba y el contrato §7 piden que no se guarde. | Decidir. Recomiendo dejar la app y cambiar la prueba. |

**Control t15 (regresión, no cuenta en las 84).** En mi primera corrida falló en `v759test`, `v7109test` e `igual7112`. Pero t15 corre las pruebas viejas contra `../app` de su propia carpeta, que en la rama de pruebas es otra app. Solo usa la app que recibe si se le da `T15_APP`. La corrí otra vez con `T15_APP` en 4391d9f6: 13 de 17 en verde de una vez. De las 4 rojas: `v759test` falló porque pide WebKit, que este contenedor no tiene; con `MOTORES=chromium` pasa 50 de 50. `v7109test` y `igual7112` fallaron porque piden `git` y la carpeta no es un repositorio. `v7109test`, con el `git` de mi copia del repositorio, pasa. `igual7112` no la volví a correr: ya estaba roja por 6bn (P3 del informe de 6bn). **`v793/ak.py`, caso `tarjetas`, queda roja de verdad:** después de cerrar el aviso del día 1, la prueba espera la tarjeta de copia o la de instalar, y sale «¿Ya pagaste?», del 1 al 8 nov. Es lo que pide el spec (6bo.2 regla 4: desde el día 1 sale con las filas del mes; 6bo.9 punto 3: mientras sale, las de instalar y de copia esperan). Con la app de la rama de pruebas, `tarjetas` pasa. Hay que poner al día `ak.py` (por ejemplo, con la marca `yp` en el estado). Si el constructor la corrió sin `T15_APP`, su resultado de t15 también es de otra app.

## Qué tiene que ir a Wil

1. **Su sí a 6bo.7.** El spec (línea 5613) dice que falta. Sin ese sí, la cuenta nueva no sube.
2. **Con ese mismo sí, K2a:** ¿«faltan N» de las cuotas baja el día que adelantás una cuota? Recomiendo que sí.

Nada de a–f cambia un texto ni una regla aprobada. K1, K2b y K3 son fallas contra la regla 9: no van a Wil, se arreglan.

## Cómo lo comprobé

- **Control propio** (`adel.py`, `ana.py`, `clas.py`). 100 estados: 9 fijos para los casos raros (modo cubierto, asignado, en cero, piso de F5 A) y 91 al azar (semilla 6107, 4 días de pago). 85 tienen al menos un adelanto (152 adelantos).
  - Camino A: paga este mes con «Pagos de este mes» (a veces con algo de más, F5 A) y adelanta todo lo que la tarjeta deja, tocando la hoja como una persona.
  - Camino B: no adelanta y paga lo mismo el 1 con «Ya pagué».
  - Compara la cuenta interna y el texto de las cuatro pestañas.
  - 0 errores de consola en los 100.
- **Mutantes:** Ma (sin a), Mb (sin b), Mf (sin f). Cada uno hace fallar el control o el caso a mano. El control lo escribí yo, no quien construyó.
- **Casos a mano** de c, d, e y f (`cdef.py`).
- **Las 28 rojas:** corrí cada archivo solo, con todo su detalle. Usé sondas en la página (`sgen2.py`: si sale la tarjeta y qué fila quedó atrás). Corrí t07, t19 y t10 con el arreglo de un renglón (`s07c.py`, `s19c.py`, `s10c.py`) sobre una copia, sin tocar la rama de pruebas.
- **Lo que no cubre:** el iPhone (selector de fecha, K1 a K3 en Safari), el inglés, la letra angosta, y adelantos de más de un mes (la app no los deja).
- Guiones en `revision/v7114-6bo7-guiones/`, con la carpeta de trabajo cambiada a `<trabajo>`.

## Vuelta 2 · los arreglos de K1, K2b y K3 (74f4c561, 11 nov 05:36Z)

App cambió 4 renglones (ef0a3716 K3, 870fb398 K2b, bf015ee5 y 74f4c561 K1). Cada uno usa `balAdv` donde lo pedía el informe: `d1State` `r.A`, `cuoEndOf`, `tlData` (con `Q.R` cuando `Q.q` es falso) y `minVsPlan` (`E` con `balAdv` cuando hay adelantos).

El mismo control, con los mismos 100 estados (semilla 6107 y los 9 fijos), contra 74f4c561:

| Qué | Antes (4391d9f6) | Ahora (74f4c561) |
|---|---|---|
| K1: «te ahorrás» cambia el día del adelanto | 8 de 85 | **0 de 85** |
| K1: fechas por deuda cambian el día del adelanto | 6 de 85 | **0 de 85** |
| K2b: «La próxima termina en» de las cuotas cambia | 1 de 85 | **0 de 85** |
| K3: aparece una fila sin pagar | 1 de 85 | **0 de 85** |
| Regla 8 (el 1, con adelanto o sin él) | 83 de 83 | **83 de 83** |
| Cuenta interna de la regla 9 | 85 de 85 | **85 de 85** |
| Errores de consola o excepciones | 0 de 100 | **0 de 100** |
| K2a: «faltan N» baja (decide Wil) | 22 de 85 | 22 de 85 |
| Adelanto que deja una deuda en ₡0 (nota) | 7 de 85 | 7 de 85 |

Lo único que todavía cambia el día del adelanto son esas dos últimas filas. Las dos ya estaban en el informe: K2a va a Wil y la otra es una nota para el spec.

Pruebas viejas que tocan lo cambiado, con 74f4c561: `mathcheck` (sin diferencias en d1 ni en u2), `invariantes`, `hoytest` y `k040_pagadas` en verde, sin errores de consola. `meses`, `camino`, `quincena16`, `super` y `pctdown`: corridas con `APP` en 74f4c561 (comprobé en su salida que leen esa app): las cinco en verde, sin errores de consola.

Dos trampas más de t15. (1) Con `SOLO=` para elegir pruebas, la misma variable llega a las pruebas de adentro, y estas no corren ningún caso. (2) `meses`, `camino`, `quincena16`, `super` y `pctdown` no reciben la app de `T15_APP`: la toman de la variable `APP` (`v7112/_k063cifras.py`). Sin ella corren la app de la rama de pruebas. **Esto corrige lo de arriba:** el «13 de 17 en verde» de 4391d9f6 incluye esas cinco, y en realidad corrieron contra otra app.
