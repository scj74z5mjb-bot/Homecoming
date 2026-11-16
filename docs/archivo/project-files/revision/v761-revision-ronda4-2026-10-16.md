# Revisión de la matemática v7.61 · ronda 4 (16 oct)

- **Qué revisé:** rama `proto/v761`, commit `46ef836`. Las reglas: spec 8e.5 (H4), 8e.6 (H5) y la nota N4, rama App, commit `9161b51` (igual al spec de `46ef836`). La nota de App `/mnt/project-files/app/v761-ronda4-para-el-revisor.md`, entera.
- **Control:** `51417c6`, el commit de la ronda 3.
- **Quién:** el hilo «Revisión de la matemática v7.61». Solo leí: no cambié nada en git.
- **Esfuerzo y modelo:** `get_session` de esta sesión a las 02:45 UTC: `effort_level` = `xhigh`, `model` = `claude-opus-5-5[1m]`, `last_served_model` = `claude-opus-5-5`. **Sin subagentes.** No consulté a Fable.
- **Mi modelo:** lo actualicé leyendo el spec, no el parche de App (no abrí `scratchpad/h4runm/modelo.py`).
- **Pruebas y salidas:** `/mnt/project-files/revision/v761-pruebas/ronda4/` (salidas en `salidas/`). Los archivos de prueba no nombran modelos (regla W53).
- **Horas:** pruebas del 16 oct, 02:50–03:40 UTC; informe escrito a las 03:40–03:50 UTC (9:40–9:50 p. m. del 15 oct, hora de Costa Rica).

## 1. Veredicto

- **H4 está arreglado.** La fila «con esto queda en cero» ahora sí deja la deuda en ₡0, también con un pago normal y después plata extra a la misma deuda. En 238 casos al azar, las 104 filas «en cero» quedan en ₡0. Con `51417c6`, 50 de 56 dejaban saldo.
- **H5 está arreglado.** ¿Y si…? pide lo que dice 8e.6 en 696 de 696 partes. La hoja de plata extra acepta cada parte, salvo en 1 caso con N2 (abajo, nota). Con `51417c6`, en 18 de 445 casos alguna parte no daba lo de 8e.6 y la hoja rechazó 2.
- **N4 sigue igual:** el mismo caso de 1 de 299. El spec ya lo anota: N2 es excepción de F3.
- **Encontré algo nuevo, de nombres, no de números (H6, conviene arreglar).** Con céntimos en una deuda ya pagada este mes, el paso 5, ¿Y si…? y «Me cayó plata extra» nombran esa deuda, y Tu plan nombra otra. Lo trajo 8e.5. Ningún número cambia. 4 de 1,000 casos.
- **Y uno viejo (H7, conviene arreglar, decide Wil):** con bola de nieve, ¿Y si…? puede decir «pagás ₡-3,701 menos de intereses». El número es cierto: esa plata extra sube los intereses del plan. La frase no sirve para ese caso. Está igual en la v7.60.2 publicada. 1 caso.
- **beta-prueba:** desde la matemática, H4 y H5 pueden subir. Nada de esta ronda bloquea la subida: H6 cambia solo un nombre y H7 ya está publicado.
- **Beta con personas:** H4 y H5 ya no la frenan. H6 y H7 no la frenan. Recomiendo arreglar H6 antes, porque es nuevo y no necesita texto nuevo. H7 necesita texto nuevo: lo decide Wil. La tarjeta está en el hilo de Revisión.
- **La decisión de subir es de Wil.**

| # | Qué | En `46ef836` | En `51417c6` | Clase |
|---|---|---|---|---|
| H4 | La fila «con esto queda en cero» deja saldo | arreglado | falla | — |
| H5 | ¿Y si…? pide de más con un pago a medias | arreglado | falla | — |
| **H6** | Una deuda pagada con céntimos de saldo: el paso 5, ¿Y si…? y «Me cayó plata extra» la nombran; Tu plan nombra otra | nuevo (4 casos) | no pasa | **conviene arreglar** |
| **H7** | ¿Y si…? dice «₡-N menos de intereses» cuando la plata extra sube los intereses (bola de nieve) | igual | igual (y en v7.60.2) | **conviene arreglar** (decide Wil: texto nuevo) |
| N5 | Con N2, ¿Y si…? puede pedir más que el saldo y la hoja no lo acepta | 1 caso | igual | nota |
| N4 | N2: completar un pago a medias adelanta la fecha | 1 de 299 | igual | nota |
| — | ₡1 a ₡3 de diferencia en «₡I menos», céntimos, clase 511, banco | igual | igual | nota |

## 2. Mi modelo con 8e.5, desde el spec

8e.5 dice: «en el reparto del mes 1 desde la base, el interés del mes de cada deuda es el mayor entre el del saldo con que arranca ese reparto (en céntimos) y el que ya anotaron sus pagos normales de este mes». Lo puse en estos lugares de `modelo.py` (copia de la ronda 3 en `modelo-ronda3.py` del scratchpad):

1. **`simular(..., int1=)`:** en el mes 1, el interés de cada deuda con saldo es el mayor entre el de su saldo y `int1`.
2. **`minimo_visible(d, saldo, i1)`:** lo que se cobra en el mes («el mínimo, o lo que debe si es menos») usa ese interés. Entra en «el pago no alcanza los mínimos».
3. **El piso de 8d.1** en `partes_mes` y `fin_mes1_b`: los mínimos de las que quedan, con `int1`.
4. **La base de F6** en `nombres_b`: el plan desde la base con F5 A, con `int1` en el mes 1. También la parte de F5 A (`base_f5a`) y las filas de `fin_mes1_b`.
5. **La guarda de ₡0:** una deuda que arranca en ₡0 no lleva interés. En `simular` ya no entra al cálculo (solo las deudas con saldo), y `minimo_visible` da 0.

**«Las dos cuentas dan lo mismo» (fin del mes):** lo comprobé con álgebra. Con F1 = hoy + capital anotado, la fila que «queda en cero» es F1 + máx(i(F1), anotado) + póliza − lo pagado. Al pagarla con lo que trae la hoja, el saldo queda en hoy − (fila − póliza que falta − interés que falta) = 0. Para las demás filas, el saldo de 8e.1 B es el mismo que el del reparto. Las pruebas lo confirman: «Terminás» de la app es igual al modelo en todos los casos de `ysi_azar`, `medias_extra`, `extras_azar` y `quitadas_azar`.

**8e.6 en `ysi_azar.py`:** sumé un chequeo nuevo. Para cada parte que nombra ¿Y si…?, calculo lo de 8e.6 desde el estado de la app: saldo de hoy + interés que falta (el de F1 al colón, menos el anotado, piso 0) + póliza que falta (8e.4) − lo que falta de su fila, hacia arriba, piso 0; con el pago del mes completo, el saldo de hoy. Todas las partes menos la última tienen que dar eso; la última, a lo sumo eso. Y la hoja «Anotar un pago extra» tiene que aceptar cada parte.

## 3. Qué corrí

Todo con Chromium, el reloj fijo el 14 oct y el 3 nov a las 10 a. m. hora de Costa Rica.

| Prueba | Qué mira | `46ef836` | `51417c6` (control) |
|---|---|---|---|
| Pruebas de App (`mathcheck`, `fechaquieta_ref`, `quitada`, `sueltos`, `segunda_opinion`, `esconder`, `banco`, `ronda2test`, `v761rev` en español e inglés) | lo de siempre y 8e | pasan; `ronda2test` 19 de 19; `v761rev` 206 de 206; `banco` 1 de 9 (el medio céntimo de siempre) | — |
| `fila_cero.py` | el ejemplo de H4 | fila ₡11,510 «queda en cero»; al pagarla, ₡0; la fecha, oct. 2026 las tres veces | fila ₡2,810; quedan ₡8,700; oct. → nov. |
| `medias_extra.py` (238 casos, semillas 21 y 31) | pago normal y después plata extra a la misma deuda; F3; F4; ¿Y si…? negativo | 0 fallas; 104 filas «en cero», todas en ₡0 | semilla 21: 43 fallas; 50 de 56 filas «en cero» dejan saldo |
| `ysi_azar.py` (594 casos, semillas 11 a 14) | ¿Y si…? anotado de verdad; 8e.6 parte por parte; la hoja acepta | 696 partes, 0 fuera de 8e.6; 39 «quedan pagadas todas», 0 fallas; 1 rechazo (N5); 3 diferencias de ₡1 a ₡3 | semillas 11 a 13 (445 casos): 18 casos con partes fuera de 8e.6; 2 rechazos (uno es el ejemplo de H5, ₡189,685) |
| `quitadas_azar.py` (300 casos, semillas 2 y 3) | nombres y «Terminás» contra el modelo; F3; F4 | 0 fallas (incluye el caso 36 de la guarda de ₡0) | — |
| `extras_azar.py` (299 casos, semillas 1 y 2) | «Terminás», F3, F4, ¿Y si…? negativo, 8e.4 | 1 falla: N4, el mismo caso de la ronda 3 | — |
| `nombres.py`, semilla 20261015 | los 5 casos de siempre | iguales que en la ronda 3 | iguales (ronda 3) |
| `nombres.py`, semilla 1 (nueva) | Tu plan, paso 5, ¿Y si…? contra el modelo | 1,000 casos, 8 marcados: H6 en 4, H7 en 1, «cero-bola» en 3 (el spec lo prevé en 8e.5) | esos 8 casos: marca 598 (H7), 879 y 965 (otro nombre de más en Tu plan); los otros 5 dan igual |

## 4. H4 y H5, uno por uno

### H4: arreglado

- **El ejemplo de la ronda 3** (préstamo ₡317,000 al 36 %, «Ya pagué» ₡25,000 y ₡290,000 de plata extra): la fila dice ₡11,510 «con esto queda en cero». Al pagarla con lo que trae la hoja (interés ₡0, porque ya se anotó), la deuda queda en ₡0. «Terminás» dice oct. 2026 el 14 oct, al pagar y el 3 nov.
- **Al azar:** 238 casos con pago normal y después plata extra. 0 fallas de F3, F4, el modelo o ¿Y si…? negativo.
- **La guarda de ₡0** (commit `46ef836`): `quitadas_azar` semilla 2, caso 36 (el que vio App), da Banco Azul en las cuatro partes, igual que el modelo.

### H5: arreglado

- **El ejemplo de la ronda 3** (`ysi_azar` semilla 12, caso 122): Moto Verde pide ₡186,685, como dice el spec. La hoja lo acepta. «Terminás» baja 13 meses, como dice el texto. Con `51417c6` pedía ₡189,685 y la hoja no lo aceptaba.
- **Al azar:** 594 casos, 696 partes. Todas dan lo de 8e.6. Los meses de 17c se cumplen al anotarlas en todos los casos menos el de N5.
- **Diferencias de ₡1 a ₡3** en «pagás ₡I menos»: semilla 12 caso 69 y semilla 13 caso 117 (₡1, las mismas que vio App) y semilla 14 caso 64 (₡3, con N2). Vienen del redondeo de las filas a colones. Clase: nota.

## 5. H6 · Un nombre distinto por céntimos (nuevo, conviene arreglar)

- **Qué pasa:** una deuda queda con céntimos después de pagarla este mes, por ejemplo ₡0.20. Pasa si la persona paga en colones lo que debe con céntimos. Tu plan dice «Lo de más va a Moto Verde». El paso 5 dice «Empezás por Visa Roja». ¿Y si…? dice «Con ₡1, Visa Roja queda pagada». «Me cayó plata extra» sugiere Visa Roja (`extraTarget`). Deudas cuenta «3 deudas», y el saldo de Visa Roja se escribe ₡0 (`money` redondea al colón).
- **Ejemplo** (`nombres.py` semilla 1, caso 147): Visa Roja ₡0.20 (pagó ₡240,083 el 5, con ₡7,083.20 de interés), Banco Azul ₡47,530, Moto Verde ₡313,728; pago al mes ₡33,000 (los mínimos), avalancha.
- **Por qué:** con 8e.5, el mes 1 desde la base ya no inventa una «sobra» para esa deuda (eso arregló H4). Ahora el mes 1 queda con ₡0 de más. Con ₡0 de más, el spec dice que el paso 5 y ¿Y si…? nombran la primera del orden de este mes (8d.3, la aclaración de 8c). Esa es Visa Roja, por sus ₡0.20. Tu plan nombra la del mes siguiente (F6). Con `51417c6`, Tu plan, el paso 5 y ¿Y si…? decían Moto Verde.
- **Cuántos:** 4 de 1,000 casos de la semilla 1 (147, 266, 777, 809). Los 4 tienen una deuda con ₡0.20 o ₡0.40. Con `51417c6`, los 4 dan el mismo nombre en todas partes.
- **Cambia algún número:** no. Los meses y los intereses son iguales.
- **Qué podría hacer App (sin texto nuevo, lo decide Wil):** que una deuda con su pago del mes completo y menos de ₡1 de saldo no sea «la deuda del mes» ni la primera de ¿Y si…? y de «Me cayó plata extra». Es una regla nueva: va al spec y la aprueba Wil. No la probé.

## 6. H7 · «Pagás ₡-3,701 menos de intereses» (viejo, conviene arreglar)

- **Qué pasa:** con bola de nieve, poner plata extra en una deuda barata puede subir los intereses del plan. El orden cambia: la deuda cara recibe lo de más más tarde. ¿Y si…? dice entonces «Terminás 1 mes antes y pagás ₡-3,701 menos de intereses».
- **Ejemplo** (`nombres.py` semilla 1, caso 598): Visa Roja, préstamo de ₡452,000 al 30 %; Banco Azul, tarjeta de ₡406,000 al 0 %; pago al mes ₡71,001; ¿Y si…? con ₡60,000. Sin la plata extra, lo de más va a Visa Roja del mes 4 al 10. Con ella, a Banco Azul hasta el mes 8. Los intereses del plan suben de ₡70,625.66 a ₡74,326.55. Mi modelo da lo mismo.
- **El número es cierto.** La frase no: «₡-3,701 menos» parece un error. 8e.2 se llama «sin ahorro negativo», pero su regla no lo impide cuando el aumento es real.
- **Desde cuándo:** igual en `51417c6`, `e9506e3` y la v7.60.2 publicada (₡-2,757).
- **Cuántos:** 1 de 2,217 frases de ¿Y si…? con «menos de intereses» que leí en esta ronda con `46ef836`.
- **Arreglo:** necesita texto nuevo (por ejemplo, «pagás ₡3,701 más de intereses»). Wil pidió no sumar texto, así que lo decide él.

## 7. Notas

- **N5 · N2 en ¿Y si…?** (`ysi_azar` semilla 14, caso 120): préstamo de ₡177,000 al 30 % con cuota de ₡5,000 y póliza de ₡1,500. La cuota no cubre interés más póliza (N2). ¿Y si…? dice «Con ₡177,925, Moto Verde queda pagada». La hoja no acepta más de ₡177,000. Es la cuenta de 8e.6 tal cual (también en mi lectura del spec). Igual en `51417c6` y en la v7.60.2: sin pagos este mes, 8e.6 no cambia nada. Arreglo posible: con N2, la parte no pasa del saldo. Lo decide Wil.
- **Revisión del código:** `bud1` y `more0` todavía usan los mínimos sin el interés anotado. Por lo que leí, no cambia ningún número: cuando el piso con el interés anotado es mayor, `simulate` sale por «el pago no alcanza» y las partes son las de `dueMin` con el interés anotado, lo mismo salvo céntimos. Para el nombre, los dos caminos terminan en `moreTo`. Las pruebas no lo ven. Es una nota para App, no un arreglo pedido.
- **Revisión del código:** el paso 4 (`wizTarget` con los saldos de hoy, en el Camino C y en «¿Por qué este orden?») también usa el interés anotado. El spec no lo nombra en esa lista. Cambia como mucho un nombre en estados con H4. No lo probé.
- **«Con ₡1, X queda pagada»:** sale con céntimos de saldo. Igual de frecuente que en la ronda 3. Es lo que dice 8e.6 («hacia arriba a colones»).
- **«Cero-bola»** (`nombres.py` semilla 1, casos 743, 879 y 965): ¿Y si…? nombra otra deuda que «Lo de más va a», porque la de Tu plan queda en cero con su fila. El spec lo prevé en 8e.5. En el 743, con `51417c6` ¿Y si…? decía Visa Roja y le pedía ₡2,426 que no hacían falta (era H5). En el 879 y el 965, con `51417c6` Tu plan nombraba dos deudas por una «sobra» inventada; ahora nombra una.
- **Clase 511, N1, N2, N3 y `banco` 1 de 9:** igual que en la ronda 3.

## 8. Errores míos en esta ronda

- `medias_extra.py` se cayó en la semilla 31: un plan que no termina da «Terminás» infinito, y la prueba no lo esperaba. La app lo decía bien («Con tu pago de ahora el plan no termina»). Además, con todo pagado, la prueba leía «0 meses» como un mes antes y marcaba F3 por error (caso 29). Arreglé la prueba y la corrí otra vez. Revisé las fallas de F3 de la ronda 3: ninguna era de este tipo.
- Corrí `nombres.py` primero con la semilla 1 y no con la 20261015 de la ronda 3. Para comparar corrí aparte los 5 casos de siempre con la 20261015. La semilla 1 queda como prueba nueva: ahí salieron H6 y H7.

## 9. No comprobado

- iPhone, Safari y la letra SF Pro.
- La regla posible de H6 y el arreglo de N5: no los probé.
- El paso 4 en estados con H4.
- La rama de stickers `proto/v761-stk`: no es parte de esta ronda.

## 10. Qué le toca a quién

- **Wil:** decidir la subida a beta-prueba (App se la pregunta). Elegir en la tarjeta de este hilo qué hacer con H6 y H7.
- **App:** nada obligatorio. Si Wil elige arreglar: H6 (regla en el spec, sin texto nuevo) y H7 (texto nuevo).
- **La directora:** relayar esto a App.

## Cómo llegué aquí

- **Supuse** que mi lectura de 8e.5 y 8e.6 es la que quiso el spec. Las pruebas de App, escritas por otro agente desde el mismo spec, dan lo mismo.
- **Pesé más** las pruebas que pueden fallar: cada chequeo de H4 y H5 falla con `51417c6` y pasa con `46ef836`.
- **Dudas:** H6 y H7 salieron con una semilla nueva de `nombres.py`. Con más semillas pueden salir más casos de esas clases. No sé cuántas personas tienen céntimos de saldo o una deuda al 0 % con bola de nieve; las frecuencias son de estados al azar, no de personas.
- **Sesgo posible:** tiendo a encontrar más cosas en cada ronda porque sumo pruebas. Lo compenso con la clase: solo lo que cambia un número visible bloquea.

## Fuentes

- Spec `docs/HOMECOMING-v7-SPEC.md`, rama App, commit `9161b51`, sección 8e (8e.1 a 8e.6, N4) y 8d.3 («Lo de más en ₡0», la aclaración de 8c). Fuente primaria del producto; la escribe App y la aprueba Wil.
- Código `app/index.html` de `46ef836` y `51417c6` (rama `proto/v761`). Fuente primaria.
- Nota de App para el revisor, ronda 4. Información de App sobre su trabajo; la comprobé con mis pruebas, no la tomé como prueba.
- Mis pruebas y su salida: `/mnt/project-files/revision/v761-pruebas/ronda4/`. Escritas por mí; pueden tener errores (ver 8).
