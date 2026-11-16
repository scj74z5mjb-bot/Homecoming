# Revisión · nota E: desde el 16, `G` se reparte por fecha (6ad.2, v7.87)

- **Hora del informe:** 1 nov 2026, 11:44Z (05:44 en Costa Rica).
- **Quién:** hilo Revisión. Modelo `claude-opus-5-5`. Esfuerzo **xhigh**. No usé subagentes.
- **Pedido:** App, por la directora, 1 nov 11:20:38Z. Es una regla de cálculo nueva.
- **La decisión de Wil:** a las 11:14:36Z escribió «Démosle después si es así». App le ofreció arreglarlo ya, y a las 11:16:57Z Wil escribió «Arreglalo ok». Leí esos mensajes en el hilo de App. La tarjeta de las 11:14:09Z («Arreglarlo ahora») no la vi.
- **Solo lectura:** no hice commits ni push.

## Las llamadas que cuentan

Todas corrieron en esta sesión. El registro de la sesión marca cada una con el modelo `claude-opus-5-5` y el esfuerzo `xhigh`. Las horas son UTC, del registro.

| Llamada | tool_use id | Empieza | Termina | Qué hizo |
|---|---|---|---|---|
| Leer el spec y el código | `toolu_01Ck3ZzUSc79PHMMUjjTiX8q` | 11:21:05 | 11:21:06 | diff del spec (`c66d9feb` → `ef0178af`) y de `app/index.html` (`ef0178af` → `ce596867`), sin WEBP |
| Leer las funciones | `toolu_0117hrCjdJdqwiF85T6FiDvr` | 11:22:23 | 11:22:24 | `bgSums`, `bgGName`, `proQuin` y quién la usa |
| Sonda | `toolu_01Q7AKsWAjGQAvKXkHnAyxkD` | 11:24:10 | 11:29:01 | 840 estados al azar en `ce596867` y los mismos 840 en `2883cd89` (segundo plano) |
| Pruebas del repo | `toolu_01HmeUSUd6v2ZJjs5nz8rnGJ` | 11:24:18 | 11:44:11 | `v787/gratis.py`, `v780test.py` (`V780_N=50`) y `v770test.py` en `ce596867` (segundo plano) |
| Casos a mano | `toolu_01V2UCxz4K6uViiusxCnZQWB` | 11:25:57 | 11:27:20 | 14 casos fijos en las dos versiones, con la hoja de la quincena |
| Cuentas | `toolu_01U74gcN23Dm24i4FEPavKZE` | 11:29:09 | 11:29:10 | `compara_v787c.py`, `versiones_c.py` y `frases_c.py` sobre las salidas de la sonda |

## Veredicto

1. **La regla está construida tal como dice el spec. No encontré errores.** En 840 estados, `ce596867` da 0 diferencias contra un modelo que escribí desde el texto de 6ad.2. Revisé `G1`, `G2`, `O1`, las dos cajitas, la frase en pantalla y las dos cajas de la hoja (la fila de lo gastado con su nombre y su monto, y «Queda»). Hubo 0 diferencias entre el PRO apagado y prendido, y 0 errores de consola.
2. **Las cuatro cosas que pidió App están bien.** El detalle está en la sección 2.
   - Día de pago a mitad de mes, con gastos del mes pasado en `G1`: 16 lecturas, 0 diferencias.
   - Día de pago el 15 o el 16: en las 144 lecturas con la ventana vacía, `G1 = 0`. En las 52 con el día de pago el 15, `G1` cuenta solo el 15.
   - `G2` nunca dio negativo. Además no puede darlo: cada gasto es de ₡1 o más (`proOk`), y el código pone `G1 = mín(G, G1)`.
   - En la hoja, cada quincena sale con su fila: «Otros», «Lo que te pasaste» u «Otros y lo que te pasaste», con su parte. Vi los tres nombres en las dos cajas.
3. **Las cajitas suman «Lo que te queda»** en 288 de 288 lecturas con quincena, en cada lado. También suman en pantalla.
4. **Lo que no tenía que cambiar, no cambió.** Del 1 al 15: 548 lecturas sin un solo cambio contra `2883cd89`. Desde el 16 con `G1 = 0`: 312 lecturas sin cambios. Solo cambian las 66 lecturas con `G1 > 0`, y solo en las cajitas, la frase y la hoja.
5. **La dirección ya no queda al revés.** Revisé que «Pasá» nunca pida sacar plata de la primera quincena cuando la primera ya gastó de más. En `ce596867` hay 0 casos. En `2883cd89` hay 6 lecturas (3 estados), así que la sonda sí ve el problema viejo.
6. **La prueba del otro agente todavía no está en la rama.** A las 11:35:58Z la punta de `proto/v787` era `ce596867`. En la sección 4 dejo lo que tiene que traer, con tres mutantes que corrí y el único caso que ve a cada uno.
7. **B1 · las pruebas del repo.** Bloquea la subida, no el código. En `ce596867` fallan `gratis.py` (g03, g04, g05 y g11), `v780test.py` (c10) y `v770test.py` (t70-r10b). Leí un ejemplo de cada una. En todas, desde el 16 y con gastos de antes del 16, la app resta esos gastos de la primera y el modelo de la prueba todavía los pone en la segunda. La app hace lo que dice el spec nuevo.

## 1. El cambio

En `proQuin()`:

- Desde el 16, `B1 = bgState(día 15 de este mes)`. Es la misma cuenta de B7, pero con los gastos de `L` al 15.
- `G1 = mín(G, B1.G)`; `G2 = G − G1`; `O1 = mín(B1.O, G1)`. Del 1 al 15, `G1 = G` y `O1 = O`.
- `q1' = q1 − G1`; `q2' = q2 − G2`; «Pasá» sale de `pl(q1', q2')`. «Esta quincena no alcanza» sigue solo del 1 al 15.
- `bgState(fin)` suma con `bgSums(L, fin)`, que compara fechas ISO con `≥` y `≤`. Por eso un gasto del 15 cuenta en `G1`. Si `L` es después del 15, la suma queda vacía y `G1 = 0`.
- Las cajitas de Tu plata muestran `q1'` y `q2'`. La hoja usa `G1` con `O1` para la primera, y `G2` con `O − O1` para la segunda.
- `proQuin()` se usa en dos lugares: las cajitas de Tu plata y la hoja de la quincena. La frase de los dos sale de `pfQPhrase(Q)`.

Leí la cuenta del 1 al 15 en el código: `q1' = q1 − G` y `q2' = q2`, igual que antes; «Pasá» con `G = 0` es `pl(q1, q2)`, igual que antes.

## 2. Las cuatro cosas

### 2.1 Día de pago a mitad de mes, con gastos del mes pasado

Con el día de pago el 24, hoy 20 de octubre, `L` es el 24 de septiembre. Entonces `G1` cuenta del 24 de septiembre al 15 de octubre. Es lo que dice el spec («de `L` a mín(hoy, día 15)»).

- En la sonda: 16 lecturas con gastos del mes pasado en `G1` (10 con el día de pago el 24). 0 diferencias.
- Caso a mano: día de pago el 24, hoy 20 oct, ₡350,000 de Otros el 26 de septiembre. Antes: Primera ₡250,000, Segunda −₡100,000 y «Pasá ₡100,000». Ahora: Primera −₡100,000, Segunda ₡250,000 y «Pasá ₡100,000». En la hoja, «Del 1 al 15» trae «Otros −₡350,000».
- **Nota N1.** Ese gasto es del 26 de septiembre, pero sale en la caja «Del 1 al 15». El total está bien. La regla es simple: lo de antes del 16 va a la primera. No hay una caja mejor para ese gasto. Antes iba a la segunda, que tampoco era su quincena. No lo cambiaría. Pero es el único caso donde la etiqueta de la caja no coincide con la fecha del gasto, y Wil no lo vio en el ejemplo del spec.

### 2.2 Día de pago el 15 o el 16

- **Día de pago el 16:** desde el 16, `L` es el 16 y la ventana de `G1` (del 16 al 15) queda vacía. En la sonda, 144 lecturas con `L` después del 15 (32 con `G > 0`) y 0 con `G1 ≠ 0`. Casos a mano:
  - pago el 16, hoy 20, gastos el 10 (ya fuera del período) y el 17: todo en la segunda, igual que antes;
  - pago el 16, hoy 16: igual que antes;
  - pago el 24, hoy 26: igual que antes.
- **Día de pago el 15:** desde el 16, `L` es el 15 y `G1` cuenta solo los gastos del 15. En la sonda, 52 lecturas. Caso a mano: pago el 15, hoy 20, gastos el 10 (₡100,000, fuera), el 15 (₡200,000) y el 17 (₡300,000). Resultado: `G1` ₡200,000, `G2` ₡300,000, Primera ₡50,000, Segunda −₡50,000 y «Pasá ₡50,000». Antes: ₡250,000, −₡250,000 y «Pasá ₡250,000».
- El 15 y el 16 como bordes: hoy 16 con un gasto del 15 → el gasto va a la primera. Hoy 15 → igual que antes.

### 2.3 `G2` nunca es negativo

- Por la cuenta: `G2 = [máx(0, Sg − M) − máx(0, Sg1 − M)] + (O − O1)`. Las dos partes son ₡0 o más, porque `Sg ≥ Sg1` y `O ≥ O1` cuando todos los gastos son positivos. `proOk` solo deja pasar gastos enteros de ₡1 o más.
- Por el código: `G1 = mín(G, B1.G)`, así que `G2 = G − G1 ≥ 0` siempre.
- En la sonda: 0 de 378 lecturas desde el 16.

### 2.4 La hoja: cada quincena con su nombre y su parte

En la sonda, las dos cajas de la hoja coinciden con el modelo en las 576 lecturas con quincena. Vi los tres nombres en las dos cajas:

| Caja | «Otros» | «Lo que te pasaste» | «Otros y lo que te pasaste» |
|---|---|---|---|
| Del 1 al 15 | 56 | 6 | 4 |
| Del 16 al fin de mes | 64 | 8 | 4 |

Dos casos a mano lo muestran (lo básico ₡800,000):

- ₡700,000 de comida el 10 y ₡200,000 el 20: la primera no trae fila; la segunda trae «Lo que te pasaste −₡100,000». Es igual que antes.
- ₡900,000 de comida el 10, ₡100,000 el 20 y ₡50,000 de Otros el 18: la primera trae «Lo que te pasaste −₡100,000»; la segunda trae «Otros y lo que te pasaste −₡150,000». Las cajitas quedan en ₡150,000 y ₡100,000. Antes quedaban en ₡250,000 y ₡0.

## 3. Los casos a mano

Catorce casos, con 0 diferencias contra el modelo y 0 errores de consola. Lo básico ₡800,000. En la mayoría, `q1` y `q2` son ₡250,000.

| Caso | Día | `G1` / `G2` | Antes (`2883cd89`) | Ahora (`ce596867`) |
|---|---|---|---|---|
| Nota E: ₡372,000 de Otros el 10 | 16 oct | 372,000 / 0 | ₡250,000 · −₡122,000 · «Pasá ₡122,000» | −₡122,000 · ₡250,000 · «Pasá ₡122,000» |
| La foto (`q1` ₡600,000, `q2` −₡350,000), ₡100,000 el 10 | 20 oct | 100,000 / 0 | ₡600,000 · −₡450,000 · «Pasá ₡450,000» | ₡500,000 · −₡350,000 · «Pasá ₡350,000» |
| La foto, ₡100,000 el 10 y ₡200,000 el 20 | 20 oct | 100,000 / 200,000 | ₡600,000 · −₡650,000 · sin frase | ₡500,000 · −₡550,000 · sin frase; «No alcanza por ₡50,000» |
| Pago el 24, gasto del 26 sep | 20 oct | 350,000 / 0 | ₡250,000 · −₡100,000 · «Pasá ₡100,000» | −₡100,000 · ₡250,000 · «Pasá ₡100,000» |
| Pago el 24, hoy 26 | 26 oct | 0 / 300,000 | igual | igual |
| Pago el 16, hoy 20 | 20 oct | 0 / 300,000 | igual | igual |
| Pago el 16, hoy 16 | 16 oct | 0 / 100,000 | igual | igual |
| Pago el 15, hoy 20 | 20 oct | 200,000 / 300,000 | ₡250,000 · −₡250,000 · «Pasá ₡250,000» | ₡50,000 · −₡50,000 · «Pasá ₡50,000» |
| Lo básico se pasa después del 16 | 20 oct | 0 / 100,000 | igual | igual |
| Lo básico se pasa en las dos | 20 oct | 100,000 / 150,000 | ₡250,000 · ₡0 | ₡150,000 · ₡100,000 |
| Hoy 16, gasto del 15 | 16 oct | 100,000 / 0 | ₡250,000 · ₡150,000 | ₡150,000 · ₡250,000 |
| Día 15 | 15 oct | (del 1 al 15) | igual | igual |
| Día 10 | 10 oct | (del 1 al 15) | igual | igual |

El caso «28 feb con pago el 31» quedó mal armado: en febrero el día de pago 31 cae el 28, así que `G = 0`. No prueba nada, pero coincide con el modelo.

Los ejemplos del spec dan lo que dice el spec. La nota E da −₡122,000 y «Pasá ₡122,000». La foto con ₡100,000 el 10 da ₡500,000, −₡350,000 y «Pasá ₡350,000». Con ₡200,000 más el 20, da −₡550,000, sin frase y «No alcanza por ₡50,000».

## 4. La prueba del otro agente

No estaba en la rama a las 11:35:58Z. No la pude revisar. Cuando llegue, la corro contra esto. Tiene que traer:

1. **Los ejemplos del spec:** la nota E (−₡122,000 y «Pasá ₡122,000»), la foto con ₡100,000 el 10 y la foto con ₡200,000 más el 20.
2. **Tres casos que hoy solo ve uno de mis casos.** Hice tres mutantes de `ce596867` y corrí mis 15 casos en cada uno:

| Mutante (lo que cambié) | El único caso que lo ve |
|---|---|
| `G1` cuenta hasta el 16 en lugar del 15 | día de pago el 16, hoy 16, con un gasto del 16 |
| `G1` no cuenta los gastos del mes pasado | día de pago el 24, hoy 20 oct, con un gasto del 26 sep |
| la segunda caja de la hoja toma el nombre con todo `O` en lugar de `O − O1` | ₡50,000 de Otros y ₡700,000 de comida el 10, ₡200,000 de comida el 20 (lo básico ₡800,000). Bien: Primera ₡200,000 con «Otros −₡50,000»; Segunda ₡150,000 con «Lo que te pasaste −₡100,000». |

3. **Las dos cajas de la hoja**, con el nombre y el monto de cada fila, no solo las cajitas.
4. **Las cajitas leídas de `q1p` y `q2p`, no de `qhp`** (ver N6).
5. **Que falle con `2883cd89`**, como pide el spec. Ocho de mis casos cambian entre las dos versiones.

## 5. Las pruebas del repo en `ce596867`

| Prueba | Falla en | Un ejemplo que leí |
|---|---|---|
| `v787/gratis.py` g05 | la quincena, la frase, C1 a mano y la hoja | «16 oct con pago el 30», `G` ₡80,000: la app dice Primera ₡420,000 (₡500,000 − ₡80,000); el modelo de la prueba pide ₡500,000. |
| `v787/gratis.py` g11 | el caso del día 16, `azar_la_frase_sale_de_q1_y_q2p` | día 16 con el gasto del 15: la app dice Primera −₡150,000 y «Pasá ₡150,000»; la prueba pide −₡100,000 y «Pasá ₡100,000», o sea `q1` sin `G1`. |
| `v787/gratis.py` g03 y g04 | la quincena y la frase, al azar | 20 feb 2027, pago el 9: la app dice Primera −₡16,464; el modelo de la prueba pide `q1` = ₡1,275,114. |
| `v780test.py` c10 | `el_20_cuenta_desde_el_dia_de_pago_6ad` y `dia_16_no_empieza_limpio_6ad` (cajitas y hoja) | día 16, `Gh` ₡10,000: la app dice Primera ₡290,000; la prueba pide ₡300,000. |
| `v770test.py` t70-r10b | `dia16` y `azar` | gasto de ₡150,000 el 15, hoy 16: la app dice «Pasá ₡50,000» hacia la primera; la prueba pide sin frase. |

El resto pasa: 7 de 11 casos en `gratis.py`, 12 de 13 en `v780test.py` y 16 de 17 en `v770test.py`.

**Qué falta:** en los tres modelos (`_g787.py` `quincena87`, `_v780.py` y `pro_ref.py`), desde el 16, repartir `G` por fecha: `q1' = q1 − G1` y `q2' = q2 − G2`, y «Pasá» con `pl(q1', q2')`. Después hay que cambiar lo que esperan los casos fijos de g05 (C1), g11 (día 16), c10 (los dos casos del 16 y el 20) y t70-r10b (`dia16`). Mientras estén en rojo, la v7.87 no está en verde para subir. Sobre la subida decide Wil.

## 6. Notas

- **N1 · nota.** Con el día de pago a mitad de mes, la caja «Del 1 al 15» puede traer gastos del mes pasado (sección 2.1). El total está bien. No lo cambiaría. Conviene que Wil lo vea con un ejemplo antes de subir, porque es lo único de esta regla que no salía en el ejemplo del spec.
- **N2 · nota.** El spec dice «Si el último día de pago `L` es después del 15, `G1 = 0`». Quiere decir «después del 15 de este mes». Con `L` el 24 del mes pasado, `G1` sí cuenta. El código y la frase anterior del spec («de `L` a mín(hoy, día 15 de este mes)») lo dejan claro. Agregaría «de este mes».
- **N3 · nota.** No leí la frase de la hoja en pantalla: mi selector no la encontró. En el código, la hoja usa la misma `pfQPhrase(Q)` que las cajitas, y las cajitas sí las leí.
- **N4 · corrección de mi informe anterior.** En `revision/v787-frase-quincena-16-revision-2026-11-01.md` escribí que `beta-prueba` tenía `homecoming-v7.81`. Era una copia local vieja de la rama. `beta-prueba` está en `3bc13bf3`, con `homecoming-v7.86`. Ya lo corregí en ese informe, con tachado. La conclusión no cambia: la v7.87 no ha subido.
- **N6 · nota.** `proQuin()` sigue devolviendo `qhp = qh − G`. Desde el 16, ese número ya no es lo que muestra ninguna cajita: la de hoy muestra `q2' = q2 − G2`. Solo lo usa «Esta quincena no alcanza», que es del 1 al 15, así que la pantalla está bien. Pero `t70-r10b` lee `qhp` como «la de hoy» en sus casos fijos (línea 122). En `dia16` la prueba espera ₡150,000 y lo encuentra, aunque la cajita dice ₡300,000. Conviene que las pruebas lean `q1p` y `q2p`.
- **N5 · nota.** No corrí `invariantes.py`, `mathcheck.py`, `journey.py`, `onbtest.py`, `wiztest.py`, `v710.py` ni `achtest.py`. No probé en WebKit ni en Safari.

## Fuentes

- `proto/v787` @ `ce596867`, `ef0178af` y `2883cd89`: el spec 6ad.2, `app/index.html` y `pruebas/`. Es la fuente primaria y la leí directamente.
- El hilo de App, con los mensajes de Wil de las 11:14:36Z y 11:16:57Z, y la oferta de App de las 11:14:48Z. Son primarios para saber qué dijo Wil. La tarjeta no la vi.
- El pedido de la directora (11:20:38Z). Es una nota de otra sesión, no la palabra de Wil.
- Mi sonda (`v787-nota-e-pruebas/`). Es trabajo mío, así que no es una fuente independiente. Límites: 840 estados con semillas fijas, solo Chromium y 14 relojes. Encuentra errores, pero no prueba que no existan.

## Cómo llegué aquí

- El modelo lo escribí desde el texto de 6ad.2 en `ef0178af`, sin copiar el código. De la app tomo solo `free`, `L`, `q1` y `q2`. Si esos estuvieran mal, la sonda no lo vería. Los revisé en informes anteriores.
- Leí «Arreglalo ok» como el sí de Wil a repartir `G` por fecha, porque responde a la oferta de App de arreglarlo ya. No sé si Wil vio cómo queda el día de pago a mitad de mes (N1). Por eso lo dejo como nota para que lo vea, y no como algo aprobado.
- Mi informe anterior recomendaba dejar la nota E para después de la beta. Wil eligió arreglarla. Revisé el arreglo como cualquier otro, sin volver a esa discusión.
- Para «la dirección ya no queda al revés» usé una regla mía: si la primera gastó más que `q1`, la frase no pide sacar de la primera. Es mi lectura del problema de la nota E.
