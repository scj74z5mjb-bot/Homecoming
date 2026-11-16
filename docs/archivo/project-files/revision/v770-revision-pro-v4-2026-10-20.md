# Revisión de la matemática · v7.70 PRO, borrador v4 (commit 38b771e) · 20 oct 2026

- **Cuándo:** 20 oct, 02:23 UTC (19 oct, 8:23 p. m. en Costa Rica).
- **Quién:** hilo Revisión. `get_session` a las 02:21 UTC: `session_context.model` claude-opus-5-5[1m], `last_served_model` claude-opus-5-5, `effort_level` xhigh. Sin subagentes.
- **Qué miré:** solo lo que cambió de la v3 (f3cc49b) a la v4, y las dos cosas que App no comprobó: M17 por minuto con los casos fijos de mis notas 9 a 13, y el orden de los pagos después del respaldo y de restaurar un archivo.
- **Contra qué:** `proto/v764` @ f4a47a6 (`app/index.html`, md5 c9c1d0b9e140d89d579ce63b2492b914), en Chromium con reloj fijo y hora de Costa Rica. Solo lectura.
- **Pruebas:** `/mnt/project-files/revision/v770-pruebas/v4/` (ver su LEEME).

## Resumen

Nada bloquea la subida: todavía no hay código. Hay **1 «conviene arreglar», y es antes de armar la tanda.** Lo demás son notas.

| | Resultado |
|---|---|
| `m29.py` de la v4 | Pasa. Con la cuenta buena cambiada por M29 para con (−200,000, 750,000); por M29 solo en la cubierta, con (40,000, 510,000); por M50, con (−200,000, 500,000). Lo mismo que dice App. |
| M17 minuto a minuto | Confirmado con la app misma (nota 6). |
| Casos fijos de las notas 9 a 13 | Bien copiados. Dos precisiones (notas 4 y 5). |
| Orden de los pagos tras el respaldo y restaurar | Sobrevive (nota 7). |
| Barra de deudas llena sin deudas con saldo, línea del total con `free > 0`, K5, K17 | Bien (notas 8 y 9). |

## Conviene arreglar (antes de la tanda)

### 1. Con «sin deudas con saldo, `dA` = 0», pagar la última deuda mueve las cajitas

La v4 tomó la letra de R10 (pro-reglas l. 191). El problema sale justo cuando pagás tu última deuda: `live` pasa a falso y `dA` cae a 0 de un toque. La plata ya pagada se pasa a la segunda quincena.

Corrido en Chromium sobre la v7.64, **pagando por la hoja de pago de la app** (`shPay` y `payConfirm`, `:2455`, `:2477`). ₡1,000,000 al mes, ₡300,000 del 1 al 15, lo básico ₡400,000, día de pago 30, pago al mes ₡50,000 (`sondas_v4.py`):

| Caso | Antes de pagar | Después, con la v4 | Después, con las filas (hoy M50) |
|---|---|---|---|
| S1: una sola deuda, ₡50,000, vence el 10. Hoy el 10, la pagás el 10 | ₡50,000 / ₡500,000 | **₡100,000 / ₡450,000** | ₡50,000 / ₡500,000 |
| S3: el Celular (₡30,000, vence el 5) ya pagado el 5; la Tarjeta (₡20,000, vence el 20) es la última. Hoy el 20, la pagás el 20 | ₡70,000 / ₡480,000 | **₡100,000 / ₡450,000** | ₡70,000 / ₡480,000 |

- En S1, la cajita de hoy **sube** ₡50,000 justo después de pagar ₡50,000.
- En S3, la cajita de hoy **baja** ₡30,000 por un pago del 5. Pagaste lo que pedía el plan, el día que vencía, y la cajita se movió igual.
- En los dos, `debt` sigue en ₡50,000 y `free` en ₡550,000. Solo se mueve el reparto. `q1 + q2 = free` se cumple: el invariante no lo ve.

**Choca con tres frases del mismo borrador y de R10:**
- T10 (l. 394): «Qué pesa de tus deudas en cada quincena, **y que pagar no lo mueve**».
- N6 (l. 169): «Pagar no mueve `dA`».
- R10 (pro-reglas l. 195): «Con la parte del plan, pagar no mueve las cajitas».

La línea de `dA` = 0 contradice esa meta en el momento que más se mira: el pago de la última deuda.

**Lo que recomiendo:** quitar la excepción. `dA` sale de las filas, con el `mín`, haya o no deudas con saldo. Es lo que la v4 llama M50. Así S1 y S3 no se mueven. La regla queda más simple (una cuenta sin excepción). «Sin deudas con saldo, `dA` = 0» pasa a ser la mutación, y falla con S1 y S3.
- *Costo:* el control de `m29.py` (una deuda quitada con ₡300,000 pagados el 5, sin otras) da −₡200,000 / ₡500,000 y la frase «Pasá ₡200,000 de la otra quincena.». Es lo que pasó: salieron ₡300,000 el 5. Con la v4 da ₡100,000 / ₡200,000, que dice que del 1 al 15 te quedan ₡100,000 después de pagar ₡300,000 el 5.
- *Por qué puede decidirse:* las cuentas de R10 no están aprobadas («Las cuentas: propuesta, falta el sí de Wilmer», pro-reglas l. 185). Va en T10.
- *Si App deja A como está:* T10 tiene que decirle a Wilmer, con el ejemplo de S3, que al pagar la última deuda la cajita de hoy baja ₡30,000. Hoy la tarjeta solo dice que lo pagado «pesa entero del 16 en adelante», y su título promete lo contrario. Ojo: la tarjeta 4b toma la recomendada si no contesta en 24 h.
- *Comprobación nueva para C6 (sirve con cualquiera de las dos):* anotar por la hoja de pago lo que pide el plan no cambia ninguna cajita, con deudas con saldo y al pagar la última. Se compara antes y después. Con la v4 falla en S1 y S3; con las filas pasa en los dos.
- *Si algún día esto llega al código así, lo marco «bloquea la subida»:* un número se mueve al revés justo al pagar.

**Mi error:** en la v3 (nota 1 de mi informe) pedí elegir entre `dA` = 0 y las filas sin probar qué pasa al pagar la última deuda. Lo tenía que haber visto ahí.

## Notas

2. **T10 B no dice qué pasa sin deudas con saldo.** Como está escrita (sin la excepción), da lo mismo que las filas. En S1 y S3 no se mueve, y en el control de `m29.py` da −₡200,000 / ₡500,000, no ₡100,000 / ₡200,000 como A. «En los otros ocho casos da lo mismo que A» es cierto: de mis 8 estados, el único sin deudas con saldo no tiene filas. Los ₡30,000 / ₡20,000 y las cajitas ₡70,000 / ₡480,000 del ejemplo de B están bien (`t10_vivas.py` de la v3).
3. **T10 A: «El pago de la bienvenida que cubrió el mes de una deuda pesa igual».** El que no cubre el mes pesa igual: en el estado 2 de `sonda_k5.py` (reparto, ₡30,000 el 3) sale la misma fila de deuda quitada, que vence el 3. Pasa con todo pago de la bienvenida que no quedó en una deuda (`d1State`, `:1722`; `goneOf`, `:1728`). Propuesta para la tarjeta: «El pago de la bienvenida que no quedó en ninguna deuda pesa igual, el día que lo hiciste.».
4. **M7: «falla solo con ₡1,000,000,000,000 justo» no es exacto.** Falla con cualquier monto desde 10¹² hasta menos de 10¹³: con ₡5,000,000,000,000 también (`casos_fijos_v4.py`). El error venía de mi nota 13 de la v3 («tiene que ser justo»). El caso fijo de 10¹² justo sirve: el `numS` de la app lee «1,000,000,000,000» como 1,000,000,000,000 y «999,999,999,999» como 999,999,999,999 (corrido en Chromium).
5. **M26 «o de más» no se puede ver con la app de hoy.** Una fila pagada trae `amount` = `paidTotal`, y eso es lo que `m29.py` usa como cuenta buena. Con el pago de más (estado 3), M26 y la cuenta buena dan los dos ₡100,000. Lo separa solo el campo nuevo de K5 (₡80,000 contra ₡100,000). El pago a medias (estado 5) sí la separa hoy: ₡80,000 contra ₡70,000. C6 debería decir que el caso de más espera al campo.
6. **M17, comprobado con la app misma.** `paydays()` y `daysToPayday()` de la v7.64 en Chromium, con un `Date` propio dentro de la página, minuto a minuto en octubre, día de pago 30. `d` cambia en **21,570 de 44,640 minutos**, todos desde las 12:01, y siempre un día menos. Son 719 minutos por cada `d` de 2 a 31. Con `Math.ceil`: **0**. El 20 a las 12:00, igual (10 y 10); a las 12:01, uno menos (10 y 9). El 29 (`d` = 1), `máx(1, …)` lo tapa a cualquier hora. Coincide con mi modelo de la v3 y con lo que dice C3. Una precisión: con `d` ≥ 8 la **cajita** cambia solo si `r` es grande. Con `r` ₡20,000 y `d` 20 contra 19, las dos dicen ₡7,000; la hoja sí cambia (por día ₡1,000 contra ₡1,052, 20 días contra 19). El caso de `d` = 7 justo la ve siempre, porque cambia la forma: que no se quite.
7. **El orden de los pagos sobrevive al respaldo y a restaurar.** Corrido por el camino real: `bkDownload()` baja el archivo, se carga otro estado sin pagos, el archivo entra por `#restoreFile`, sale «¿Restaurar este respaldo? Reemplaza los datos que tenés ahora.», se toca «Sí» y se recarga. En el archivo, en lo restaurado y en lo recargado va p2 (el 20, anotado primero) antes que p1 (el 5). La fila de la deuda quitada sigue venciendo el 20, con ₡40,000. Sin errores en la consola.
   - En el código: `bkDownload` (`:2121`) y `save` (`:1587`) usan `JSON.stringify`; `load` (`:1568`) y `restoreFromFile` (`:2154`) usan `JSON.parse` y `Object.assign`, sin ordenar. «Deshacer» (`:3354`) quita con `filter` y no reordena. Lo único que ordena por fecha es `demoData` (`:1557`), solo con los datos de ejemplo, que reemplazan todo.
   - **La excepción, para después de la beta:** el respaldo automático (apagado en la beta: `SW_RESPALDO`, `:663`) fusiona con `mergeList` (`:3218`). Pone primero el orden del servidor. Corrido: un pago de este teléfono (pA, el 20) y uno del otro que llegó antes al servidor (pB, el 5) quedan pB, pA. Con el respaldo encendido, «el primero que anotaste» pasa a ser «el primero que llegó al respaldo».
8. **K17: la línea es la 412.** Mi informe de la v3 decía 413, por error. El borde de C3 (₡999 → ₡6,000; ₡1,000 → ₡7,000) está bien.
9. **Lo demás, bien** (`casos_fijos_v4.py`, 0 fallas, y lectura del código):
   - M9, M10 y M12 con el gasto del borde en Gustitos cambian la cajita; en Comida, con `B < ess`, solo cambian «Gastaste {B}». Es lo que dice C2.
   - M24 falla con la entrada del 10 (día de pago 15, hoy 20: 0 % contra 100 %) y con la de `L` (30 set: 100 % contra 0 %).
   - M25 falla con `free` < 0. M51 falla con `free` = 0 y gastos, y no con `free` = 0 sin gastos. Nunca sale «Gastaste ₡0».
   - M52 falla con 0 filas (100 % contra 0 %). La barra llena «siempre que la fila sale» es la letra de R9 (pro-reglas l. 178). Con `debt` = lo pagado, es la misma cuenta.
   - M27 falla con ₡200,000 de ahorro (₡70,000 contra −₡30,000) y no se ve sin ahorro. M30 falla con la deuda del 15.
   - K5 dice bien lo de las filas sin pagar (`amount + part` = la parte), lo del pago de más (₡100,000 sin el campo, ₡80,000 / ₡20,000 con él), lo de la cubierta y lo de la deuda quitada con dos pagos.
   - Con `free` = 0, arriba dice «Lo que te queda» y ₡0: `mn_short` sale solo con `free < 0` (`:2011`, `:2029`).

## Cómo llegué aquí

- **Supuse** que «pagar no mueve las cajitas» es la meta de R10, y que la línea de `dA` = 0 es un caso que nadie probó contra esa meta. Lo leo así porque las dos están en la misma regla y R10 no da ninguna razón para la excepción. Puede haber una razón que no está escrita.
- **Pesé más** las corridas por la hoja de pago real que mi modelo: el hallazgo 1 sale de `monthParts()` y `monthPayments()` de la app después de `payConfirm`. Las cajitas no existen todavía; `q1` y `q2` salen de la fórmula de N6 con esos números.
- **Dudas:**
  - Probé dos casos de «pagar la última». No probé pagar la última con más de lo que pide el plan: ahí `free` cambia y algo tiene que moverse; con las filas cae en la quincena en que vence esa deuda.
  - Con las filas, un pago hecho el día de pago del mes anterior (estado 4: 30 set) igual pesa en la segunda quincena de octubre, porque las filas son del mes del calendario. Pasa con las dos reglas; no lo cuento como hallazgo.
  - M17 lo medí solo en octubre de 2026 con día de pago 30. Costa Rica no cambia de hora; con cambio de hora los números serían otros.
  - El cambio de reloj de M17 es un `Date` propio dentro de la página, no el reloj de Playwright. Probé el 20 a las 12:00 y 12:01 y el 29: dan lo esperado.
  - Para restaurar no usé la hoja de Ajustes: el archivo entra por el campo `#restoreFile`, que está siempre en la página (`:642`), y el «Sí» es el botón real de la pregunta.
- **Sesgos:** tiendo a querer reglas sin excepciones; eso empuja mi recomendación. El hallazgo 1 contradice una elección de App que salió de mi propio pedido de la v3, y eso puede hacer que lo infle o que lo achique. Lo dejé en «conviene arreglar» con los números para que lo decida quien decide.

## Fuentes

Todo es del repo y de corridas propias; no consulté nada externo.
- `docs/investigacion/2026-10-20/v770/spec-v770-borrador.md`, `m29.py` y `ej.py` @ 38b771e (App). Borrador sin aprobar: fuente de lo que se propone, no de lo que vale.
- `docs/propuestas/2026-10-15-pro-reglas.md` @ f3cc49b, igual en 38b771e (md5 65b6438f4db16413bf34f03fefc12859). Sus cuentas de R10 dicen «propuesta, falta el sí de Wilmer».
- `app/index.html` de `proto/v764` @ f4a47a6: es lo que corre en beta-prueba; es la fuente de verdad del comportamiento de hoy.
- Corridas: `sondas_v4.py`, `casos_fijos_v4.py` y `m29.py` con sus tres copias mutadas (`v4/salidas/`). Mi modelo (`modelo770.py`, de la v3) sale de pro-reglas §3. Su límite: lo escribí yo, y en esta ronda solo confirmé con la app la parte de M17 y la del hallazgo 1.
