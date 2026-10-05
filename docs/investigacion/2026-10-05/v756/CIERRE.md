# Cierre de v7.56 en `proto/l-cambiar` (6l R + v7.56 unidos)

Rama `proto/l-cambiar`, worktree `/home/user/Homecoming/.claude/worktrees/l-cambiar`. Base del cierre: `d7a4dee` (la unión con caché v7.56). Punta: `4a6c47c`, igual a `origin/proto/l-cambiar`; empujé después de cada commit. Caché sin cambiar (`homecoming-v7.56`, nunca se publicó). No toqué `main`, `claude/dreamy-faraday-wt46rh`, el spec ni CLAUDE.md. No abrí ningún .xlsx. De la línea `const WEBP=` imprimí sin querer sus primeros 8 caracteres («const WE») al buscar su número de línea; nada del base64 (va al registro de errores).

## En corto

- **Arreglé 3 cosas reales y dentro de lo aprobado**, cada una con su prueba que falla antes (guion del verificador) y pasa después: dos de D7 (las encontró el adversario de v7.56) y la columna de «Cambiar» del recibo en inglés a 320 (la encontró el revisor-iphone; viene de antes de v7.56).
- **La revisión de código** (skill `code-review`, nivel alto) sobre mis commits encontró 8 cosas: acepté 2 (una regla CSS que apretaba también el paso 5; una función copiada en la prueba) y rechacé 6 con motivo (abajo).
- **Nada más estaba roto por la unión.** Lo demás que encontraron los cuatro verificadores es de gusto, necesita texto o necesita decisión de Wilmer: va en la lista para él, con opciones y una recomendada.
- **Suite completa sobre `4a6c47c`, valor por valor contra la unión (`d7a4dee`):** **36 de 36 salen con código 0** (las 30 de CLAUDE.md, `listatest` con 32 casos, `tourtest`, `primerusotest`, `ntest`, `iniciotest` y `cambiartest`), sin errores de consola. Contra la unión, solo cambia lo que este cierre cambia a propósito y ruido de tiempo, ids y bytes (detalle abajo).
- **Falta, y no lo puedo hacer como subagente:** `revisor-entrega` (otro modelo), `revisor-iphone` otra vez sobre el recibo, la línea de `listatest.py` en CLAUDE.md y pegar las reglas en el spec (vive en otra rama).

## Commits (de `d7a4dee` a `4a6c47c`)

| Commit | Qué | Prueba |
|---|---|---|
| `fdd6482` | **D7, Deudas.** «Borrar todo», «Datos de ejemplo», restaurar un archivo y conectarse al plan de otro teléfono apagan la memoria «la siguiente ya viene como compra a cuotas» (`debtNextCuo=false` en `reset`, `loadDemo`, `restoreFromFile` y `syncJoin`). Antes, después de borrar todo, «+ Agregar una deuda» venía como «Compra a cuotas». Hallazgo H2 del adversario de v7.56 | `l30`: falla con `d7a4dee` en borrar, ejemplo, restaurar y conectar (viene «Compra a cuotas»); pasa después. Control: recargar (ya pasaba) |
| `9c1d8df` | **D7, Armá tu plan, paso 1.** Tocar el tema repone también la línea calculada de la compra a cuotas («Te faltan ₡120,000. Termina en marzo de 2027.») cuando el formulario vino solo como compra a cuotas. Una línea: `wizCuoPreview()` después de reponer los campos, como ya se hacía con los pasos 2 y 3. Regresión de `cdcc149` contra v7.51 EN-01-T4. Hallazgo H3 del adversario | `l31`: falla con `fdd6482` (la línea queda escondida y vacía); pasa después. Control: la misma compra elegida a mano (ya pasaba). `SOLO=en-01-t4 v751test.py` pasa |
| `64ee8ee` | **Recibo «Hasta que te paguen» a 320 px.** En inglés los «Change» iban en zigzag (111, 120 y 117 px) y «−₡800,000» y «−₡520,000» se metían 8 y 5 px en el margen («Essentials» y «payments» no se parten). Por debajo de 360 px el botón lleva 2 y 4 px de aire a los lados en vez de 8 y 10. Va contra v7.47 («Cambiar» en columna). Viene de antes de v7.56 (revisor-iphone, hallazgo 1) | `l32`: falla con `9c1d8df` en inglés a 320 (día y noche); pasa después. Controles: español a 320/360/390 e inglés a 360/390 |
| `9ae671f` | **Acota `64ee8ee` a la hoja.** La regla apretaba también el «Cambiar» de «Lo de más» del paso 5 de Armá tu plan, que no lo necesita (tiene uno solo). Ahora es `#sheet .receipt .rc-row .rc-edit`. Hallazgo de la revisión de código | `l32` suma el control del paso 5 (márgenes 8 y 10 px a 320 y 390, ES y EN: falla con `64ee8ee`, pasa después) y el recibo en inglés a 340 |
| `4a6c47c` | `l30` usa el `_puerto()` de `_comun` en vez de una copia. Solo la prueba | `l30` pasa igual |

**Lo que se ve distinto (para el enlace de prueba):** solo el recibo de Hoy por debajo de 360 px. En inglés, los «Change» en columna (117 px) y los montos enteros. En español, la columna de «Cambiar» se corre 6 px a la derecha (106 → 112) y «Lo básico (tu cálculo)» ocupa 3 renglones en vez de 4. Capturas antes y después: `build756/cierre/cap/comp-recibo-320-en.png` y `comp-recibo-320-es.png`. Volver atrás es borrar una regla CSS.

**De dónde salen las pruebas (regla 12):** `l30` y `l31` son las sondas `pd7.py` y `pd7b.py` del adversario de v7.56 con asserts; `l32`, los guiones `revrecibo.py` y `revrecibo2.py` del revisor-iphone. Lo que agregué yo, que hice el arreglo: en `l30` los casos «restaurar» y «conectar» (el adversario solo probó borrar y el ejemplo); en `l32` el control del paso 5, el ancho 340 y la noche. Las tres están en `pruebas/lista6l/` (las corre `listatest.py`, que ahora tiene 32 casos).

## Cada hallazgo de los cuatro verificadores, y qué pasó

| Quién | Hallazgo | Qué pasó |
|---|---|---|
| Adversario 6l R | H1, dos «este mes» con montos distintos al terminar las deudas | Necesita a Wilmer (W1) |
| Adversario 6l R | H2, recorrido paso 2 a 375 × 667 | Necesita a Wilmer (W3) |
| Adversario 6l R | Ya conocidos: «Cambiar» de «Pago a deudas» sin deudas; recibo en inglés a 320 con ₡13 millones o más | W2; el segundo mejora con `64ee8ee` (ya no sale de la pantalla) y lo que queda es W9 |
| Adversario 6l R | Paso 3 distinto solo con estados escritos a mano | Sin cambio: por la pantalla no se llega (lo dice el mismo adversario) |
| Adversario v7.56 | H1, arreglo 11 con 2 deudas (rama `gen`) | Necesita texto (W4) |
| Adversario v7.56 | Empate con órdenes distintos en Tu plan (`p11c`) | Necesita texto (W5) |
| Adversario v7.56 | H2, D7 sobrevive a «Borrar todo» y al ejemplo | **Arreglado** (`fdd6482`) |
| Adversario v7.56 | H3, el tema borra la línea de la compra a cuotas | **Arreglado** (`9c1d8df`) |
| Adversario v7.56 | «Es la más pequeña» de una deuda más grande a la vista | Viene de antes; necesita texto (W6) |
| Revisor Sonnet | 1, Hoy se contradice | W1 y W2 |
| Revisor Sonnet | 2, falta la línea de `listatest.py` en CLAUDE.md | Para el orquestador (abajo, 1) |
| Revisor Sonnet | 3, las reglas de los informes no están en el spec | Listas para pegar (abajo); D9 es W7 |
| Revisor Sonnet | 4, `a283e37` dejó dos pruebas en rojo 8 commits | Historia ya empujada; va al registro de errores |
| Revisor Sonnet | 5, ningún informe dice «no comprobado en el visor» | Lo digo aquí; va al registro |
| Revisor Sonnet | 6, el recibo en inglés a 320 sí se sale | **Arreglado** (`64ee8ee`, `9ae671f`); «Más abajo» sobre el título es W8 |
| Revisor Sonnet | 7, `monthParts` no está en `mathcheck.py` | Para el orquestador (abajo, 4) |
| Revisor Sonnet | 8, la fila de la bienvenida junta 3 claves con « · » | Sin cambio: son datos separados, no una frase armada; es el mismo patrón de las filas de siempre (`min_mo` · `due_day`) |
| Revisor Sonnet | 8, «12 commits» en `467fbc4`; 30 caracteres de `const WEBP=` | Historia ya empujada; van al registro |
| Revisor iPhone | 1, «Change» en zigzag en inglés a 320 | **Arreglado** (`64ee8ee`, acotado en `9ae671f`) |
| Revisor iPhone | 2–6, de gusto | W11 |

## Revisión de código (skill `code-review`, nivel alto, sobre `d7a4dee..64ee8ee`)

| Hallazgo | Qué hice | Por qué |
|---|---|---|
| La regla CSS también aprieta el paso 5, sin anunciarlo | **Aceptado** (`9ae671f`) | Era un cambio visible sin necesidad |
| `l30` copia `_puerto()` de `_comun` | **Aceptado** (`4a6c47c`) | Menos código repetido |
| Al juntarse con otro teléfono (`applyShared` en `syncNow` y al rotar la clave) los datos pueden cambiar enteros y la memoria D7 no se apaga | Rechazado | La memoria es de lo que hizo esta persona en este teléfono en esta sesión («acabo de anotar una compra a cuotas»). Lo que llega del otro teléfono al juntarse no borra esa intención. Los cuatro caminos que la apagan son los que esta persona elige para reemplazar sus datos |
| Mejor guardar la memoria junto a los datos o un `replaceData()` único | Rechazado por ahora | Cambios pequeños (regla 2). Hoy no hay una sola función que reemplace `S`; crearla toca más código. Queda como sugerencia |
| La causa es que el rótulo no se encoge; `min-width:0;overflow-wrap:anywhere` lo arregla en todo ancho | Rechazado | Parte las palabras («Essentia-ls», «payment-s»; lo midió el revisor-iphone). `hyphens:auto` no se puede comprobar en Safari desde aquí. Los montos de ocho cifras quedan para Wilmer (W9) |
| El tema repone con `el.value=` sin disparar `input`; mejor disparar el evento | Rechazado | Disparar `input` en todos los campos llama otros manejadores (por ejemplo la sacudida de los topes 30/40 de la bienvenida). La segunda llamada a `wizCuoPreview` cuando ya corrió `wizTypeUI` no cambia nada |
| No se subió el caché | Rechazado | La tarea dice que v7.56 nunca se publicó; el prototipo publicado no usa service worker |
| No se actualizó el spec (regla 1) | Lo dejo al orquestador | El spec vive en `claude/dreamy-faraday-wt46rh` y la tarea me pide no tocarlo. Las reglas para pegar van abajo |

## Suite completa, valor por valor

Corrí las 36 en dos filas, una vez, sobre `4a6c47c` (`build756/cierre/suite/final/`, `finalB/` y juntas en `todo/`). Comparé cada valor con la corrida de la unión sobre `d7a4dee` (`build756/union/suite/union/`) con `cierre/comparar.py` (el de la unión). Una primera corrida la corté a los 10 minutos porque la revisión de código pidió un cambio a la app (`9ae671f`); esta es la segunda, entera sobre la punta.

| Prueba | rc unión / cierre | Qué cambió, valor por valor | Lectura |
|---|---|---|---|
| `listatest` | 0 / 0 | l01–l29: 0 valores distintos (solo 2 tiempos en `info_`). l30, l31 y l32 son nuevos y pasan. 32 de 32, sin inconclusos | igual + lo nuevo |
| `v751test` | 0 / 0 (38 de 38) | EN-10-T1: `es/until/alto` 912 → 886 px (el recibo en español a 320 tiene un renglón menos: «Lo básico (tu cálculo)» en 3). R9-05: bytes y etag de `index.html` (cambió el archivo) y `vez` 3 ↔ 4 y 17 ↔ 18 (el orden entre los dos servidores, que ya variaba) | a propósito / ruido |
| `tourtest` | 0 / 0 | `malos: []` en las dos; ningún booleano cambia. 180 valores de tiempo (`cuadros`, `*_ms`, `max_por_cuadro`, `botones_fuera` ±1–8, `la_que_se_va` ±1, `gesto_mide` 308 → 285). Uno raro: en `girar/light_debts0/lados` apareció un cuadro de 440 × 1526 con la máquina cargada (carga 6–8: corría otro agente). Repetí `SOLO=girar` con la máquina libre: los `lados` vuelven a ser los de las 8 corridas anteriores y `malos` sigue vacío | ruido de carga |
| `cambiartest` | 0 / 0 | 2 ids al azar | ruido |
| `seguridadtest` | 0 / 0 | el código al azar (`1_cur_code`) | ruido |
| `cazatest`, `syncfix` | 0 / 0 | la ruta del detalle / `segundos` | ruido |
| `rtest` (30/30), `qtest`, `invariantes`, `journey`, `wiztest`, `v710`, `mathcheck`, `presupuestocheck`, `presupuestotest`, `v740test`, `anillotest`, **`botonestest`**, `etiquetadtest`, **`margenestest`**, `campostest`, `cuotastest`, `primerusotest`, `ntest`, `synctest`, `achtest`, `stktest`, `nametest`, `hoytest`, `v725test`, `v727test`, `v729test`, `v734test`, `onbtest`, `iniciotest` | 0 / 0 | **0 valores distintos** | igual |

`botonestest` y `margenestest` iguales quiere decir que el arreglo del recibo no movió nada de lo que ellas miden en español (columnas de botones, márgenes de 22 px y campos de 48 px). La columna en inglés la mide `l32`.

## Reglas que salieron al construir (para pegar en el spec; esperan el visto bueno de Wilmer)

### En 6l R, «Detalles fijados al construir (5 oct)»

- **El recibo sin pago a deudas.** Cuando la parte de deudas es 0 (sin deudas con saldo y sin pagos en el período, o sin deudas nunca), el recibo de Hoy no muestra «Pago a deudas», como ya pasaba con «Ahorro» en 0. Antes decía «−₡0».
- **Corte del período.** Sin deudas con saldo, lo pagado cuenta los pagos que no son «extra» con fecha desde el último día de pago (incluido) hasta hoy (incluido). Un pago con fecha futura cuenta desde su día. Un pago hecho el mismo día de pago entra en el período nuevo.
- **Paso 3 de Armá tu plan.** Resta el ahorro escrito, redondeado como lo va a restar Tu plata. Se guarda lo escrito.
- **El ✓ de «Tus deudas» sin deudas con saldo.** Sale si lo pagado llega al pago al mes menos ₡0.5 (la tolerancia del ✓ de Hoy). Con pago al mes 0 y algo pagado, sale ✓.
- **El total de «Tu mes».** Negrita 700 y 17 px; las filas, 650. El monto del total va en la misma columna que los de las filas.
- **Pagar desde «Pagos de este mes» abierta en Tu plata** vuelve a esa hoja, encima de Tu plata.
- **Gastos del año.** Cada uno se redondea como su tarjeta (monto ÷ 12) y después se suman. Uno de una sola vez ya pagado no suma.
- **«Apartado ✓» con el ahorro al mes en 0.** Sale solo si apartaste algo en el período.

### En 6l S, «Detalles fijados al construir v7.56 (5 oct)»

- **D9 · el préstamo al 0 %.** Reemplazar «un préstamo al 0 % cuenta como hoy» por la frase que Wilmer elija (W7). Lo construido: un préstamo al 0 % es deuda sin intereses; si las demás son compras a cuotas, las horas de Hoy cuentan todo (l16 c: 189 h y ₡820,000).
- **11 · «esa tasa».** Es la tasa más alta entre las deudas con saldo que no son compras a cuotas (empate con ±0,005). Una tasa supuesta que no es la más alta no cambia nada.
- **11 · paso 4.** «Da casi igual…» sale solo cuando los dos órdenes empiezan igual y la deuda es la más pequeña y la más cara a la vista. Si queda de primera solo por los pagos de este mes, dice lo de antes («Con los pagos de este mes, queda de primera…»). Las frases que siguen con «Con los meses otra queda más pequeña…» o «Después de…» esperan T7. **Ojo:** esas frases también salen con 2 deudas, no solo con 3 o más (W4).
- **11 · con compras a cuotas.** Dos deudas con intereses y una compra a cuotas que empiezan igual: el paso 4 dice «Da casi igual… sin contar las compras a cuotas». «Con 3 o más deudas» (T7) se leyó como las ramas que siguen con «Después de…» o «Con los meses…», no como un conteo que incluye las compras a cuotas.
- **11 · Tu plan con órdenes distintos.** Con la tasa de arriba supuesta, queda como antes hasta que haya texto (v7.58). Con empate en la tasa de arriba, también (W5).
- **1 · sin texto nuevo.** La fila de la deuda de la bienvenida junta claves que ya existen con « · » (`per_mo_amt` · `dv_apr_v` · `due_day`). «₡20,000 + ₡5,000» sale de `pay_more_all: "{min} + {more}"`, sin palabras, en ES y EN.
- **1 · paso 5.** La fila de «Faltan de anotar» sin lo de más no lleva línea chica; con lo de más, «₡15,000 + ₡30,000». Con la de la bienvenida como única deuda viva, los pasos 2 y 5 usan el plural.
- **1 · su hoja y su formulario** siguen con «Cuota del mes» / «Cuota al mes», el tipo «Préstamo» y la póliza hasta T1. En v7.56 la fila no dice «cuota» y su hoja sí.
- **5 · «vence».** Es una deuda con saldo cuyo día del mes que viene (acotado al largo de ese mes) cae antes del próximo día de pago. Si cae el mismo día de pago, no quita la frase.
- **D7 · Armá tu plan.** La memoria vive en el borrador (`wiz.nextType`) y la pone solo «Guardar y agregar otra» con una compra a cuotas nueva. «Ya anoté todas» no la pone.
- **D7 · Deudas.** La memoria es de esta sesión y de estos datos: no se guarda ni viaja en el respaldo; recargar, «Borrar todo», «Datos de ejemplo», restaurar un archivo y conectarse al plan de otro teléfono la apagan. Lo que llega del otro teléfono al juntarse no la apaga.
- **D2 · el reloj.** Cuenta desde la primera vez que «Más abajo» sale en esa pantalla; bajar y subir no lo reinicia. Si se cumple con una hoja abierta, al cerrarla ya no sale. Si un render deja la misma pestaña (tema, idioma, otro teléfono), sigue el mismo reloj.
- **Recibo a menos de 360 px (v7.47).** El «Cambiar» del recibo «Hasta que te paguen» lleva 2 px de aire a la izquierda y 4 a la derecha (antes 8 y 10), para que siga en columna en inglés. El del paso 5 no cambia. Con montos de ocho cifras en una fila, a 320 la columna no alcanza (W9).

## Filas para el registro de errores de ESTADO (sección 7b)

| Fecha | Error | Patrón | Regla o candado |
|---|---|---|---|
| 5 oct | D7 (`cdcc149`): la memoria «la siguiente es compra a cuotas» sobrevivía a «Borrar todo», «Datos de ejemplo», restaurar y conectarse | Estado de sesión nuevo sin pensar en los caminos que reemplazan los datos | Todo estado de sesión nuevo se revisa contra `reset`, `loadDemo`, `restoreFromFile` y `syncJoin`; prueba `l30` |
| 5 oct | D7 (`cdcc149`): tocar el tema borraba la línea calculada de la compra a cuotas | El tema repone los campos, pero una vista previa que se calcula al cambiar el tipo no se recalcula si el tipo ya venía puesto | Después de reponer campos, el tema recalcula toda vista previa que dependa de ellos; prueba `l31` |
| 5 oct | Recibo en inglés a 320 con los «Cambiar» fuera de columna, desde antes de v7.56 | `botonestest` mide la columna solo en español | Las medidas de diseño corren en los dos idiomas; `l32` cubre el recibo; falta `botonestest` en inglés |
| 5 oct | `a283e37` dejó `v727test` y `v751/r2-04` en rojo durante 8 commits | La suite se corrió al final de la tanda, no con el commit | Antes de cada commit, `grep` en `pruebas/` del texto o dato que se toca y correr esas pruebas (la regla del 3 oct ya pide ponerlas al día en el mismo commit) |
| 5 oct | La unión dejó CLAUDE.md sin la línea de `listatest.py` (al agente le bloquearon la edición) | Choque en un archivo que el agente no puede editar | El orquestador lee «Lo que falta» de cada informe de unión antes de seguir |
| 5 oct | El constructor de 6l R imprimió 30 caracteres de la línea `const WEBP=`, y yo en este cierre 8 («const WE», con `cut -c1-12`) | Ubicar la línea con `grep -n … \| cut -c` | Para ubicarla: `grep -n '^const WEBP=' app/index.html \| cut -d: -f1` (solo el número) |
| 5 oct | Ningún informe de v7.56 dijo «no comprobado en el visor de claude.ai» | La plantilla de informe nombra solo iPhone y Safari | Toda tarea a agentes pide «No comprobado en: iPhone, Safari, visor de claude.ai» |
| 5 oct | El mensaje de `467fbc4` dice «12 commits» y son 11 | Contar a mano | Contar con `git rev-list --count` |

## Lo que necesita a Wilmer (opciones; la recomendada primero y marcada)

**W1 · Hoy se contradice cuando terminás las deudas** (adversario de 6l R H1 y revisor Sonnet 1). Las 3 deudas en ₡0, último pago de ₡50,000 el 28 de setiembre, día de pago 24, hoy 3 de octubre: la tarjeta dice «Todo lo de este mes está pagado · ₡0 en total» y, en la misma pantalla, «Te quedan ₡511,292», que resta esos ₡50,000. El recibo dice «Pago a deudas −₡50,000» y Tu plata «Tus pagos de este mes · ₡50,000». En v7.55 era peor (el recibo restaba ₡520,000).
- **a (recomendada):** sin deudas con saldo, la tarjeta cuenta el período como el recibo y Tu plata: «… · ₡50,000 en total». Mismo texto; un solo «mes» en toda la app, como ya decidió R6 a.
- b: sin deudas con saldo, la tarjeta no dice el total.
- c: dejarlo hasta R6 b.

**W2 · «Cambiar» de «Pago a deudas» sin deudas con saldo** (conocido). Abre «Cuánto pago al mes», que dice «En total: ₡520,000 al mes. Incluye ₡435,500 de deudas que ya están en cero», mientras el recibo dice −₡50,000.
- **a (recomendada):** abre «Historial de pagos», igual que la fila de Tu plata (R6 a). Sin texto nuevo.
- b: sin deudas con saldo, esa fila no lleva «Cambiar».
- c: dejarlo hasta R6 b.

**W3 · Recorrido de Tu plata, paso 2, en pantallas bajas** (adversario de 6l R H2). A 375 × 667 (iPhone SE 2.ª y 3.ª) quedan afuera «Gastos del año» y el total; a 360 × 640, dos filas y el total; a 360 × 740, solo el total. La lista mide unos 585 px. El spec solo permite dejar el total afuera «a 360 y 320 px».
- **a (recomendada):** dejarlo así y cambiar el detalle del spec a «en pantallas bajas (menos de unos 740 px de alto) el marco puede dejar afuera las últimas filas y el total». El total es el mismo número que el paso 1 acaba de mostrar. Confirmarlo en el iPhone de Wilmer: en Safari, con las barras, la pantalla es más baja todavía.
- b: en pantallas bajas el marco se alinea abajo (se ve el total y se corta «Te llega al mes»).
- c: en pantallas bajas el paso 2 ilumina solo las últimas filas y el total.

**W4 · Arreglo 11 con 2 deudas** (adversario de v7.56 H1). Tarjeta «No la sé» de ₡2,000,000 y préstamo de ₡2,600,000 con cuota grande: el paso 4 dice «Es la más pequeña y también la que cobra más intereses» con la tasa supuesta. T7 solo cubre «3 o más deudas».
- **a (recomendada):** T7 («Es la más pequeña.») aplica siempre que la tasa de arriba no sea clara, con 2 o más deudas.
- b: dejar «3 o más» y escribir otro texto para 2.
- c: dejarlo como está.

**W5 · Empate en la tasa más alta con órdenes distintos** (adversario de v7.56, `p11c`). Tu plan dice «Primero Tarjeta BAC, la más cara (36% al año): la que cobra más intereses por cada colón que debés.» con BCR también al 36 %. El spec 11 dice que con empate no se dice esa frase, pero solo trae texto para cuando los dos órdenes coinciden.
- **a (recomendada, la más corta):** «Primero {nombre}, una de las más caras ({tasa}% al año).» (v7.58, con T7).
- b: nombrar las dos empatadas.
- c: dejarlo.

**W6 · «Es la más pequeña» de una deuda que a la vista es más grande** (paso 4, viene de antes). Préstamo ₡2,400,000 contra tarjeta ₡2,000,000: «Te sugiero empezar por Préstamo. Es la más pequeña…»; la bola de nieve la elige por los pagos de este mes.
- **a (recomendada):** en ese caso, «Con los pagos de este mes, es la más pequeña.» (texto nuevo, v7.58).
- b: dejarlo.

**W7 · D9 y el préstamo al 0 %.** El spec dice «cuenta como hoy», que se puede leer de dos formas.
- **a (recomendada):** un préstamo al 0 % es deuda sin intereses, así que con solo compras a cuotas y ese préstamo las horas de Hoy cuentan todo (lo construido; l16 c). Solo se reescribe la frase del spec.
- b: «como en v7.55» (23 h, ₡100,000 y la línea de cuotas): cambian el código y l16 c.

**W8 · «Más abajo» tapa el título «Todo lo de este mes está pagado» a 320 durante 6,5 s** (P4, espera). Captura: `build756/V/capturas/hoy-pagado-320-dark.png`.
- **a (recomendada):** que la píldora esquive el título de la tarjeta, como ya esquiva los avisos de error (lo que recomendó la síntesis del prototipo para D2).
- b: aceptarlo (el spec permite tapar el texto de la tarjeta).

**W9 · Recibo con montos de ocho cifras a 320.** Con ₡20,000,000 en una fila, la columna no alcanza: después del arreglo, en español se corre 2 px y en inglés 16 px, dentro de la pantalla (antes, en inglés llegaba a 325 px, fuera de la pantalla).
- **a (recomendada para la beta):** aceptarlo; es raro (₡13 millones o más en una fila).
- b: a menos de 360 px, el «Cambiar» baja debajo del rótulo.
- c: letra más chica en los montos a 320.

**W10 · Lo que se ve distinto por este cierre** (verlo en el enlace de prueba): el recibo a menos de 360 px (columna 6 px a la derecha en español, «Lo básico (tu cálculo)» en 3 renglones, inglés en columna).
- **a (recomendada):** dejarlo.
- b: volver atrás (una regla CSS) y aceptar el zigzag en inglés.

**W11 · De gusto (revisor-iphone 2–6).**
- Progreso, «Historial de pagos»: dos rayas a 13 px. **Recomendada:** `#paysCard .door{border-top:0}` (no medido).
- Deudas, renglón chico de la fila que se parte en cualquier espacio («toca / pagar el 15»). **Recomendada:** cada pedazo sin partir, que corte solo en « · » (no medido).
- Tu mes, fila del ahorro sin monto al mes: 170 px de alto a 320. **Recomendada:** dejarla (nada se sale).
- Hoy, «pagado» solo en el segundo renglón en Pro Max. **Recomendada:** `text-wrap:balance` en el título (en iOS más viejo que 17.5 no hace nada).
- Espacio entre tarjetas 18, 20 y 22 px. **Recomendada:** dejarlo.

## Para el orquestador (no necesita a Wilmer)

1. **CLAUDE.md:** agregar debajo de la línea de `rtest.py` la de `listatest.py` (línea 75 de `git show origin/proto/v756:CLAUDE.md`), cambiando «(l01–l29, …)» por «(l01–l29, escritos desde el spec por otro agente; 17 fallan con v7.55 y 12 son controles que pasan; l30–l32 son del cierre de v7.56, con el guion de los verificadores: D7 al borrar, cargar el ejemplo, restaurar o conectarse; el tema en el paso 1; los «Cambiar» del recibo a 320 en inglés; …)». No lo edité: la tarea no lo pide y a la unión se lo bloquearon.
2. **Spec:** pegar las reglas de arriba en 6l R y 6l S de `claude/dreamy-faraday-wt46rh`.
3. **`revisor-entrega`** sobre `d7a4dee..4a6c47c` y **`revisor-iphone`** sobre el recibo a 320 (la medida es mía y la prueba la armé a partir de la suya).
4. **`mathcheck.py` no cubre `monthParts`** (lo valida el modelo de `rtest.py`). Si se quiere en `mathcheck.py`, que lo escriba otro agente (spec 6l S).
5. **Enlace de prueba** aparte antes del de Wilmer.

## No comprobado

- **No comprobado en iPhone, en Safari ni en el visor de claude.ai.** Todo se midió en Chromium 1194 de Linux; no hay WebKit en el contenedor. Lo que más depende de eso: el recibo a 320 (la letra del iPhone parte distinto), «Más abajo», el recorrido en pantallas bajas.
- **Los montos de ocho cifras** solo los medí con los datos de ejemplo multiplicados.
- **`l30` «conectar»** usa el servidor local (`servidor/local.mjs`), no Netlify.

## Skills (regla 11)

- **Usé `code-review`** (nivel alto) sobre mis commits: aplicaba a medias, porque lo hice sobre mi propio trabajo y la regla 12 pide otro revisor; por eso igual falta `revisor-entrega`.
- No aplicaban: `artifact-*`, `docs`, `docx`, `pdf`, `dataviz` (no hay página, documento compartido ni gráfico; el informe es para el orquestador). `simplify` no lo corrí: el cambio a la app son 6 líneas.

## Cómo llegué aquí

- **Supuse** que «dentro de lo aprobado» incluye arreglar algo que rompe una regla ya aprobada (v7.47, «Cambiar» en columna) aunque se vea distinto, si no cambia textos ni colores; por eso lo hice y lo marco en W10 para que Wilmer lo vea. También supuse que la memoria D7 debe apagarse solo en los caminos que la persona elige para reemplazar sus datos, no al juntarse con otro teléfono.
- **Pesé más** no tocar textos, la matemática ni el spec, y que cada arreglo tuviera una prueba vista fallar antes.
- **Dudas:** el recibo a 320 en Safari; si Wilmer considera el arreglo del recibo un cambio de diseño (por eso W10 deja volver atrás).
- **Error mío:** al ubicar la línea `const WEBP=` usé `cut -c1-12` y salieron 8 caracteres de ella («const WE»). Lo anoté en el registro.
- **Sesgos:** soy el mismo tipo de modelo que construyó v7.56 y que escribió parte de las pruebas nuevas (los casos «restaurar», «conectar», el control del paso 5). La revisión de código la corrí yo sobre lo mío. Falta otro modelo.
