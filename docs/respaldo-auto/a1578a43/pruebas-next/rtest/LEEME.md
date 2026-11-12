# rtest.py — pruebas de 6l R («Tu plata» con «Tu mes»), v2

Escrita desde el spec (`docs/HOMECOMING-v7-SPEC.md`, 6l R, aprobado por Wilmer el 3 oct) por un agente que no construye (regla 12). El material de `docs/investigacion/2026-10-03/presupuesto-a/` solo sirvió para escoger números de ejemplo. Lo que dice el diseño y no dice el spec quedó como `info_*`, que solo se imprime.

La v2 aplica la crítica independiente (`CRITICA.md`; archivos del crítico en `scratchpad/critica-r/`). Lo que acepté está en «Qué cambió en v2». Lo que rechacé, con su motivo, está al final. La v1 quedó en `antes/`.

**Cómo se corre:**
```
cd pruebas
CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome python rtest.py [carpeta-de-la-app]   # o APP=carpeta; sin nada: ../app
SOLO=r09 python rtest.py      # un caso; SOLO=r1 corre r1x; SOLO=rc corre los controles
```
- Estilo de `qtest.py` / `iniciotest.py`: Playwright, un JSON por caso y un `assert` al final.
- **Tres clases de claves:**
  - `ok_*` tienen que ser verdaderas: es lo que pide 6l R.
  - `pre_*` también tienen que ser verdaderas, pero solo dicen que la prueba pudo **preparar** el caso. Si una es falsa, el caso dice «NO SE PUDO PREPARAR»: no es una falla de 6l R, hay que mirar la prueba. `pre_datos_cargados` va en todos los casos.
  - `info_*` y lo demás solo se imprime.
- Reloj fijo: 3 de octubre de 2026, 10:00, zona `America/Costa_Rica`. r11 usa también el 25 de octubre y r15 el 15 de noviembre.
- Servidor http propio en un puerto al azar entre 20000 y 60000, con los service workers bloqueados. Es autónoma: no lee otras pruebas.
- **Datos:** el estado se escribe a mano en la prueba. `BASE` es el ejemplo «base» de la app con aguinaldo 0, nombre «Ana», recorrido visto y consejos vistos. Se pone en localStorage y la app se abre dos veces: la primera da los logros y sus avisos, que tapan clics.
- **Los números esperados** salen de `partes()`, un modelo escrito en la prueba desde «La cuenta cuadra siempre». Usa `Math.round` de JS, porque `round()` de Python redondea al par.
- **Cómo lee:** todo se lee de la pantalla (DOM) con `window.__rt` (`RT_JS`), cargado como script de inicio. No toca la app. Un elemento que todavía no existe da `ok_*=false`, nunca una excepción.
- **Esperas:** después de cada toque, `quieto()` espera a que la página deje de moverse (página, hoja, recorrido, pestaña y animaciones con fin; la misma foto 4 veces seguidas, cada 70 ms). Ya no hay esperas fijas después de tocar; solo al abrir la app.
- **Duración:** de 9 a 10½ minutos, medido con la máquina cargada (carga 7–13 en 4 núcleos, otros agentes corriendo). Libre no lo medí.

## Qué cambió en v2 (crítica aceptada)

| Punto de la crítica | Arreglo |
|---|---|
| 1. r01 no atrapa «Ver tu mes ›» ni una hoja «Tu mes» | r01 cuenta «tu mes» **sin distinguir mayúsculas** y toca **cada botón de Tu plata** y **cada puerta de Hoy** (`recorrer()`), con el recibo incluido. Atrapa `x1`, una hoja «Tu mes» que abre «Ver el mes ›» y una puerta «Este mes ›» en Hoy |
| 2. R6 con deudas mezcladas (`x4`) | Caso nuevo **r20** (el `x_mixtas` del crítico) |
| 2. ✓ con los mínimos (`x3`) | Caso nuevo **r21** (el `x_check_entre` del crítico) |
| 3. «por semana» que cambia ₡1 (`x8`) | Escenario **`semana`** en r13 (lo básico ₡837,002.40: 4,290 → 143 por día → ₡1,000 por semana) |
| 4. r12 rechaza la raya en el contenedor (`x7`) | La raya se mide **donde se ve**: la más gruesa entre la última fila y el texto del total (bordes, `<hr>`, barritas de hasta 6 px, `::before`/`::after`), contra la más gruesa entre dos filas. Pasa con `x7` y con la raya puesta como borde de la última fila |
| 5. Signos «−» (`x5b`) | `ok_sin_signos_menos` en r03, con «Lo que te queda» y con «No alcanza por» |
| 6. R2 con otro nombre (`x1b`) | r02 toca cada botón de Tu plata: ninguno abre el recibo (`ok_ningun_boton_de_tu_plata_abre_el_recibo`) |
| 7. r17 da por buena una caja más grande (`x6`) | Lo iluminado tiene que estar **dentro** de la tarjeta de la lista; el marco no puede tomar el número de arriba; a 390 × 844 (ES y EN) **las 5 filas y el total** quedan dentro del marco |
| 9. r06 depende del alto | r06 ya no centra la fila: la deja justo encima de las pestañas, con la tarjeta del ahorro abajo (`pre_`), y exige que **la página baje** (el `x_fila_ahorro_mueve` del crítico) |
| 9. Claves de preparación con `ok_` | Ahora son `pre_` |
| 9. «No más renglones que hoy» casi no se mide | r05 mide los renglones de la fila del ahorro en **10 combinaciones** (ES/EN, 390/320, ₡500 a ₡1,234,567, $50) contra los de 475c08b; uno más solo en inglés a 320 con $50 o ₡500 |
| 9. r11 «ninguna hoja dice ₡0» | Pasó a `info_` |
| 4.4 «nombres nuevos en el recibo» | rc1 (control) exige los 5 nombres del recibo en español; r18 los de inglés (solo cambia el primero) |
| 4.10 «esos textos salen de la app» en inglés | r18: ningún título «When you get paid» / «When you get paid, in this order» |
| 5. Selectores frágiles | r05 busca la etiqueta por su texto (no por `.name`); r07 lee «Al mes, en total» del texto de la fila (no de `<small>`) y el monto de Tu plan también por el título de la tarjeta; r15 busca «Tu aguinaldo» en Hoy aunque no haya `#stepsCard`; r15 marca `pre_` si `loadDemo` no está |

**Agregado mío:** r10 tiene un segundo escenario. Con ₡600,000 pagados (la última cuota cerró la deuda con más que su parte del plan), la parte de deudas es lo pagado, con ✓, y dice «No alcanza por ₡38,708». Así r10 cae por un **número** distinto del de hoy, no solo porque falta la fila. La crítica notó que hoy los números de r10 dan 41,292 por casualidad.

## Resultado contra 475c08b (`contra-475c08b.txt`)

- **30 casos:** 21 de 6l R (r01–r21) y 9 controles (rc1–rc9).
- **r01–r21:** los 21 fallan con `ok_*=false`. No hay excepciones ni errores de consola, y todas las `pre_*` son verdaderas.
- **rc1–rc9:** los 9 pasan.

Por qué cae cada caso está en la tabla de abajo. Matices:
- **r10, r20 y r21:** caen por el texto de la fila o porque falta la fila, y porque la lista no tiene «Te llega al mes» ni total. Los números de arriba, Hoy y el recibo dan 41,292 hoy, por casualidad, en el primer escenario de r10 y en r20. **Por número** caen: el segundo escenario de r10 (41,292 contra −38,708) y r21 (41,292 contra 91,292).
- **r13:** cae por número en `decimales_40_60`, `medio_exacto` y `por_dia` (41,292 o 41,309 contra 41,291 o 41,310). También en `semana`: 142 contra 143 por día y sin «Por semana» contra ₡1,000. Los otros 7 escenarios caen solo porque falta la fila de ingreso y el total.
- **Dentro de un caso que falla, algunas claves ya pasan hoy y funcionan como control:** `ok_paso3_96816` (r14), `ok_sin_signos_menos` y `ok_lo_basico_800000` (r03), `ok_monto_del_pago_al_mes` (r07), `ok_*_no_ilumina_el_numero_de_arriba` (r17), `ok_recibo_lo_demas_igual` (r18) y `ok_*_no_mas_renglones_que_hoy` (r05).

## Contra la maqueta del diseño (`contra-maqueta.txt`, `mutantes.py`)

`mutantes.py` arma copias de 475c08b con `mock.js` v3 (`scratchpad/presupuesto-a/trabajo-final/`) inyectada y corre `rtest.py` en cada una. Sirve para saber dos cosas: que las pruebas **pueden pasar** y que cada una **atrapa lo que busca**.

- **La copia «buena»:** todo lo recomendado, el inglés nuevo, R7 y el paso 3 con partes redondeadas. **Tiene que pasar los 30 casos.**
- **Copias con UNA cosa mal:** en cada una, el caso que le toca tiene que fallar en la clave que busca.
  - Las 15 del autor (v1): variantes `__V` de la misma maqueta, más una sin R7.
  - Las 9 equivocadas del crítico (`x1`, `x1b`, `x2`, `x3`, `x4`, `x5`, `x5b`, `x6`, `x8`), copiadas igual de `critica-r/mut.py`.
  - 7 nuevas (`m_*`): «Ver el mes ›» que abre una hoja «Tu mes»; una puerta «Este mes ›» en Hoy que abre «Tu mes»; la raya del total igual de fina que las otras; dos formas de que la fila del ahorro crezca; un nombre nuevo en el recibo; lo pagado cortado en el pago al mes.
- **Copias CORRECTAS con otra forma** (`x7`, la raya en lo que envuelve al total, y `m_raya_en_la_fila`): **tienen que pasar**, para que la prueba no rechace algo bien hecho.

Las copias viven en esta carpeta (`appmock-*`) y se borran al terminar, salvo `appmock-buena`. No son código para la app.

**Resultado (`contra-maqueta.txt`, corrida del 3 oct, 17:45 UTC):**
- La copia buena pasa los 30 casos.
- Las 31 copias equivocadas (30 más la de sin R7) se atrapan todas: 35 de 35 comprobaciones, cada una en la clave que busca.
- Las 2 correctas pasan r12 y r19.
- Ejemplos:
  - `x4` cae en r20 y `x3` en r21.
  - `x8` cae en `ok_semana_por_semana`.
  - `x1`, la hoja «Tu mes» con otro nombre y la puerta en Hoy caen en `ok_un_solo_tu_mes`.
  - `x1b` cae en `ok_ningun_boton_de_tu_plata_abre_el_recibo`.
  - `x2` cae en `ok_la_pagina_baja`.
  - `x5` y `x5b` caen en `ok_sin_signos_menos`.
  - `x6` cae en `ilumina_la_lista_entera` y `no_ilumina_el_numero_de_arriba`.
  - `m_fila_crece_b` cae solo en `no_mas_renglones_que_hoy` (el monto sigue en dos renglones).

## Caso por caso

| Caso | Qué parte del spec prueba (6l R) | Por qué falla en 475c08b (valor leído) |
|---|---|---|
| r01 | «La lista se llama **«Tu mes»** / «Your month» (R1 a), sin bajada. Reemplaza «Cuando te pagan, en este orden».» y «"Tu mes" nombra un solo lugar… (ni pestaña, ni hoja, ni enlace «Ver tu mes ›»)». Cuenta «tu mes» sin distinguir mayúsculas en las 4 pestañas y en lo que abre cada botón de Tu plata y cada puerta de Hoy | Título «Cuando te pagan, en este orden» y bajada «Un orden sencillo…». «tu mes» sale 0 veces |
| r02 | «Sin «Ver de dónde sale ›» (R2); la pestaña Hoy lo conserva.» Ningún botón de Tu plata abre el recibo | «Ver de dónde sale ›» en Tu plata abre el recibo |
| r03 | «Filas, de arriba abajo» y «la lista empieza con «Te llega al mes»»; el total «Al final»; «No entra: … signos «−»» | Filas: «Lo básico», «Tus deudas», «Apartá…», «Gastos del año». No hay «Te llega al mes» ni total |
| r04 | ««Te llega al mes» → la hoja del ingreso (R3).» Guardar ₡1,500,000 cambia la fila, el número y el total (₡91,292) | No hay fila que tocar |
| r05 | «El monto va en dos renglones, «al mes» abajo; la fila no tiene más renglones que hoy, salvo en inglés a 320 con $50 o ₡500 (uno más)» y «`per_mo_amt` lleva espacio duro». 10 combinaciones | La fila dice «₡60,000», sin «al mes». Los renglones son los de hoy, así que esa clave pasa |
| r06 | «→ baja a la tarjeta del ahorro (R4 a)»: sin hoja, la página baja, ₡1,800,000 a la vista | Abre «Agregué a mi ahorro» y la página no se mueve (scrollY 149 → 149) |
| r07 | ««Tus deudas · Al mes, en total» → «Pagos de este mes» encima de Tu plata, sin ir a Hoy (R5).» Cerrar y el atrás dejan en Tu plata. Con una sola deuda, igual | Dice «Tus pagos de este mes». El toque salta a Hoy |
| r08 | «Sin deudas con saldo (R6 a), lo que pagaste… desde el último día de pago» y «La fila «Tus deudas» sale solo si la parte de deudas es mayor que 0»: 561,292 | Arriba, Hoy y el recibo dicen ₡41,292: siguen restando ₡520,000 |
| r09 | R6 a con ₡50,000 hoy: «Tus pagos de este mes» sin ✓, «Historial de pagos»; 511,292; el recibo resta −₡50,000 | Sin fila. ₡41,292 en todas partes. El recibo resta −₡520,000 |
| r10 | R6 a: «Pagadas este mes ✓» cuando lo pagado llega al plan (₡520,000), y con ₡600,000 la parte es lo pagado: «No alcanza por ₡38,708» | Sin fila. Con ₡600,000, ₡41,292 en todas partes contra −38,708 |
| r11 | «la fila sigue diciendo «este mes» hasta el siguiente día de pago»; «(pagos que no son «extra»)»; «desde el siguiente día de pago, 0» | Sin fila. ₡41,292 el 3 y el 25 de octubre |
| r12 | «el total… Es texto plano, con una raya más gruesa arriba, y no se toca. Reemplaza «Lo que te queda: unos {week} por semana.» (R8)» | No hay total. Sigue «Lo que te queda: unos ₡9,000 por semana.» |
| r13 | ««Te llega al mes» − filas = total = Hoy = recibo» y «Una sola función da las cinco partes… Cambia ₡1 en Hoy, el recibo, «por día» y «por semana»». 11 escenarios | Ver «Matices» arriba |
| r14 | «= paso 3 de Armá tu plan», con céntimos por la bienvenida: ₡96,816 | Arriba, Hoy y el recibo dicen ₡96,817; el paso 3 ya dice ₡96,816 |
| r15 | «Datos de ejemplo: aguinaldo 0 en los 7 (R7). Del 1 de noviembre al 20 de diciembre, Hoy pide el aguinaldo.» | Los 7 campos con monto. El 15 nov., Hoy no dice «Tu aguinaldo» |
| r16 | «El consejo del día va debajo del ahorro (R9).» | Consejo de 1,140 a 1,293 px; el ahorro empieza en 1,311 |
| r17 | «Recorrido, paso 2: ilumina la lista entera, con «TU MES», y dice «Tu mes» / «Lo que te llega, menos lo que sale…»». A 390 × 844, las 5 filas y el total en el marco | Dice «Cuando te pagan» / «Seguí este orden…». Ilumina solo la fila «Lo básico» |
| r18 | «Inglés: «What comes in each month» en lugar de «Take-home pay»…», «Your month» y «esos textos salen de la app» | «When you get paid, in this order»; «Take-home pay» en el recibo y la hoja |
| r19 | «nada fuera de pantalla a … 320 px» (CLAUDE.md) con la lista de 6l R; «emergencia» no se parte («Va incluido») | 4 filas y sin total; «emergencia» se parte con «lo que puedas» |
| r20 | «Sin deudas con saldo (R6 a)…»: con una deuda en ₡0 y dos con saldo, sigue «Al mes, en total» ₡520,000 | Dice «Tus pagos de este mes»; la lista no tiene «Te llega al mes» ni total |
| r21 | «lleva «Pagadas este mes ✓» solo si lo pagado llega al pago al mes»: ₡470,000 sin ✓; 91,292 | Sin fila. ₡41,292 contra 91,292 |

### Controles (pasan en 475c08b; lo que 6l R no cambia)

| Control | Qué asegura |
|---|---|
| rc1 | «Lo básico» ₡800,000 abre su hoja. «Gastos del año» ₡28,708 baja a su tarjeta. Arriba, «Lo que te queda» ₡41,292 con «Por semana: unos ₡9,000». El recibo conserva «Hasta que te paguen», «Te quedan ₡41,292» y **los nombres de sus 5 filas** |
| rc2 | «Agregué» abre su hoja; anotar ₡60,000 pone «Apartado ✓» y el ahorro sube a ₡1,860,000 |
| rc3 | Con deudas con saldo, un pago de ₡50,000 hoy no cambia la parte de deudas: ₡520,000 y ₡41,292 |
| rc4 | Sin céntimos, arriba, Hoy y el recibo dan 41,292 |
| rc5 | El 3 de octubre Hoy no pide el aguinaldo; anotarlo muestra el plan («te sugiero») |
| rc6 | La frase del día sigue en Tu plata |
| rc7 | El paso 1 del recorrido dice «Lo que te queda» e ilumina la tarjeta del número |
| rc8 | Inglés: «Money», «What you have left» con «Per week», «Until payday» |
| rc9 | Hoy y Tu plata no se corren de lado a 320, de día ni de noche |

## Lo que el constructor tiene que saber

La prueba lee la pantalla. Esto es lo que espera encontrar:
- **La lista:** una tarjeta (`section` o `.card`) dentro de `#view` cuyo primer `.eyebrow`, `h2` o `h3` dice exactamente «Tu mes» / «Your month». Si no la encuentra, usa `#payOrder`.
- **Las filas:** cada fila es un `button` (o `[role=button]`, o `a[href]`) dentro de la lista. La etiqueta es el primer texto de la fila, dentro de `.name` si existe. El monto se lee de `.amt` si existe; si no, del último monto con ₡ o $ del texto. Subtítulos: «Al mes, en total», «Tus pagos de este mes», «Pagadas este mes ✓» y «Apartado ✓» se buscan en el texto de la fila.
- **El total:** un elemento **que no sea botón** cuyo texto entero sea «Lo que te queda ₡X» / «No alcanza por ₡X» (un «›» escondido se acepta). No puede tener `tabindex`, `role`, `data-action`, `cursor:pointer`, ✓ ni flecha visible.
- **La raya:** cualquier borde visible, `<hr>`, barrita de hasta 6 px o `::before`/`::after` entre la última fila y el texto del total. Tiene que ser más gruesa que la más gruesa entre dos filas.
- **La tarjeta de arriba:** `#moneyCard` con `.big` y `.eyebrow`, o una tarjeta cuyo eyebrow sea «Lo que te queda» o «No alcanza por».
- **Ids que se siguen usando:**
  - Tu plata: `#fundCard` (con `.big`), `#yearlyCard`, `#moneyTip`. Si faltan, se busca por el título de la tarjeta.
  - Hoy: `#untilCard` (con `.dato` y `[data-action=until]`). Si existe, `#stepsCard`.
  - Hoja: `#sheet.open`, `#sheetBody`, `#shade`; dentro, la primera fila de entrada es la del monto. Recibo: `.receipt` con `.rc-row` (`span` y `strong`) y `.tot`.
  - Recorrido: `[data-action=tour]`, `#tourNext`, `#tourSkip`, `#tourT`, `#tourB`, `#tour`, `.tour-c0`/`.tour-c3` o `#tourHole`, y `tourEl()` (apoyo, para saber qué ilumina).
  - Bienvenida y Armá tu plan (r14): `[data-action=onb-next|onb-skip|onb-finish|onb-demo]`, `#onbIn`, `#onbName`, `[data-action=wiz-open|wiz-next|wiz-exit]`, `#wType`, `#wName`, `#wBal`, `#wApr`, `#wMin`, `#wDue`, `#wBudget`, `#wFund`, `#wFundR`.
  - Pestañas: `.tabs [data-tab=today|debts|savings|progress]` con `.tab.on`. Deudas: `#planHead .big`, o una tarjeta «Tu plan» con `.big`.
  - Aguinaldo: `#agui`, o el campo de la etiqueta «Monto del aguinaldo».
- **Funciones internas que la prueba usa para preparar:** `S`, `save(true)`, `render()`, `loadDemo('base'|'cards'|'small'|'house'|'tight'|'split'|'cuotas')`, `tipOfDay()` (rc6) y `tourEl()`.
- **«Te llega al mes»** abre una hoja con **un solo** campo y el texto «Lo que te llega al mes», con un botón «Guardar». Al guardar vuelve a Tu plata.
- **La fila del ahorro** se toca y la página **se mueve** hasta que el monto de `#fundCard` se ve entre el encabezado y las pestañas. Sin hoja.
- **El recibo de Hoy** conserva los nombres de hoy. En español: «Te llega al mes», «Lo básico (tu cálculo)», «Pago a deudas», «Ahorro», «Gastos del año (una parte cada mes)» y «Te quedan hasta el…». En inglés solo cambia la primera, a «What comes in each month».
- **El recorrido de Tu plata, paso 2:** ilumina la tarjeta de la lista, o algo **dentro** de ella que tenga el título y todas las filas. Ningún bloque más grande, y el número de arriba no puede quedar en el marco. A 390 × 844, las 5 filas y el total quedan dentro del marco. En la maqueta, el total va de 475 a 516 px y el marco de 5 a 581.
- **Cruces con otras tandas:**
  - r14 pasa por la bienvenida y por Armá tu plan hasta el paso 3. Si v7.56 o M (coma de miles) cambian esos campos, las `pre_` de r14 lo van a decir.
  - Ninguna prueba usa Ajustes: la hoja del ingreso se abre desde la lista (r04) o desde «Change» del recibo (r18). Así no se asume la Ajustes vieja ni la nueva de 6l Q.
- **No quedan cosas que la prueba rechace mal**, que yo sepa: la raya donde sea, las esperas por condición y la etiqueta sin `.name`. Si alguna clave falla con algo que el constructor cree correcto, que avise antes de cambiar la prueba: la arregla quien no construye (regla 12).

## Para el spec (regla 1: antes de construir)

1. **Agregar a 6l R lo de «Va incluido»** (`para-wilmer.md`), que Wilmer aceptó con «estoy de acuerdo con todas las recomendaciones» pero que el spec no dice:
   - «al mes» nunca se separa del monto;
   - a 320 px «emergencia» no se parte;
   - de noche y a 320 px no se sale nada.

   Las pruebas ya lo exigen: r05 `*_sin_palabras_partidas`, r19 `*_sin_palabras_partidas` y `ok_lo_que_puedas_emergencia_entera`. Si no se agrega, esas claves piden más que el spec. Yo generalicé «emergencia no se parte» a «ninguna palabra partida» en la lista y en la fila del ahorro.
2. **Cambiar «`rtest.py`, r01–r15»** por «r01–r21 y rc1–rc9».

## Preguntas para Wilmer (las pruebas no las deciden)

1. **¿Un pago hecho el mismo día de pago cuenta para ese período?** El modelo dice que sí (`fecha >= último día de pago`). Ningún caso tiene un pago ese día.
2. **Sin lo básico, ¿la lista lleva total?** Hoy Tu plata dice «Agregá tus gastos básicos…». Ningún caso lo prueba.
3. **El consejo «debajo del ahorro»: ¿justo debajo o en cualquier lugar más abajo?** La prueba acepta cualquier lugar más abajo. Que quede antes de «Gastos del año» solo se imprime.
4. **«Ilumina la lista entera»: a 360 × 740 y 320 × 568 no cabe.** ¿Vale cortarla entre filas (6l G), con el total afuera? La prueba lo exige solo a 390 × 844. Más bajo, solo se imprime.
5. **El subtítulo de Tu plata** sigue diciendo «Lo que te queda, qué hacer cuando te pagan, y tu ahorro de emergencia.» / «…what to do when you get paid…». El spec no lo toca y la prueba tampoco. Con «Tu mes», ¿se queda?
6. Siguen de v1:
   - **Redondeo de «Gastos del año»:** cada gasto ÷ 12 ya redondeado, como hoy.
   - **Con ✓, ¿el subtítulo de «Tus deudas» cambia?** La prueba solo exige «Pagadas este mes ✓».
   - **El recibo sin pago a deudas:** ¿la fila desaparece o dice −₡0? Solo se imprime.
   - **Fila del ahorro sin monto:** ¿lleva «al mes»? Solo se imprime.

## Lo que rechacé de la crítica (con motivo)

| Propuesta | Por qué no |
|---|---|
| Bajar r19 y «al mes nunca se separa del monto» a `info_` porque no están en 6l R | Wilmer los aprobó («Va incluido» y «todas las recomendaciones»). Si se bajan a `info_`, un constructor que lea solo el spec los puede dejar pasar sin que nadie se entere. Los dejé como `ok_` y lo anoté en «Para el spec»: el orquestador los agrega a 6l R antes de construir |
| Dejar los 5 casos como `x_*`, que solo corren con `SOLO=x_` | Así no correrían en la suite. Tres quedaron como casos propios: r20, r21 y el escenario `semana` de r13. Dos se juntaron con el caso que ya probaba lo mismo: `x_tu_mes_sin_mayusculas` en r01 y `x_fila_ahorro_mueve` en r06 |
| Probar «barra y puntos de color» y «línea que explique «Al mes, en total»» (no entran) | El crítico los marcó de riesgo bajo. Una prueba genérica de «puntos de color» dependería de cómo están hechos (tamaño, `border-radius`, color) y podría rechazar el ✓ o el chevron. Queda sin probar y lo digo |
| Cambiar los selectores del recorrido (`#tourNext`, `#tourT`, `.tour-c0`, `tourEl()`) | 6l R solo cambia el texto y lo que ilumina el paso 2, no el motor del recorrido (6l G). Buscar todo por texto haría la prueba más lenta y más frágil. Los dejé y los nombré en «Lo que el constructor tiene que saber» |
| `ok_lo_basico_igual` con el subtítulo exacto | No lo rechacé del todo. El monto se sigue exigiendo y el subtítulo pasó a `info_`. «Igual que hoy» habla de adónde lleva la fila, y D3 (v7.58) puede tocar ese texto |
| r13 `sin_salario` exige «Te llega al mes ₡0» | Lo dejé. «La cuenta cuadra siempre» lo sostiene: con «—» la resta no se puede hacer |

## No comprobado

- **No comprobado en iPhone ni en Safari.** Todo se midió en Chromium 1194 de Linux. Los renglones a 320 px (r05, r19) pueden partir distinto con la letra del iPhone. Los topes de renglones de r05 salen de 475c08b medido aquí.
- **Las implementaciones equivocadas son cambios sobre la maqueta del diseño**, no sobre el código real de 6l R. El constructor puede equivocarse de maneras que no pensé.
- **`quieto()`** se probó con la máquina cargada (carga 7–13 en 4 núcleos). En una máquina mucho más lenta puede llegar a su tope (3 a 6 s según el toque) y seguir; ahí no falla, solo deja de esperar.
- **`recorrer()`** toca cada botón de Tu plata y las puertas de Hoy. Si 6l R pone en Hoy una puerta que abre Armá tu plan, la cierra con `wiz-exit`; eso no se probó.
- **El `revisor-entrega`** no lo corrí yo: lo tiene que correr el orquestador.
