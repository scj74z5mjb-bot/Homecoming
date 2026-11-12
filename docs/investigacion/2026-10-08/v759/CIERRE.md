# CIERRE · v7.59 «Matemática» (`proto/v759`, base 15b76bc = v7.58)

Worktree `/home/user/Homecoming/.claude/worktrees/v759`. Todo con commit y push a `origin/proto/v759`. No toqué `main`, `claude/dreamy-faraday-wt46rh`, `proto/l-cambiar` ni `beta-prueba`; no abrí ningún `.xlsx`; no imprimí la línea `const WEBP=`; no hay nombres de modelos en archivos (solo en los trailers de los commits). El spec no se tocó: las reglas de abajo esperan a Wilmer y se pegan en `6l S/U`.

## Commits (15b76bc..HEAD)
| hash | qué |
|---|---|
| 07a8844 | `v759test.py` (50 casos, escritos desde el spec por quien no construye); contra la base: 41 FALLA / 9 PASA (los 9 controles) |
| 3bac868 | 6l S 8 / P2 b: lo de más nunca va a una compra a cuotas; T9; `mathcheck.py` |
| 8aefa6f | `ttxttest` q1a al día con P2 b |
| e3d12fe | P6 a, pago a medias: Hoy pide lo que falta |
| ac05246 | D1 con P1 a/b/c |
| 5944e83 | D7: fila «Tus cuotas · … al mes» + «La próxima termina en {mes}» |
| accc24e | W1 y W2 (Hoy cuenta el período como Tu plata) |
| efc1ba2 | pruebas viejas al día (P2 b, P6, D1, D7) |
| 8d05c3e | U2: «Ya pagué» con el interés del mes (opción A), saldo de inicio de cualquier mes, `RATE_CAP_HASTA` |
| 89fd2cf | caché `homecoming-v7.59` en `app/sw.js` (commit propio, regla 3) |
| 57e22d8 | `iniciotest` c4 y `ntest` n02 al día con U2 |
| 1ffdef7 | **cierre · hallazgo 1 del adversario:** una deuda en ₡0 con pagos de este mes ya no vuelve como pago pendiente; `v759fix.py` c1 + 40 casos en `mathcheck.py` (fallan con 57e22d8) |
| d0fb574 | **cierre · revisor 5:** `v750-4` vuelve a esperar 300 ms (el comentario nuevo se la comía) |
| 855fc0c | **cierre · hallazgo 4 del adversario:** `mathcheck.py` cubre las dos trampas de U2 que solo veía `v759test` (24 y 12 discrepancias con cada mutación) |
| a768568 | CLAUDE.md: `v759fix.py` en la lista |
| b1c73a4 | **cierre · hallazgo 3 del adversario:** «La próxima termina en {mes}» lleva el año si cae en otro año; `v759fix.py` c2 (ES y EN, dos controles; falla con a768568) |
| 88384c1 | **cierre · revisor 4:** `modelosindependientes.py` + `modelo_ind_mp.py` + `modelo_ind_u2.py` (los modelos del adversario, con assert y semillas fijas) |

## Qué arreglé / qué no, hallazgo por hallazgo
**Adversario de matemática**
1. Pago fantasma en una deuda en ₡0 · **arreglado** (1ffdef7). Repro del adversario, ES y EN.
2. Solo cuotas con «lo de más»: texto y selector dicen lo contrario de P2 b · **no tocado**, necesita texto nuevo de Wilmer (abajo, A). Los números están bien.
3. «La próxima termina en» sin año · **arreglado** (b1c73a4) con la frase `date_my` que ya existía; en el mismo año queda como T6. Revisé los demás lugares donde la app escribe un mes calculado (`monthName(`): «Terminás en…» y la hoja de compra ya llevan año; «última cuota este mes» y el gasto del año caen dentro de 12 meses.
4. Pruebas que no fallan «limpio» con la versión anterior · **arreglado en lo que se podía** (855fc0c): las dos trampas del spec ahora las ve `mathcheck.py`. Con la versión anterior sigue cayéndose con `ReferenceError` (`estInterest` no existe): no es evitable sin que la prueba conozca la versión; las pruebas de cuotas, P6 y D1 sí fallan con un `assert`.
5. La línea sigue diciendo «cubre justo los intereses» si la persona borra el campo · **no tocado**: es la regla 4 de U2 (la app no vuelve a tocar el campo) y el texto es decisión de Wilmer (abajo, D).

**Revisor de entrega**
1. Faltan pasos: el `revisor-iphone` ya corrió (nada fuera de pantalla: 240 vistas de `margenestest` en español y un script propio en inglés, 320/360/390, día y noche); **sigue sin comprobarse en iPhone real ni en Safari instalado**. Rendimiento: lo medí (Chromium de escritorio, `monthPayments` y render con 30 deudas y 600 pagos): `monthPayments` 0,65 ms (base 0,25), Hoy 1,3 ms (base 0,85), Deudas 2,9 ms (base 3,4). En un iPhone será más lento (no medido); aun diez veces más no se nota. Script: `cierre/perf.py`.
2. Diez reglas que el spec no decía y una que cambia 6l F · **abajo**, para pegar en el spec. Lo digo con esas palabras: la regla 4 cambia una decisión aprobada (6l F) y la regla 6 es el caso de «¿A qué deuda fue?» con una deuda de la bienvenida que se quitó sola.
3. Frase de Tu plan con un préstamo al 0 % y compras a cuotas («la más pequeña» a secas) · **no tocada**, sin texto decidido (abajo, C).
4. `cazatest` pierde cobertura de D1 · **cubierto con otra mano** (88384c1): los modelos del adversario cubren D1 (300 escenarios, 4 modos), P6 y P2 b; fallan con 6 mutaciones del motor. El modelo de `cazatest` sigue sin D1 (no lo reescribí).
5. Espera comentada en `v750-4` · **arreglado** (d0fb574). Busqué el mismo patrón (`# …; await`) en `pruebas/`: no hay otro.
6. `v758test` p20 · **sigue fallando, igual que con la base**: lee el spec y la línea de D9 todavía dice «Reemplazar «un préstamo al 0 % cuenta como hoy»». Es W7, que es solo de spec y no está en este árbol. Se arregla al pegar W7 en el spec, no en el código.

**Revisor iPhone:** sin errores contra las reglas de Diseño. Dos cosas de gusto, ninguna viene de v7.59 (abajo, E y F).

## La suite (leída por código de salida y, en las que imprimen JSON, comparada valor por valor con la corrida anterior)
Tres corridas, todas en Chromium salvo `v759test` (Chromium y WebKit de Playwright), sin errores de consola en ninguna. El cierre anterior se cortó con la máquina a medias: su resumen cubría 22 programas (a768568, todos `rc=0`); yo corrí los que faltaban sobre HEAD (88384c1) y repetí los que miran lo que toqué.
- **Anterior, sobre a768568 (no repetidas, `rc=0`):** achtest, anillotest, cambiartest, campostest, etiquetadtest, iniciotest, journey, listatest, mathcheck, nametest, ntest, onbtest, paso3test, presupuestocheck, presupuestotest, primerusotest. Mis cambios posteriores (b1c73a4: una línea de la fila «Tus cuotas» de Deudas; 88384c1: solo pruebas) no cambian lo que miden; ninguna lee ese texto.
- **Repetidas sobre HEAD por tocar Deudas con cuotas:** cuotastest, invariantes (877 claves ES = 877 EN), botonestest, margenestest, hoytest, cazatest (80 escenarios, 0 diferencias); las cuatro últimas imprimen exactamente lo mismo que antes. Además medí a mano la fila «Tus cuotas» con el año («septiembre de 2027» / «September 2027», el mes más largo) a 320, 360 y 390, ES y EN, día y noche: dentro de la pantalla, sin cortar, a 320 baja a dos líneas (`cierre/ancho.py`).
- **Nuevas sobre HEAD, `rc=0`:** `v759test` **92 PASA** (50 casos Chromium + 42 WebKit, 0 FALLA, 0 EXCEPCION), `v759fix` (c1 y c2, ES y EN), `modelosindependientes` (7 corridas, 0 diferencias), `v751test` 38 de 38, tourtest, qtest, rtest, tuitest, ttxttest, seguridadtest, syncfix, synctest, stktest, v710, v725test, v727test, v729test, v734test, v740test, v758b, wiztest. Los que imprimen JSON (invariantes, v710, wiztest, v725–v740, stktest, cuotastest) dan exactamente lo mismo que la corrida completa anterior (`diff` sin diferencias).
- **Única que falla:** `v758test` p20 (`ok_w7_d9_sin_reemplazar_pendiente`), igual que con la base 15b76bc: lee el spec, y la línea de D9 sigue diciendo «Reemplazar «un préstamo al 0 % cuenta como hoy»». Es W7 (solo de spec). Las otras 38 comprobaciones de `v758test` pasan.
- **Pueden fallar (se vieron fallar):** `v759fix` c2 falla con a768568; `modelosindependientes` falla con seis mutaciones del motor (lo de más a las compras a cuotas, P6 con capital, D1 sin descontar cuotas, redondeo entero, saldo de inicio con `monthRegular`, «No la sé» tras la tasa supuesta); `v759test` 41 FALLA / 9 PASA contra la base.
- Tiempos: la suite que faltaba tardó 63 min en dos hilos (tourtest 21 min, v759test 14, v751test 16, v758test 17).

## Reglas que salieron al construir (para pegar en el spec; esperan el visto bueno de Wilmer)
1. **P2 b: `rank` no cambió, cambió el reparto.** `rank` sigue ordenando para decir cuál va primera (Tu plan, paso 4, `firstToFall`). `simulate` hace `rank(...)` sin las compras a cuotas para repartir lo de más y para la meta del mes. `mathcheck.py` lo escribe aparte (`rank_x`). Con solo compras a cuotas no hay meta del mes (`target` = null) y Tu plan cae a `rank`.
2. **P2 b con «Faltan de anotar»:** si tus únicas deudas con saldo son compras a cuotas, «Faltan de anotar» sí recibe lo de más (las cuotas no la frenan). La invariante de Q («nunca antes de que termine la última deuda tuya») cuenta solo tus deudas que sí reciben lo de más.
3. **P6: el plan del mes se calcula con los saldos de inicio del mes** y pagar de más a una deuda **no** baja lo que piden las otras. La suma de las filas de la lista del mes ya no es el pago del mes cuando hay una fila a medias: `amount` es lo que falta y `part` lo ya pagado; `amount + part` sí suma el pago del mes (Deudas, paso 5). Hoy y Deudas muestran lo que falta.
4. **P6 y las fechas (cambia 6l F):** «Terminás en…» (pasos 2 y 5), la cuota de la hoja de la compra a cuotas y el `.ics` corren un mes solo con el pago del mes **completo** (`monthDone`), no con cualquier pago. Con la última cuota a medias, Hoy sigue avisando «última cuota este mes».
5. **D1, definiciones:** huérfano = pago `pre` regular de este mes cuya deuda ya no está en la lista. NC = pago del mes − lo que cobran las compras a cuotas; P = lo pagado; R = NC − P; A = deudas vivas que no son compras a cuotas y sin pago este mes. R ≤ 0 cubierto; R ≥ lo que cobra A, se reparte B − P; si no, se pregunta (con una sola deuda posible se asigna sola). La respuesta se guarda como `to` en todos los pagos huérfanos. Si «Faltan de anotar» se queda no hay huérfano ni pregunta (P1 b). Sin respuesta (por Deudas) se pide el pago completo de cada una.
6. **D1, la marca `pre`:** la pone `payConfirm` cuando `isOnbDebt(d) && needsPlan()`. Una deuda de la bienvenida que se quitó sola por «+ Agregar deuda» también deja un pago `pre` huérfano; al abrir Armá tu plan después puede salir «¿A qué deuda fue?» aunque la persona no vea «antes del plan» como algo especial. **Es lo que dice el spec; conviene que Wilmer lo mire.**
7. **D1, el paso 5:** «Este mes pagás {x}:» usa la suma de `amount + part` y, con el mes cubierto, nunca el texto «distintos a tu plan».
8. **D7:** la fila-puerta sale con 2 o más compras a cuotas contando las terminadas; si no hay cuota viva la fila dice «Tus cuotas» a secas y no «₡0 al mes». La hoja ordena por mes de fin (las terminadas al final) y al cerrar una deuda vuelve a «Tus cuotas».
9. **W1:** sin deudas con saldo la tarjeta de Hoy usa `monthParts().paid` (los pagos regulares desde el último día de pago). Con deudas, sigue la suma de las filas.
10. **U2:** `{date}` de `pay_int_done` sale de `dateWords` (`date_dm`, con el año en curso); `d.aprUnknown` se mira antes que `aprAssumed(d)`; «Cambiar la fecha» recalcula con `okDate`.
11. **(cierre) Una deuda en ₡0 con pagos regulares de este mes sale pagada** con lo que se pagó (pendiente = 0), aunque su parte del mes —calculada con el saldo de inicio— lleve un interés que nunca se anotó (pago de contado, o «Intereses incluidos» en 0). Es 6l F: «una deuda en ₡0 ya terminó».
12. **(cierre) «La próxima termina en {month}» lleva el año si el mes cae en otro año** (`date_my`: «noviembre de 2027» / «November 2027»); en el mismo año, solo el mes, como pide T6.
13. **(cierre) Invariante 1 de §5** («Sumar los pagos del mes en Hoy = presupuesto, siempre») necesita su excepción: si todas las deudas con saldo son compras a cuotas, lo de más queda libre (6l S 8, P2 b) y las filas suman solo las cuotas. La segunda mitad de 6l A «Minicuotas D1» («si solo quedan cuotas, lo de más va a la más chica») queda reemplazada por 6l S 8.
14. **(cierre) Los modelos independientes** (`modelosindependientes.py`) entran a la lista de pruebas de CLAUDE.md.

## Filas para el registro de errores (docs/ESTADO.md 7b)
| Fecha | Error | Patrón | Regla o candado |
|---|---|---|---|
| 7 oct | v7.59 mostraba «Tu próximo pago ₡1,500, Tarjeta» con la tarjeta en ₡0 (pago de contado o «Intereses incluidos» en 0); v7.58 decía «1 ya pagado» | La parte del mes se calculaba con el saldo de inicio, con el interés del mes, y ninguna prueba anotaba un pago con 0 de interés que terminara la deuda | Los pagos de prueba incluyen siempre el borde (deuda que termina, interés 0); `v759fix.py` c1 y 40 casos en `mathcheck.py` |
| 7 oct | Con solo compras a cuotas y plata de más, Deudas dice «Eso de más va a una sola deuda a la vez» y muestra «Cuál va primero»; Armá tu plan pregunta «¿Cuánto más podés pagar?» (P2 b, lo de más queda libre) | Se cambió la matemática y se revisaron las pruebas, no los textos y controles que describen ese reparto en el caso extremo | Cuando una decisión cambia el motor, se corre `grep` de los textos que describen ese comportamiento y se mira cada pantalla en el caso extremo (aquí: solo cuotas). **Abierto, espera texto de Wilmer** |
| 7 oct | «La próxima termina en noviembre» con 14 cuotas: es noviembre de 2027 | Un mes sin año se lee como el más cercano | Todo mes calculado que cae en otro año lleva el año (`date_my`); `v759fix.py` c2 |
| 7 oct | `mathcheck.py` no veía dos trampas que el spec nombra (saldo de un mes pasado con `monthRegular`; «No la sé» antes de la tasa supuesta); solo `v759test.py` | La prueba de quien hizo el motor no copió las trampas del spec | Cada trampa que nombra el spec se prueba también en `mathcheck.py`, con su mutación vista fallar (24 y 12 discrepancias) |
| 7 oct | `v750-4` perdió una espera de 300 ms: el comentario nuevo quedó antes de `; await pg.wait_for_timeout(300)` | Un comentario `#` en medio de una línea con `;` | El comentario va al final de la línea o en su propia línea; revisar con `grep -nE "#[^\"']*;[[:space:]]*await" pruebas/*.py` |
| 7 oct | Al poner `cazatest` al día con D1 se borró `p.pre` en vez de modelar D1: se perdió esa cobertura | Quitar lo que el modelo no entiende | Se compensó con modelos independientes (`modelosindependientes.py`); poner una prueba al día no quita cobertura sin cubrirla en otro lado |
| 7 oct | La plataforma reemplazó la máquina a mitad de la suite y el agente de cierre se cortó | Un resumen que solo se escribe al final | `corre.sh` escribe una línea por programa al terminar; el cierre lee ese archivo y no repite lo hecho |

## Necesita a Wilmer (corto)
**A. Solo compras a cuotas y plata de más (importante).** Los números siguen tu P2 b (lo de más queda libre). Pero con solo cuotas, tres textos y un control dicen otra cosa: Deudas («Eso de más va a una sola deuda a la vez», «Primero Ropa, la más pequeña», y «Cuál va primero», que no cambia nada) y Armá tu plan (paso 2 «Lo que pongás de más baja tu deuda más rápido», paso 4 «Lo de más ₡60,000» que no se usa). Con una sola cuota es igual («Eso de más baja tu deuda más rápido»).
   - **A1 (recomendada):** con solo cuotas, la línea dice solo lo cierto, con tus mismas palabras: «Pagás ₡100,000 al mes: ₡40,000 más que tus pagos.»; se esconde «Cuál va primero» y «¿Por qué este orden?»; el paso 2 pasa directo («Tus cuotas se terminan solas»: ese texto es nuevo y lo apruebas tú). Una frase nueva en ES y EN.
   - A2: solo esconder «Cuál va primero» y quitar la frase falsa; no tocar Armá tu plan. Más chico; deja la pregunta del paso 2.
   - A3: volver a que lo de más vaya a la cuota más chica cuando solo quedan cuotas (6l A). Quita todos los textos nuevos y cumple «siempre suma el presupuesto», pero contradice tu «nunca» de P2 b.
**B. Las 10 reglas de arriba**, sobre todo la 4 (cambia 6l F) y la 6 (¿A qué deuda fue?). Dame el sí o el cambio y se pegan en el spec.
**C. Frase de Tu plan** con un préstamo al 0 % y compras a cuotas: dice «la más pequeña» a secas. Recomendada: «la más pequeña sin contar las compras a cuotas», la que ya existe, también aquí.
**D. «Cubre justo los intereses» si borraste el campo.** Recomendada: dejarlo como está (regla 4 de U2) y mirarlo en la beta.
**E. `.btn` sin `text-align:center`:** «Revisar mi plan paso a paso» se parte en dos líneas y queda a la izquierda a 320 px (ya pasaba en v7.58). Recomendada: sí, una línea de CSS.
**F. «Más abajo» tapa el final del texto del paso 4 a 320 px** («₡405,021 de intereses…»), de antes. Recomendada: mirar en el iPhone si se va al deslizar antes de cambiar nada.
**No comprobado en:** iPhone real, Safari instalado, visor de claude.ai, personas. WebKit solo con el de Playwright (`v759test` corre en los dos motores).
**Regla 11 (skills):** no hay página, informe visual ni gráfico: ninguno aplicaba. **Regla 12:** pasó por el adversario, el `revisor-entrega` y el `revisor-iphone`; los hallazgos están arriba.
