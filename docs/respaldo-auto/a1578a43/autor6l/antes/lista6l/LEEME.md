# Pruebas de v7.56 (spec 6l S, sin texto nuevo) · `listatest.py` y `lista6l/l01…l23`

Escritas desde el spec (`docs/HOMECOMING-v7-SPEC.md`, 6l S, tabla «Cómo se construye», fila v7.56), las imágenes A1, A2, A4, A5, A11, D2, D7 y D9 y el material de `docs/investigacion/2026-10-03/lista-6l/`. No leí ni escribí el arreglo: del código de 475c08b solo saqué los ganchos del DOM para tocar y leer (ids, `data-action`) y los textos del diccionario que ya existen.

## Qué hay

| Archivo | Va en el repo como |
|---|---|
| `listatest.py` | `pruebas/listatest.py` (corredor; busca los casos en `lista6l/` junto a él) |
| `lista6l/_comun.py` | `pruebas/lista6l/_comun.py` (servidor, navegador, ayudas; no es un caso) |
| `lista6l/l01.py … l23.py` | `pruebas/lista6l/` (un caso por archivo) |
| `contra-475c08b.txt` | no va: es la salida contra 475c08b |

Uso: `CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome python listatest.py [carpeta-de-la-app]` (o `APP=carpeta`; sin nada, `../app`). `SOLO=l04` corre uno; `SOLO=l04,l05` varios; `SOLO=l1` corre l10–l19. Un caso solo: `python lista6l/l04.py`.
Estilo de `qtest.py` / `iniciotest.py`: un JSON por caso, las claves `ok_*` tienen que ser verdaderas, `info_*` solo se imprimen, `errores*` (consola y página) tienen que estar vacíos, y `assert` al final. Cada caso levanta su propio servidor en un puerto al azar entre 20000 y 60000, con service workers bloqueados. Reloj fijo (`pg.clock.install`) en todos los casos: 2 nov 2026 y 2 feb 2027 (día 31), 21 y 26 oct 2026 (arreglo 5) y 2 o 6 oct 2026 en los demás. El corredor dice si cada caso falló por valor, por excepción o por la consola.

Preparar: la bienvenida, Deudas, «+ Agregar una deuda», Armá tu plan, «Cambiar mi pago», Ajustes y las hojas se tocan con clics. Cuando el estado no se arma con un par de clics (todo pagado este mes, solo compras a cuotas, días 31), va escrito a mano en el caso y se pone en localStorage desde una página del mismo origen que no es la app. `S.tips`/`save(true)` se usan solo para que los consejos del recorrido no tapen. Leer: la pantalla (`innerText` del DOM). `S` no se usa para ningún `ok_*`.

## Resultado contra 475c08b (`contra-475c08b.txt`)

- **15 casos fallan, todos por valor** (claves `ok_*` falsas; ninguno por excepción, selector ni consola): l01 l02 l04 l06 l07 l08 l10 l12 l13 l14 l16 l18 l19 l21 l23.
- **8 controles pasan**: l03 l05 l09 l11 l15 l17 l20 l22 (cada grupo tiene el suyo).

### Que también pueden pasar, y que los controles pueden fallar (regla 12)
Fuera de la carpeta, en `scratchpad/lista6l-verif/` (no se entrega):
- `parche.py` arma una copia de 475c08b con un parche **de verificación**, no con el arreglo: unas 20 líneas que hacen lo que dice el spec. Con esa copia **pasan los 23** (`con-parche.txt`). Sirve para saber que ninguna prueba pide algo imposible o contradictorio.
- `parche-mal.py` arma un mutante que se pasa de la raya: hace lo nuevo y además cambia lo que el spec dice que no cambia. Con él **fallan los 8 controles**, cada uno por su valor (`controles-con-mutante.txt`).
- Ojo: el parche de verificación lo escribí yo, el mismo que escribió las pruebas. Muestra que se puede pasar, no que el arreglo de verdad vaya a pasar.

## Cada caso

| Caso | Grupo | Qué prueba (spec 6l S) | Por qué falla con 475c08b (lo que se leyó) |
|---|---|---|---|
| **l01** | 2 · día 31 | «En un mes de 30, una deuda del 31 dice 30 en toda la app.» 2 nov 2026; tarjeta, préstamo y compra a cuotas del 31, y el día de pago 31. Se leen Hoy, «Pagos de este mes», «Hasta que te paguen», Deudas, «Debés en total», las tres hojas y Tu plata: ningún 31 (sin contar montos ni «31 de octubre», que sí existe); las filas y las hojas dicen 30. | Las filas de Deudas dicen «toca pagar el 31» (también «Tus cuotas») y las tres hojas «Día que toca pagar 31». Hoy y «Pagos de este mes» ya dicen 30. |
| **l02** | 2 · día 31 | Bordes: en inglés «due on the 30th» (nada de «31st»); 2 feb 2027, una deuda del 31 y otra del 30 dicen 28 en Hoy, la lista del mes, Deudas y las hojas. | EN: «due on the 31st» en filas y hojas. Febrero: filas «el 31» / «el 30» y hojas 31 / 30 (Hoy y la lista ya dicen 28). |
| l03 | 2 · CONTROL | «Donde se escribe el día (el campo y la fila «Día de pago» de Ajustes) se ve el dato, 31.» El campo del formulario («Cambiar») trae 31; Ajustes «Día de pago 31» y su hoja chica, 31; guardar sin tocar y abrir el 2 dic: la fila vuelve a decir «toca pagar el 31». | Pasa. Con el mutante falla (campo y fila dicen 30). |
| **l04** | 5 · «Nada más que hacer» | «Con todo pagado, si alguna deuda vence el mes que viene antes del día de pago, la tarjeta dice solo «Todo lo de este mes está pagado». No sale «Nada más que hacer…» ni el total.» Caso A5: 26 oct, te pagan el 24 y las deudas tocan el 5, el 15 y el 20, pagadas. En ES y EN. La tarjeta, sin el rótulo, el dibujo y las puertas, dice solo el título. | «₡520,000 en total. Nada más que hacer hasta que te paguen el 24.» (EN «…Nothing else to do until payday on the 24th.»). |
| l05 | 5 · CONTROL | Si nada vence antes del día de pago, la frase completa sigue: 21 oct, te pagan el 30 → «₡520,000 en total. Nada más que hacer hasta que te paguen el 30.». | Pasa. Con el mutante (la quita siempre) falla. |
| **l06** | 11 · empate | «…cuando otra deuda tiene la misma tasa máxima… Si los dos órdenes coinciden: «Da casi igual por cuál empecés…» en el paso 4, «Con tus deudas, los dos órdenes cuestan casi lo mismo…» en Deudas, y la línea de la más pequeña en Tu plan.» Caso A11: dos «No la sé» en Armá tu plan. Paso 4 en ES y EN; después Deudas, y con «La más cara primero», la línea «Primero Tarjeta Popular, la más pequeña…». | Paso 4: «Es la más pequeña y también la que cobra más intereses. Se empieza por ella de cualquier forma.» (EN «…charges the most interest…»). Deudas: «…la más pequeña también es la más cara. Elegí cualquiera.» Tu plan: «Primero Tarjeta Popular, la más cara (36.48% al año): la que cobra más intereses…». |
| **l07** | 11 · tasa supuesta | «…o cuando esa tasa es supuesta («No la sé»…)». Una sola «No la sé» (la más pequeña) y un préstamo al 14 % dado. Paso 4 con «Da casi igual…», Deudas con «cuestan casi lo mismo». | Las mismas dos frases de l06. |
| **l08** | 11 · el 20 % de la bienvenida | «…(… o el 20 % de la bienvenida)». Bienvenida 100,000 + Tarjeta 70,000 al 18 % → «Faltan de anotar» 30,000 al 20 % supuesto. Deudas: «cuestan casi lo mismo»; con «La más cara primero», «Primero Faltan de anotar, la más pequeña…». | «…la más pequeña también es la más cara. Elegí cualquiera.» y «Primero Faltan de anotar, la más cara (20% al año): la que cobra más intereses…». |
| l09 | 11 · CONTROL | Con lo de arriba claro (36 % y 12 %, dados) sigue «Es la más pequeña y también la que cobra más intereses.», «…también es la más cara. Elegí cualquiera.» y «Primero …, la más cara (36% al año)…». | Pasa. Con el mutante (siempre «Da casi igual») falla. |
| **l10** | 4 · la frase | «Se quita «Tu primer sticker llega con tu primer pago»». Recién salida de la bienvenida, en Progreso, en ES y EN. | La tarjeta dice «Tu primer sticker llega con tu primer pago.» (EN «Your first sticker arrives with your first payment.»). |
| l11 | 4 · CONTROL | Con 0 ganados la tarjeta sigue con los dos que siguen («Tu plan armado», «Tus gastos en orden») y «Tu álbum 0 de 26». | Pasa. Con el mutante (sin las dos cajitas) falla. |
| **l12** | 1 · filas | «Con «Todas mis deudas» … las filas dicen «₡150,000 al mes · 20% · toca pagar el 15».» «Tu plan y «Cambiar mi pago» usan el plural («Tus pagos»).» Caso A1 (bienvenida 2,500,000 / 150,000 / 600,000): fila exacta, desglose «Tus pagos», hoja «Tus pagos suman ₡150,000 al mes.»; con ₡20,000 de más, «₡20,000 más que tus pagos». Nada de la tarjeta Tu plan ni de la fila dice cuota o mínimo. | Fila «cuota ₡150,000 · 20% · toca pagar el 15»; desglose «Tu cuota»; hoja «Tu cuota es ₡150,000 al mes.»; «₡20,000 más que tu cuota». |
| **l13** | 1 · filas, inglés | Lo mismo con la bienvenida en inglés («All my debts»): «₡150,000 a month · 20% · due on the 15th», «Your payments», «Your payments add up to…», «…more than your payments». | «installment ₡150,000 · …», «Your installment», «Your installment is…», «…more than your installment». |
| **l14** | 1 · «Faltan de anotar» | «Con … «Faltan de anotar», las filas dicen …» y «Con lo de más, la fila dice «₡20,000 + ₡5,000», sin palabra.» Bienvenida 100,000 + Tarjeta 80,000: «Faltan de anotar» 20,000 (pago 4,000) recibe lo de más. Fila de Deudas «₡4,000 al mes · 20% · toca pagar el 15»; en «Cuánto va a cada deuda», «₡4,000 + ₡11,000 · toca pagar el 15». La tarjeta sigue con «mínimo» (guardia). Si el paso 5 de Armá tu plan muestra «Faltan de anotar» (arreglos de v7.55), su fila tampoco dice cuota ni mínimo. | «cuota ₡4,000 · 20% · …» y «cuota ₡4,000 + ₡11,000 · …». En 475c08b el paso 5 todavía no muestra la fila (`info_paso5_fila_faltan` = null; esa clave pasa sin nada que mirar). |
| l15 | 1 · CONTROL | «El tipo «Préstamo» y la póliza de su hoja no cambian.» y «Si se vuelve tuya (K-5), es un préstamo y dice «Tu cuota».» La hoja sigue con «Póliza al mes ₡0» y el formulario con «Préstamo». Con el nombre cambiado: «cuota ₡150,000 · …», «Tu cuota», «Tu cuota es ₡150,000 al mes.». Un préstamo propio: «cuota …» y «Tu cuota». | Pasa. Con el mutante (un préstamo propio sin «Tu cuota») falla. |
| **l16** | D9 | «Sin deudas con intereses, las horas de Hoy cuentan las compras a cuotas.» Caso D9: lo que te llega 750,000 y solo compras a cuotas por ₡720,000 → «166 h» y «₡720,000 ·», sin «…no entran en estas horas». (b) Igual con una tarjeta ya en ₡0. (c) Con un préstamo al 0 % de ₡100,000: 189 h y ₡820,000. | (a) y (b) «0 h · ₡0 · …» con «Más ₡720,000 en compras a cuotas…»; (c) «23 h · ₡100,000». |
| l17 | D9 · CONTROL | Con una tarjeta al 36 % las compras a cuotas siguen fuera: 69 h, ₡300,000 y la línea «Más ₡720,000 en compras a cuotas, sin intereses: no entran en estas horas.» (6l A, Minicuotas D2). | Pasa. Con el mutante (siempre cuenta todo) falla. |
| **l18** | D7 · la siguiente compra | «Después de guardar una compra a cuotas, la siguiente ya viene como compra a cuotas.» En Armá tu plan: una compra con «Guardar y agregar otra» → el formulario siguiente trae «Compra a cuotas» y sus cajas (cuántas cuotas faltan; no saldo). Y la tercera también. | El siguiente formulario vuelve a «Tarjeta», con saldo y tasa. |
| **l19** | D7 · la siguiente compra | Lo mismo en Deudas con «+ Agregar una deuda». | Vuelve a «Tarjeta». |
| l20 | D7 · CONTROL | «Después de otro tipo, no cambia.» Después de un préstamo, y de un préstamo guardado después de una compra, el formulario trae el tipo de siempre (el del primer formulario), en Armá tu plan y en Deudas. | Pasa. Con el mutante (recuerda cualquier tipo) falla en Deudas. |
| **l21** | D2 · se va sola | ««Más abajo» se va sola a los 6,5 s y no vuelve en esa pantalla.» Deudas a 390×664: sale (si no sale, no pasa); a los 5 s sigue; a los 7,6 s no está. Después no vuelve al bajar y subir, al cambiar el tema ni al cambiar el tamaño. En otra pantalla (Progreso o Tu plata) sí sale. Reloj de verdad, margen ±1,1 s. | A los 7,6 s sigue ahí, y vuelve al subir, con el tema y con el tamaño. |
| l22 | D2 · CONTROL | «Antes de eso, bajar la esconde y subir la trae, como hoy.» y 6l G («se queda»): en Deudas, antes de los 6 s, bajar la esconde y subir la trae; en Hoy recién salida de la bienvenida a 390×844 sale (P4 espera: puede tapar texto de la tarjeta). | Pasa. Con el mutante (bajar la esconde para siempre) falla. |
| **l23** | D2 · avisos | «No tapa los avisos de error.» Bienvenida a 320×568: 100,000 / 500,000 / 300,000 → «Pagás más de lo que te llega…». Ningún renglón del aviso queda debajo de la píldora (se mide renglón por renglón). En ES y EN. | La píldora (510–554 px) cae sobre el 2.º y el 3.er renglón del aviso (506–550 px), en los dos idiomas. |

## Pruebas existentes que pueden cambiar con v7.56 (no las corrí contra un arreglo)
- `achtest.py` l. 91 espera «Tu primer sticker llega con tu primer pago.» con 0 ganados (arreglo 4).
- `primerusotest.py`, el bloque «Más abajo» (l. 223–263), si mira la píldora después de 6,5 s en la misma pantalla (D2).
- `v727test.py` l. 173–264 y `wiztest.py` l. 47 (una «No la sé»), si alguna de esas deudas queda arriba con empate o con la tasa supuesta (11).
- `cuotastest.py` l. 150 (`cmp_equal_cuo`) solo si su tarjeta tuviera la tasa supuesta (11).
- No encontré pruebas que busquen «Nada más que hacer» (5) ni «toca pagar el 31» (2).

## Dudas del spec (las marqué en las pruebas como lectura mía)
1. **2:** leo «en toda la app» también para el día de pago de la persona (31 → «hasta el 30»), menos la fila de Ajustes. Con 475c08b eso ya pasa; lo único que dice 31 es el día de las deudas.
2. **5:** «la tarjeta dice solo «Todo lo de este mes está pagado»». Exijo eso en el texto. La puerta «Ver los 3 pagos del mes» queda libre (`info_*`), como dice plan-final.
3. **11:** «la línea de la más pequeña en Tu plan» la leo como la que empieza «Primero {name}, la más pequeña…» (`plan_snow`), que es la de hoy con «La más pequeña primero». Con dos deudas, si la tasa de arriba es supuesta y los órdenes son distintos (la «No la sé» es la grande), el spec no dice nada para v7.56. No lo probé.
4. **1:** que la fila de «Faltan de anotar» en el paso 5 no diga «cuota» es lectura mía del título del arreglo («La deuda de la bienvenida no dice «cuota» ni «mínimo»»). Va en l14, condicionada a que la fila exista. Leo que «₡20,000 + ₡5,000» lleva « · toca pagar el 15» después, como hoy. Solo exijo que empiece con los montos, que tenga el día y que no tenga la palabra.
5. **D9:** cuento como «sin deudas con intereses» una tarjeta en ₡0 (l16 b) y un préstamo al 0 % (l16 c). Es lo que dicen las palabras del spec. Wilmer solo vio el caso de las compras a cuotas.
6. **D7:** «la siguiente» la probé dentro de la misma sesión, en Armá tu plan y en Deudas por separado. Si se recuerda después de recargar o de una pantalla a la otra, el spec no lo dice. No lo probé.
7. **D2:** no dice si los 6,5 s cuentan desde la primera vez que sale o desde cada vez que vuelve después de subir. La prueba no baja la página antes de medir, así que sirve con las dos lecturas. «Esa pantalla»: no probé volver a la misma pestaña más tarde, porque puede ser «esa pantalla» u otra. Los avisos de error solo los probé en la pregunta 3 de la bienvenida a 320. Es donde hoy tapa. En Armá tu plan, el error sube la página y la píldora no sale.

## Riesgos que conozco
- Las pruebas dependen de ganchos del DOM de hoy: `#planCard`, `.row-btn`, `.wz-row`, `#hoursCard`, `.focus-card`, `#wType` y `#dType` con `.on`/`aria-pressed`, `#wLeft`/`#wBal`/`#dLeft`/`#dBal`, y los `data-action`. La píldora y la tarjeta de logros se buscan también por texto. Si v7.56 cambia un id, el caso falla por excepción, no por valor; el corredor lo dice aparte.
- l21 y l22 miden tiempo de verdad. En una máquina muy cargada, el margen de ±1,1 s puede no alcanzar. La navegación espera hasta 45 s porque la app pesa ~5 MB; con 10 s, una corrida cayó una vez abriendo la página.
- 6l R (Tu plata «Tu mes») se construye en paralelo. l01 y l02 leen Tu plata sin buscar nada fijo, y l21 acepta Progreso o Tu plata. Ninguna depende de cómo quede Tu plata.
- Nada comprobado en iPhone.

## Cómo llegué aquí
- **Supuse** que lo de v7.56 es exactamente la fila de la tabla «Cómo se construye». Por eso no probé la hoja ni el formulario de la deuda de la bienvenida (T1), la tira de stickers (v7.57), T7, D10 ni D8.
- **Pesé más** que cada caso falle por el valor que el spec nombra, con el caso de la imagen que vio Wilmer (A1, A2, A4, A5, A11, D2, D9), y que cada grupo tenga un control de lo que no debe cambiar. Lo comprobé en los dos sentidos: con el parche de verificación pasan los 23, y con el mutante fallan los 8 controles.
- **Dudas:** las siete de arriba, sobre todo D2 (desde cuándo cuentan los 6,5 s) y 11 (la tasa supuesta arriba con órdenes distintos).
- **Sesgo:** soy el mismo tipo de modelo que escribió el plan y va a construir. Leí plan-final y las críticas, que ya traen reproducciones; eso pudo empujarme a probar lo que el plan pensaba construir más que lo que dice el spec. Por eso cité el spec en cada caso y dejé fuera lo que solo dice el plan, como `cueKey` por pestaña o «sin el 20 %».
- **Skills:** ninguno aplicaba. Son pruebas y un LEEME para el orquestador; no es página, documento compartido ni gráfico.
