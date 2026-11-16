# Reglas chicas: K004, K017, K025

Investigación del 9 nov 2026 sobre la v7.112 (rama proto/v7112, copia extraída). Solo lectura y reproducciones cortas. No se construyó nada.

## Resumen

| Fila | Decisión | ¿Wil? | ¿Bloquea la beta? | Tamaño |
|---|---|---|---|---|
| K004 | Pregunta para Wil: regla más angosta o dejarla como está. Recomiendo la angosta. | Sí: cambia algo aprobado | No | S |
| K017 | Cerrar como hecha. Wil ya la decidió (24 A) y está construida. | No | No | nada |
| K025 | Cerrar como está. Wil eligió «sin unos» (1 A); medido sin desbordes. | No | No | nada |

## K004 · «Ya lo pagué» otra vez (6t.6)

**Hechos**
- Spec, línea 3581: 6t.6 «DECIDIDO C». Wil, hilo de App, 28 oct 15:03:51Z: «las recomendadas me parecen» (1A 2A 3C 4A).
- Regla del spec: gasto de cada año, sin «Pagado ✓», fuera de la gracia, y `yrCubre(y) === yrNextYear(y) − 1`.
- El mismo 6t.6 dice lo que cuesta: quien paga a tiempo el del año siguiente ve la pregunta una vez. Y dice: una regla más angosta «no se hace sin su sí».
- Código, `app/index.html` línea 4352 (`case 'yearly-paid'`): la condición es la misma del spec. **No es un error contra el spec.**
- Tampoco es una regla de cálculo: ninguna cifra cambia. Solo cambia cuándo sale una pregunta. Pero toca algo que Wil aprobó.
- No encontré respuesta de Wil a la regla angosta en PENDIENTES.md ni en DECISIONES.md.

**Reproducción (v7.112, reloj fijo, 390 px)** · Riteve, mes 9, ₡14,500, pagado el 15 set 2026:
- Hasta el 30 nov 2026: «Pagado ✓», no ofrece el botón.
- 1 dic 2026, 15 mar, 31 jul, 1 ago, 20 ago, 10 set y 30 set 2027: tocar «Ya lo pagué» abre «Ya anotaste el de set. 2026 el 15 de setiembre de 2026. ¿Es otro pago?».
- 1 oct 2027: sale la pregunta de la gracia («¿De cuál setiembre es este pago?»), como siempre.
- Igual con el pago anotado el 28 oct 2026.
- La prueba de la suite `pruebas/v7703/t01-sale.py` pasa en mi copia (`"fallan": []`).

**Regla exacta que propongo**
La pregunta sale solo si además faltan 2 meses o más para el mes del gasto: `yrMonthsLeft(y) >= 2`.
En el mes del gasto y en el mes anterior, «Ya lo pagué» guarda directo, como antes de la v7.70.3.
Ejemplo, Riteve de setiembre: pregunta del 1 dic al 31 jul; del 1 ago al 30 set guarda sin preguntar; desde el 1 oct, la gracia igual que hoy.

**Pregunta para Wil**
«Quien paga a tiempo el gasto del año siguiente ve "¿Es otro pago?" una vez. ¿La angostamos?»
- **Preguntar solo si faltan 2 meses o más** (recomendada): el que paga a tiempo no ve la pregunta. Un toque sin querer en esos dos meses se guarda sin preguntar.
- **Dejarla como está**: un toque de más por año por cada gasto del año. Cero trabajo.

**Por qué no bloquea la beta:** por el código, el primer caso real de «pagar a tiempo el del año siguiente» llega cerca de agosto de 2027 (razonado con el código; no lo corrí mes por mes para todos los meses).

**Trabajo que falta si dice que sí:** nota en el spec 6t.6, una condición en la línea 4352, cambiar dos casos de `t01-sale.py` (20 ago y 30 set 2027), prueba nueva, subir el caché.

**Prueba que puede fallar:** con pago del 15 set 2026, el 20 ago y el 10 set 2027 «Ya lo pagué» no abre la pregunta y guarda `paid` con la fecha de hoy; el 1 dic 2026 y el 31 jul 2027 sí la abre. Falla con la v7.112 (hoy la pregunta sale en las cuatro fechas).

**Riesgo:** bajo. No toca montos. Lo que se pierde: la protección contra el doble toque en esos dos meses.

## K017 · 66-Q9, fila «A {nombre}» con ₡0

**Hechos**
- Spec, línea 2833: 66-Q9 quedó como punto abierto para Wil.
- Spec, línea 2974 y DECISIONES.md línea 192 (PRO-CAJ): Wil, 20 oct 18:57:34Z, hilo de App: «Cajitas: todo lo recomendado, salvo 2 B · 6 B · 8 B». Queda 24 A.
- Spec 6q.8, línea 3162: «24 A. La sugerencia del aguinaldo no lleva la fila «A {name}» cuando da ₡0 (cierra 66-Q9).»
- Código, `app/index.html` línea 2694: la fila solo sale con `p.tg&&p.toDebt>0` (comentario «v7.70 · spec 6q.8 24 A»).
- Prueba que ya existe: `pruebas/v770/t70-c04.py`, líneas 101–104 (`ok_24a`).

**Reproducción (v7.112, 5 dic 2026, aguinaldo ₡100,000)**
- Deuda de ₡0.40 sin pago: dos filas, «A tu ahorro ₡0» y «Para vos ₡100,000». No sale «A Tarjeta».
- Control, deuda de ₡250,000: «A Tarjeta ₡70,000» y «Para vos ₡30,000».
- Sin deudas: dos filas.

**Decisión:** cerrar K017 como hecha. La fila de PENDIENTES quedó vieja: la pregunta ya tiene la palabra de Wil y el código la cumple.

## K025 · 66-Q10, número de la cajita «Por día»

**Hechos**
- Spec, línea 2834: 66-Q10 abierto; opciones «dejarlo así» o «Por día sin unos en el número».
- La misma tanda de Wil (20 oct 18:57:34Z) deja 1 A. Spec 6q.8: «1 A · Sin «unos». La cajita «Por día» dice «₡1,300»» (la hoja sigue con «unos»).
- Código, línea 2637: la cajita `mnDay` usa `money(dy)`, sin «unos». El caso «unos {monto} no cabe» ya no existe en la cajita.
- Código, línea 2254: `fitCajitas` baja el número a 18 px y después a 16 px si no cabe.

**Medido (v7.112, letra Inter, ES y EN iguales)**

| Ancho | Hasta 7 cifras (₡1,277,400) | 8 cifras (₡12,890,300) |
|---|---|---|
| 320 px | 22 px, cajitas en columna | 22 px |
| 360 px | 22 px (sobran 2.7 px) | 18 px |
| 390 px | 22 px (sobran 11.7 px) | 18 px |
| 440 px | 22 px | 22 px |

Nada se sale del número, de la cajita ni de la página. Siempre un renglón. 8 cifras por día es un salario de cientos de millones: no es un caso de la beta.

**Decisión:** cerrar K025 como está, sin pregunta ni foto. Wil ya eligió la opción que quita el problema, y lo que queda (bajar a 18 px con montos enormes) es la regla de cajitas que ya está en el spec.

**Prueba que puede fallar (ya existen):** `t70-c04.py` (1 A: la cajita no dice «unos») y `pruebas/v763/p15.py` (fitCajitas).

## Lo que no pude comprobar

- **No comprobado en iPhone** (letra SF Pro): los anchos de K025 son de Chromium con Inter.
- **No comprobado con la letra angosta** (`letra-angosta.conf`): no la corrí.
- **No comprobado el paso a 16 px** de `fitCajitas`: ningún monto de la prueba lo alcanzó.
- **No comprobado el handoff** `docs/handoff/2026-10-28-app.md` (fuente de K004): no está en la copia extraída. Usé el spec 6t.6, que dice lo mismo.
- **No corrí `t70-c04.py`**: comprobé 24 A y 1 A con mi reproducción, no con la prueba de la suite.
- El Chromium de la ruta dada (1194) no está en este contenedor; corrí con el 1243.
- Las fotos de K004 y K017 quedaron medio tapadas por el aviso «Logro nuevo». La evidencia son las lecturas de pantalla, no la foto.
- Un error de consola «404» sale solo en la primera página de cada corrida. No lo investigué; no viene de estas reglas.

## Observación aparte (no es de estas filas)

Con deuda de ₡0.40, la sugerencia del aguinaldo muestra «A tu ahorro ₡0». 24 A solo esconde la fila de la deuda. No revisé si el spec quiere esa fila en ₡0.

## Dónde está la evidencia

- Script: `/tmp/claude-0/-home-user-Homecoming/a02603ff-a987-5b56-95c5-06ea1567f101/scratchpad/tmp-reglas-chicas/repro/repro.py`
- Medidas de K025: misma carpeta, `k025.json`
- Fotos: `/tmp/claude-0/-home-user-Homecoming/a02603ff-a987-5b56-95c5-06ea1567f101/scratchpad/tmp-reglas-chicas/fotos/` (`k025-{seis,siete,ocho}_cifras-{320,390,440}.png`, `k004-a-tiempo-10set2027-390.png`, `k017-deuda-0-40-390.png`)
