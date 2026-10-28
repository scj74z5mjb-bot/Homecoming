# v7704 · prueba independiente de 6t.8 (v7.70.4): cerrar «¿Pagaste todo?» sin elegir guarda «No, me falta pagar»

Escrita desde el texto de 6t.8 (y de 6t.4 para la pregunta y «Después de «Sí» o «No»») por alguien que no construye (regla 12), sin ver
el código ni la prueba de quien construye la v7.70.4. Reusa los ayudantes de `pruebas/v7702/_v7702.py` (estado de base, modelo de «Tu mes»,
lectura de Tu plata, corredor) y el `pagar` de `pruebas/v7702/t11-pagaste-todo.py` (llegar a «Ya pagué», escribir el monto, «Anotar el pago»).

Corre desde `pruebas/`:

```
export CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome MOTORES=chromium MOTOR=chromium
python v7704test.py ../app            # o APP=carpeta; sin nada: ../app
SOLO=t05 python v7704test.py ../app   # uno o varios (coma); también python v7704/t05-dos-cierres.py ../app
```

Imprime un JSON por caso y al final `{"resumen": "v7704test", "fallan": [...]}` (el corredor de v7702: el assert va solo al final, después
del resumen). Claves: `ok_*` deben ser verdaderas; `ok_control_*` muestran que el caso llega a donde mide (la pregunta salió, no se había
guardado nada, el «No» de referencia funcionó); `info_*` solo se leen; `errores*` vacíos (consola y página).
Reloj fijo: miércoles 28 oct 2026, 10:00 de Costa Rica. 390 × 844, español, dedo (has_touch), movimiento reducido.

## Escenarios (`_v7704.py`, `ESC`)

- **tarjeta**: una sola tarjeta al 0 %, Tarjeta T, saldo ₡1,000,000, mín. ₡20,000, el 20; pago al mes ₡100,000 (es toda su parte).
  «Ya pagué» desde la tarjeta de Hoy, ₡50,000 → «¿Pagaste todo lo de Tarjeta T este mes?». Abierta desde una tarjeta: después de «No» no
  queda ninguna hoja (6t.4).
- **pagos**: las tres deudas de v7702 t11 (partes ₡30,000 / ₡45,000 / ₡25,000); Tarjeta B por ₡20,000 desde «Pagos de este mes» → la
  pregunta. Después de «No» se vuelve a «Pagos de este mes», ya al día («Faltan ₡25,000»).

## Qué es «lo mismo que «No»» (cómo se compara)

Para cada escenario se corre una vez «No, me falta pagar» en una página aparte, con el mismo estado y el mismo reloj, en la MISMA app
(`referencia_no`). Después de cada cierre se pide:

- UN pago guardado, igual registro por registro (sin el `id`, que es al azar) al que guardó «No»; y además el de 6t.4 escrito a mano:
  deuda, fecha de hoy, el total escrito, sin `extra` y **sin `all`**; el saldo bajó el monto una sola vez;
- el aviso de las horas (`#toast` empieza con `pay_toast`) e igual, letra por letra, al de «No»;
- la pregunta no queda en pantalla (ni su título ni sus botones visibles), ni el formulario de «Ya pagué»;
- tarjeta: ninguna hoja abierta y el fondo cerrado; pagos: «Pagos de este mes» abierta, con el mismo título y la misma fila de la deuda que
  con «No» («Faltan ₡25,000»);
- «Tu mes» como el modelo de v7702 con ese pago sin marca (la deuda queda pendiente: «Pagado ✓» y «Por pagar», lo que te queda ₡362,500),
  y Hoy y el número de arriba de Tu plata iguales que con «No»;
- «Deshacer el último pago» (Progreso, con su confirmación) lo quita: nada guardado, el saldo de antes y «Tu mes» como al empezar.
  (La v7.70.3 no tiene un «Deshacer» en el aviso: `toast()` solo pone texto. El Deshacer de la app es la fila de Progreso.)

## Qué mide cada caso

| Caso | Qué mide | v7.70.3 |
|---|---|---|
| t01-afuera | un toque en `#shade` (tarjeta y pagos): todo lo de arriba | **falla**: no guarda nada, sin aviso, «Tu mes» sigue con «Por pagar −₡100,000», no hay qué deshacer |
| t02-arrastrar | un dedo de verdad (CDP `Input.dispatchTouchEvent`) que baja 260 px desde la manija de `#sheet` (tarjeta y pagos); control c: un arrastre de 40 px no cierra, no guarda, y después «No» guarda uno | **falla** a y b (igual que t01); el control c pasa |
| t03-atras | `history.back()` (lo que dispara el gesto o el botón atrás) en tarjeta y pagos; además sigue en la app | **falla** (igual que t01) |
| t04-escape | la tecla Escape en tarjeta y pagos | **falla** (igual que t01) |
| t05-dos-cierres | dos cosas seguidas sin esperar: a afuera+Escape, b afuera+atrás (pagos), c afuera+atrás (tarjeta; atrás saca de la app a la página de antes: solo se mide lo guardado), d dos toques afuera (pagos), e Escape y enseguida «No» (el botón que estaba), f «No»+Escape, g «No»+afuera (pagos), h «No»+arrastre: siempre UN pago igual al de «No» | **falla** a, b, c, d (cero pagos); pasan e, f, g y h (ver abajo) |
| t06-si-no | controles: «Sí» (un pago con `all: 1`, saldo, aviso, sin hojas), «No» en tarjeta y en pagos (la misma revisión que los cierres), «Sí»+Escape (sigue un pago con `all: 1`), cerrar el formulario de «Ya pagué» antes de «Anotar el pago» tocando afuera o con Escape (no guarda nada, sin aviso) | pasa |
| t07-quitada | con la pregunta abierta llega del otro teléfono el plan sin Tarjeta B (`shared()` sin la deuda → `okShared` → `applyShared` → `save(true)` → `render(true)`, lo que hace `syncNow`); después «No», «Sí», afuera, atrás, Escape o arrastrar: nada guardado, Tarjeta B no vuelve, las otras con su saldo, sin aviso de pago, la pregunta no queda | pasa |

## Qué falla con la v7.70.3 y por qué (corrida del 28 oct, `w7704t/app` = `w7703/app`, caché `homecoming-v7.70.3`)

`{"resumen": "v7704test", "fallan": ["t01-afuera", "t02-arrastrar", "t03-atras", "t04-escape", "t05-dos-cierres"]}`, sin errores de
consola. En t01–t04 fallan, en los dos escenarios, las mismas 11 claves: `un_pago_guardado`, `el_pago_de_6t4`, `sin_marca_all`,
`igual_que_con_no`, `saldo_bajo_una_vez`, `aviso_de_las_horas`, `aviso_igual_que_con_no`, `filas_como_6t` (y las dos de la pareja de
deudas), `deshacer_quita_el_pago`, y en pagos `pagos_al_dia_como_con_no`. Es el error que busca 6t.8: cerrar la pregunta sin elegir no
guarda el pago ni avisa. Todos los `ok_control_*` pasan (la pregunta sale, nada guardado antes, «No» de referencia bien).

Lo que se vio en la v7.70.3 y no dice 6t.8 punto 1: cerrar la pregunta **no vuelve** al formulario de «Ya pagué» con lo escrito. Abierta
desde la tarjeta, no queda ninguna hoja (la pregunta reemplaza a «Ya pagué»: el historial tiene un solo nivel, `hc_h` 1); desde «Pagos de
este mes», se vuelve a «Pagos de este mes» con la fila sin cambiar. Lo que escribió la persona se pierde. Por eso `la_pregunta_no_queda`,
`sin_formulario_de_ya_pague`, `ninguna_hoja_abierta` y `vuelve_a_pagos_de_este_mes` ya pasan con la v7.70.3: no separan versiones.

t05 e (Escape y enseguida «No») pasa con la v7.70.3: Escape cierra la hoja pero el botón «No» sigue en la página (`closeSheet` no borra el
contenido) y `payPend` sigue puesto, así que el toque guarda un pago. Con la v7.70.4 sirve para otra cosa: que el cierre gaste `payPend` y
el «No» de después no guarde un segundo pago. f, g y h («No» primero) pasan con las dos.

## Cómo se probó la prueba (que puede fallar y que puede pasar)

Con un guion que se pone antes de la página (`V7702_INIT=archivo.js`, el gancho de `_v7702.py`), sobre la v7.70.3:

- **maqueta de 6t.8**: envuelve `closeSheet`; si hay `payPend` y la pregunta está abierta, gasta `payPend` y llama
  `payCommit(..., false)` (lo mismo que «No»). Con ella **pasan los siete casos**: la prueba se puede cumplir.
- **mutante «marca»** (cerrar guarda con `all: 1`): fallan t01–t05 por `el_pago_de_6t4`, `sin_marca_all`, `igual_que_con_no`, «Tu mes» y
  `la_deuda_queda_pendiente`.
- **mutante «doble»** (cerrar guarda pero no gasta `payPend`): falla solo t05 e (`un_solo_pago`, `igual_que_con_no`,
  `saldo_bajo_una_vez`, «Tu mes»: dos pagos). En la maqueta, a, b y d no lo tumban porque el segundo cierre ya no encuentra la pregunta
  abierta; una construcción que deje la pregunta en pantalla un rato más sí caería en ellos.

Los guiones no están en el repo (son de prueba de la prueba): `scratchpad/v7704t-tmp/maqueta.js` y `mut-*.js`.

## Lo que no se prueba

- **El arrastre real del iPhone** (Safari): aquí es un dedo de Chromium por CDP. **No comprobado en iPhone.**
- **El gesto de atrás del iPhone** (deslizar desde el borde, instalada o en Safari): aquí es `history.back()`, que es lo que el gesto
  dispara en el navegador. **No comprobado en iPhone.**
- La app cerrada o recargada con la pregunta abierta (6t.8 punto 5: no guarda, a propósito): no se prueba.
- Inglés, noche y 320 px: 6t.8 no trae texto nuevo (punto 6); no se repiten aquí.
- La deuda quitada se simula llamando a `applyShared` como `syncNow`, sin servidor ni segundo teléfono.
- WebKit: corre solo con Chromium (`MOTORES=chromium`).
