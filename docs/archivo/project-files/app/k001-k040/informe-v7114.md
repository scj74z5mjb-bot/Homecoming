# K001 y K040 medidas en la v7.114 (beta-prueba b7c29897)

13 nov 2026, cuarta versión, después de tres vueltas de revisión independiente. Chromium 1243, reloj fijo a las 10:00 de Costa Rica, 440 px, de día, en español. No se tocó la app, los worktrees ni git.

## Veredicto

| Fila | ¿Sigue fallando en la v7.114? | Caso que lo muestra |
|---|---|---|
| K001 · el alquiler entero en una quincena, «no alcanza» falso | **No.** | El caso original (abajo): «Del 16 al fin de mes» da ₡0, sin frase, y las cajas suman ₡250,000, igual a «Lo que te queda». Con la regla vieja daba −₡190,000 y «Pasá ₡190,000 de la otra quincena.». |
| K040 · con día de pago 30, un pago del 31 oct cae en noviembre | **No es error de cuenta: es la regla escrita (N6, 6l R6 a, 6y.1). Sigue igual y espera las preguntas 10/11 y 12/13.** | Ver K040 abajo. Fuentes: `fable-cierre/decisiones.md`, línea 17 («La cuenta se queda como está y recibe una prueba… La fila no cierra: falta el rótulo»), y `app/preparar-11nov/K040/K040-dia-de-pago-30.md`, línea 82: la F1 (6bo.7) solo cubre el caso 2 de esa tabla. |

## Ejemplo para Wil (K001)

```
Ganás ₡1,300,000 al mes, ₡650,000 por quincena; tu día de pago es el 1. Lo básico es ₡800,000, la cuota del préstamo ₡200,000 (vence el 20) y el ahorro ₡50,000.
Del 16 al 29 ya gastaste ₡210,000 de lo básico. El 30 anotás el alquiler entero: ₡380,000. Arriba, «Lo que te queda» dice ₡250,000.
Con la regla vieja, «Del 16 al fin de mes» bajaba a −₡190,000 y decía «Pasá ₡190,000 de la otra quincena». Las dos sumaban ₡60,000.
En la v7.114 dice ₡0, sin esa frase, y «Del 1 al 15» dice ₡250,000.
₡250,000 + ₡0 = ₡250,000, igual que arriba. Es la regla que elegiste: que sumen siempre igual.
```

Foto: `k001-original-regla-vieja-vs-v7114.png` (dos pantallas de 440 px, de día, con el rótulo grande adentro).
- La «regla vieja» es una copia de prueba de la v7.114 con **una línea cambiada** (`Gh=bgState().G` → `Gh=Math.max(0,Bh-eh)+Qh`). **No es la v7.80 real.** Se arma con `sondas/hacer_copia_regla_vieja.py`.
- No usé la copia del revisor: viene del commit 6053024f (otra rama) y tiene otra línea distinta, además de la del cálculo.
- Las dos pantallas las medí yo otra vez para esta versión, con `sondas/r2/sonda_original_r2.py` (resultados en `sondas/r2/`).
- **El −₡190,000 no sale del alquiler solo.** Sale de sumar lo gastado del 16 al 29 (₡210,000) y el alquiler (₡380,000): ₡590,000 contra la mitad de lo básico (₡400,000). Con solo el alquiler de ₡380,000, la copia vieja también da ₡0 y no muestra frase. Lo medí con las dos apps (`sondas/r2/solo_alquiler_*.json`). Por eso el ejemplo nombra los ₡210,000.

## K001 · el caso original

Es el de la Revisión 3: `revision/v780-revision-presupuesto-pro-2026-10-28.md`, §6, `alquiler_el_30`.
- Datos: ₡1,300,000 al mes y ₡650,000 del 1 al 15. Lo básico, ₡800,000, en los 5 grupos de la maqueta, con el PRO prendido. Un préstamo con cuota de ₡200,000 que vence el 20. Ahorro, ₡50,000. Día de pago 1.
- Gastos: ₡150,000 el 5; del 16 al 30, ₡590,000, con el alquiler de ₡380,000 el 30. Reloj: 30 nov.

| | «Lo que te queda» | Del 1 al 15 | Del 16 al fin de mes | Frase de la hoja | «No alcanza» |
|---|---|---|---|---|---|
| Spec (cuenta escrita en la sonda) | ₡250,000 | ₡250,000 | ₡0 | ninguna | no |
| v7.114, PRO con grupos | ₡250,000 | ₡250,000 | ₡0 | ninguna | no |
| v7.114, PRO apagado | ₡250,000 | ₡250,000 | ₡0 | ninguna | no |
| Copia con la regla vieja (con grupos y apagado) | ₡250,000 | ₡250,000 | −₡190,000 («Lo que te pasaste −₡190,000») | «Pasá ₡190,000 de la otra quincena.» | no |

La Revisión 3 decía «Esta quincena no alcanza por ₡190,000». Eso venía de un modelo hecho con la regla de frases de entonces. En la copia, la frase de hoy (6ad.2, desde el 16) dice «Pasá…». Sin errores de consola.

## K001 · la cuadrícula cerca del día de pago

Archivo: `sondas/v2/grilla_k001.json`, 155 casos.
- Días de pago 15, 24, 28, 30 y 31, en noviembre de 2026, febrero de 2027 y febrero de 2028 (bisiesto).
- Relojes: el día antes del pago, el día de pago, el día después, el 15, el 16 y el último del mes.
- **Qué cubre:** el PRO apagado, sin deudas, quincenas iguales (₡425,000 y ₡425,000), salario ₡850,000, lo básico ₡500,000, ahorro ₡100,000, y el gasto el mismo día de pago.
- **Qué no cubre:** el PRO con grupos, deudas, quincenas disparejas y gastos en otros días. Eso lo cubren la v3 y la v4 (más abajo) y el caso original.
- Escenarios:
  - A: el alquiler de ₡300,000 en «Casa».
  - B: A más ₡100,000 en «Otros».
  - C: control, con ₡400,000 en «Otros», un mes que de verdad no alcanza.
- **Resultado: todo verde en el archivo.**
  - Las dos cajas suman igual a «Lo que te queda»: 155 de 155.
  - Cada caja, la cajita y «Lo que te queda» son iguales al modelo: 155 de 155.
  - «No alcanza» falso: 0.
  - El control C muestra «No alcanza» en Tu plata y en Hoy en 23 de 23.
  - Errores de consola: 0.
- **Corrección:** la primera corrida (`sondas/v1-primera-corrida/`) marcaba en rojo `cajita_igual_modelo` en los 23 casos de C. Era un error de la sonda, no de la app: el signo de «te falta» se invertía dos veces. Está corregido en `sonda_grilla.py`, y la v2 se volvió a correr entera.
- «No alcanza» falsos: 0 no prueba el arreglo, porque con la regla vieja también da 0. Lo que lo prueba son las sumas y las cajas.
- **La sonda puede fallar.** Corrí días de pago 24 y 30 de noviembre contra la copia con la regla vieja (`sondas/v2/mutante_k001.json`): 19 de 27 casos salen en rojo. Ejemplo, A con día de pago 30 el 30 nov: cajas ₡175,000 y ₡25,000, que suman ₡200,000 en vez de ₡250,000.
- **B, el mismo día de pago 30 o 31** (`sondas/v2/pasa_B.json`, 6 casos: 30 nov, 28 feb 2027 y 29 feb 2028):
  - Arriba dice ₡150,000. La caja 2 da −₡25,000 («Otros −₡100,000») y la hoja dice «Pasá ₡25,000 de la otra quincena.».
  - Es la nota E de 6ad.2: lo gastado se resta de la quincena en que cae. No es un «no alcanza».

## K040

Datos: la tarjeta en ₡0, pagada con ₡300,000 el último día del mes en que te pagaron (31 oct o 31 ene). Salario ₡1,000,000, lo básico ₡400,000, ₡500,000 en la primera quincena. **El pago se escribió en el estado, sin toques.**

Archivo: `sondas/v2/grilla_k040.json`, 142 casos (días de pago 15, 24, 28, 30 y 31; noviembre y febrero). Dio igual que la primera corrida en los 142.
- **Sin otra deuda (71 casos):**
  - «Lo que te queda» sigue R6 a: el pago cuenta hasta el siguiente día de pago. Da ₡300,000 y desde ese día ₡600,000.
  - «Tu mes» dice «Tus deudas · Pagadas este mes ✓ −₡300,000».
  - Caja 1 + caja 2 = «Lo que te queda» en todos los casos.
- **En qué caja cae:**
  - El 31 oct, en «Del 1 al 15»: ₡0 y ₡300,000.
  - Del 1 nov al día antes del siguiente pago, en «Del 16 al fin de mes»: ₡300,000 y ₡0. Del 1 al 15, la cajita dice «₡300,000 te queda», aunque esa plata ya pagó la tarjeta.
  - Es N6 al pie de la letra: la caja 1 toma solo filas del mes de calendario.
- **Con otra deuda viva (71 casos):** el pago cuenta el 31 oct («Lo que te queda» ₡250,000) y desde el 1 nov ya no (₡550,000), aunque el período sea el mismo. Las cajas suman igual. Es el hecho 12 de `fable-cierre/analisis/quincena.md`, y la regla de 6y.1 (por mes de calendario).
- **Las fotos 6 y 7 de `preparar-11nov/K040`:** los números siguen valiendo en la v7.114. Pero se tomaron en 42f013d2, antes de K023b: ahí la fila «Tus deudas» sale en verde, y en la v7.114 el monto con ✓ va en el color normal del texto. No las volví a tomar.

## Pruebas que ya existían (con `APPDIR` en la v7.114)

- `k001_quincena.py`: control (4), alquiler30 (48), alquiler3 (12) y azar (71) pasan.
  - En la primera corrida, alquiler30 y alquiler3 se cayeron por un `TimeoutError` en un clic, con la máquina en carga 8 y 4 núcleos.
  - Solas (`SOLO=alquiler30,alquiler3`) pasaron.
- `k040_pagadas.py`: pago24 y pago30 pasan. Son 29 comprobaciones por idioma (ES y EN) en cada caso: 58 cada uno, más 3 de control.

## Lo supuesto y lo que no está comprobado

- El modelo de K001 lo escribí yo desde B4, 6ad.2 (con la nota E), N6, 6an.5 y 6bl.1. No usa funciones de la app; para armar el estado y leer la pantalla usé las ayudas de las pruebas.
- **La cuadrícula v2 va con el PRO apagado, sin deudas, quincenas iguales y el alquiler el día de pago.** El PRO con grupos, las deudas, las quincenas desiguales, el interés, lo de más, los pagos anotados, las cuotas a medias y los gastos con fecha futura los cubren la v3 y la v4 (más abajo), además del caso original.
- Para K040 solo modelé «Lo que te queda» (R6 a). Que las cajas sigan N6 lo deduje leyendo el spec, sin un modelo aparte.
- Solo Chromium. **No comprobado en iPhone.** La cuadrícula está solo en español y de día.
- La copia de la regla vieja es una línea cambiada en la v7.114, no la v7.80.

## Archivos (en `sondas/`)

- **Sondas:**
  - `sonda_grilla.py`: cuadrícula K001 y K040.
  - `sonda_original.py`: caso original y fotos.
  - `sonda_pasa.py`: la frase de B.
  - `foto_k001.py`: foto de la primera versión, `k001-31oct-dia.png`.
  - `hacer_copia_regla_vieja.py`.
  - `dbg.py`, `sonda_bloqueo.py` y `sonda_traza.py`: las usé para investigar los timeouts.
  - `foto.out`: el error de la foto. `_k.py` toma el primer argumento como carpeta de la app.
- **`v3/`** y **`v4/`**: las sondas y resultados de las secciones v3 y v4.
- **`r2/`**: el caso original medido otra vez para el ejemplo nuevo, con el control de solo el alquiler y la foto lado a lado.
- **`v2/`** (vale esta para la cuadrícula sin PRO): `grilla_k001.json`, `grilla_k040.json`, `mutante_k001.json`, `pasa_B.json` y los `.log`.
- **`v1-primera-corrida/`**: la primera corrida, con el error de signo en `cajita_igual_modelo`.
- **`caso-original/`**: `orig_v7114.json`, `orig_regla_vieja.json` y las dos fotos sueltas.
- **`pruebas-del-repo/`**: `k001_run.json`, `k001_run2.json` y `k040_run.json`. En la copia de `k040_run.json` cambié el nombre de la deuda por «Tarjeta».

## Skills

- Usé `design:ux-copy` para el ejemplo de Wil: los mismos rótulos que la pantalla y frases cortas. No usé sus plantillas en inglés.
- Usé `backend-design:testing-with-discernment` para la pregunta «¿falla si se rompe?». Por eso corrí la copia con la regla vieja.
- No aplicaban: `dataviz`, `artifact-design` y `data:*` (no hay gráfico ni página), ni las de seguridad.

## K001 v3: PRO con grupos, deudas vivas y quincenas desiguales

Pedido por la regla de la garantía. Sonda: `sondas/v3/sonda_v3.py`. Resultados: `sondas/v3/grilla_v3.json` y `sondas/v3/mutante_v3.json`.

**Qué cubre (198 casos en la v7.114):**
- **El PRO prendido con grupos válidos:** lo básico ₡800,000 repartido en los 5 grupos de la maqueta.
- **Plata:** salario ₡1,300,000 y ahorro ₡50,000.
- **Quincenas:** ₡650,000/₡650,000, ₡500,000/₡800,000 y ₡900,000/₡400,000. Las tres en cada reloj.
- **Deudas vivas (rotan):**
  - D1: un préstamo de ₡150,000 que vence el 10 (primera quincena) y una tarjeta de ₡50,000 que vence el 25 (segunda);
  - D2: D1 más una compra a cuotas de ₡40,000 que vence el 5.
- **Gastos (rotan entre moderados y con los grupos pasados de lo básico):**
  - el día de pago: ₡380,000 en «Casa» y ₡70,000 en «Otros»;
  - lejos del día de pago, a los 3, 9, 13 y 20 días: «Comida», «Pasajes», «Otros», «Gustitos» o «Familia»;
  - uno el día 1;
  - dos del período anterior, que no cuentan.
- **Días de pago y relojes:** 15, 24, 28, 30 y 31, con los mismos relojes y meses de antes (noviembre, febrero de 2027 y febrero de 2028).

**Modelo:** sale del spec: B4, B5–B7 con grupos (el Sg total), 6ad.2 con la nota E, N6, 6y.1, 6an.5 y 6bl.1.

**Supuesto para poder escribir la parte de deudas sin el motor:**
- sin pagos anotados, sin interés y con el pago al mes igual a la suma de los mínimos;
- así, en «Pagos de este mes» cada fila pesa su mínimo, y la caja 1 suma las que vencen el 15 o antes.

**Resultados en la v7.114:**
- Caja 1 + caja 2 = «Lo que te queda», al colón: **198 de 198**.
- Cada caja y la cajita coinciden con el modelo: **198 de 198**. «Lo que te queda» también.
- «No alcanza» falsos: **0**.
- En los 6 casos donde el mes de verdad no alcanza, «No alcanza» sale en Tu plata 6 de 6.
- Errores de consola: 0. Casos que fallen: ninguno.
- **Lo que se ve y es regla aprobada, no falso:**
  - En 39 casos, del 1 al 15, la cajita dice «te falta» aunque el mes alcanza. Pasa con la primera quincena corta, por las deudas del 5 y del 10 o por el gasto grande. Es 6an.5 (aprobada el 4 nov) y coincide con el modelo.
  - En 168 casos la hoja trae «Pasá … de la otra quincena.».
- Ejemplo: día de pago 30, el 30 nov, ₡650,000/₡650,000, D2 y gastos moderados.
  - Las cajas dicen ₡60,000 y ₡80,000. Suman ₡140,000, igual a «Lo que te queda».

**Contra la copia con la regla vieja** (días de pago 24 y 30, noviembre, 33 casos):
- **0 de 33** cajas suman «Lo que te queda»: todos salen en rojo.
- «No alcanza» falsos: 0 también con la regla vieja. Ese 0 no prueba el arreglo; lo prueban las sumas y las cajas.
- Ejemplo, el mismo caso de arriba (mismo día, quincenas, deudas y gastos): la caja 2 da −₡190,000 en vez de ₡80,000.
- Nota: la versión anterior comparaba ₡310,000 y −₡170,000 con −₡440,000 de la copia vieja. Esa comparación era válida (el día de pago todavía no hay gastos «lejos», así que los dos archivos tienen los mismos gastos); solo el rótulo «grupos pasados» estaba mal. El revisor midió −₡440,000 con esos gastos.

**Dudas del spec:** no encontré un punto con grupos o con deudas que el spec deje abierto y que cambie estos números. Lo que sigue es regla escrita o algo que no probé:
- La caja 1 toma las filas del mes de calendario (N6), aunque el período haya empezado el mes anterior.
  - Con día de pago 30, el 1 dic la parte de deudas pasa a las filas de diciembre, dentro del mismo período.
  - El spec lo da por conocido (6bo.11). No lo resolví.
- **No probado:** deudas con interés, el pago al mes por encima de los mínimos, pagos anotados («Ya pagué», «¿Ya pagaste?»), compras a cuotas con el mes pagado a medias (6bs) y gastos con fecha futura. Los cubre la v4.
- Solo Chromium y en español. No comprobado en iPhone.

## K001 v4: interés, lo de más, pagos anotados, cuotas a medias y gastos con fecha futura

Sonda: `sondas/v4/sonda_v4.py`. Resultados: `sondas/v4/grilla_v4.json` y `sondas/v4/mutante_v4.json`.

**Qué cubre (198 casos en la v7.114):** la base de la v3 (PRO con grupos, quincenas de ₡650,000/₡650,000, ₡500,000/₡800,000 y ₡900,000/₡400,000, los mismos días de pago, relojes y meses, los mismos gastos cerca y lejos del día de pago) más:
- **Deudas con interés:** una tarjeta al 36 % (base del mes ₡600,000, mínimo ₡30,000, vence el 25) y un préstamo al 18 % (₡2,000,000, ₡90,000, vence el 10). Además, una compra a cuotas de ₡40,000 que vence el 5 (10 cuotas).
- **Lo de más:** pago al mes ₡260,000, ₡100,000 por encima de los mínimos. Según el plan del mes, va a la tarjeta (bola de nieve).
- **Pagos ya anotados este mes** (132 casos; en 66 no hay pagos):
  - el préstamo, su parte entera (₡90,000);
  - la tarjeta, la mitad de su parte (₡65,000);
  - la compra a cuotas, ₡15,000 de ₡40,000: el mes a medias de 6bs;
  - ₡25,000 «extra» a la tarjeta.
  - Todos con fecha en el mes de calendario de hoy y no después de hoy. Se escribieron en el estado, sin toques.
  - En los 132 casos, «Tu mes» muestra «Pagado».
- **Gastos con fecha futura:** ₡50,000 en «Comida» mañana y ₡100,000 en «Otros» en 3 días. No tienen que contar.

**Modelo:** la parte de las deudas sale del spec y de `pruebas/mathcheck.py` como referencia independiente del motor:
- la base del mes (F1 de 6l): el saldo de hoy más el capital de los pagos normales de este mes; el «extra» no vuelve a la base (F3);
- el plan del mes: `sim()`, `cobro_mes1()` y `split()` de mathcheck. Da ₡130,000 a la tarjeta, ₡90,000 al préstamo y ₡40,000 a la compra a cuotas. El revisor lo rehízo a mano desde el spec y coincide (mathcheck es la referencia del proyecto, pero está ajustada a la app; por eso se rehízo a mano);
- **Ojo:** el interés y los pagos anotados de esta tanda no cambian ninguna cifra esperada (con 0 % da lo mismo, y ningún pago pasa de su parte). La v4 prueba que no estorban. Lo que sí distingue: los gastos con fecha futura no cuentan, lo de más entra en «Tus deudas», una fila pagada a medias pesa su parte entera y el «extra» no cuenta;
- «Tus deudas» = Σ máx(plan, lo pagado sin «extra») de cada fila (6ak.1 y 6y.1);
- la caja 1 suma esas filas cuando vencen el 15 o antes (6ak.1, C1).
- El resto, como la v3: B4 (los gastos después de hoy no cuentan), B5–B7 con grupos, la nota E de 6ad.2, N6, 6an.5 y 6bl.1.

**Resultados en la v7.114:**

| Qué se midió | Resultado |
|---|---|
| Caja 1 + caja 2 = «Lo que te queda», al colón | 198 de 198 |
| Cada caja y la cajita iguales al modelo («Lo que te queda» también) | 198 de 198 |
| «No alcanza» falsos | 0 |
| Meses que de verdad no alcanzan, con «No alcanza» en Tu plata | 23 de 23 |
| Errores de consola | 0 |
| Casos que fallen | ninguno |

- «No alcanza» falsos: 0 no prueba el arreglo, porque con la regla vieja también da 0. Lo prueban las sumas y las cajas.
- Regla aprobada, no falso: en 31 casos, del 1 al 15, la cajita dice «te falta» con el mes alcanzando (6an.5). En 146 casos la hoja trae «Pasá…».

**Contra la copia con la regla vieja** (días de pago 24 y 30, noviembre, 33 casos):
- **0 de 33** suman «Lo que te queda»: todos salen en rojo.
- Ejemplo con el mismo caso en los dos archivos: día de pago 30, el 30 nov, ₡500,000/₡800,000, con pagos y gastos moderados.
  - v7.114: −₡30,000 y ₡150,000, que suman ₡120,000, igual a «Lo que te queda».
  - Regla vieja: −₡30,000 y −₡120,000.

**Dudas y lo que no cubre:**
- **Los pagos de esta tanda no pasan de la parte del plan.** Por eso máx(plan, lo pagado) siempre da el plan. No probé un pago normal que pase su parte (F5 A, donde lo de más cuenta como «extra» y la base no baja del saldo de hoy). Tampoco un pago con «Sí, era todo» ni una deuda que termina este mes.
- **El interés de cada pago anotado** lo puse como saldo de la base × tasa ÷ 1200 (6l U2, regla 1), también en el pago a medias. Si la app guardara otro interés en ese caso, la base cambiaría. Aquí no se ve, porque escribí el pago en el estado.
- **No probé pagos de otro mes de calendario dentro del período** (el pago del 31 con día de pago 30): es K040, regla escrita, y está arriba.
- 6bs cambia «faltan N» y «termina en», no la fila de «Tus deudas». Supuse que la fila de la compra a cuotas a medias pesa la cuota entera, máx(₡40,000, ₡15,000). Coincidió en los 198 casos.
- Solo Chromium y en español. No comprobado en iPhone.

## Revisión de entrega (regla 12)
- **Primera vuelta:** agente `revisor-entrega` (otro modelo), esfuerzo high, de 05:05Z a 05:14:35Z del 13 nov 2026. Id de la llamada: toolu_0192FRQGSpyddedSjQpXK3Po. Veredicto: «no se muestra así». Encontró 8 problemas; ninguno cambiaba el resultado. Los 8 se corrigieron en la segunda versión.
- **Segunda vuelta:** el mismo revisor. Veredicto: «no todavía», con 5 puntos. Se corrigieron en esta tercera versión:
  - el ejemplo para Wil nombra los ₡210,000 gastados del 16 al 29, y se volvió a medir con las dos apps (`sondas/r2/`);
  - lo que cubren la cuadrícula y las secciones v3 y v4 está al día;
  - el rótulo del ejemplo de la v3;
  - la línea de que «no alcanza falsos: 0» no prueba el arreglo;
  - «otro modelo» en vez del nombre, y «Cómo llegué aquí» al final.
- **Tercera vuelta:** el mismo revisor, terminó hacia las 06:25Z. Id de la llamada: toolu_01G4CiBRNpd3juxcxsmaa1jw. Veredicto: «se puede mostrar, con un arreglo de una frase antes»: el ejemplo tiene que decir que la cuota vence el 20 (con la cuota el 10 el ejemplo no se cumple). El revisor ya lo midió con el texto nuevo: da −₡190,000 y «Pasá ₡190,000…». App hizo ese arreglo y los de texto (puntos 2 a 4) en este archivo.

## Cómo llegué aquí

- **Supuse** que «no alcanza falso» es que la app diga «no alcanza» cuando el mes sí alcanza. El «te falta» del 1 al 15 con quincenas disparejas es la regla del 4 nov (6an.5), así que no lo conté como falso.
- **Pesé más** que las cajas sumen igual a «Lo que te queda», porque esa es la regla del 1 nov.
- **Dudas:** que K040 se cierre depende de lo que Wil conteste a 10/11 y 12/13. El caso de otra deuda viva no tiene pregunta propia.
- **Sesgo:** el modelo y la sonda son míos. Para la parte de deudas de la v4 usé el motor de mathcheck como referencia aparte. El control C, la copia con la regla vieja y las dos vueltas de revisión bajan ese riesgo, y la tercera vuelta dio «se puede mostrar».
