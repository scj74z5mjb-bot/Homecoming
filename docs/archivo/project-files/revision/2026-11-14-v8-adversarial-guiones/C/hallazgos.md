# Atacante C · la misma cifra en dos pantallas (v8, 14 nov 2026)

Área: «ningún número difiere entre pantallas». Todo corrió en local, contra `/home/user/Homecoming/app/index.html`, con Chromium de Playwright (Node), reloj fijo `2026-11-14T10:00:00-06:00` (salvo en las pruebas de fechas), pantalla de 440×956, DPR 1, movimiento reducido. No toqué el repositorio.

**Resumen:** crucé **47 cantidades en 18 lugares** (39 en el arnés principal y 8 en Armá tu plan). Tres hallazgos, ninguno bloquea la beta:

| id | qué | severidad | confianza |
|---|---|---|---|
| C1 | Con céntimos en los saldos, las filas de Deudas y del anillo suman ₡1–2 más que «Debés en total» | después | alta |
| C2 | Con céntimos en el ahorro, «Tenés hoy» + «Te faltan» da ₡1 más que la meta | después | alta |
| C3 | Paso 5 de Armá tu plan: «Este mes pagás ₡56,000» y la única fila dice «cuota ₡34,053» | después (el spec se contradice: decide Wil) | alta en lo que se ve, media en la clasificación |

Sin céntimos y sin pagos a medias, no encontré ni una cifra distinta: 0 diferencias en 10,832 comparaciones con 200 escenarios al azar y en 8,000 comparaciones más en fechas de borde. Los detalles están abajo.

Los guiones están en esta carpeta, en `guiones/`. Las salidas están en `salidas/` y las capturas en `capturas/`.

---

## C1 · Con céntimos, las filas de Deudas y del anillo no suman «Debés en total»

**Qué ve la persona.** Ejemplo «base» con 60 céntimos en cada saldo (Tarjeta ₡620,000.60, Préstamo Popular ₡6,400,000.60, Carro ₡9,200,000.60):
- la franja de Deudas y el centro del anillo dicen **₡16,220,002**;
- las tres paradas del camino y las tres filas del anillo dicen ₡620,001, ₡6,400,001 y ₡9,200,001, que suman **₡16,220,003**.

**Pasos en el teléfono.**
1. Deudas › Tarjeta › Cambiar › Saldo: escribir `620000.60` y Guardar. El campo acepta céntimos: `guiones/ui-centimos.cjs` lo escribe con el teclado, el campo muestra «620,000.60» y queda guardado 620000.6.
2. Repetir en Préstamo Popular (`6400000.60`) y Carro (`9200000.60`).
3. Mirar la franja de Deudas y sumar las paradas. Tocar la franja para abrir el anillo y sumar sus filas.

También pasa sin escribir céntimos a mano: un pago con céntimos deja el saldo con céntimos.

**Guion:** `guiones/repro-centimos.cjs`. Esta es su salida real, recortada (completa en `salidas/repro-centimos.out`):
```
"deudas": { "total": "₡16,220,002",
  "paradas": [["Tarjeta","₡620,001"],["Préstamo Popular","₡6,400,001"],["Carro","₡9,200,001"]] },
"anillo": { "centro": ["Debés en total","₡16,220,002","1,935 h","de trabajo"],
  "filas": [["Carro","₡9,200,001"],["Préstamo Popular","₡6,400,001"],["Tarjeta","₡620,001"]] },
"C1": { "totalQueSeVe": 16220002, "sumaDeParadas": 16220003, "centroAnillo": 16220002, "sumaFilasAnillo": 16220003 }
```
Capturas: `capturas/C1-deudas.png` y `capturas/C1-anillo.png`.

**Al azar.** Corrí 60 escenarios con céntimos (semillas 7001–7060, tolerancia 0, `salidas/cents.jsonl`):
- en 14 la franja no es la suma de las paradas;
- en esos mismos 14 el centro del anillo no es la suma de sus filas;
- en 5, un pedazo del anillo («Otras») no es la suma de sus filas.

**Dónde.** Cada fila redondea su saldo por separado y el total se redondea una sola vez:
- `app/index.html:3829` (`shTotal`, las filas del anillo: `money(d.balance)`);
- `app/index.html:3780` (`debtsBlock`, la fila de cada deuda, que la capa v8 `v8/js/18-camino.js` pasa al camino).

`fitRound` (`app/index.html:3306`) existe para esto, pero solo se usa en «Te sugiero repartir…» (`app/index.html:4791`).

**Por qué es un hallazgo.** El título del spec 6bd.3 dice «las partes suman el total que se muestra». La regla se aplicó solo a P074, y Wil escribió «necesito que la matemática sea impecable» (6bd.4).

**Severidad: después.** La diferencia es de ₡1–2, solo con céntimos, y lo guardado es exacto. Choca con la regla de Wil, pero no lleva a pagar mal.

**Arreglo propuesto (no aplicado).**
- En `shTotal` y en `debtsBlock`, mostrar las filas con `fitRound(saldos, Math.round(total))`.
- Hacer lo mismo con el pedazo «Otras» del anillo y sus filas.
- Hay que pasar por el spec primero (regla 1 de CLAUDE.md).
- Ojo: entonces el saldo de una fila puede verse ₡1 distinto que en la hoja de esa deuda, que lo redondea solo. Hay que escoger cuál de los dos pares cuadra. Por eso lo marco como decisión de Wil, no como arreglo mecánico.

**Confianza: alta.** Lo derribé así:
- el mutante con `fitRound` en las filas del anillo y del camino cuadra;
- sin céntimos, 0 diferencias en 200 escenarios;
- no aparece en las revisiones anteriores (busqué en `revision/` «anillo», «shTotal», «fitRound» y «suma de las filas»).

---

## C2 · Con céntimos en el ahorro, «Tenés hoy» + «Te faltan» no da la meta

**Qué ve la persona.** Ejemplo «base»: lo básico ₡800,000, meta de tres meses ₡2,400,000, ahorro ₡1,800,000.60. En la hoja «Siguiente paso: tres meses»:
- meta **₡2,400,000**;
- «Tenés hoy» **₡1,800,001**;
- «Te faltan» **₡600,000**.

1,800,001 + 600,000 = **2,400,001**. Progreso dice «faltan ₡600,000», igual que la hoja.

**Pasos en el teléfono.**
1. Ahorro › Agregué: escribir `0.60` y Guardar. `guiones/ui-centimos.cjs` lo hace: el ahorro pasa de 1800000 a 1800000.6.
2. Progreso › tocar «Siguiente paso».

**Guion:** `guiones/repro-ahorro.cjs`. Salida real, recortada (completa en `salidas/repro-ahorro.out`):
```
"hoja": { "titulo": "Siguiente paso: tres meses", "meta": "₡2,400,000",
  "filas": [["Tenés hoy","₡1,800,001"],["Te faltan","₡600,000"],["Ahorro al mes","₡60,000"],["Llegás","Set. 2027"]] },
"cuenta": { "meta": 2400000, "tenes": 1800001, "faltan": 600000, "suma": 2400001, "progresoFaltan": 600000 },
"barrido": { "ahorroEntero": 1420, "distintosEntero": 0, "ahorroConCentimos": 1382, "distintosConCentimos": 613 }
```
- Con `MUTANTE=1` (en una copia, «Te faltan» = meta que se ve − tenés que se ve): `"distintosConCentimos": 0` (`salidas/repro-ahorro-mutante.out`).
- Captura: `capturas/C2-ahorro-hoja.png`.
- Al azar con céntimos: 11 de 60 escenarios.

**Dónde.** `app/index.html:4103` (`savNext`): `miss=Math.ceil(nxt[0]-f)` redondea lo que falta hacia arriba con el saldo exacto. «Tenés hoy» es `money(f)`, que redondea al más cercano. Uno sube y el otro redondea, así que con ₡X.50–₡X.99 se pasan por ₡1.

**Severidad: después.** Es ₡1 y solo con céntimos en el ahorro.

**Arreglo propuesto (no aplicado).** `miss = Math.ceil(meta) − Math.round(f)` (las partes que se ven), con tope 0. El mutante lo prueba: 0 de 1,382.

**Confianza: alta.** Sin céntimos, 0 de 1,420. No aparece en revisiones anteriores.

---

## C3 · Armá tu plan, paso 5: el encabezado del mes no es la suma de las filas cuando hay un pago a medias

**Qué ve la persona.** Semilla 60 de `gen.js`: una compra a cuotas de ₡56,000 al mes, con ₡21,947 ya anotados este mes. En el paso 5 se ve:
- arriba, «Tu cuota ₡56,000»;
- después, «Este mes pagás **₡56,000**, porque ya anotaste pagos distintos a tu plan:»;
- y una sola fila, «Deuda 1 (cuotas) · cuota · **₡34,053**».

La persona lee dos montos distintos para «la cuota» en la misma pantalla y un encabezado que no es la suma de la lista. En «Pagos de este mes» esa misma fila dice ₡34,053 «Por pagar» y arriba «Pagaste ₡21,947», y ahí sí cuadra.

**Pasos en el teléfono.**
1. Con un plan armado, anotar con «Ya pagué» una parte de la cuota de este mes (menos que la cuota).
2. Deudas › Revisar mi plan › Siguiente, Siguiente, Siguiente › elegir el mismo orden.
3. Mirar el paso 5.

**Guion:** `guiones/wizcruce.cjs`. Recorre Armá tu plan sin cambiar nada y lo cruza con Deudas y Tu lista. Salida real (80 semillas, `salidas/wizcruce-80.log`):
```
casos 69 saltados 11 comparaciones 702 distintas 4 errores 0
{"seed":60,"k":"paso 5: «Este mes pagás ₡X» vs suma de sus filas","a":56000,"b":34053,"head":"Este mes pagás ₡56,000, porque ya anotaste pagos distintos a tu plan:","yaPagadoDeFilasAMedias":21947,"explicaDif":true,"filas":[{"name":"Deuda 1 (cuotas)","sub":"cuota","amt":"₡34,053"}]}
{"seed":35,... "a":1855903,"b":1708156, "yaPagadoDeFilasAMedias":147747,"explicaDif":true ...}
{"seed":39,... "a":4543027,"b":4542502, "yaPagadoDeFilasAMedias":525,"explicaDif":true ...}
{"seed":46,... "a":5068793,"b":4584449, "yaPagadoDeFilasAMedias":484344,"explicaDif":true ...}
```
En los 4 casos, la diferencia es exactamente lo ya pagado de las filas a medias (`explicaDif: true`). Captura: `capturas/C3-paso5-semilla60.png`.

**Dónde.**
- `app/index.html:5199`: `mpSum` = `amount + part`.
- `app/index.html:5214`: el encabezado usa `mpSum`.
- `app/index.html:5201`: cada fila muestra `money(x.amount)` (lo que falta), con la pista `payWord` («cuota» o «mínimo»), sin decir que ya hubo un pago.

**Comportamiento del spec, decide Wil.** El spec se contradice:
- línea 166: «El encabezado "Este mes pagás" es la suma de las filas»;
- 6l P6 (línea 1219): «`amount + part` sí suma el pago del mes (Deudas, paso 5). Hoy y Deudas muestran lo que falta».

El código sigue la segunda. Lo que se ve choca con «ningún número difiere entre pantallas»: la pista «cuota» va con ₡34,053 y la cuota es ₡56,000.

**Severidad: después.** Solo con un pago a medias este mes y al revisar el plan, y no cambia ninguna cuenta.

**Arreglo propuesto (no aplicado), sin texto nuevo:** en la fila a medias, cambiar la pista «cuota»/«mínimo» por `mp_left` («Faltan {amount}», que ya existe en ES y EN), como en «Pagos de este mes». Otra opción: que la fila muestre `amount + part`, igual que el encabezado.

**Confianza:** alta en lo que se ve; media en si es error o decisión vieja.

---

## Comportamiento del spec ya decidido (no lo cuento como hallazgo, lo repito por la regla de Wil)

- **Horas de Hoy vs horas del anillo con compras a cuotas.** En el ejemplo «cuotas», Hoy dice «Tu deuda, en horas de trabajo **234 h**», y al tocarla el anillo dice «**400 h** de trabajo». Es D9/W7 (6l D2): con una deuda con intereses, Hoy no cuenta las cuotas. Wil escogió quitar la línea que lo explicaba (`hours_cuo`, 8f punto 3 «B»). El spec lo dice: «ya no hay línea que lo diga». En la v8 el toque lleva directo de una cifra a la otra. En los 200 escenarios al azar crucé las horas de Hoy contra su regla (préstamo o tarjeta al 0 % = sin intereses) 99 veces, con 0 diferencias. Las crucé contra el centro del anillo 53 veces, cuando no hay cuotas, también con 0 diferencias.
- **Ya conocidos, no los repito:** el monto del `.ics` («Pago del mes: {mínimo}») contra el monto del plan (R2-07), y el recordatorio de una tarjeta ya pagada este mes (p059, descartado 8).
- **Última cuota con céntimos (6bh.3 b):** en «Tus cuotas», «Al mes» sube la última cuota con céntimos y el saldo se redondea. Sale en 2 de 60 escenarios con céntimos y es lo que dice el spec.
- **Cuando todo se paga en el mes 1:** cada fila sube su céntimo (K064, 6bh.3), y la suma de «Cuánto va a cada deuda» puede quedar ₡1 arriba del saldo redondeado. Pasó en 12 de 3,000 estados del modelo (ejemplo: filas ₡114,622 y deuda ₡114,620.58). Es lo que dice el spec.
- **Armá tu plan con el pago por debajo de los mínimos:** el paso 5 sube «Al mes» a los mínimos (7 de 80 semillas; por ejemplo la 6: ₡205,200 → ₡228,000) sin que la persona escriba nada. Es la regla de siempre: el plan no arranca por debajo de los mínimos. Lo anoto porque Deudas sigue mostrando el número viejo hasta «Empezar mi plan».

---

## Lo que probé y pasó

**Inventario.** Crucé 47 cantidades en 18 lugares.

Los 18 lugares:
- Hoy: franja, horas y «Hasta tu día de pago»;
- Pagos de este mes;
- Deudas: franja, Tu plan, camino de paradas y bloque de cuotas;
- el anillo y sus pedazos;
- la hoja de cada deuda;
- Tus cuotas;
- Tu plata;
- Progreso: tarrito, camino, intereses, Tu lista y ahorro;
- Cuánto del camino llevás;
- Tus intereses;
- Siguiente paso del ahorro;
- Historial de pagos;
- Armá tu plan, paso 5;
- la verdad del motor.

La lista de las 39 comparaciones del arnés está en `salidas/cents.jsonl` (campo `cuentas`).

**200 escenarios al azar** (`guiones/gen.js` + `guiones/cruce.cjs`, semillas 1–200, 14 nov). Lo que varía:
- 1–40 deudas: tarjetas, préstamos con póliza y compras a cuotas;
- tasas de 0 a 60 % y cuotas que a veces no cubren el interés;
- salario bajo, alto y 0;
- 0 a 6 meses de historial con pagos saltados y a medias;
- plata extra, pagos de este mes con fecha futura y adelantos;
- PRO prendido y apagado, español e inglés, bola de nieve y avalancha.

Resultado:
- **10,832 comparaciones de 39 tipos: 0 diferencias reales y 0 errores de consola.**
- Las 58 marcas del primer recorrido eran del arnés y las corregí: el bloque de una sola cuota que no leía, «Al mes» de cuotas como suma de min(cuota, saldo) y la regla D9 con tasa 0.
- Volví a correr esas 57 semillas con el arnés corregido: **57 casos, 3,343 comparaciones, 0 diferencias, 0 errores** (`salidas/rev57.log`).

**Fechas de borde** (`guiones/bordes.sh`, 25 escenarios cada una, 70 % con pagos de este mes):

| fecha | comparaciones | diferencias |
|---|---|---|
| 30 nov 21:00 (mes de 30 días) | 1,137 | 0 reales |
| 31 dic 21:00 (cambio de año) | 1,173 | 0 reales |
| 28 feb 2027 | 1,388 | 0 |
| 29 feb 2028 | 1,422 | 0 |
| 1 ene 2027 | 1,296 | 0 |
| 31 oct 2026 (día 31) | 1,308 | 0 |

Las marcas del 30 nov y el 31 dic eran del arnés: Node calculaba el mes en UTC y no en hora de Costa Rica. Revisé que las 174 eran exactamente ese corrimiento de −1 mes.

**El reloj pasa la medianoche con la app abierta** (`guiones/reloj.cjs`): el 30 nov, el 31 dic y el 28 feb a las 23:59:30, con la app abierta 90 s en cada una de las 4 pestañas. Comparé contra abrirla de nuevo ese día: **72 casos, 0 diferencias**. Revisé que la fecha sí cambia y que la pestaña sí se vuelve a dibujar.

**Español contra inglés** (`guiones/paridad.cjs`): 30 escenarios, 4 pestañas y sus hojas de primer nivel, **378 pantallas, 0 diferencias** en plata, horas y %.

**Armá tu plan** (`guiones/wizcruce.cjs`, 80 semillas): 69 llegaron al paso 5 sin tocar nada, con **702 comparaciones**. Cuadró todo esto:
- «Al mes», «Tus pagos» y «Lo de más» contra Deudas;
- «Terminás … en N meses» contra «Terminás todo»;
- el mes final contra la última fecha de Tu lista;
- la fecha de «{name} queda en cero» contra su fila de Tu lista;
- el monto de cada deuda contra «Este mes» de su parada.

La única diferencia es C3. Se saltaron 11 semillas:
- 2 con todo en cero;
- 7 con el pago bajo los mínimos (arriba);
- 2 en las que el paso 2 pide más pago para seguir.

**`simulate` contra `pruebas/mathcheck.py`.** Lo corrí con un puente Node (`guiones/shim/`), porque aquí Python no tiene Playwright. **Todos los contadores de diferencias en 0** (`salidas/mathcheck.out`):

| bloque | casos |
|---|---|
| principal | 240 escenarios (239 pagados, diferencia máxima de intereses 0) |
| new_scenarios | 580 |
| cuotas | 168 |
| faltan | 240 |
| d1 | 300 |
| k2a | 480 |
| k2a_extra | 400 |
| fecha_quieta | 297 |
| u2 | 110 campos / 62 filas |
| p6 | 253 deudas |
| hits | 8,226 meses |

**Invariantes propios del spec** (`guiones/inv.cjs`, 3,000 estados). Mi modelo mes a mes del §3 da igual que `simulate` en 3000/3000. Pasan 3000/3000:
- I1: lo que va a cada deuda suma el pago del mes;
- I2: el orden no cambia el total del mes;
- I3: más pago nunca termina más tarde;
- I4: una deuda en ₡0 no cambia el plan;
- I5: intereses = pagado − capital − pólizas;
- I6: el saldo no sube si el pago cubre el interés;
- I7: todo queda en cero dentro del plan;
- I8: intereses finitos y ≥ 0.

I1b (filas enteras) pasa 2988/3000; los 12 que faltan son el caso K064 de arriba.

**Céntimos desde la pantalla** (`guiones/ui-centimos.cjs`): «620000.60» en Saldo y «0.60» en Agregué entran y se guardan con céntimos. Así que C1 y C2 se pueden alcanzar a mano.

## Lo que no pude probar

- iPhone y Safari de verdad: todo fue en Chromium.
- El contenido del `.ics` y del CSV contra el historial, fila por fila. Solo leí el código: `csv()` en `app/index.html:4348` saca horas con `payHours`, igual que la hoja.
- Las horas de la bienvenida contra Hoy no las corrí. Por código: `h = deuda / (salario / onbHm())` y `onbFinish` guarda `S.hours = onbHm()`, así que coinciden por construcción.
- El caso «hoy = día de pago» solo salió cuando cayó al azar, y no lo forcé. Tampoco forcé una deuda pagada de más ni tasa 0 con salario 0 juntas: solo salieron al azar (4 % de salarios en 0, 10 % de tasas en 0).
- Armá tu plan después de editar en el paso 1, y el paso 3 («Te quedan») al azar. El paso 3 solo lo crucé en el ejemplo «base»: ₡41,292, igual que Tu plata.
