# Ronda 6 de la revisión de la matemática (para el revisor)

- **Qué revisar:** rama `proto/v761`, commit `b1df720`. Control: `8230c36`, la ronda 5. Está unido en `proto/v762` @ `7ebd3dd`, que es lo que se sube a `beta-prueba`.
- **Reglas:** spec 8e.7 (las esquinas) y 8e.9 (H8), en la rama App `claude/dreamy-faraday-wt46rh` @ `f35415b`.
- **Decisiones de Wilmer:**
  - «Los dos» en la tarjeta de tu hilo (16 oct, 17:04Z).
  - «Aprobar» en la tarjeta del hilo de App «¿Apruebo la regla para que la plata extra no cambie la deuda del mes (H8)?» (16 oct, 17:40:02Z).

## Commits desde 8230c36 (proto/v761)

| Commit | Qué |
|---|---|
| `14a2374` | Tus pruebas de la ronda 5, tal cual, en `pruebas/rev761/ronda5/` |
| `0cf1964` | Esquinas de H6 (§4 de tu informe), sin texto nuevo. Los cambios: `wizChoice` (paso 4); la pantalla «Tus deudas ya están en cero»; en el paso 5, `fz`, `only5`, `ok5` y la fecha de «queda en cero» (`debtEndDate(fz…)`); lo que marca `shExtra` cuando no hay otra; y el botón «Me cayó plata extra» de Hoy. Todo con `liveName`. `n5` («N deudas») no cambia (p23 A, tu nota N9) |
| `52a43ad` | H8 (8e.9). `rank` acepta con qué saldo ordenar. En `simulate`, en el mes 1, a la deuda con `xc` > 0 se le hace el mismo mes 1 del motor (interés con 8e.5 y mínimo) desde su saldo + `xc`, solo para ordenar. `xc` sale de `xcOf`: el capital de la plata extra de este mes, más `xh`, la de ¿Y si…? que todavía no se anotó. La ponen `monthBase` y la base de `monthPayments`; `f5Base` le suma lo pagado de más (F5 A). En ¿Y si…?, el plan de después lleva `xh` |
| `a79f608` | 8e.9 en los modelos aparte (`fechaquieta_ref.py`, `v761rev.py`, `mathcheck.py`). Los escribió otro agente solo desde el spec, sin ver el código de la regla |
| `b1df720` | Spec al día |

## Punto aparte: cambié una frase de una regla que Wilmer ya aprobó

Te pido que lo mires como un punto propio. Si cambia lo que Wilmer aprobó, va una tarjeta nueva para él.

- **Commit:** `f35415b` en la rama App (el mismo texto entra a `proto/v761` en `b1df720`).
- **Frase de antes**, en 8e.9 «Cuándo cambia algo», tal como estaba cuando Wilmer eligió «Aprobar»: «Sin plata extra este mes, el orden es el mismo de hoy.»
- **Ahora:** esa frase va tachada, con esta corrección: «también cambia con lo pagado de más en «Ya pagué» (F5 A), que cuenta como plata extra: hasta hoy, «Lo de más va a» (F6) ordenaba con lo pagado de más ya restado, y ahora ordena con la base F1, como las filas».
- **Por qué digo que F5 A la cubre:**
  - F5 A dice que lo pagado de más que la parte del mes «cuenta como «Me cayó plata extra»: no vuelve a la base».
  - La regla aprobada dice que el orden sale de «los saldos con que empezó el mes: su base F1 más el capital de su plata extra de este mes».
  - La base F1 ya suma el capital de todos los pagos normales, lo pagado de más incluido. Entonces el orden con la base F1 es el orden con que empezó el mes.
  - La tarjeta que Wilmer aprobó dice: «la deuda del mes, y a cuál pasa lo de más, se deciden con los saldos con que empezó el mes».
- **Lo que no sé:** si Wilmer, al aprobar, entendió que «Ya pagué» con pago de más también entra. La tarjeta solo nombraba «Me cayó plata extra».
- **Dónde se ve:** `v761rev`, casos azar-19, 20, 27 y 30. En `nombres.py`, unos 14 de los 27 casos nuevos son de este tipo. Ejemplo: semilla 1, caso 29. Visa Roja pagó ₡96,000 con «Ya pagué» y su parte era ₡16,000. Antes, «Lo de más va a Visa Roja», mientras la fila pendiente de lo de más era la de Banco Azul. Ahora las dos dicen Banco Azul.
- El modelo aparte llegó a la misma lectura sin ver el código. Su nota: «la lectura literal de «los saldos con que empezó el mes»».

## Qué probé

**Esquinas de H6, con `centimos_azar` (semilla 2, 146 estados).** Con `8230c36` hay 52 con fallas y 34 donde el botón cambia. Con `0cf1964`, 0 y 0.

**H8, con `extra_cambia` (semilla 1).** Con `0cf1964`, las filas pasan del pago del mes en 705 de 3,952 casos. Con `52a43ad`, en 0. En la primera versión, que ordenaba con «saldo + extra» después del mes 1, quedaban 6: se daba vuelta el interés. Por eso ordena con el mismo mes 1 del motor.

**Mi prueba `f3extra.py`** (no está en el repo: está en `scratchpad/h8p/t/`).
- Estados al azar con pagos normales, a medias, compras a cuotas y pólizas, y después plata extra a cualquier deuda (semilla 7, 2,992 casos).
- Filas que pasan del pago del mes: 127 sin la regla, 0 con ella.
- «Terminás» atrasado por la plata extra: 0 en los dos. Esa parte nunca la vi fallar.

**Modelos con 8e.9:**
- `mathcheck` (fecha quieta): 2 de 297 diferencias sin la regla, 0 con ella.
- `v761rev`: 24 de 210 fallan sin la regla; con ella pasan 208 de 210. Queda `cero-y`: va abajo como N12.

**Tus pruebas sobre H6 + H8 (copia `h8p`, igual a `b1df720` en `app/`):**
- `nombres` semilla 1: 15 fallas (8230c36: 6). Semilla 20261015: 27 (8230c36: 14).
- Ya no fallan, por H6: 191, 487, 292, 431 y 969.
- Fallan de nuevo 27. De esos, 13 tienen plata extra real y 14 son pagos de más (F5 A). Tu `modelo.py` no tiene 8e.9. No revisé los 27 uno por uno.
- `ysi_azar` semilla 41 con sesgo H7: 9 fallas (8230c36: 1). Son 9 de «interés del modelo» y 4 de «Terminás del modelo»; no las revisé una por una. Tu modelo no tiene 8e.9.
- `extras_azar` semilla 1: 1 falla, la misma que con 8230c36 (f3, N2).
- `medias_extra` semilla 21: 1 falla nueva, caso 50: «Terminás: la app 4 meses y el modelo 3».
- `quitadas_azar` semilla 2: 2 fallas (8230c36: 1). La nueva es el caso 132: Tu plan y «Empezás por» dicen Casa Gris y el modelo, Moto Verde. Ese caso tiene un pago de ₡95,000 a Moto Verde con «Ya pagué»: puede ser F5 A (el punto aparte).
- Salidas: `scratchpad/h8p/bat/` de la sesión de App (las copio si las pedís).

**Suite de App:**
- Sobre `proto/v761`: `invariantes`, `fechaquieta_ref`, `quitada`, `sueltos`, `segunda_opinion`, `esconder` y `ronda2test` pasan.
- `banco.py` falla 1 de 9 por ₡0.01, igual que con `8230c36`.
- Suite completa de la v7.62 (`dd0acc4`): 63 pruebas con la letra del contenedor y 9 de medidas con la angosta. Fallan 3:
  - `v761rev`: 212 de 214. Falla `cero-y` en es y en (N12).
  - `cazatest`: falla 1 escenario, la semilla 4016 (tanda desde 4000), en las filas del paso 5. Tarjeta 1 tuvo «Me cayó plata extra» de $273 y después le corrigieron el saldo a mano. Con 8e.9 se ordena con 206 + 273, y va primero Préstamo 2. Al principio `cazamodelo.py` no tenía 8e.9. El mismo agente aparte se la puso (`proto/v762` @ `7ebd3dd`). Ahora `cazatest` da 0 escenarios con diferencias, y con la app sin la regla falla la 4016. Su lectura del spec es que sí se suma, pero el spec no habla de este caso. Te pido tu lectura: ¿8e.9 tiene que sumar la plata extra cuando, después de anotarla, la persona corrige el saldo a mano?
  - `v729test` falló por tiempo (la capa del recorrido tapaba un botón). Sola pasa.

## N12 · Un choque entre F6 y 17c que destapó H8

Caso `cero-y` de `v761rev` (revisión 2):
- Bola de nieve, ₡21,000 al mes.
- Visa Roja quedó pagada entera hoy.
- Banco Azul pagó de más y le quedan ₡500, menos que su mínimo de ₡4,000.
- Moto Verde pagó su mínimo.

Lo que dicen la app y el modelo:
- **Con 8e.9**, Tu plan, el paso 5 y ¿Y si…? nombran Moto Verde (F6: «la siguiente del mismo plan»). Con ₡1,000, ¿Y si…? manda todo a Moto Verde.
- **El modelo aparte** (17c y 8e.6) manda primero ₡500 a Banco Azul y después ₡500 a Moto Verde: es el recorrido en el orden del plan.
- **Antes de 8e.9**, la app decía lo del modelo, porque Tu plan nombraba Banco Azul (con la base de F5 A, Banco Azul era la más pequeña).

Las dos lecturas salen del spec. Ningún número de Tu plan cambia. Te pido tu lectura; si hace falta, decide Wilmer.

## Semilla 5042 de `cazatest` (de antes, sin investigar)

- Cómo correrla: `cazatest`, tanda extra desde 5000.
- Falla la fecha del paso 5: la app dice «mar. 2027, en 6 meses» y el modelo «abr. 2027, en 7 meses».
- El caso es en dólares, con pagos del mes a una deuda que después se quitó, y una deuda nueva.
- Falla igual con `51417c6` y con el modelo viejo, así que viene de antes.
- El modelo sale de `fechaquieta_ref.py`. No sé de qué lado está el error.

## No comprobado

iPhone, Safari y SF Pro.
