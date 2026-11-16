# Verificación · grupo «quincena» (P118, K001, K040)

9 nov 2026 · sobre la v7.112 (copia extraída). Solo lectura. Informe verificado: `fable-cierre/analisis/quincena.md`.

## Veredicto corto

| Fila | ¿De acuerdo? | Lo que cambio |
|---|---|---|
| P118 | No del todo | L sigue siendo la recomendada, pero la pregunta a Wil esconde dos costos de L (abajo). |
| K001 | No | Cerrarla ya por la decisión del 1 nov, con una prueba que no dependa de L. |
| K040 | Sí | Falta una pieza del mismo hallazgo: «Pagadas este mes» con un pago de octubre. |

## Cómo comprobé

- Mi cuenta: `scratchpad/tmp-verif-quincena/modelo_propio.py`, escrita desde el spec (N6, 6ad.2 con nota E, 6an.4, 6an.5, «Corte del período»), sin el código ni el modelo del investigador.
- La app: `correr_app.py` → `app.json`. v7.112 copiada, Chromium 1243, 390×844, reloj fijo 10:00 CR, 7 casos, 0 errores de consola.
- La app y mi cuenta coinciden en los 7 casos: la cajita, «Lo que te queda», la caja 2 de la hoja y «Pasá…».

| Caso | Arriba | Cajita hoy | L | M | Caja 2 de la hoja |
|---|---|---|---|---|---|
| 60/40, día 20 | ₡200,000 | −₡50,000 | ₡200,000 | ₡80,000 | −₡50,000 |
| 50/50, día 20 | ₡200,000 | ₡50,000 | ₡200,000 | ₡100,000 | ₡50,000 |
| 60/40, ₡150,000 en «Otros» el 18 | ₡50,000 | −₡200,000 | ₡50,000 | −₡70,000 | −₡200,000 |
| Borde: día 16, ₡300,000 en «Otros» el 15 | No alcanza por ₡100,000 | −₡100,000 | −₡100,000 | −₡100,000 | −₡50,000 |
| Borde: lo básico impar (₡700,001), día 20 | ₡199,999 | −₡50,001 | ₡199,999 | ₡80,000 | −₡50,001 |
| K040, 20 nov | ₡300,000 | ₡0 | ₡300,000 | ₡150,000 | ₡0 |
| K001 original, pago el 1, día 30 | ₡250,000 | ₡0 | ₡250,000 | ₡125,000 | ₡0 |

- K001 con la N7 vieja (antes de 6ad.2): mi cuenta da −₡190,000 en la segunda mitad, igual que la Revisión 3.

## P118

- Lo que Wil decidió el 3 nov (14:29:15Z, «A · Arrastra lo que faltó», spec 6an.4, línea 4888): «Solo se arrastra lo que faltó; lo que sobró en la primera no se suma.»
- El 4 nov (6an.5, línea 4898): «Lo que sobra en una quincena no se suma a la otra en ninguna de las dos mitades.»
- Origen de la fila: Wil, «2c», 6 nov 14:57:29Z (spec 6bz.7, línea 5486): la quincena desigual «va en otra tanda, con su propia regla». El informe no lo cita.
- Qué cambia cada opción: **L**, «lo que sobró no se suma», solo del 16 en adelante; **M**, las dos mitades y la hoja (N6); **R**, nada de la cuenta, pero agrega texto nuevo.
- **Dos costos de L que la pregunta no dice:**
  1. L cambia el número también con quincenas iguales. Con 50/50, el día 20 pasa de ₡50,000 a ₡200,000. La pregunta solo muestra 60/40.
  2. Hoy, con 50/50, la cajita y la caja «Del 16 al fin de mes» de la hoja dicen lo mismo (₡50,000). Con L dirían ₡200,000 y ₡50,000.
     - Con L, desde el 16, no coinciden siempre que la primera quincena tenga sobrante.
     - No es «se verá más»: es casi siempre. Choca con «ningún número difiere entre pantallas».
- **El spec que hay que tocar es más que 6an.4 punto 1 y 6an.5 punto 2.** También 6an.3 (línea 4880: «el 20: … la caja de la segunda»), 6an.4 punto 1, cuarto guion (4890: «dan números distintos» solo con la primera corta) y 6an.4 punto 3 (4893: «con `q1'` ≥ 0 da `q2'`»).
- Pruebas: falta en la lista `pruebas/v7112/k065_tu_mes.py`, que lee `#pfQNow` aunque solo compara la hoja. En `an4.py` cambian de esperado `d20_primera_sobra` y `d20_sobra_y_corta`. La prueba propuesta (día 20, cajita = arriba) sí falla con la v7.112.
- Ojo: con L, que la cajita sea igual a arriba no puede fallar, porque es el mismo número por definición (lo dijo la revisión del 7 nov). La prueba que de verdad cuida es la guarda del 1 al 15.

## K001

- Lo confirmo: el «no alcanza» falso venía de la N7 vieja (`Gh`, comparar con la mitad de lo básico). Wil la reemplazó el 1 nov 00:17:46Z, «Sí, que sumen siempre igual» (6ad.2, línea 4193).
- En la v7.112: el día 30, sin frase, la cajita da ₡0 y arriba ₡250,000.
- **No estoy de acuerdo en atarla a P118.** La prueba propuesta pide que la cajita sea igual a arriba (₡250,000). Eso solo pasa si Wil elige L. Si elige R o dejarlo, la fila «se reabre» por una regla que no es la suya.
- La variante de la deuda que vence el 20 es P118, no K001: ahí no hay un gasto grande anotado.
- **Decisión:** cerrar K001 ya, como resuelta por 6ad.2. Prueba:
  - el caso `alquiler_el_30` el día 30, con pago el 1 y el 30: caja 1 + caja 2 = arriba (₡250,000) y sin «no alcanza»;
  - el alquiler anotado el 3, día 10: cajita ₡175,000.
  - Las dos fallan si se vuelve a restar `Gh`: dan ₡60,000 y ₡125,000.
- Corrección: el 30/70 del día 10 («−₡50,000 te falta») no es la regla del 4 nov. 6an.5 dice «Con `q2'` ≥ 0 el número sigue siendo `q1'`, como antes». Es 6an.1 (3 nov) más N6 (lo básico mitad y mitad).

## K040

- Lo confirmo en el código y en la app: no es un error de cuenta. Sin deudas con saldo, la parte de deudas es lo pagado desde el día de pago. `dA` solo toma filas del mes de calendario (N6). Por eso el pago cae entero en la caja 2. Caja 1 + caja 2 = arriba.
- Un argumento más para dejarlo: el pago del 31 oct salió de la plata del 30, y esa plata es la de «16 al fin de mes». La caja 2 es defendible.
- Con L, afuera ya no se ve nada raro. Sin L, del 16 al 29 nov la cajita dice ₡0 con ₡300,000 arriba.
- **Falta, del mismo hallazgo (P059 D1):** el 20 nov, «Tu mes» dice «Tus deudas · Pagadas este mes ✓ −₡300,000» y, al tocarla, la hoja dice «31 de octubre». Es la regla escrita (spec, línea 985), pero el rótulo contradice la fecha. No hay fila aparte: va en la misma pregunta a Wil o como fila nueva.
- La prueba propuesta sirve: falla si el pago se pierde, se duplica o se mueve.

## Hechos

- Comprobados: 13 de 14.
- Las citas de las líneas 4885, 4895 y 4182 están 3 a 11 líneas más abajo (4888, 4898 y 4193).
- «Antes decía no alcanza por ₡190,000» salió de un modelo de la Revisión 3, no de la app.
- El barrido (25 y 70 de 120) se corrió sobre la v7.111.

## Lo que no comprobé

- Ni el iPhone, ni el inglés.
- No leí el chat del proyecto después del 8 nov 01:00Z, cuando estaba puesta la pregunta de P118. No sé si Wil contestó.
- No construí L. Sus números salen de mi cuenta.
