# rtest.py — pruebas de 6l R («Tu plata» con «Tu mes»)

Escrita desde el spec (`docs/HOMECOMING-v7-SPEC.md`, 6l R, aprobado por Wilmer el 3 oct) por un agente que no construye (regla 12). El material de `docs/investigacion/2026-10-03/presupuesto-a/` solo sirvió para escoger números de ejemplo. Lo que dice el diseño y no dice el spec quedó como `info_*`, que solo se imprime.

**Cómo se corre:**
```
cd pruebas
CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome python rtest.py [carpeta-de-la-app]   # o APP=carpeta; sin nada: ../app
SOLO=r09 python rtest.py      # un caso; SOLO=r1 corre r1x; SOLO=rc corre los controles
```
- Estilo de `qtest.py` / `iniciotest.py`: Playwright, un JSON por caso, las claves `ok_*` tienen que ser verdaderas y hay un `assert` al final.
- Reloj fijo: 3 de octubre de 2026, 10:00, zona `America/Costa_Rica`. r11 usa también el 25 de octubre y r15 el 15 de noviembre.
- Servidor http propio en un puerto al azar entre 20000 y 60000, con los service workers bloqueados.
- Es autónoma: no lee `iniciotest.py`.
- **Datos:** el estado se escribe a mano en la prueba. `BASE` es el ejemplo «base» de la app con aguinaldo 0, nombre «Ana», recorrido visto y consejos vistos. Se pone en localStorage y la app se abre dos veces: la primera vez da los logros y saca sus avisos, que tapan clics.
- **Los números esperados** salen de `partes()`, un modelo escrito en la prueba desde «La cuenta cuadra siempre». Usa `Math.round` de JS, porque `round()` de Python redondea al par.
- **Cómo lee:** todo se lee de la pantalla (DOM) con `window.__rt` (`RT_JS`), cargado como script de inicio. No toca la app.
  - La lista se busca por su título, «Tu mes» / «Your month». Si no está, usa `#payOrder`.
  - Las filas se buscan por su etiqueta.
  - El total es el texto «Lo que te queda ₡X» / «No alcanza por ₡X» que no es botón.
  - Así un elemento que todavía no existe da `ok_*=false`, nunca una excepción.
- **Apoyo:** `S` se usa solo de apoyo. También `loadDemo()` en r15 y `tourEl()` en r17, para saber qué ilumina el recorrido.
- **Duración:** unos 5 minutos.

## Resultado contra 475c08b (`contra-475c08b.txt`)

- **28 casos:** 19 de 6l R (r01–r19) y 9 controles (rc1–rc9).
- **r01–r19:** los 19 fallan. Todos dan `ok_*=false` por lo que leen en la pantalla, sin excepciones ni errores de consola.
- **rc1–rc9:** los 9 pasan. Es lo que no tiene que cambiar.

## Además: contra la maqueta del diseño (`contra-maqueta.txt`, `mutantes.py`)

Para saber que las pruebas **pueden pasar** y que cada una **atrapa lo que busca**, corrí `rtest.py` contra copias de 475c08b con `mock.js` v3 inyectado. `mock.js` es la maqueta del diseñador (`scratchpad/presupuesto-a/trabajo-final/`).

**La copia «buena»:**
- `__V={incomeEn:true}`.
- Más lo que la maqueta no trae: aguinaldo 0 en los ejemplos (R7) y el paso 3 con partes redondeadas.
- Ahí tienen que pasar los 28 casos.

**Las copias con una decisión de 6l R al revés:**
- Cada una usa las variantes `__V` de la misma maqueta: `door`, `label:'b'`, `incomeTap:false`, `fundScroll:false`, `nbsp:false`, `oldMo`, `debtsHere:false`, `terminadas:'c'` y `'a0'`, `payHist:false`, `centimos:false`, `tipAfter:false`, `tourText:false`, `incomeEn:false`.
- Una copia más va sin R7.
- En cada copia, el caso tiene que fallar en la clave que busca.
- El resultado está al final de `contra-maqueta.txt`.

Las copias viven en esta carpeta del scratchpad (`appmock*`). No son código para la app.

**Resultado:** la copia buena pasa los 28 casos, y las 15 copias con una decisión al revés fallan donde tienen que fallar. Así se atrapó cada una:

| Copia | Decisión al revés | Lo atrapa |
|---|---|---|
| `door` | R2 «no» | r02 |
| `label_b` | R1 (b) | r01 (bajada y título viejo) |
| `incomeTap` | R3 «no» | r04 |
| `fundScroll` | R4 (b/c) | r06 |
| `nbsp` | «al mes» con espacio normal | r05, solo con ₡500 y $50 |
| `oldMo` | columna de v2 | r05 (3 renglones a 320) |
| `debtsHere` | R5 «no» | r07 |
| `term_c` | resta el plan sin deudas | r08, r09 |
| `term_a0` | ₡520,000 con ✓ por ₡50,000 pagados | r09, r11 |
| `payHist` | «Cuánto pago al mes» en vez del historial | r09, r11 |
| `centimos` | resta exacta | r13 (.40/.60, ,5 y por día), r14 |
| `tipAfter` | R9 «no» | r16 |
| `tourText` | recorrido de la punta | r17 |
| `incomeEn` | «Take-home pay» | r18 |
| `sin_r7` | ejemplos con aguinaldo | r15 |

Con `nbsp`, las filas de ₡60,000 pasan igual: la maqueta pone el monto en un `span` que no se parte, y «al mes» cabe junto en otro renglón. Ojo: esa variante solo se atrapa con los montos cortos.

## Caso por caso

| Caso | Qué parte del spec prueba (cita de 6l R) | Por qué falla en 475c08b (valor leído) |
|---|---|---|
| r01 | «La lista se llama **«Tu mes»** / «Your month» (R1 a), sin bajada. Reemplaza «Cuando te pagan, en este orden».» y «"Tu mes" nombra un solo lugar, la lista de Tu plata». Cuenta «Tu mes» como palabra entera en las 4 pestañas, el recibo y cada hoja que se abre desde la lista y la tarjeta del ahorro | Título «Cuando te pagan, en este orden». Debajo, «Un orden sencillo…». «Tu mes» sale 0 veces |
| r02 | «Sin «Ver de dónde sale ›» (R2); la pestaña Hoy lo conserva.» | Tu plata tiene 1 enlace al recibo («Ver de dónde sale»). La parte de Hoy pasa |
| r03 | «Filas, de arriba abajo: «Te llega al mes» … «Lo básico» … «Tus deudas…» … «Apartá tu ahorro de emergencia…» … «Gastos del año»» y «la lista empieza con «Te llega al mes»»; el total «Al final» | Filas: «Lo básico», «Tus deudas», «Apartá…», «Gastos del año». No hay «Te llega al mes» ni total. Sigue igual: «Lo básico · Casa, comida… · ₡800,000» |
| r04 | ««Te llega al mes» → la hoja del ingreso (R3).» Al guardar ₡1,500,000, la fila, el número y el total cambian (₡91,292) | No hay fila que tocar. No abre nada y la lista no cambia |
| r05 | «El monto va en dos renglones, «al mes» abajo» y «`per_mo_amt` lleva espacio duro». ₡60,000 (390 y 320), ₡500 (320), ₡1,234,567 (390) y $50 en inglés (320). Ninguna palabra partida | La fila dice «₡60,000», sin «al mes». No cambia: a 320, «Apartá tu ahorro de emergencia» en 2 renglones |
| r06 | «→ baja a la tarjeta del ahorro (R4 a)»: sin hoja, en Tu plata, con ₡1,800,000 a la vista | Abre la hoja «Agregué a mi ahorro», y la tarjeta queda fuera de la pantalla (su monto a 942 px, con 764 de alto útil) |
| r07 | ««Tus deudas · Al mes, en total» → «Pagos de este mes» encima de Tu plata, sin ir a Hoy (R5).» Mismo monto que Deudas › Tu plan. Cerrar y el atrás dejan en Tu plata. Con una sola deuda, igual | Subtítulo «Tus pagos de este mes». El toque salta a Hoy (pestaña `today`). Con una deuda, ni abre la hoja |
| r08 | «Sin deudas con saldo (R6 a), lo que pagaste … desde el último día de pago» y «La fila «Tus deudas» sale solo si la parte de deudas es mayor que 0»: 3 deudas en ₡0, nada pagado desde el 24 de set. → 561,292 en lista, arriba, Hoy y recibo | Arriba, Hoy y recibo dicen ₡41,292: siguen restando ₡520,000. No hay total en la lista |
| r09 | R6 a con el último pago (₡50,000 hoy) menor que el plan: «dice «Tus pagos de este mes» con lo pagado, lleva «Pagadas este mes ✓» solo si lo pagado llega al pago al mes, y abre «Historial de pagos»». Total 511,292; el recibo resta −₡50,000 | Sin fila. Total ₡41,292 en todas partes. El recibo resta −₡520,000 |
| r10 | R6 a cuando lo pagado (520,000 desde el 24) llega al plan: «Pagadas este mes ✓» con ₡520,000 | La punta esconde la fila «Tus deudas» sin deudas con saldo, y la lista no tiene total. Arriba y Hoy ya dan 41,292 por casualidad: restan el plan |
| r11 | «Si la última se pagó después del día de pago y antes de fin de mes, la fila sigue diciendo «este mes» hasta el siguiente día de pago». Pagada el 28 set., hoy 3 oct.: ₡50,000 e historial con ese pago primero, sin «₡0». «(pagos que no son «extra»)»: un pago «extra» de ₡100,000 no cuenta. «desde el siguiente día de pago, 0»: el 25 oct., sin fila y ₡561,292 | Sin fila. ₡41,292 en todas partes, el 3 y el 25 de octubre |
| r12 | «Al final, el total «Lo que te queda {monto}» / «No alcanza por {monto}». Es texto plano, con una raya más gruesa arriba, y no se toca. Reemplaza «Lo que te queda: unos {week} por semana.» (R8)». Se revisa que no sea botón, ni tenga tabindex, role o `data-action`, cursor de mano, ✓ ni flecha visible. La raya tiene que ser más gruesa que la de las filas. Tocarlo no cambia nada. Con lo básico ₡950,000: «No alcanza por ₡108,708» | No hay total. Sigue la línea «Lo que te queda: unos ₡9,000 por semana.» en la lista |
| r13 | ««Te llega al mes» − filas = total = Hoy = recibo» y «Una sola función da las cinco partes, cada una redondeada como money()… Cambia ₡1 en Hoy, el recibo, «por día» y «por semana»». Son 10 escenarios: base, no alcanza, ahorro 0, sin deudas, cuotas, dólares, .40/.60, ,5 exacto, sin salario y «por día» (1,450,017.50 / 800,000.40) | Sin fila de ingreso no hay resta. Con .40/.60 y ,5 exacto, Hoy, arriba y el recibo dicen ₡41,292 contra 41,291 de las partes; el recibo, además, no cuadra consigo mismo. En «por día», ₡41,309 contra 41,310, y el recibo dice «unos ₡1,376 por día» contra 1,377 |
| r14 | «= paso 3 de Armá tu plan», con céntimos: «el recibo de hoy dice ₡96,817 (la cuenta exacta, 96,816.98) y sus filas restan ₡96,816; con las partes redondeadas dice ₡96,816». Todo por clics, desde la bienvenida | Arriba, Hoy y el recibo dicen ₡96,817, pero las filas del recibo restan 96,816. El paso 3 ya dice ₡96,816, porque usa el mínimo redondeado hacia arriba: hoy la app se contradice en ₡1 |
| r15 | «Datos de ejemplo: aguinaldo 0 en los 7 (R7). Del 1 de noviembre al 20 de diciembre, Hoy pide el aguinaldo.» Revisa el campo «Monto del aguinaldo» de los 7. El 15 nov. se usa «Ver con datos de ejemplo» de la bienvenida | Campos con 1450000, 1200000, 780000, 2400000, 650000, 900000 y 750000. El 15 nov., Hoy no muestra «Tu aguinaldo» (no hay tarjeta de pasos) |
| r16 | «El consejo del día va debajo del ahorro (R9).» | Consejo de 1,140 a 1,293 px; el ahorro empieza a 1,311 px |
| r17 | «Recorrido, paso 2: ilumina la lista entera, con «TU MES», y dice «Tu mes» / «Lo que te llega, menos lo que sale, es lo que te queda.»» y en inglés «Your month» / «What comes in, minus what goes out, is what you have left.». Se mide a 390 × 844, 360 × 740 y 320 × 568: el título y «Te llega al mes» dentro del marco, y la tarjeta sin tapar el título | Dice «Cuando te pagan» / «Seguí este orden…». Ilumina solo la fila «Lo básico» |
| r18 | «Inglés: «What comes in each month» en lugar de «Take-home pay» (la fila y el recibo de Hoy) y de «Take-home pay a month» (la hoja del ingreso)» y «Your month» | Título «When you get paid, in this order». El recibo dice «Take-home pay» y la hoja «Take-home pay a month» |
| r19 | Regla de CLAUDE.md «nada fuera de pantalla a … 320 px», con la lista de 6l R: 5 filas y total, nada fuera de la tarjeta, ninguna palabra partida, de día y de noche, ES y EN. Y de «Va incluido» (para-wilmer, aceptado con «todas las recomendaciones»): «A 320 px, «emergencia» ya no se parte» | 4 filas y sin total. Con «lo que puedas» y «Apartado ✓», «emergencia» se parte a 320 px. Nada se sale, eso sí |

### Controles (pasan en 475c08b; lo que 6l R no cambia)

| Control | Grupo | Qué asegura |
|---|---|---|
| rc1 | La lista (r01–r04, r12) | «Lo básico» (₡800,000) abre su hoja. «Gastos del año» (₡28,708) baja a su tarjeta. Arriba, «Lo que te queda» ₡41,292 con «Por semana: unos ₡9,000». El recibo de Hoy conserva «Hasta que te paguen» y «Te quedan ₡41,292» |
| rc2 | El ahorro (r05, r06) | «Agregué» abre su hoja. Anotar ₡60,000 pone «Apartado ✓» y el ahorro sube a ₡1,860,000 |
| rc3 | Deudas y R6 (r07–r11) | Con deudas con saldo, un pago de ₡50,000 hoy no cambia la parte de deudas: sigue ₡520,000 y quedan ₡41,292 |
| rc4 | La cuenta (r13, r14) | Sin céntimos, arriba, Hoy, título, total y resta del recibo dan 41,292 |
| rc5 | Aguinaldo (r15) | El 3 de octubre Hoy no lo pide. Anotarlo muestra el plan («te sugiero») |
| rc6 | Consejo (r16) | La frase del día sigue en Tu plata |
| rc7 | Recorrido (r17) | El paso 1 dice «Lo que te queda» e ilumina la tarjeta del número |
| rc8 | Inglés (r18) | La pestaña sigue «Money», arriba sigue «What you have left» con «Per week», y el recibo sigue «Until payday» |
| rc9 | 320 px (r19) | Hoy y Tu plata no se corren de lado, de día ni de noche |

## Supuestos y dudas del spec (para quien construye y para Wilmer)

1. **«Desde el último día de pago», ¿incluye el día de pago?** El modelo dice que sí (`fecha >= último día de pago`). Ningún caso tiene un pago justo ese día, así que la prueba no decide eso.
2. **Redondeo de «Gastos del año»:** el modelo suma cada gasto ÷ 12 ya redondeado, como hoy muestra la tarjeta (₡1,208 + ₡17,500 + ₡10,000). Con los datos de la prueba da lo mismo que redondear la suma. El spec no dice cuál de las dos.
3. **Con ✓, ¿qué dice el subtítulo de «Tus deudas»?** Sin deudas con saldo y con lo pagado que llega al plan, la prueba pide que la fila contenga «Pagadas este mes ✓» (r10). No exige que también diga «Tus pagos de este mes»: el spec dice «lleva «Pagadas este mes ✓»» sin aclarar si reemplaza al subtítulo.
4. **El recibo sin pago a deudas:** cuando la parte de deudas es 0, el spec no dice si la línea «Pago a deudas» desaparece o dice −₡0. Quedó como `info_recibo_sin_pago_a_deudas`. Lo que sí se exige es que el recibo cuadre.
5. **«Ilumina la lista entera»:** en 475c08b, lo muy alto se corta entre dos filas (6l G).
   - A 390 × 844, la lista con la maqueta mide más que el marco. El diseño decía que a 390 «cabe la lista entera», pero la maqueta no lo cumple con estos datos.
   - Por eso la prueba exige que lo iluminado sea la lista (apoyo: `tourEl()`), y que el título y «Te llega al mes» queden dentro del marco.
   - Que la lista entera quepa en el marco quedó como `info_`.
6. **Fila del ahorro sin monto («lo que puedas»):** el spec no dice si lleva «al mes». Solo se imprime (`info_sin_monto`).
7. **«No más renglones que hoy»:** solo se exige lo que ya mide la punta (a 320, «Apartá tu ahorro de emergencia» en 2 renglones con ₡60,000). La excepción del inglés con $50 o ₡500 (un renglón más) no se prueba.
8. **Numeración:** el spec dice «r01–r15». Aquí hay r01–r19 más rc1–rc9, numerados por el spec. No calzan con la tabla r01–r15 del diseño (`diseno-final.md` §7).
9. **El paso 3 ya dice ₡96,816 en 475c08b** (r14), y Hoy, arriba y el recibo dicen ₡96,817. La causa es que el paso 3 usa el mínimo redondeado hacia arriba (`dueMin`) y la bienvenida guarda el pago con céntimos. O sea, hoy la app ya se contradice en ₡1 entre el paso 3 y Hoy. Con «una sola función da las cinco partes» se arregla.
10. **Lo que puede chocar con otras tandas:**
    - r14 usa la bienvenida, Armá tu plan hasta el paso 3 (`#wFund`, `#wFundR`) y una deuda del mismo monto que la de la bienvenida, para que «Faltan de anotar» no entre.
    - Si v7.56 o M cambian esos campos, revisar r14.
    - Ninguna prueba usa Ajustes: la hoja del ingreso se abre desde la lista (r04) o desde «Change» del recibo (r18).

## No comprobado

- **No comprobado en iPhone ni en Safari.** Todo se midió en Chromium 1194 de Linux. Los renglones a 320 px (r05, r19) pueden partir distinto con la letra del iPhone.
- **El revisor:** el `revisor-entrega` no lo corrí yo; lo tiene que correr el orquestador.
