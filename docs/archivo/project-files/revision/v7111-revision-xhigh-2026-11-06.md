# v7.111 · tarjeta «Tus intereses», Progreso Y2 y Deshacer · Revisión xhigh, 6 nov 2026

**Pedido.** App, 23:33:41Z: revisar en xhigh `proto/v7111` @ b672fa5b. Es la condición de Wil (16:43:26Z) para quitar la llave de la fila de intereses. Tres puntos: la tarjeta contra la hoja, la v7.109 (céntimos, `red`, `capOf`) y Deshacer desde la hoja. Solo leí. Comparé con la v7.110 (`proto/v7110` @ 4f826336).

## Veredicto

- **1 · La tarjeta y la hoja dan el mismo número, al colón, en los 1,800 estados.** Pero ese número está mal en algunos estados (A1): «Solo el mínimo» cuenta dos veces el pago de este mes. Ya pasaba en la v7.110, escondido con la llave. La v7.111 lo muestra a todos.
- **2 · Céntimos, `red` y `capOf` no mueven distinto la tarjeta y la hoja.** 0 diferencias.
- **3 · Deshacer deja saldos y stickers igual que en la v7.110.** Pero la hoja «Historial de pagos» se queda abierta y vieja (A2).
- Además, el recorrido de Progreso no se revisó (A3). Necesita textos de Wil.

Por la regla de la garantía, A1 y A2 se arreglan o Wil dice que sube así. Yo no apruebo subidas.

| | Qué | Desde |
|---|---|---|
| A1 | «Solo el mínimo» cuenta dos veces el pago de este mes: el ahorro sale más bajo o negativo | v7.110 (con la llave); ahora lo ve todo el mundo |
| A2 | La hoja del historial no se actualiza al deshacer | nuevo en v7.111 |
| A3 | El recorrido de Progreso habla del tarrito, que ya no está | nuevo en v7.111 |
| N1–N4 | Notas | |

## 1 · La tarjeta contra la hoja

**Cómo.** `tarjeta.py`: 600 estados × 3 meses = 1,800 medidas. Los pagos de cada mes se anotan con la interfaz («Ya pagué», «¿Pagaste todo?», «Me cayó plata extra»). Hay además pagos viejos del año armados a mano, uno de 2025 y uno con fecha después de hoy. En cada medida abro Progreso, leo la tarjeta, toco «Ver tus intereses ›» y leo la hoja.

| Comprobación | Medidas | Fallan |
|---|---|---|
| Tarjeta grande = hoja grande (el texto) | 1,800 | 0 |
| Fila «Con tu plan te ahorrás» ⇔ número del ahorro de la hoja; mismo texto | 1,800 / 781 | 0 |
| Sin fila cuando la hoja dice `int_same` o `int_never` | 438 | 0 |
| Filas por deuda suman el total | 1,606 | 0 |
| Total = cuenta propia en Python desde `S.payments` | 1,800 | 0 |
| «Intereses» del Historial de pagos = tarjeta (sin pólizas ni otros años) | 589 | 0 |
| Sin nota en «no termina»; con nota cuando hay filas de comparación | 413 / 1,095 | 0 |
| Línea de tasa supuesta ⇔ deuda con saldo y tasa supuesta | 1,508 | 0 |

Casos dentro: «no termina» 413, ahorro > 0 781, ahorro ₡0 con `int_same` 25, ahorro ₡0 sin la frase (plan de un mes o sin intereses después) 286, sin plan 292, tasas supuestas 210, sin deudas y con pagos 33, inglés 378, fin y principio de año.

**Contra la v7.110** (`comparar110.py`, los mismos 1,800 estados, la v7.110 con `HC_INTERESES = true`): 0 diferencias en la fila «Intereses en 2026» contra la tarjeta, el total, las filas, el ahorro, `int_same`, `int_never`, los dos números de comparación, «Terminás» contra `int_end` de «Con tu plan» y la tasa supuesta. El texto de `yearInt`, `minVsPlan`, `capOf`, `principalOf`, `monthEnd` y `planEndQ` es el mismo en las dos versiones.

### A1 · «Solo el mínimo» cuenta dos veces el pago de este mes

- **Cuándo:** hay pagos este mes y el presupuesto no cubre los mínimos de la base del mes, aunque sí los de hoy (por eso hay plan). `monthSplit` de la base da `short`.
- **Por qué:** con `short`, `f5Base` toma todo lo pagado como «pagado de más» (`over=own-(sp.short?0:…)`) y lo quita de la base. Después `minVsPlan` arranca «solo el mínimo» de esa base y vuelve a restar el mínimo de este mes (`b2`).
- **Caso (k558, 10 oct 2026):** dos préstamos. Presupuesto ₡182,404; mínimos de la base ₡182,405. El préstamo 1 ya pagó su cuota (₡109,804). La hoja dice:
  - «Con tu plan terminás en 2 meses · ₡4,946»
  - «Solo el mínimo terminás en 1 mes · ₡4,092»
  - sin ahorro y sin `int_same`.
  - Con la copia arreglada (abajo) da ₡4,946 y 2 meses en las dos, y sale `int_same`.
- **Tamaño en mis estados** (buscados a propósito: 22 % con presupuesto igual a los mínimos; no es uso real):
  - 103 estados con base corta y pagos este mes;
  - en 16 cambia el número;
  - en 13 la tarjeta muestra un ahorro más bajo (mediana ₡854; hasta ₡69,524 menos);
  - en 2, «Solo el mínimo» termina antes o cuesta menos que tu plan.
- **Un caso más, de céntimos (k291):** tu plan es solo el mínimo y hay un pago de ₡37,783.50. `f5Base` redondea lo pagado (`own=Math.round(…)`), así que ₡0.50 cuenta como pagado de más. La hoja da ₡417,429 contra ₡417,428, en vez de `int_same`.
- **Arreglo probado en una copia** (solo dentro de `minVsPlan`; App decide):
  - para «solo el mínimo», una base con `over = own − dueMin(base)` cuando hay `short`;
  - `own` en céntimos (`cents`), no con `Math.round`.
  - En los 1,800: solo cambian estados con `short` (0 sin `short`). Ahorro negativo: 3 → 0. «Solo el mínimo» termina antes: 2 → 0. Con céntimos, 15 estados se mueven entre ₡1 y ₡4.
- No toqué `f5Base` en «Terminás», «Lo de más va a» ni el paso 5. No revisé si esas pantallas tienen lo mismo con `short`.
- **¿Regla nueva?** Creo que no. 6bf.2 dice «solo el mínimo» desde la base del mes, con solo mínimos también este mes; con `short` el código no hace eso. Si App lo ve como cambio de regla, va a Wil.

## 2 · Céntimos, `red` y `capOf` (v7.109)

- 1,712 de los 1,800 estados tienen céntimos y 1,039 tienen `red` (unos de «Ya pagué», otros a mano). Tarjeta = hoja en todos.
- La tarjeta da lo mismo que una cuenta aparte: la suma de round(total − póliza) − round(capital + `red`), mayor que 0, de los pagos de este año hasta hoy. Por deuda también (1,606). La cuenta aparte sigue la fórmula del spec, así que no es una referencia independiente de la regla, solo del código.
- Las dos pantallas llaman `yearInt()` y `minVsPlan()` en el mismo dibujo. No hay un camino de la v7.109 que entre solo en una.
- Lo único de céntimos es el −₡1 de A1. Viene de `f5Base`, no de la v7.109.

## 3 · Deshacer desde la hoja del historial

`deshacer.py`: 6 casos, la misma secuencia en las dos versiones, con toques reales y la confirmación. Casos: tres pagos; dos seguidos; un solo pago (con sticker); un solo pago, dos veces; un pago repartido (`grp`); el pago que termina una deuda a cuotas.
- **Saldos, stickers (`S.earned`), número de pagos y `onbGone`:** iguales en 14 de 14 medidas. Progreso, debajo, se actualiza: «Historial de pagos · 2», «Tus logros», horas e intereses.

### A2 · La hoja del historial queda vieja después de deshacer

- Tres pagos, deshacer uno: la hoja sigue con 3 filas, «Pagaste en total» ₡82,500 y el pago deshecho arriba. `S` ya tiene 2.
- Dos seguidos: la segunda pregunta dice ₡45,000. La fila de arriba sigue siendo la de ₡10,000, ya deshecha.
- Un solo pago: la hoja sigue con su fila y el botón. Tocarlo no hace nada.
- Tocar la fila del pago deshecho abre la deuda, que dice «Todavía no anotaste pagos de esta deuda.» (`fila_vieja.py`). Al volver, la hoja se dibuja bien.
- **Causa:** el botón `undo-pay` hace `save(); render(true)`, que dibuja Progreso pero no la hoja. En la v7.110 no había hoja abierta.
- **Arreglo sugerido (App decide):** después de deshacer, si la hoja abierta es `pays`, dibujarla otra vez con `shPays()`. Si ya no quedan pagos, cerrarla. `deshacer.py` lo comprueba: hoy falla con la v7.111 (3 filas con 2 pagos).

## Otras cosas

- **A3 · El recorrido de Progreso no se revisó.** 6cb y 6cb.2 lo piden, y el diff no lo toca:
  - el paso 1 «Tu tarrito · Se llena con las horas que traés de vuelta…» ilumina `#jarHero`, que ya no tiene tarrito (foto `recorrido-paso1-v111.png`);
  - el paso «Si te equivocaste» (Deshacer) ya no sale, porque el botón no está en la pantalla; sale «Tu álbum»;
  - la tarjeta «Tus intereses» no tiene paso.
  - Son textos: los decide Wil.
- **N1 · La fila «Historial de pagos» lleva la cuenta («3»).** 6cb.2 dice: «usa `n_pays` si existe; si no, la fila va sin cuenta». `n_pays` no existe. O se quita el número, o se cambia el spec.
- **N2 · El inglés de la tarjeta (4 textos) espera el sí de Wil** (6cb.2).
- **N3 · Aviso del logro (6cb.1): bien.** El tarrito mide 26 × 36 y va dentro del aviso, en ES y EN, a 390 y 320 px. El aviso mide 56 o 71 px y no se sale. Sigue encendido a los 3.5 s; a los 4 s entra el logro siguiente. Un aviso normal se apaga antes de 3 s.
- **N4 · 320 px: bien.** La tarjeta, las filas del ahorro, la fila del historial y la de logros, con los montos más largos (₡15,145,492), en ES y EN: nada se sale ni se tapa (96 medidas).

## Archivos

`/mnt/project-files/revision/v7111-revision-xhigh-2026-11-06-guiones/`:
- `tarjeta.py` → `tarjeta.log`, `tarjeta.json`, `tarjeta_estados.json.gz` (los 1,800 estados medidos): puntos 1 y 2.
- `comparar110.py` → `comparar110.log`: los mismos estados en la v7.110.
- `negativos.py`, `corto.py`, `redondeo.py` → sus `.log`: A1, su causa y el arreglo en una copia.
- `deshacer.py`, `fila_vieja.py` → sus `.log` y `deshacer.json`: punto 3 y A2.
- `recorrido.py` → `recorrido.log` y las fotos: A3 y N3. `ancho.py` → `ancho.log`: N4.
- `base.py` y `h3.py` (el arnés de pagos de mi revisión de la v7.109). Se corren con las carpetas `app/` de las dos versiones (`V111=`, `V110=`).

Llamadas: modelo claude-opus-5-5, esfuerzo xhigh, sin subagentes. Empecé a las 23:34Z y terminé a las 00:02Z (7 nov).

## Fuentes

- `proto/v7111` @ b672fa5b y `proto/v7110` @ 4f826336 (git): spec 6bf.2, 6bf.6, 6bj, 6cb, 6cb.1, 6cb.2, y `app/index.html`. Son primarias.
- Mis revisiones de la v7.106 (el A1 de entonces) y de la v7.109 (el arnés `h3.py`). Son mías: las usé como herramientas y las volví a correr, no como prueba.
- La memoria del proyecto (`intereses-progreso-6nov`), para saber qué aprobó Wil. No la comprobé en el chat.

## Cómo llegué aquí

Leí el diff y el spec. Después medí en la pantalla, no en las funciones, porque la pregunta era qué ve la persona. Como la tarjeta y la hoja llaman a las mismas funciones, esperaba 0 diferencias entre ellas. Por eso busqué también si el número compartido está bien, y así salió A1. A1 no es de la v7.111, pero lo pesé alto porque la v7.111 lo muestra a todos y la tarjeta lo pone en Progreso. Los conteos salen de estados armados para tocar los bordes, así que no dicen qué tan seguido pasa en uso real. El arreglo de A1 lo probé solo en una copia de `minVsPlan`. No sé si App quiere arreglarlo ahí o en `f5Base`, que mueve otras pantallas.
