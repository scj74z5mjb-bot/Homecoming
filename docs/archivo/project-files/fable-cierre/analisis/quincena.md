# Grupo «quincena» · P118, K001, K040

9 nov 2026 · sobre la v7.112 (rama proto/v7112, copia extraída). Solo lectura: no se tocó código, spec ni pruebas.

## Resumen

| Fila | Decisión | ¿Wil? | ¿Bloquea la beta? | Tamaño |
|---|---|---|---|---|
| P118 | Lo que sobra del 1 al 15 pasa a la segunda: desde el 16 la cajita es igual a «Lo que te queda» | Sí: regla de cálculo y cambia lo que eligió el 3 y el 4 nov | No | M |
| K001 | El «no alcanza» falso ya no sale; lo que queda lo arregla P118. Se cierra con P118 y una prueba | No (ya contestó el 1 nov) | No | S |
| K040 | No es error de cuenta: es la regla escrita. Dejarlo así y fijarlo con una prueba | Sí: descartar pide su palabra | No | S |

## Hechos (con fuente)

Rutas: `SPEC` = `v7112/docs/HOMECOMING-v7-SPEC.md`; `APP` = `v7112/app/index.html`; `REPRO` = mi corrida, abajo.

1. La cajita hoy: del 1 al 15 `q1' + mín(0, q2')`; del 16 en adelante `q2' + mín(0, q1')`. Lo que sobra no pasa. `APP:2579`.
2. Wil lo eligió el 3 nov 14:29:15Z, tarjeta «¿Qué dice la cajita de la quincena si la primera quedó corta?», opción «A · Arrastra lo que faltó». El spec lo escribe así: «Solo se arrastra lo que faltó; lo que sobró en la primera no se suma.» `SPEC:4885` (6an.4).
3. El 4 nov 00:46:23Z eligió «A · Sí, igual que del 16» para el 1 al 15. El spec: «Lo que sobra en una quincena no se suma a la otra en ninguna de las dos mitades.» `SPEC:4895` (6an.5, punto 2).
4. `q1' + q2'` siempre da «Lo que te queda» (`leftNow()`). `SPEC:4182` (6ad.2); el revisor lo comprobó en 275 estados. `/mnt/project-files/revision/p118-revisor-2026-11-07.md`.
5. P118 base (₡600,000 del 1 al 15, ₡400,000 después, lo básico ₡700,000, ahorro ₡100,000), día 20: arriba «Lo que te queda ₡200,000», cajita «−₡50,000 te falta». Día 10: «₡200,000 te queda». `REPRO` casos `p118_6040_20` y `p118_6040_10`. Igual a `/mnt/project-files/app/p118-quincena/tablas.md`.
6. La regla vieja de K001 (N7: comparar cada mitad con la mitad de lo básico) ya no existe. Wil, tarjeta 1 nov 00:17:46Z: «Sí, que sumen siempre igual». `SPEC:4182`. La fila K001 decía «Cambia N7: necesita pregunta a Wil»; esa pregunta ya se contestó.
7. K001, el caso original de la Revisión 3 (₡1,300,000; ₡650,000 del 1 al 15; lo básico ₡800,000 en grupos; deuda ₡200,000 que vence el 20; ahorro ₡50,000; alquiler ₡380,000 el 30): el día 30 la cajita dice «₡0 te queda», sin frase de «no alcanza»; arriba ₡250,000. `REPRO` `k001_original_pago30_30`. Antes decía «no alcanza por ₡190,000»: `/mnt/project-files/revision/v780-revision-presupuesto-pro-2026-10-28.md:81`.
8. K001, variante segunda mitad (₡500,000 y ₡500,000; lo básico ₡600,000; deuda ₡200,000 el 20; ahorro ₡100,000), día 20: arriba ₡100,000, cajita «−₡100,000 te falta». Con la opción recomendada daría ₡100,000. `REPRO` `k001_deuda_el_20_dia20`.
9. K001, variante primera mitad (₡300,000 y ₡700,000; lo básico ₡700,000; ahorro ₡100,000), día 10: arriba ₡200,000, cajita «−₡50,000 te falta», frase «Pasá ₡50,000 de la otra quincena.» La opción recomendada no lo cambia. `REPRO` `k001_3070_dia10`. Es lo que Wil aprobó el 4 nov (hecho 3).
10. K040 (día de pago 30; «Ya pagué» ₡300,000 el 31 oct que deja la única deuda en ₡0; ₡500,000 del 1 al 15; lo básico ₡400,000):
    - 31 oct: el pago está en la caja «Del 1 al 15» (Sale −₡500,000).
    - 2 nov: pasó a «Del 16 al fin de mes» (Sale −₡500,000, Queda ₡0). Cajita «₡300,000 te queda» = arriba.
    - 20 y 29 nov: arriba ₡300,000, cajita «₡0 te queda».
    - 30 nov (día de pago): el pago ya no cuenta; arriba ₡600,000.
    `REPRO` casos `k040_*`. Sin errores de consola.
11. Por qué pasa K040: sin deudas con saldo, la parte de deudas es lo pagado desde el último día de pago (`APP:2066`; regla escrita en `SPEC:1001`, «Corte del período»). La caja del 1 al 15 solo toma filas de «Pagos de este mes» del mes de calendario (`APP:2444–2451`); en noviembre no hay fila, así que todo cae en la segunda. Las dos cajas siguen sumando «Lo que te queda».
12. K040 con otra deuda con saldo: el pago del 31 oct no se resta en noviembre (arriba ₡550,000). `REPRO` `k040_con_deuda_viva_11-20`. Es la regla de `SPEC:984`.
13. Pruebas que escriben la regla que cambia: `pruebas/v795/an4.py:64,70,98,100,207` (`_lo_que_sobro_no_se_suma`) y `pruebas/v797/an5.py:12,47`.

`REPRO`: `/tmp/claude-0/-home-user-Homecoming/a02603ff-a987-5b56-95c5-06ea1567f101/scratchpad/tmp-quincena/repro.py` → `repro.json`. La app v7.112 en Chromium 1243, 390×844, reloj fijo 10:00 de Costa Rica, 20 casos, 0 errores de consola. Lee `#pfQNow`, `#moneyCard`, `#untilCard`, `#pfQB1`, `#pfQB2` y la frase de la hoja.

## P118 · decisión: lo que sobra pasa a la segunda (L)

**Regla exacta.** Del 16 en adelante la cajita muestra `leftNow()`, la misma expresión de «Lo que te queda» (= `q1' + q2'`). Del 1 al 15 no cambia: `q1' + mín(0, q2')`. «te falta» o «te queda» según el signo, como hoy. La hoja, la frase, Hoy y el recibo no cambian.

**Qué cambia cada opción de lo que Wil eligió:**
- **Lo que sobra pasa:** solo el segundo guion de 6an.4 punto 1 y 6an.5 punto 2, y solo del 16 en adelante. «Arrastra lo que faltó» queda igual. Sin texto nuevo.
- **Repartir según el salario:** cambia las dos mitades. Saca un número que no está en ninguna otra pantalla (₡80,000 el día 20) y puede decir «te falta» con la plata en la mano (−₡30,000 el día 10 con ₡150,000 gastados). Obliga a rehacer la hoja.
- **Mismo número, otra frase:** no cambia la cuenta. Agrega un texto nuevo en español e inglés. El «−₡50,000» sigue ahí.

**Por qué.** Lo que sobró del 1 al 15 ya lo tiene la persona. Hoy, en 25 de 120 casos al azar desde el 16, la cajita dice «te falta» con el mes alcanzando (`/mnt/project-files/app/p118-quincena/barrido.json`).

**Lo malo.** Desde el 16 la cajita repite el número de arriba. Y afuera diría «del 16 al fin de mes ₡200,000» mientras la caja de adentro dice «Queda −₡50,000» con la frase «Pasá ₡50,000 de la otra quincena». Ya pasa hoy cuando se arrastra lo que faltó; no es nuevo, pero se va a ver más.

**Necesita a Wil:** sí. Es regla de cálculo y cambia algo que él aprobó. No encontré respuesta suya en PENDIENTES, DECISIONES ni avisos.

**Pregunta para Wil:** «Te pagan ₡600,000 del 1 al 15 y ₡400,000 después. El día 20 arriba dice "Lo que te queda ₡200,000" y la cajita "−₡50,000 te falta". ¿Qué dice la cajita desde el 16?»
- **Lo que sobró pasa a la segunda (recomendada):** dice «₡200,000 te queda». Sin texto nuevo. Cambia lo del 3 nov solo desde el 16.
- **Repartir según el salario:** dice «₡80,000 te queda». Número que no sale en otra pantalla; hay que rehacer la hoja.
- **Mismo número, otra frase:** sigue «−₡50,000» con «la otra quincena lo cubre». Texto nuevo.
- **Dejarlo como está:** sigue «−₡50,000 te falta».

**Trabajo que falta:** spec primero (6an.4 y 6an.5); una expresión en `pfMonthExtra()`; referencia independiente; reescribir `v795/an4.py` y `v797/an5.py`; correr y revisar las otras que leen la cajita (`v780/_v780.py`, `v780/c10-quincena.py`, `v787/_g787.py`, `v787/gratis.py`, `v787/medianoche.py`, `v770/t70-c01.py`, `v770/t70-c05.py`, `v793/pagodemas.py`, `v7109test.py`, `v7821/_k.py`, `v7702/_v7702.py`, `v7703/_v7703.py`); Revisión; subir el caché.

**Prueba que puede fallar:** día 20 del caso base: la cajita dice «₡200,000 te queda», igual a arriba (con la v7.112 falla: «−₡50,000 te falta»). Guardas: día 10 con ₡300,000 y ₡700,000 sigue «−₡50,000 te falta»; día 16 con `q1'` −₡310,000 y `q2'` ₡280,000 sigue «−₡30,000 te falta»; el 15 y el 16 a medianoche.

## K001 · decisión: se cierra con P118 y una prueba

- El «no alcanza» falso del caso original ya no sale (hecho 7). Lo arregló la decisión del 1 nov (hecho 6).
- Lo que queda es la segunda mitad con un pago grande (hecho 8): es P118. La opción recomendada lo arregla. No empeora ningún caso que corrí.
- La primera mitad con salario desigual (hecho 9) no cambia: es la regla que Wil aprobó el 4 nov. La causa es que lo básico se parte a la mitad (N6, `SPEC:3050`). Arreglarlo pediría preguntar en cuál quincena se paga el alquiler: dato y texto nuevos. No lo propongo.
- **Necesita a Wil:** no, más allá de la pregunta de P118. Si Wil no elige «lo que sobra pasa», el hecho 8 sigue y K001 vuelve a abrirse.
- **Trabajo que falta:** agregar el caso `alquiler_el_30` a nivel de quincena (hoy `pruebas/v780/c03-fijos.py:108–114` solo mira la tarjeta).
- **Prueba que puede fallar:** caso original, día 30: sin frase de «no alcanza» y cajita igual a arriba (₡250,000); variante del hecho 8, día 20: «₡100,000 te queda». Las dos fallan con la v7.112 (₡0 y −₡100,000).

## K040 · decisión: no es error de cuenta; dejarlo así y fijarlo

- Confirmado corriendo la app (hecho 10) y en el código (hecho 11). El mes cuadra y las cajas suman. Es la regla escrita.
- Es angosto: sin deudas con saldo, quincena encendida y un pago entre el día de pago y el fin de mes. Dura hasta el siguiente día de pago.
- Lo único raro afuera es del 16 en adelante: cajita «₡0 te queda» con ₡300,000 arriba. Eso es P118; con la opción recomendada dice ₡300,000. Adentro queda la segunda caja con «Sale −₡500,000».
- Mover el pago a la primera caja sería peor del 1 al 15: la cajita diría «₡0 te queda» con ₡300,000 arriba (cuenta a mano, no corrida).
- **Necesita a Wil:** sí, porque descartar pide su palabra. Cabe en una línea junto a P118.
- **Pregunta para Wil:** «Con día de pago 30, un pago del 31 oct sale en noviembre dentro de la caja "Del 16 al fin de mes". Las sumas cuadran. ¿Lo dejamos así?»
  - **Dejarlo así (recomendada):** sin cambio de regla; se agrega una prueba que lo fija.
  - **Pasarlo a la primera caja:** regla nueva; del 1 al 15 la cajita diría ₡0 con ₡300,000 arriba.
- **Prueba que puede fallar:** el caso del hecho 10 en 31 oct, 2, 20 y 30 nov: caja 1 + caja 2 = «Lo que te queda»; el pago sale en una sola caja; el 30 nov ya no cuenta.

## Lo que no pude comprobar

- No comprobado en iPhone ni en inglés.
- No corrí ninguna prueba del repo contra la opción recomendada: no construí nada. La lista de pruebas a tocar sale de leerlas y de la revisión del 7 nov.
- Los números de «con la opción recomendada» salen de sumar `q1' + q2'` leídos de la app, no de una app cambiada.
- La maqueta y las tablas de P118 se hicieron sobre la v7.111 a 440×956; yo repetí dos casos en la v7.112 a 390×844 y dan igual.
- El Chromium de la tarea (1194) no está en este contenedor; usé el 1243. Playwright no estaba instalado: lo puse solo en mi carpeta temporal.
- No busqué en la carpeta compartida entera si Wil ya contestó P118; solo en PENDIENTES, DECISIONES y avisos.
- El hecho 12 (el mismo pago se resta o no según haya otra deuda con saldo) es regla escrita, pero no revisé si alguien ya lo levantó como fila aparte.
