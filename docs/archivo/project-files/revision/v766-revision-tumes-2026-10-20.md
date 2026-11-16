# Revisión de la matemática v7.66 «Tu mes»: «Por día», la hoja del ingreso y las horas

**Hora:** 20 oct 2026, 00:14 UTC (19 oct, 6:14 p. m. en Costa Rica).
**Quién:** el hilo «Revisión de la matemática v7.61». Solo lectura: sin commits, sin push, sin PR.
**Modelo y esfuerzo:** `get_session` de esta sesión dice `session_context.model` = `claude-opus-5-5[1m]`, `last_served_model` = `claude-opus-5-5`, `effort_level` = `xhigh` (leído a las 00:09 UTC). Sin subagentes.
**Qué se revisó:** el borrador `docs/investigacion/2026-10-19/v766/convenciones-v766-borrador.md` de `claude/dreamy-faraday-wt46rh`. Empecé con la versión 2 (`8d60adc`). Llegó la versión 3 (`7798d4a`, 23:42 UTC): comparé las dos y **N1–N4 y N6 son iguales letra por letra** (diff vacío); K1, K2 y K5 no cambian. La v3 agrega C31 y C32, que caen en esta ronda.
**Fuera de esta ronda:** «¿Ya pagaste?» (N5, K3, K4).

---

## Lo que necesita alguien

Nada bloquea. Ningún número de la v7.64 dio distinto que mi modelo. **Hay cuatro puntos que conviene arreglar en el borrador antes de construir.** Son de App; ninguno necesita a Wilmer salvo el 2, si App decide cambiar a quién nombra la sugerencia.

| # | Qué | Clase |
|---|---|---|
| 1 | C15, tal como está escrita, da «Para vos» **₡-1** con un aguinaldo de ₡1,49 o menos | conviene arreglar |
| 2 | «A {name}» del aguinaldo y «Me cayó plata extra» nombran deudas distintas en 21 de 61 estados al azar. N4d y K2 piden que sean iguales | conviene arreglar |
| 3 | La mutación M5 no la atrapa ningún escenario de la lista de K1 | conviene arreglar |
| 4 | U6 en Ajustes: «0,4» (redondea a 0) puede leerse como «0 → 173» o como «fuera de rango»; y con `S.hours` vacío la fila diría «0», no «—» | conviene arreglar |

El resto son notas (§5).

---

## 1. «Por día» (N1, N2, K1)

**Cómo:** `pruebas/k1_pordia.py`. Reloj fijo (`clock.install`), zona `America/Costa_Rica`, horas 00:05, 10:00 y 23:55. Cada caso se carga en la v7.64 y se lee de la pantalla: Tu plata arriba (`#moneyCard .big`), el total de «Tu mes» (`#mnTot .amt`), la cajita de los días (`#mnDays`) y la cajita de Hoy (`#untilCard`). La fórmula N1 y la división de la hoja se evalúan en la página con `freeCash()`, `paydays()` y `daysToPayday()` de la app. Todo se compara con `modelo766.py`, escrito desde el spec (6e7, 6l R, U6) y el borrador, con enteros y `Fraction`. No copia el JS.

**Escenarios:** 149 fijos (todos los del borrador: días de pago 1, 15, 24, 28, 29, 30 y 31; hoy = el día de pago, el antes y el después, 28 feb 2027, 28 y 29 feb 2028, 30 nov, 31 dic y 1 ene; ₡2,999 y ₡3,000 en 30 días; ₡3,099 y ₡3,100 en 31; ₡45,000 en 28, 30 y 31; negativo; 0; sin lo básico; 9 × 10¹⁵ − 1; ₡452,317.48; dólares; todas las deudas en 0 con pagos el día antes, el día de pago y después, y uno «extra»; con ahorro y gastos del año), más 400 al azar con la semilla 766 y otros 400 con la 1019.

**Resultado:**

| Semilla | Casos | Fallas | Con cajita | Errores de consola |
|---|---|---|---|---|
| 766 | 549 | 0 | 456 | 0 |
| 1019 | 549 | 0 | 465 | 0 |

- `paydays().days`, `paydays().last/next` y `daysToPayday()` = el modelo en los 1,098 casos, también a las 23:55 (cuando en UTC ya es mañana) y en febrero.
- `freeCash()` = el modelo. Tu plata arriba = total de «Tu mes» = Hoy, en todos los casos con lo básico.
- N1 en la página = el modelo. La división de la hoja (`floor`, C4) = el modelo.
- Invariantes (sobre el modelo): `a × d ≤ free`, `a % 100 = 0` en colones, `free − a × d < 101 × d`, y `{n}` = la cajita de los días **solo** el día de pago. 0 fallas.

**Mutaciones** (cuántos casos con lo básico dan otro número que el modelo; una mutación «se ve» si la cajita cambia, aparece o desaparece):

| Mutación | Semilla 766 | Semilla 1019 | ¿La atrapa un fijo del borrador? |
|---|---|---|---|
| M1 ÷ `daysToPayday()` | 310 | 301 | sí (₡41,292 en 30, y otros 85) |
| M2 `round` en las dos | 200 | 185 | sí (₡41,292: 1,400 en vez de 1,300) |
| M2 `round` solo afuera | 169 | 153 | sí |
| M2 `round` solo adentro | 46 | 51 | sí (₡2,999 en 30: 100 en vez de nada) |
| M3 `st = 1000` | 369 | 365 | sí |
| M4 `st = 100` en dólares | 65 | 68 | sí (los dos casos en dólares) |
| **M5 `S.salary` sin redondear** | 12 | 16 | **no**: solo mis dos casos nuevos (punto 3) |
| M6 días del mes de hoy | 77 | 92 | sí (₡45,000, 3 oct, día 24) |
| M6 días del mes del último pago | 47 | 58 | sí, pero solo los de febrero con día 30 o 31 (nota 5c) |
| M7 la hoja con `round` | 173 | 176 | sí (₡45,000 en 31) |
| Sin el `floor` de adentro | 0 | 0 | — (equivalente, como dice el borrador) |

**Montos enormes (C10):** `pruebas/n1_flotante.js` compara N1 en punto flotante con la cuenta exacta (BigInt): 4,962,442 casos debajo de 2⁵³ (los 300 mil enteros de abajo de 2⁵³, 300 mil al azar y fronteras de la centena, para 28 a 31 días y en ₡ y $): **0 distintos**. Hay prueba: con `free < 2⁵³` y `d ≥ 28`, `free ÷ d < 2⁴⁹`, así que el error de redondeo es a lo más 1/32 y la distancia a un entero es al menos 1/31; el `floor` no puede pasarse. El caso del borrador (70,141,196,600,161,496 en 31 días) sí falla: `a × 31` se pasa por ₡4. El límite del borrador (9 × 10¹⁵) es correcto; el exacto es 2⁵³ = 9,007,199,254,740,992.

---

## 2. El ₡1 del aguinaldo (C15)

**Cómo:** `pruebas/c15_agui.py`, aritmética exacta, tres órdenes: **hoy** (`aguiPlanText`, `:2042`, cada fila con `money()`), **C15** («Para vos» = aguinaldo redondeado − las otras dos ya redondeadas) y **primero** (se redondean el aguinaldo y el ahorro, la meta sale de lo redondeado, «Para vos» es lo que queda). En la página, la frase de hoy con el ejemplo del borrador dice «₡50,000 a tu ahorro, ₡10,001 a Visa, y ₡40,000 para vos» con ₡100,000: suma 100,001, como dice el borrador.

| Casos | Hoy no suma | C15 «Para vos» < 0 | «Primero» < 0 o no suma |
|---|---|---|---|
| 280,000 chicos (₡0,01 a ₡40) | 73,883 | **186** | 0 |
| 300,000 de ₡10,000 a ₡3,000,000 con céntimos | 31,736 | 0 | 0 |
| 200,000 enteros | 0 | 0 | 0 |

- **C15 da «₡-1» con aguinaldos de ₡1,49 o menos** (el más grande: ₡1,49). Ejemplo: aguinaldo ₡1,22, faltan ₡0,50 para la meta del ahorro, meta con saldo ₡0,50 o más: filas 1 + 1 y «Para vos» = 1 − 1 − 1 = **−1**. `money(-1)` en la página da «₡-1» (comprobado). Con ₡7,67 o más no puede pasar (cota: «Para vos» sin redondear ≥ 0,15 × aguinaldo − 0,65, y redondear las tres filas mueve a lo más 1,5). En 400,000 casos al azar de ₡0,01 a ₡1,000: 0.
- **«₡-0» no puede salir:** `money()` tiene `||0` (`:1595`). En la página: `money(-0)`, `money(-0,4)` y `money(-0,5)` dan «₡0».
- **Cuándo no suma hoy:** solo cuando una fila cae en ,50 exacto (por ejemplo la meta con saldo ₡10,000.50, el ahorro con ,50 o lo básico con ,50). Siempre es +₡1, nunca −1 (200,000 casos: 2,634 con +1). **Con céntimos solo en el aguinaldo, suma siempre:** las otras filas son enteras y redondear no las mueve. El borrador dice «también pasa con un aguinaldo con céntimos»: eso solo es cierto si otra fila también tiene céntimos (nota 5d).
- **El orden «primero»** nunca da negativo y siempre suma (por construcción: ahorro ≤ round(aguinaldo ÷ 2) ≤ aguinaldo, y meta ≤ round(0,7 × resto) ≤ resto). **Costo:** frente a la frase de hoy cambia ₡1 en «A tu ahorro» en 7,199 de 300,000 casos con céntimos y en «A {name}» en 22,395. Ninguna otra pantalla muestra esos dos números, así que nadie los compara.

**Punto 1 (conviene arreglar).** Dos salidas:
- **A (recomiendo):** escribir C15 con el orden «primero»: «Se redondean el aguinaldo y lo que va al ahorro; lo de la deuda sale de ese resto ya redondeado; «Para vos» es lo que queda». Garantiza las dos cosas para cualquier monto.
- **B:** dejar C15 y anotar el ₡-1 de ₡1,49 o menos como límite conocido, como C10.

---

## 3. La hoja del ingreso (N4, K2, C13, C32)

**Cómo:** `pruebas/k2k5_horas_hoja.py`, partes E. Corrido en la v7.64.

- **N4a, «Cada mes»:** «Te llega al mes» (`#payOrder [data-f="sSal"]`) = la fila de Ajustes (`setVal('sal')`) = `money(S.salary)` = el modelo, en los 7 ejemplos (`base`, `cards`, `small`, `house`, `tight`, `split`, `cuotas`) y con ₡452,317.48 (→ ₡452,317), ₡12,345,678.9 (→ ₡12,345,679), ₡99,999,999.5 (→ ₡100,000,000) y ₡0,5 (→ ₡1). 11 de 11.
- **Lo que guarda Ajustes hoy** (la referencia para «guardar en la hoja = guardar en Ajustes»):

| Escrito | Salario | Día de pago |
|---|---|---|
| «1.234.567» | 1,234,567 | 31 |
| «₡700,000» | 700,000 | 31 |
| «15,5» | 15.5 | 16 |
| «31» | 31 | 31 |
| «0» | no guarda (queda 650,000) | **1** |
| «-5» | 5 | 5 |

- **C13 (corrido):** día 31 en noviembre: Ajustes «31», Tu plata «hasta el 30». En febrero de 2027: «31» y «hasta el 28».
- **C32 (corrido, el borrador lo tenía como inferido):** el aguinaldo de ₡650,000 guardado en 2026 (`aguiYear` 2026), hoy 14 oct 2027: la hoja muestra «650,000» en el campo y la sugerencia con ese monto. Se confirma el conflicto 18.

**Punto 2 (conviene arreglar): «A {name}».** N4d dice que «A {name}» nombra la misma deuda que «Me cayó plata extra» y que «Lo de más va a». En 61 estados (uno fijo y 60 al azar con la semilla 766), «A {name}» = `targetDebt()` = el primer nombre de «Lo de más va a» en todos, pero **≠ «Me cayó plata extra» en 21**. La razón está en el código: `shExtra` usa `extraTarget()||targetDebt()` (`:2487`), y `extraTarget()` (`:3060`) salta la deuda que el plan ya deja en cero este mes. Ejemplo: bola de nieve, ₡60,000 al mes, Visa ₡30,000 (mínimo ₡5,000) y Banco ₡500,000 (mínimo ₡20,000). El plan termina Visa este mes. La sugerencia dice «₡30,000 a Visa»; «Me cayó plata extra» sugiere Banco. Las dos cosas no pueden ser iguales a la vez. **Recomiendo** que el aguinaldo use la misma deuda que «Me cayó plata extra» (también es plata de más) y que K2 compare con esa. Cambia lo que ve la persona en algunos estados (hoy la frase nombra a `targetDebt()`). El reparto no está en el spec (l. 195), así que no rompe nada aprobado; App decide si va por la regla de 24 h o a Wilmer.

**Mutaciones de K2:** «Para vos» como hoy se ve con la meta de ₡10,000.50 (40,000 en vez de 39,999). El salario + 1 se ve con cualquier entrada. El día sin redondear se ve con «15,5» (15.5 en vez de 16). El aguinaldo sin `aguiYear` **solo se ve con un caso de otro año**, que K2 no lista; agregar el de arriba (2026 visto en octubre de 2027).

---

## 4. Las horas (U6, N6, K5, C31)

**Cómo:** `pruebas/k2k5_horas_hoja.py`, partes A, B, C, D y F. Con `reduced_motion` para leer los números sin la animación. El centro de «Debés en total» se lee de `RING.all.h`, el texto que `ringCenter` dibuja (`:1961–1962`, `:1974`).

**A. Hoy (173), por la bienvenida real** (`onbStep = 5`, la revelación, `onb-finish`): la revelación = la cajita de horas de Hoy = el centro = el modelo en los 9 pares (₡1,000,000 / ₡650,000 → 266 h; ₡12,000,000 / ₡1,450,000 → 1,432; ₡2,345,678.9 / ₡452,317.48 → 897; ₡7 / ₡650,000 → 0; y otros 5). 9 de 9.

**B. Con U6:** después de `onbFinish` pongo `S.hours = round(round(h) × 52 ÷ 12)` (lo que dejaría U6) y comparo Hoy y el centro con la revelación candidata (`deuda ÷ (salario ÷ S.hours)`) y con el modelo. h = 1, 20, «37,5», 40, 48, 54, 60 y 112 por los 9 pares: **72 de 72 iguales**. Coinciden con la tabla de U6 (₡650,000 y ₡1,000,000: 20 h → 134; 40 → 266; 48 → 320; 54 → 360; 60 → 400; 112 → 746).

**F. Prueba 1 de U6, en la página:** los 112 valores de h dan el `S.hours` del modelo y la ida y vuelta exacta.

| Mutación (K5) | Prueba 1 (h de 1 a 112) | Prueba nueva de K5 (revelación = Hoy = centro, h = 1, 20, 37,5, 40, 48, 54, 60, 112) |
|---|---|---|
| 4,33 en vez de 52 ÷ 12 | 20 de 112 (h = 53, 56, 59 … 110) | **no se ve** |
| 4 | 111 de 112 | no se ve como desigualdad; sí contra el modelo |
| 4,345 | 69 de 112 | igual |
| `floor` en vez de `round` | 37 de 112 | igual |
| sin redondear `h × 52 ÷ 12` | 75 de 112 | igual |
| `floor` de lo escrito («37,5» → 37) | — | contra el modelo, solo con «37,5» |
| la revelación con 173 | — | 54 de 72 (todas menos h = 40) |
| `onbFinish` escribe 173 | — | 54 de 72 (todas menos h = 40) |
| el aviso con 173 | — | prueba 5 de U6: ₡120,000 con 60 h da ₡462 la hora (avisa); con 173, ₡694 (no avisa; ver nota 5i) |
| Ajustes guarda siempre | 112 puntos fijos: 173 lo es, 170 no. De 4 a 485, 370 valores cambiarían | prueba 12 de U6 (170) |

Lectura: «revelación = Hoy = centro» no puede ver las mutaciones de `S.hours`, porque las tres pantallas usan el mismo `S.hours`. Esas las ve la prueba 1 o la comparación con un modelo aparte. K5 incluye la prueba 1, así que está completo; sin ella, 4,33 pasaría (nota 5e).

**C. Ajustes hoy y valores raros:**

| `S.hours` guardado | Al cargar | Fila de Ajustes hoy | Hoy | Guardar sin tocar | Fila con U6 |
|---|---|---|---|---|---|
| 170 | 170 | 170 | 131 h | 170 | 39 |
| 173 | 173 | 173 | 133 h | 173 | 40 |
| 40 | 40 | 40 | 31 h | 40 | **9** |
| 1000 | 1000 | 1000 | 769 h | 1000 | 231 |
| 2 | 2 | 2 | 2 h | 2 | **0** |
| 0,4 | 0.4 | 0.4 | 0 h | 0.4 | **0** |
| null o sin la clave | null | — | 0 h | null | **0** si no se cuida |
| 0, −5, «abc» (solo con datos tocados a mano) | igual | 0, −5, — | 0 h | igual | 0, **−1**, NaN |

- Guardar sin tocar no cambia `S.hours` en ningún caso (`edited('sHrs')`, `:3150`). 11 de 11.
- `load()` no revisa `hours`: un 0, un negativo o un texto entran tal cual. `okShared` (`:3205`) solo cuida los archivos.
- **Lo que hoy guarda Ajustes al escribir** (al mes) y lo que guardaría U6 (a la semana): «» → 173 / 173; «0» → 173 / 173; «abc» → 173 / 173; «37,5» → 37.5 / 165; «48» → 48 / 208; «113» → 113 / no guarda; «-5» → 5 / 22; «40 horas» → 40 / 173; **«0,4» → 0.4 / ¿?**.

**Punto 4 (conviene arreglar).** Dos huecos en el texto de U6 y C31:
- **«0,4»:** `num()` lee 0,4 y `round` da 0. U6 dice «vacío o 0 sigue dando 173» y «fuera de 1–112: no guarda». Las dos leen bien. Propongo: «0» es lo que `num()` lee como 0 (vacío, «0», «abc»): 173. Todo lo demás que redondea fuera de 1–112 («0,4», «113») no guarda y sacude.
- **La fila con `S.hours` vacío o raro:** con la fórmula de U6, `null` daría «0», no «—» como hoy. Propongo: si `S.hours` no es un número mayor que 0, la fila dice «—» (como hoy con `fmtIn`). Así C31 («se muestran tal cual») no muestra «−1» ni «NaN» con datos tocados.

**D. La regla de 40 h (corrido en Armá tu plan, paso 4):** con el mismo ahorro de la avalancha (₡57,161) y el mismo ingreso (₡329,630), 173 h da 30 h → la app elige bola de nieve; 260 h da 45 h → avalancha; 87 h da 15 h → bola de nieve. Es lo que dice U6 (la regla sigue en 40 h, medida con tus horas). Ver nota 5f.

---

## 5. Notas

- **5a. N1, cota más justa:** lo que queda sin repartir es a lo más `st × d − 1` (en colones, `100 × d − 1`). La del borrador (`< 101 × d`) es correcta pero floja.
- **5b. M5, cuándo se ve:** solo con céntimos de ,50 o más **y** `free` múltiplo exacto de `100 × d`. Con ,48 nunca (el caso ₡452,317.48 de K1 no la ve). Estimado (inferido): con 400 casos al azar que no buscan la frontera, la probabilidad de verla es de pocos por ciento. Mis dos casos: salario ₡302,999.50 con lo básico ₡300,000 en 30 días (`free` ₡3,000: cajita ₡100; M5: sin cajita) y ₡344,999.50 (₡45,000: ₡1,500; M5: ₡1,400). **Esto es el punto 3:** agregar uno de esos a la lista fija.
- **5c. M6 tiene dos lecturas:** «los días del mes» de hoy, o del mes del último día de pago. El ejemplo del borrador (3 oct, día 24) solo atrapa la primera: setiembre tiene 30 días, igual que el período. La segunda la atrapan los casos de febrero con día de pago 30 o 31, que ya están en la lista.
- **5d. El texto de N4d:** «también pasa con un aguinaldo con céntimos» sobra o hay que precisarlo (ver §2).
- **5e. K5:** las mutaciones 4,33, 4, 4,345, `floor` y «sin redondear» las atrapa la prueba 1, no la prueba nueva de la revelación. Conviene decirlo en K5, para que nadie quite la prueba 1 creyendo que la nueva la cubre.
- **5f. C27, en números:** con 60 h a la semana, el logro «Un mes de trabajo» llega a las 173 h, que para esa persona son 2,9 semanas; y la regla de 40 h cambia de monto con las horas (ejemplo de §4 D). U6 lo dejó así a propósito («se mira en la beta») y Wilmer lo vio en las opciones (C27, «la vio, no la dijo»). No es un error de cuenta; lo anoto porque el texto «Un mes de trabajo» deja de ser cierto para quien no trabaja 40 h.
- **5g. Día de pago «0»:** Ajustes guarda 1, sin aviso (`:3152`). «1.234.567» y «₡700,000» guardan 31. Es lo de hoy; queda como referencia para la hoja nueva.
- **5h. «0 h» sin horas:** con `S.hours` vacío, Hoy dice «0 h» (como C30 con salario 0). Si C30 queda en A («—»), que valga también cuando `hourly()` es 0 por las horas.
- **5i. Un número del borrador:** N6d dice «₡120,000 con 40 h da ₡693». La app mostraría **₡694**: 120,000 ÷ 173 = 693.64 y `money()` redondea al más cercano (node: `Math.round(120000/173)` = 694). Con 60 h, ₡462 está bien. Corregir el ejemplo, sobre todo si una prueba lo copia.

---

## Errores míos en esta ronda

- La primera corrida de la parte A/B leyó el centro de «Debés en total» del texto de la hoja y no lo encontró (marcó 81 fallas falsas). El centro está dentro del SVG; lo leí de `RING.all.h`, el texto que dibuja `ringCenter`. Después: 0 fallas.
- La primera expresión para sacar el nombre de la sugerencia del aguinaldo agarraba «tu ahorro, ₡…» y daba 61 de 61 distintos. La corregí; quedan 21 de 61.

## Archivos

- Pruebas: `/mnt/project-files/revision/v766-pruebas/` (`modelo766.py`, `k1_pordia.py`, `c15_agui.py`, `k2k5_horas_hoja.py`, `n1_flotante.js`, `LEEME.md`) y sus salidas en `salidas/`.
- Copia de la v7.64 usada: `proto/v764` @ `f4a47a6`, caché `homecoming-v7.64`.

---

## Cómo llegué aquí

- **Qué supuse:** que la v7.66 va a usar `freeCash()`, `paydays()` y `daysToPayday()` sin cambiarlos (N0 del borrador). Por eso probé la fórmula N1 dentro de la página de la v7.64 y no una app construida, que no existe. Lo mismo con U6: puse `S.hours` a mano como lo dejaría U6; no probé la pantalla de horas, que no existe.
- **Qué pesé más:** que cada número salga igual en todas las pantallas y que cada mutación se vea con un escenario de la lista del borrador, no solo con los míos. Por eso M5 y el aguinaldo de otro año son puntos.
- **Dónde tengo dudas:**
  - Punto 2: recomiendo «Me cayó plata extra» como referencia porque el aguinaldo es plata de más. Hay otra lectura: que el aguinaldo siga a «Lo de más va a» (la del plan). Elegí por el sentido de la plata, no por cuál coincide con el código.
  - Punto 1: la cota de ₡7,67 es mía y a mano; la búsqueda (₡0,01 a ₡40 en cuadrícula y ₡0,01 a ₡1,000 al azar) la respalda, pero no es exhaustiva para todos los céntimos de las otras filas.
  - Mi generador al azar de K1 busca las fronteras de la centena a propósito (35 % de los casos). Eso infla los números de M5; la conclusión del punto 3 sale de los casos fijos, no de esos números.
- **Sesgos posibles:** reviso desde lo que ya hace la v7.64; eso empuja a pedir que lo nuevo coincida con lo de hoy. En el punto 2 recomiendo cambiar lo de hoy, a propósito.
- **Fuentes:** solo el repositorio (borrador v2 y v3, spec `8d60adc`, código `f4a47a6`) y corridas propias. Ninguna fuente externa.
