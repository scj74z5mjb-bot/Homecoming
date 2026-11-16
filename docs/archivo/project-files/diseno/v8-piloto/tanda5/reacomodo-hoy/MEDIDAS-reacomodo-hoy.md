# MEDIDAS · reacomodo de «Hoy» (tanda 5)

14 nov 2026. Maqueta: `reac.css` + `reac.js` encima de la v8 real (no se tocó la v8). Todas las tablas salen de scripts de esta carpeta
(`medir.js`, `toques.js`, `tablas.js`, `cuadros.js`, `vivo.js`); las completas están en `datos/`. Reloj fijo: miércoles 11 de noviembre de 2026.
En las capturas, «Préstamo Popular» se llama «Préstamo personal», «Tarjeta Credix» «Tarjeta» y «Celular en Gollo» «Celular» (nada de marcas).

## Las dos propuestas

| | `data-reac` | Idea en una línea |
|---|---|---|
| Ordenada · «Lo de hoy primero» | `hoy-ordenado` | El acceso redondo «Ver los N pagos del mes» pasa a ser la primera fila del bloque de vidrio: tres filas parejas, 24 px entre bloques. |
| Arriesgada · «El mes en el camino» | `mes-en-el-camino` | La franja es la parada de hoy. Debajo, UN bloque: la línea sigue con los pagos que faltan después de ese, termina en el día de pago y, al pie, las horas. Lo ya pagado no se repite: lo cuenta el encabezado («N ya pagados») y está a un toque. |
| Variante de la arriesgada (para comparar) | `mes-en-el-camino` + `data-reac-paradas="todas"` | La primera versión que hice: TODAS las paradas (pagadas con ✓, la próxima resaltada) y las horas en su bloque aparte. Con `data-reac-plegar="1"`, los ya pagados se juntan en una parada cuando hay más de 5 pagos. |

La primera versión de la arriesgada me quedó tímida (seguían 4 bloques, el monto de la franja salía dos veces y la página crecía 160 px). La rehice
después del mensaje de Wil de las 08:29Z; la primera queda como variante, medida igual.

## «Lo que veo mal» del encargo, comprobado

| Punto | ¿Es cierto? | Con qué |
|---|---|---|
| 1 · el acceso redondo queda suelto entre la franja y el bloque | Sí | `v8-hoy-base-440-dia.png` |
| 2 · «Hasta tu día de pago» es el mismo número grande de Tu plata | Sí: ₡41,292 en Hoy = «Lo que te queda» ₡41,292 en la franja de Tu plata = `money(leftNow())` | `tablas.js` (punto 2) |
| 3 · cuatro bloques con cuatro formas | Sí: acceso redondo, bloque de filas, lista numerada, consejo; separaciones de 24, 32 y 32 px | `tablas.js` (largo) |
| 4 · del mes solo se ve el próximo pago | Casi: además sale «N ya pagados» debajo del acceso | captura `v8-hoy-uno-pagado-440-dia.png` |

## Qué se quita y qué se mueve

Regla `no-se-pierde` de `medir.js`: cada texto de la v8 de hoy sigue en Hoy y no entra ninguno, salvo estas listas exactas (calculadas aparte de `reac.js`).

| Qué | «Lo de hoy primero» | «El mes en el camino» | Variante «todas» |
|---|---|---|---|
| Acceso redondo «Ver los N pagos del mes» (PASE fila 4) | Se va como botón redondo; la misma frase y lo que abre pasan a la primera fila del bloque | Se va la frase; lo que abre pasa al encabezado «Pagos de este mes ›» (el título de esa hoja) | Igual |
| «N ya pagados» | A la derecha de esa fila | A la derecha del encabezado | Igual (plegada: es el nombre de la parada) |
| «Hasta tu día de pago» (rótulo, «hasta el N», monto, lo que abre) | Queda en su fila | Es la última parada del camino (el mismo botón `#untilCard`, movido) | Igual |
| «Tu deuda, en horas de trabajo» | Queda en su fila | Al pie del mismo bloque, con su raya | Queda en su bloque |
| Entra | Nada | «Pagos de este mes» y, por cada pago que falta después del de la franja: nombre, monto y «toca pagar el N» | «Pagos de este mes» y, por cada pago del mes: nombre, monto, «toca pagar el N» o «pagado el N» y ✓ |
| Sale sin volver | Nada | «Ver los N pagos del mes» | «Ver los N pagos del mes» |
| «Tus próximos pasos», «Un consejo», avisos | Igual, a 24 px | Igual, a 24 px | Igual |
| Con una sola deuda | El bloque queda con sus dos filas (la app no pone ese acceso) | Bloque sin encabezado: el día de pago y las horas | Encabezado sin flecha y la parada de la deuda |
| Sin deudas | Hoy queda como la v8 | Hoy queda como la v8 | Igual |

## De dónde sale cada cosa (ninguna cifra, fecha, nombre ni ✓ es nuevo)

| En pantalla | Sale de |
|---|---|
| Paradas y su orden | `monthPayments()` (ya vienen por día de pago); en la propuesta, las que no están pagadas menos la primera |
| El pago de la franja | `monthPayments().filter(x => !x.paid)[0]` (lo mismo que `vToday().next`) |
| Nombre · monto | `esc(x.d.name)` · `money(x.paid ? x.paidTotal : x.amount)` (las expresiones de `shMonth()`) |
| «toca pagar el N» · «pagado el N» | `t('due_on', {day: ordDay(dueThisMonth(x.d))})` · `t('paid_on', …)` |
| Color del punto | `ringColor(x.d)`, el de Deudas |
| «Pagos de este mes» | `t('this_month')`, el título de la hoja que abre |
| «N ya pagados» | el `<small>` del acceso de la app (`focus_list_paid1` / `focus_list_paid`), movido |
| Día de pago («hasta el 24», «₡41,292») | el botón `#untilCard` que dibuja `hoyCajitas()`, movido entero |
| Qué abre una parada | `data-action="dhist"` con el id de la deuda: lo mismo que «›» en su fila de la hoja «Pagos de este mes» |

La regla `paradas=hoja` abre la hoja real en cada estado y compara fila por fila.

## Toques antes y después (clics reales, misma hoja o pantalla)

`toques.js`: 18 funciones × 3 versiones contra la v8 de hoy. Tabla completa: `datos/toques.md`. **54 de 54 llegan a lo mismo y sin errores**. Lo que cambia:

| Función | v8 de hoy | Lo de hoy primero | El mes en el camino | Variante «todas» |
|---|---|---|---|---|
| Ver los pagos que faltan en el mes, con fecha y monto | 1 | 1 | 0 (a la vista) | 0 |
| Hoja de una deuda que falta pagar (Carro) | 2 | 2 | 1 | 1 |
| Hoja de una compra a cuotas que falta pagar (Lentes) | 2 | 2 | 1 | 1 |
| Hoja de la deuda del próximo pago (Tarjeta) | 2 | 2 | 2 | 1 |
| Hoja de una deuda ya pagada (Tarjeta) | 2 | 2 | 2 | 1 |
| Con una sola deuda: hoja de la deuda desde Hoy | no existe | no existe | no existe | 1 (nueva) |

Igual en las cuatro: «Ya pagué» (1), hoja «Pagos de este mes» (1), «Ya pagué» de otro pago (3), recordatorios (2; 1 con una deuda), horas (1),
día de pago (1), paso del aguinaldo (1), «Anotar» (1). Ninguna función queda a más toques que hoy.

## Cifras repetidas (veces que sale cada monto en Hoy, a 440, de día)

| Estado | Monto | v8 de hoy | Lo de hoy primero | El mes en el camino | Variante «todas» |
|---|---|---|---|---|---|
| base | ₡140,000 (el de la franja) | 1 | 1 | 1 | 2 |
| uno-pagado | ₡165,000 (el de la franja) | 1 | 1 | 1 | 2 |
| una-deuda | ₡520,000 | 1 | 1 | 1 | 2 |
| siete | ₡15,000 (el de la franja) | 1 | 1 | 1 | 2 |
| cuotas | ₡15,000 | 1 | 1 | 2 | 2 |

En «cuotas» el segundo ₡15,000 no es una repetición: es la cuota de Zapatos (parada) y la tarjeta «Tus cuotas» de la app, que ya decía
«te quedan ₡15,000 más al mes». Tabla completa: `datos/tablas.md`.

## Largo (bloques debajo de la franja y alto de la página, px)

| Estado | Ancho | v8 de hoy | Lo de hoy primero | El mes en el camino | Variante «todas» |
|---|---|---|---|---|---|
| base (3 sin pagar) | 440 | 4 bloques · 1164 | 3 · 1117 (−47) | 3 · 1217 (+53) | 4 · 1324 (+160) |
| base | 320 | 4 · 1219 | 3 · 1172 (−47) | 3 · 1319 (+100) | 4 · 1420 (+201) |
| uno-pagado | 440 | 4 · 1184 | 3 · 1117 (−67) | 3 · 1147 (−37) | 4 · 1324 (+140) |
| todos-pagados | 440 | 4 · 1054 | 3 · 987 (−67) | 3 · 956 (−98) | 4 · 1194 (+140) |
| cuotas | 440 | 5 · 1314 | 4 · 1254 (−60) | 4 · 1361 (+47) | 5 · 1602 (+288) |
| siete (7 pagos, 2 pagados) | 440 | 4 · 1178 | 3 · 1110 (−68) | 3 · 1357 (+179) | 4 · 1598 (+420); plegada 1510 (+332) |
| siete | 320 | 4 · 1227 | 3 · 1160 (−67) | 3 · 1495 (+268) | 4 · 1760 (+533); plegada 1648 (+421) |
| una-deuda | 440 | 3 · 1106 | 3 · 1090 (−16) | 3 · 1093 (−13) | 4 · 1234 (+128) |

El camino se acorta solo: cada «Ya pagué» le quita una parada. A principio de mes es más largo que la v8 (53 px con tres pagos); a fin de mes, más corto.

## Movimiento (`cuadros.js`, 440, de día; cuadros en `cuadros/`)

| ms | tramo de entrada | tramo 2 | tramo 3 | tope |
|---|---|---|---|---|
| 0 | 0.00 | 0.00 | 0.00 | 0.00 |
| 100 | 0.67 | 0.00 | 0.00 | 0.00 |
| 200 | 1.00 | 0.33 | 0.00 | 0.00 |
| 300 | 1.00 | 1.00 | 0.00 | 0.00 |
| 400 | 1.00 | 1.00 | 0.67 | 0.00 |
| 500 | 1.00 | 1.00 | 1.00 | 0.49 |
| 600 | 1.00 | 1.00 | 1.00 | 1.00 |

Una sola vez, al entrar a Hoy; termina a los 600 ms; con «reducir movimiento», 0 animaciones y la línea ya puesta.

## Texto nuevo propuesto

Ninguno. Las dos propuestas y la variante usan solo frases que ya están en el diccionario (`this_month`, `focus_list`, `focus_list_paid1`,
`focus_list_paid`, `due_on`, `paid_on`, `eb_until`, `until_day`), en español y en inglés.

## Pruebas (el número lo imprime cada script)

| Prueba | Qué cubre | Resultado |
|---|---|---|
| `medir.js` | 9 anchos (320–440), día y noche, 14 estados; las dos propuestas, la variante «todas» y esa plegada | 9378 de 9378 |
| `medir.js` con `EN=1` | lo mismo en inglés, a 320 y 440 | 2084 de 2084 |
| `toques.js` | 18 funciones, clics reales, huella de la hoja | 54 de 54 llegan a lo mismo y sin errores |
| `cuadros.js` | el movimiento | 10 de 10 |
| `vivo.js` | «Ya pagué» con la capa, tema, cambio de pestaña, inglés, variante plegada, recorrido, Armá tu plan | 30 de 30 |

Desglose de `medir.js`: consola 783 de 783 · fuera-cortado 774 de 774 · espacio-8px 774 de 774 · toques-44 774 de 774 · no-se-pierde 774 de 774 · albaricoque-1 774 de 774 · linea-4px 522 de 522 · paradas=hoja 261 de 261 · contraste-texto 774 de 774 · contraste-graficos 3168 de 3168.

Estados: base (3 sin pagar; el primero ya venció el 5 y la app no lo marca), uno-pagado, todos-pagados, sin-deudas (camino real: quitar las deudas),
una-deuda, cuotas (`loadDemo('cuotas')`), siete (7 pagos, 2 pagados), dia-pago-hoy, sin-dia-pago (con los avisos de PRO), sin-basico, no-alcanza,
largo (nombres y montos largos), pro, quincena (el día de pago cae antes que dos pagos).

## Cada regla se vio fallar (sabotajes, `fallas.sh`; salida completa en `datos/falla-*.log`)

| Sabotaje (`FALLA=`) | Regla que tiene que fallar | Salida | Qué imprimió |
|---|---|---|---|
| `fuera` | fuera-cortado | 1 | 0 de 12 · «fuera rc-t 440→760 \| fuera de su fila rc-t «Ver los 3 pagos »» |
| `encima` (a 320) | fuera-cortado | 1 | 4 de 12 · «encimado «Ver los 3 pago» y «1 ya pagado»» |
| `espacio` | espacio-8px | 1 | 4 de 12 · «pegado div#hoyCajitas… / «Tus próximos pasos» 1px» |
| `toque` | toques-44 | 1 | 0 de 12 · «door rc-mes-fila 360.0×30.0» |
| `contraste` | contraste | 1 | texto 6 de 12 · ««Ver los 3 pagos del mes» 1.3 (#C9C3B8 sobre #DCDCF4)»; gráficos 42 de 46 · «tope 1.11» |
| `perdido` | no-se-pierde | 1 | 0 de 12 · «sale sin permiso: ["Ver los 3 pagos del mes","hasta el 24"]» |
| `nuevo` | no-se-pierde | 1 | 0 de 12 · «entra sin permiso: ["₡99,999"]» |
| `paradas` | paradas=hoja | 1 | 0 de 4 · «paradas [["Préstamo personal","toca pagar el 15","₡1",…» (y no-se-pierde 4 de 12: entra «₡1», no entró «₡165,000») |
| `linea` | linea-4px | 1 | 0 de 8 · «marca fuera del eje 19.0» |
| `albaricoque` | albaricoque-1 | 1 | 0 de 12 · «2» (y no-se-pierde: entra «Ya pagué») |
| `error` | consola | 1 | 1 de 13 · «sabotaje \| sabotaje» |
| `lento` (`cuadros.js`) | termina en 600 ms | 1 | 7 de 10 · «el movimiento dura 1200 ms (tope: 600)» |
| `sin-freno` (`cuadros.js`) | reducir movimiento | 1 | 9 de 10 · «con «reducir movimiento» algo se mueve o falta» |
| `dos-veces` (`cuadros.js`) | una sola vez | 1 | 9 de 10 · «se repite al volver a pintar Hoy» |
| `otra` (`toques.js`) | misma hoja | 1 | 4 de 6 · «no se pudo tocar #view .rc-ruta .rc-parada[data-id=d3]» |
| `muda` (`toques.js`) | se puede tocar | 1 | 2 de 6 · «no se pudo tocar #view button.rc-cab» |
| `pegada` (`vivo.js`) | «Ya pagué» con la capa | 1 | 27 de 30 · «(1) después de «Ya pagué»: franja d2 [] cab» |

Los sabotajes de `medir.js` corrieron a 440 con los estados base y uno-pagado (el de `encima`, a 320, que es donde muerde), todos con el código final.
La regla linea-4px, además, falló de verdad una vez mientras hacía la variante plegada (la marca quedaba a 26 px y no a 24).

## Ya venía así en la v8 de hoy

- A 320 px con un monto de diez cifras, la fila «Hasta tu día de pago» escribe su rótulo una letra por renglón (el bloque mide 559 px).
  Las dos propuestas lo arreglan (el número baja a su renglón). Antes y después: `v8-hoy-largo-320-dia.png` y `hoy-ordenado-largo-320-dia.png`.
- El pago que ya venció (Tarjeta, tocaba el 5 y hoy es 11) no lleva ninguna marca de atraso. No lo cambié.

## Votos y dudas para Wil

1. **Cuál va.** Las dos quitan el acceso redondo que Wil aprobó en la fila 4 del PASE. Recomiendo «El mes en el camino».
2. **Lo ya pagado: contado en el encabezado (propuesta) o con su parada y su ✓ (variante «todas»).** Recomiendo contado: 3 bloques en vez de 4,
   ningún monto repetido y la página no crece 160 px. Se pierde ver los ✓ sin tocar.
3. **El día de pago siempre es la última parada**, aunque caiga antes que algún pago (estado «quincena»: «hasta el 15» queda debajo de
   «toca pagar el 27»). Lo dejé último porque ese monto ya descuenta todos los pagos del mes. La otra opción es ordenarlo por fecha. Recomiendo último.

Dudas menores: en Hoy cada compra a cuotas es una parada con su fecha (la fila 32 del PASE las junta en «Tus cuotas», pero en Deudas);
un pago a medias sale con lo que falta, como en la franja, sin la palabra «Faltan».

## Defectos que quedan

- La línea entra al bloque desde arriba, pero no toca la franja: que «la franja es la primera parada» se entienda sin explicarlo no está probado con personas.
- Con 7 pagos la propuesta crece 179 px a 440 (268 a 320): los pagos que faltan no se pliegan.
- Con una sola deuda el camino es solo el tope y el día de pago: la línea casi no dice nada.
- Al pie del bloque, las horas son otro tema que los pagos del mes: comparten bloque para bajar a tres, no porque vayan juntas. (Su rótulo cabe en un renglón a 440; a 320 ocupa tres, igual que en la v8 de hoy.)
- «quincena»: ver voto 3.

## No comprobado en

- iPhone ni Safari (todo se midió en Chromium).
- El movimiento a ojo en un teléfono; solo cuadros sacados con el reloj de la animación.
- El recorrido de Hoy con la capa: los cuatro pasos encuentran lo que iluminan y no hay errores, pero no miré cómo queda la ventana sobre el camino.
- Lector de pantalla y teclado: las paradas son botones con texto; no se probó con VoiceOver.
- Personas: nadie que no sea yo leyó el camino.
- 7.114: solo se usó para las capturas «antes».

---

# Tercera propuesta · «Todo el mes en un camino» (`data-reac="camino-desde-arriba"`)

Agregada el 14 nov 2026 entre las 09:40Z y las 10:23Z, a pedido del hilo de diseño. No toca las dos propuestas de arriba ni sus números.

## Qué es

El camino nace en la franja azul. El próximo pago (el número grande, su deuda, su fecha y «Ya pagué») es la primera parada: lleva la marca resaltada
del camino (16 px con aro) y una línea de rayas que baja, entra al bloque de vidrio y sigue por los pagos que faltan hasta el día de pago.
El bloque es el de «El mes en el camino»: encabezado «Pagos de este mes ›» con «N ya pagados», paradas, día de pago y las horas al pie.
Las horas se quedan en Hoy, en el mismo lugar que en «El mes en el camino».

| Qué cambia contra «El mes en el camino» | Cómo |
|---|---|
| Texto y botón de la franja | Pasan del centro a la columna de los nombres del camino (alineados a la izquierda). Mismas frases, letras y colores. |
| Marca y línea de la franja | Nuevas, en el blanco de la franja (`--cr-on-franja`): mismo punto, aro y grosor que en Deudas. Ningún color nuevo. |
| Encabezado del bloque | Corrido a la columna de los nombres: la línea pasa por su izquierda. |
| Tramo que entra al bloque | De rayas (lo que falta), desde 4 px debajo del borde del bloque. |
| Texto nuevo · cifras nuevas | Ninguno · ninguna. |

Qué pasa con la línea cuando el próximo pago ya venció (en «base» hoy es 11 y la tarjeta tocaba el 5): **nada**. La marca y la línea son las mismas.
La app no tiene «vencido» en Hoy (la franja sigue diciendo «Toca pagar el 5 de noviembre.») y no inventé una marca ni una frase. Si Wil quiere que
se note, es una decisión con texto nuevo.

Qué pasa en cada estado:

| Estado | Qué se ve |
|---|---|
| base · uno-pagado · siete · cuotas · quincena | Marca en la franja y un solo camino hasta el día de pago; lo pagado, contado en el encabezado. |
| una-deuda | Marca en la franja y la línea baja directo al día de pago (bloque sin encabezado). «Recordármelo en el calendario» queda en la columna. |
| todos-pagados | ~~No hay próximo pago: la franja queda centrada como en la v8, sin marca ni línea, y el bloque queda como en «El mes en el camino».~~ Cambió: ver «Ajuste: con todo pagado» al final de esta sección. |
| sin-deudas | Hoy queda como la v8. |
| noche | Igual; la marca y la línea usan el claro de la franja de noche. |

## Alto de la página (440 × 956 y 320, px; `tablas.js`)

| Estado | Ancho | v8 de hoy | El mes en el camino | Todo el mes en un camino |
|---|---|---|---|---|
| base | 440 | 1164 | 1217 (+53) | 1217 (+53) |
| uno-pagado | 440 | 1184 | 1147 (−37) | 1147 (−37) |
| todos-pagados | 440 | 1054 | 956 (−98) | 956 (−98) |
| siete | 440 | 1178 | 1357 (+179) | 1357 (+179) |
| quincena | 440 | 1184 | 1217 (+33) | 1217 (+33) |
| una-deuda | 440 | 1106 | 1093 (−13) | 1093 (−13) |
| sin-deudas | 440 | 956 | 956 | 956 |
| base | 320 | 1219 | 1319 (+100) | 1331 (+112) |
| uno-pagado | 320 | 1239 | 1225 (−14) | 1237 (−2) |
| siete | 320 | 1227 | 1495 (+268) | 1509 (+282) |

A 440 mide lo mismo que «El mes en el camino»; a 320, 12 a 16 px más (la fecha de la franja pasa a dos renglones). Bloques: 3, igual.

El número grande se achica para caber en su columna (lo ajusta la v8 sola, con su misma regla): 68 px a 440 (igual), 64 a 390 (antes 68),
58 a 360 (antes 68) y 52 a 320 (antes 64).

## Pruebas

| Prueba | Resultado |
|---|---|
| `PROPS=camino-desde-arriba node medir.js` (9 anchos, día y noche, 14 estados) | 5031 de 5031 |
| lo mismo en inglés (`EN=1`, 320 y 440) | 1118 de 1118 |
| `CUALES=camino-desde-arriba node toques.js` (18 funciones, clics reales) | 18 de 18 llegan a lo mismo y sin errores |
| `PROP=camino-desde-arriba node cuadros.js` (movimiento) | 10 de 10 |
| `vivo.js` (ahora con esta propuesta: «Ya pagué» tres veces, pestañas, recorrido) | 37 de 37 (las tres propuestas y las variantes) |

Desglose de `medir.js`: consola 261 de 261 · fuera-cortado 252 de 252 · espacio-8px 252 de 252 · linea-4px 252 de 252 · franja-camino 252 de 252 · espacio-8px-franja 252 de 252 · toques-44 252 de 252 · no-se-pierde 252 de 252 · albaricoque-1 252 de 252 · paradas=hoja 126 de 126 · contraste-texto 252 de 252 · contraste-graficos 2376 de 2376.

Toques: iguales a «El mes en el camino» (tabla en `datos/toques-camino-desde-arriba.md`).

Reglas nuevas:
- `franja-camino`: la marca y la línea de la franja van en el eje de la línea del bloque (±0,6 px) y a la altura del número grande; 4 px libres
  debajo del aro, antes del bloque y dentro del bloque; 8 px o más entre la marca o la línea y cualquier texto o botón de la franja y del encabezado;
  sin próximo pago no hay marca ni línea.
- `espacio-8px-franja`: «todo con su espacio» (`espacio-lib.js`, 8 px) dentro de la franja, contra la v8 de hoy.
- Contraste (peor píxel) de la marca, su aro y la línea de la franja arriba, al medio y abajo, y del tramo que entra al bloque.

Contraste medido (el peor de todos los anchos y estados):

| Qué | De día | De noche |
|---|---|---|
| Marca y aro de la franja | 7,36:1 (#FFFFFF sobre #304DB5) | 9,36:1 |
| Línea de la franja, arriba y al medio | 7,36:1 | 9,36:1 |
| Línea de la franja, abajo (sobre el desvanecido) | 4,87:1 (#FCFCFC sobre #556BBB) | 9,17:1 (#ECE7DD sobre #2E3862) |
| Tramo que entra al bloque (sobre lo más azul del vidrio) | 4,64:1 (#304DB5 sobre #C3CCF3) | 7,28:1 (#B5C6FF sobre #2E344D) |
| Puntos del bloque | 3,38:1 (#009276 sobre #F4EDEA) | 4,6:1 (#C889D7 sobre #323549) |

Movimiento (440, de día; cuadros en `cuadros/camino-desde-arriba-base-440-dia-NNNms.png`): la línea de la franja es el primer tramo.

| ms | franja | entrada | tramo 3 | tramo 4 | tope |
|---|---|---|---|---|---|
| 0 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| 100 | 0.89 | 0.00 | 0.00 | 0.00 | 0.00 |
| 200 | 1.00 | 0.78 | 0.00 | 0.00 | 0.00 |
| 300 | 1.00 | 1.00 | 0.67 | 0.00 | 0.00 |
| 400 | 1.00 | 1.00 | 1.00 | 0.56 | 0.00 |
| 500 | 1.00 | 1.00 | 1.00 | 1.00 | 0.49 |
| 600 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |

## Cada regla nueva se vio fallar (a 440, base y uno-pagado; `datos/falla-medir-franja-*.log`, `datos/falla-cuadros-arriba-*.log`)

| Sabotaje (`FALLA=`) | Regla | Salida | Qué imprimió |
|---|---|---|---|
| `franja-eje` | franja-camino | 1 | 0 de 4 · «línea de la franja fuera del eje 6.0» |
| `franja-pegada` | franja-camino | 1 | 0 de 4 · ««₡140,000» a 3.0 px de la marca» |
| `franja-espacio` | espacio-8px-franja | 1 | 0 de 4 · «pegado button.btn.wide «Ya pagué» / «Toca pagar el 5 de noviembre» 3px» |
| `franja-contraste` | contraste-gráficos | 1 | 20 de 40 · «franja-marca 2.48 (#5E76CC sobre #2F3C6E)» |
| `lento` (`cuadros.js`) | termina en 600 ms | 1 | 7 de 10 · «el movimiento dura 1237.5 ms (tope: 600)» |
| `sin-freno` (`cuadros.js`) | reducir movimiento | 1 | 9 de 10 · «con «reducir movimiento» algo se mueve o falta» |
| `dos-veces` (`cuadros.js`) | una sola vez | 1 | 9 de 10 · «se repite al volver a pintar Hoy» |

El primer intento de `franja-espacio` (2 px debajo de la fecha) salió con 0: no mordía. Lo cambié por el botón a 2 px de la fecha y salió con 1.
La regla fuera-cortado falló de verdad una vez con esta propuesta: a 320, con una sola deuda, la flecha de «Recordármelo en el calendario»
se salía 9 px de la pantalla («fuera chev 323→329»). Arreglado (la frase baja de renglón) y vuelto a medir.

## Las dos propuestas de antes, después de este cambio

`reac.js` y `reac.css` son compartidos, así que volví a medir lo anterior con el código final: `medir.js` a 320 y 440 con las cuatro pasadas de antes,
2136 de 2136 (ahora también mide el contraste del tramo de entrada); `cuadros.js` de «El mes en el camino», 10 de 10; `vivo.js`, 37 de 37.
La corrida completa de 9 anchos de esas pasadas (9378 de 9378) es de antes de este cambio: no la repetí.

## Defectos que quedan

- ~~Con todo pagado la franja vuelve al centro (no hay primera parada): al pagar el último pago, el texto de la franja salta de la izquierda al centro.~~ Resuelto: ver «Ajuste: con todo pagado».
- La franja de Hoy queda alineada a la izquierda y las de las otras pestañas siguen al centro. No lo medí ni lo comparé pestaña por pestaña.
- A 320 el número grande baja de 64 a 52 px y la fecha de la franja ocupa dos renglones.
- A 320, con «N ya pagados», el encabezado «Pagos de este mes» ocupa dos renglones.
- Los de «El mes en el camino» que siguen: con 7 pagos crece 179 px; «quincena» («hasta el 15» debajo de «toca pagar el 27»); las horas al pie son otro tema.

## No probado

- iPhone ni Safari. El movimiento a ojo en un teléfono.
- ~~El recorrido de Hoy: sus cuatro pasos encuentran lo que iluminan con esta propuesta, pero no miré cómo queda la ventana sobre la franja alineada a la izquierda.~~ Mirado: ver «Ajuste: con todo pagado».
- ~~Contraste del texto de la franja: no se volvió a medir (mismas letras y colores sobre el mismo azul; solo cambió la alineación).~~ Medido: ver «Ajuste: con todo pagado».
- VoiceOver, teclado y personas.
- La franja con la app a media animación del número (carretes): las capturas son con el número quieto.

## Crítica en tres renglones

Queda mejor que «El mes en el camino»: arregla su defecto principal (la línea no tocaba la franja) y Hoy pasa a ser una sola lectura de arriba a abajo, igual que Deudas.
Lo que cuesta: la franja pierde el centrado, a 320 el número grande se achica (64 → 52 px) y con todo pagado la franja vuelve al centro, que es un salto visible.
Yo la elegiría, pero primero resolvería ese salto (la franja de «todo pagado» también a la izquierda, con el ✓ como marca) y la probaría con 5 personas.


## Ajuste: con todo pagado la franja también es la primera parada (14 nov, 10:25Z–10:46Z)

Los números de esta parte reemplazan a los de «Pruebas» de más arriba en esta sección (5031 de 5031 y 1118 de 1118 eran de antes del ajuste).

Qué cambió:
- Con todo el mes pagado, la franja («Todo lo de este mes está pagado») va a la izquierda, en la misma columna, y es la primera parada del camino.
- Marca: el punto de siempre (12 px, sin aro), en el blanco de la franja. Es lo que hace Deudas con una parada pagada este mes: «la pagada este mes
  no cambia de punto» (`../reacomodo-deudas/reac.css`, línea 48). La línea va llena, como lo ya caminado en Deudas (`.rc-llena`), desde la marca hasta el
  día de pago. No usé el punto hueco de Deudas: allá es para una deuda que ya está en ₡0, y su revisión anotó que se confundía con el aro.
- Ya no queda el palito suelto encima de la marca del día de pago: es el final de la línea que viene de la franja.
- Al pagar el último pago el texto no salta: la columna queda en 80 px antes y después (a 440).
- «Sin deudas» sigue como la v8.

Alto con todo pagado: 956 a 440 (igual que antes del ajuste; v8 de hoy 1054) y 1079 a 320 (antes 1055; v8 de hoy 1139): el título ocupa dos renglones a 320.

| Prueba | Resultado |
|---|---|
| `PROPS=camino-desde-arriba node medir.js` (9 anchos, día y noche, 14 estados) | 5355 de 5355 |
| lo mismo en inglés (`EN=1`, 320 y 440) | 1190 de 1190 |
| `PROP=camino-desde-arriba node cuadros.js` (base) | 10 de 10 |
| `PROP=camino-desde-arriba ST=todos-pagados node cuadros.js` | 10 de 10 (franja 0→1 en 300 ms, entrada 0→1 en 500 ms, tope a los 600 ms) |
| `vivo.js` (con el paso nuevo: pagar el último y comprobar que la columna no se mueve) | 38 de 38 |

Desglose de `medir.js`: consola 261 de 261 · fuera-cortado 252 de 252 · espacio-8px 252 de 252 · linea-4px 252 de 252 · franja-camino 252 de 252 · espacio-8px-franja 252 de 252 · toques-44 252 de 252 · no-se-pierde 252 de 252 · albaricoque-1 252 de 252 · paradas=hoja 126 de 126 · contraste-texto 504 de 504 · contraste-graficos 2448 de 2448.
Sube de 5031 a 5355 porque ahora mide también el texto de la franja (contraste-texto: 252 fotos de la franja más) y la marca y la línea de «todo pagado».

Contraste del texto de la franja, ahora a la izquierda (peor píxel de 252 fotos): 5,77:1 de día («Tu próximo pago», #DCE3F7 sobre #344CB4, 12 px) y
7,06:1 de noche. Ninguno baja de 4,5:1.
Marca y línea con todo pagado: marca 7,36:1 de día y 9,36:1 de noche; línea abajo, sobre el desvanecido, 4,85:1 de día y 9,17:1 de noche;
tramo que entra al bloque 4,62:1 de día y 7,33:1 de noche.

Sabotajes nuevos, vistos fallar:

| Sabotaje | Regla | Salida | Qué imprimió |
|---|---|---|---|
| `FALLA=salto node vivo.js` (con todo pagado la franja vuelve al centro) | la columna no se mueve | 1 | 37 de 38 · «al pagar el último pago el texto de la franja salta: columna 80 → 68» |
| `FALLA=franja-texto` (`medir.js`) | contraste-texto en la franja | 1 | 4 de 8 · ««Tarjeta» 2.51 (#5E76CC sobre #2C3C6C)» |

Los cuatro sabotajes de la franja de antes se corrieron otra vez con el código final, ahora con los estados base y todos-pagados: los cuatro salieron con 1.
`franja-pegada` y `franja-espacio` solo muerden con próximo pago (2 de 4): mueven el número grande y el botón, que con todo pagado no están.

El recorrido de Hoy, mirado (`recorrido.js`, 440, de día; capturas `capturas/recorrido-camino-desde-arriba-base-440-dia-paso-1.png` a `-paso-4.png`,
y `recorrido-v8-base-440-dia-paso-N.png` para comparar): ilumina bien. El paso 2 ilumina el mismo rectángulo que en la v8 (20,164 a 420,408) y adentro
quedan la marca, el número, la fecha y «Ya pagué»; el círculo de «tocá aquí» sigue al botón. Un detalle: la línea de la franja sigue 28 px por debajo
de la ventana y esa punta queda oscurecida. Los pasos 1 (horas, al pie del bloque) y 3 (día de pago) iluminan su fila entera. 0 errores de consola.

No probado en este ajuste: `medir.js` de las otras propuestas no se repitió (este cambio solo entra con `camino-desde-arriba`; `vivo.js`, que las
cubre, dio 38 de 38); el recorrido solo se miró a 440 de día y en el estado base; iPhone y Safari.

Crítica, al día: sigue siendo mejor que «El mes en el camino» y ya no tiene el salto. Lo que queda en contra: a 320 el número grande se achica
(64 → 52 px), y la franja de Hoy va a la izquierda mientras las otras pestañas siguen al centro.
