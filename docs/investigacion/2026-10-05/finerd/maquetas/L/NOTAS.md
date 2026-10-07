# L · Primera vez: bienvenida, primeras preguntas y Armá tu plan (maqueta, 7 oct)

Base: v7.57 (`proto/l-cambiar` @ 10ded26), copia `scratchpad/maq-L/`. No se tocó `app/`, `pruebas/`, `servidor/` ni el spec. Sin commit ni push.

## 1. Qué es

Una copia de v7.57 con la parte L del encargo JKL. Las variantes se prenden con una clase en `<body>` (las capturas las ponen y llaman a `render()`; la clase no se guarda: al recargar vuelve a la normal).

| Clase | Qué hace |
|---|---|
| `bienv-1`, `bienv-2`, `bienv-3` | Las tres bienvenidas (solo el paso 0). |
| `menos-texto` | Textos más cortos: cada clave `px_<clave de hoy>` reemplaza a la de hoy (función `pt()`); donde no hay `px_`, sale el texto de hoy. Y, en «¿Y si…?», las cajitas con los números. |

**Siempre puestas** (sin clase): las cajitas de «Tus horas» (deuda y hora de trabajo), del paso 2 («Tus pagos», «ya está contado») y del paso 3 («Lo que te queda»), y las flechitas a 347 en los pasos 4 y 5. Las cajitas son el componente de H2 (`.e1-duo`, `.mini`) **sin la flechita**, porque estas no se tocan.

### Las tres bienvenidas

Todas conservan «Empezar» y «Ver con datos de ejemplo» (probado con clics en `flujo.py`: llevan a la pregunta del nombre y a los datos de ejemplo). El enlace «Ya uso Homecoming en otro teléfono» (solo sale con servidor) no se tocó. Ninguna quita uno de los dos botones.

| | Qué se ve | Palabras en pantalla (hoy: 47) | «Empezar» abajo a 320 × 568 (pantalla: 568) |
|---|---|---|---|
| **Opción 1 · la casa sola** | La casa de borde a borde (390 de ancho, no 340), el lema, los dos botones y una línea de privacidad. Se quitan el rótulo, la frase larga y «Un plan puede cambiar. Tu valor no.». | 18 | 455 (se ve) |
| **Opción 2 · cuatro cajitas** | La casa en franja (se recorta el cielo), el lema y cuatro cajitas con cifra: «3 preguntas», «2 minutos», «Cuenta: no hace falta», «Tus datos: en tu teléfono». | 23 | 512 (se ve; «Ver con datos de ejemplo» queda cortado) |
| **Opción 3 · la pregunta** | Primero el texto: «¿Cuántas horas de tu vida debés?», «Tres preguntas y lo sabés.», los botones y la línea de privacidad. La casa baja, debajo. Sin el lema. | 25 | 296 (se ve, y también a 375 × 667) |

Hoy, a 320 × 568, «Empezar» queda en 592: hay que bajar. Con las tres opciones se ve sin bajar. Imágenes: `imagenes/l-bienvenida-1.jpg`, `l-bienvenida-2.jpg` (opción 3 y opción 2 de noche), `l-bienvenida-320.jpg`.

**Qué hallazgo respalda cada una** (rutas desde `docs/investigacion/2026-10-05/finerd/`). Primero, un límite: la investigación **no vio la bienvenida de ninguna app** (`SINTESIS.md:131`: «la bienvenida, los errores, las hojas y el movimiento siguen sin verse [NV]»; `capturas-wilmer/D-interfaz.md:189`: «Primer uso: finerd no se ve»). Así que lo que sigue respalda la dirección, no la pantalla.

- **Opción 1**
  - `capturas-wilmer/D-interfaz.md:13`: Homecoming tiene 3 a 4 veces más palabras que finerd en la primera pantalla.
  - `E-direcciones.md:18` y `:237`: la dirección «arte adelante» (E3) es la que menos palabras muestra en la primera pantalla (30 contra 44 a 48) y la más distinta de un banco.
  - `vanguardia/1-apple-premios.md:379` (y `:16`): «una bienvenida clara y paciente» sale en los cuatro años de premios de Apple (Afterplace y stitch 2023, Rytmos 2024, Skate City 2025, Moonlitt y Pine Hearts 2026).
  - `vanguardia/7-ilustracion-identidad.md:267`: Apple deja la bienvenida como lugar posible para la marca; `SINTESIS.md:78`: el arte propio tico es lo único que no vimos en ninguna de las 26 apps.
- **Opción 2**
  - `capturas-wilmer/D-interfaz.md:13`: finerd pone cifras donde Homecoming pone frases (hasta 15 cifras por pantalla).
  - `vanguardia/4-premios-diseno.md:223`: «decir el tiempo que pide Homecoming» en la bienvenida.
  - `vanguardia/3-top-tiendas.md:435`: decir «sin Excel» desde el primer momento, en la bienvenida (6 de 26 fichas lo dicen); `SINTESIS.md:83`: «números con lectura humana» y «datos en el teléfono» entre lo que suben en las tiendas.
  - `LENGUAJE.md`, punto 2: las cajitas ya son el lenguaje de Hoy.
- **Opción 3**
  - `SINTESIS.md:78`: las horas son lo que ninguna otra app hace (HourSpend las usa solo).
  - `capturas-wilmer/D-interfaz.md:21`: las horas van a 17 px en Hoy; es lo que menos se ve de lo que más distingue a Homecoming.
  - `vanguardia/6-intuitivo-masivo.md:146`: las 3 preguntas ya van una por pantalla.
  - `capturas-wilmer/B-funciones.md:140`: una persona nueva con todo vacío (barras en 0 %) puede desanimarse. Esta opción no muestra nada vacío y pone «Empezar» arriba.
  - Cuidado: `LENGUAJE.md`, punto 14, rechazó «las horas como cifra gigante en Hoy». Aquí es una pregunta, no una cifra; igual va como pregunta abajo.

### Primeras preguntas y Armá tu plan

Con `menos-texto` (tabla de la sección 4):

- Nombre, tres preguntas, «Tus horas»: ayudas más cortas; la del nombre se quita.
- Armá tu plan: intro, paso 1 (ayudas del tipo, del saldo y del mínimo), paso 2 (la pregunta y la ayuda), paso 3, ocho de las frases del paso 4 y la del paso 5.
- «¿Cuál me conviene?»: una línea. «¿Y si…?»: frases con cifras pasan a cajitas.

Con cajitas (siempre):

- **Tus horas:** dos cajitas, «Debés en total» y «Tu hora de trabajo», en vez de «{deuda}, a {hora} la hora de trabajo».
- **Paso 2:** una cajita «Tus pagos / ₡435,500 / al mes, ya está contado» en vez de «Tus pagos suman… Eso ya está contado.»
- **Paso 3:** una cajita «Lo que te queda / ₡125,792 / al mes» en vez de «Te quedan ₡125,792 al mes para todo lo demás.»
- **¿Y si…? (solo con `menos-texto`):**
  - pago extra: «Terminás antes» y «Menos intereses»;
  - aumento: 4 cajitas;
  - gasto sorpresa: 2 o 3;
  - pierdo el trabajo: 1.

  Sin la clase, la hoja es igual a hoy.

Flechitas: en el paso 4 las filas se meten 23 px y en el paso 5 la tarjeta deja 22 + 1 de borde: todas terminan en 347 a 390.

Imágenes (antes arriba, después abajo), en `imagenes/`: `l-primeras-1.jpg`, `l-primeras-2.jpg`, `l-plan-1.jpg`, `l-plan-2.jpg`, `l-conviene-ysi-1.jpg`, `l-ysi-2.jpg`. Los PNG de 390 × 844 (×2), uno por pantalla y variante, están en `scratchpad/maq-L/capturas/` con el prefijo `l-`: «hoy» es v7.57, «mt» es `menos-texto`, «cajitas» es solo lo que va siempre, `op1`/`op2`/`op3` las bienvenidas. De noche, una sola: `l-bienv0-op2-noche.png`.

## 2. Líneas tocadas

`index.html.patch` (contra `maq-v757/index.sinwebp.html`; 10 bloques, 342 líneas de parche). Números de línea de `maq-L/index.sinwebp.html`:

- **467–492:** CSS. Cajitas (`.e1-duo`, `.mini`), las tres bienvenidas (`.bv1`, `.bv2`, `.bv3`), `.onb p:empty`, flechitas a 347 (`.wiz .doors .door`, `.wiz .wz-rows`).
- **761–831 y 1230–1300:** 71 claves `px_` en español y en inglés, justo antes de `ob_eyebrow`.
- **1712–1730:** `MT()`, `pt()`, `pxMini()`, `pxDuo()`, `pxPlain()`, `bvOpt()`, `bvBtns()`, `bvHtml()` y `pxExtra()` (nuevas).
- **1733:** `renderOnb`, paso 0: `if(onbStep===0&&bvOpt())` usa `bvHtml()`; si no hay clase, queda el código de hoy.
- **1737–1744:** pasos del nombre, preguntas y horas: `t()` pasa a `pt()` en los textos de ayuda; la frase de las horas pasa a `pxDuo`.
- **2406:** `wizTypeUI`. **2453–2475:** vista previa de los pasos 2 y 3 (cajita de «Lo que te queda», `pxPlain`) y `wizWhy` (con `const t=pt`). **2495–2496:** `shWhy`. **2501–2514 y 2560:** `renderWiz` (intro, pasos 1 a 3 y la frase del paso 5). **2732–2759:** `shWhatIf` (ganchos `MT()` en cada rama y `pxPlain`).

Texto de usuario: `esc()` en todo lo que sale a pantalla (nombre de la persona en «Tus horas», nombres de deudas en `pxExtra`). Sin lookbehind `(?<`: revisado en lo agregado.

`patch --dry-run` sobre `maq-v757/index.sinwebp.html` da la copia exacta (`cmp`); sobre `maq-v757/app/index.html` (con la línea WEBP, que no se imprimió) también: bloques con desfase de 1 línea, resultado idéntico a `maq-L/app/index.html`.

## 3. Medidas

Cada una se vio fallar una vez. Guiones en `herramientas/` (usan las rutas del scratchpad de esta sesión; `aplicar-L.py` rehace `maq-L/app/index.html` desde `maq-v757`).

1. **Sin desborde horizontal** (`medir.py`): 34 pantallas y variantes × 390 y 320, de día, **en español y en inglés** (136 casos): ningún elemento fuera de la pantalla, ningún número de cajita cortado, ninguna letra bajo 14 px. Falla si hace falta: con una letra de 2,6 rem en las cajitas de la bienvenida a 320, `falla-desborde.py` da «FALLA» (página de 444 en 320) y sin eso «pasa».
2. **Flechitas a 347 ± 1 (390)** (`medir.py`): en v7.57, paso 4 = **370** y paso 5 = **355** → FALLA. Ahora, paso 4 y paso 5 = **347**, con y sin `menos-texto`, en español y en inglés. Las demás pantallas de L no tienen flechitas (las cajitas no las llevan).
3. **Sin errores de consola:** capturas, `medir.py` (es y en), `flujo.py` y `ramas.py`: ninguno.
4. **Paridad del diccionario** (`paridad.py`): 71 claves `px_` en es y en, ninguna vacía en un solo idioma, mismos `{marcadores}`. Falla si hace falta: quitando `px_wz0_b` del inglés da «solo es: px_wz0_b» y sale con código 1.

Además (sin que lo pidieran, porque cambia lo que se decide):
- **«Empezar» se ve sin bajar** (`visible.py`): a 390 × 844 y 375 × 667 se ve hoy y en las tres; a 320 × 568, hoy no (592 > 568) y las tres sí.
- **Todas las ramas de «¿Y si…?»** (`ramas.py`): pago extra de ₡30,000 a ₡30,000,000, aumento de 0 y 10 %, gasto sorpresa que el ahorro cubre y que no, trabajo con y sin ahorro, con y sin `menos-texto`, en es y en: todas escriben algo, sin `undefined`, `NaN` ni `Infinity`.
- **Palabras visibles** (`palabras.py`, 390, de día, español; cuentan las que llevan letras): bienvenida 47 → 18 / 23 / 25; nombre 20 → 8; pregunta 1 23 → 15; pregunta 2 26 → 18; pregunta 3 44 → 28; horas 64 → 49; Armá tu plan: intro 48 → 26, paso 1 114 → 85, paso 2 62 → 49, paso 3 52 → 41, paso 4 51 → 49, paso 5 70 → 68; ¿Cuál me conviene? 31 → 29; ¿Y si…?: pago extra 40 → 31, aumento 42 → 30, gasto sorpresa 44 → 39, trabajo 69 → 52. El paso 4 y el 5 casi no bajan: casi todo es lo que se necesita para decidir (por qué empezar por esa deuda; cuánto va a cada una).
- **Botones de 44 px:** todo lo nuevo cumple. Uno que ya estaba en v7.57 no: «Cambiar» del paso 5 mide 26 px de alto (pastilla `.rc-edit`); no se tocó (ver preguntas).

## 4. La tabla de textos

«Hoy» sale del diccionario de v7.57. Los conteos de palabras los calculó el guion (`tabla.py`), no a mano. «(se quita)» = sin reemplazo. Cada clave nueva está en español y en inglés con prefijo `px_`.

| Pantalla | Hoy (es) | Propuesto (es) | Propuesto (en) | Por qué |
|---|---|---|---|---|
| Bienvenida, opciones 1 y 3 | No necesitás cuenta. Tus datos financieros se quedan con vos. | Sin cuenta. Tus datos se quedan en tu teléfono. | No account. Your data stays on your phone. | Dice dónde quedan los datos (tu teléfono) y es una palabra más corta. Sigue diciendo que no hace falta cuenta. (10 a 9 palabras.) |
| Bienvenida, opción 2 | (una frase) | Para empezar | To start | Cuatro cajitas con cifra en vez de dos frases: lo que te pedimos y lo que no. Las cuatro juntas dicen lo mismo que «No necesitás cuenta. Tus datos financieros se quedan con vos.» |
| Bienvenida, opción 2 | — | 3 preguntas | 3 questions |  |
| Bienvenida, opción 2 | — | Tarda | Takes |  |
| Bienvenida, opción 2 | — | 2 minutos | 2 minutes | El «2 minutos» es una estimación mía, no medida (ver preguntas). |
| Bienvenida, opción 2 | — | Cuenta | Account |  |
| Bienvenida, opción 2 | — | No hace falta | Not needed |  |
| Bienvenida, opción 2 | — | Tus datos | Your data |  |
| Bienvenida, opción 2 | — | En tu teléfono | On your phone |  |
| Bienvenida, opción 3 | Tu ritmo. Tu plan. | ¿Cuántas horas de tu vida debés? | How many hours of your life do you owe? | La pregunta que la app responde, con las palabras de la bienvenida de hoy («horas de tu vida»). Reemplaza el lema; el lema «Tu ritmo. Tu plan.» no aparece en esta opción (ver preguntas). |
| Bienvenida, opción 3 | Entendé tu deuda, planeá según tu vida y mirá tu progreso. Sin juicios, sean como sean tus números. | Tres preguntas y lo sabés. | Three questions and you will know. | Dice cuánto se pide antes de empezar, en 5 palabras (hoy son 18). (18 a 5 palabras.) |
| Nombre | ¿Cómo te gustaría que te llame? | ¿Cómo te llamo? | What should I call you? | De 6 a 3 palabras. |
| Nombre | Tu nombre o un apodo, para saludarte. Es opcional. | *(se quita)* | *(removed)* | Se quita sin reemplazo: «Saltar» y la etiqueta «Nombre o apodo» ya dicen que es opcional, y el saludo «Hola, …» dice para qué. (9 a 0 palabras.) |
| Pregunta 1 · cuánto debés | Sumá tarjetas, préstamos, todo. Un número aproximado sirve; después lo podés separar por deuda. | Tarjetas, préstamos, todo junto. Aproximado sirve. | Cards, loans, everything together. A rough number works. | De 14 a 6 palabras. «Después lo podés separar por deuda» se dice en la pantalla de las horas. |
| Pregunta 2 · cuánto pagás | ¿Cuánto pagás al mes, en total, a tus deudas? | ¿Cuánto pagás al mes a tus deudas? | How much do you pay toward your debts each month? | «En total» sobra: la ayuda dice «todas juntas». (9 a 7 palabras.) |
| Pregunta 2 · cuánto pagás | Sumá lo que pagás de tarjetas y préstamos en un mes normal. | Todas juntas, en un mes normal. | All together, in a normal month. | De 12 a 6 palabras. |
| Pregunta 3 · cuánto te llega | Lo que te llega al mes: salario, pensión, alquileres o lo que sacás de tu negocio. | Salario, pensión, alquileres o tu negocio. | Salary, pension, rent or your business. | De 16 a 6 palabras: la lista de fuentes sin repetir la pregunta. |
| Pregunta 3 · cuánto te llega | Si te pagan por quincena, sumá las dos. Si cambia, poné lo de un mes flojo. | Quincena: sumá las dos. Si cambia, poné un mes flojo. | Paid every two weeks: add both. If it changes, use a slow month. | De 16 a 10 palabras; misma regla (quincena y mes flojo). |
| Tus horas | {debt}, a {hourly} la hora de trabajo | (cajitas) |  | Se quita la frase «{deuda}, a {hora} la hora de trabajo»: la dicen dos cajitas, «Debés en total» (clave que ya existía) y «Tu hora de trabajo» (px_rev_hour, abajo). |
| Tus horas | — | Tu hora de trabajo | Your hour of work | Rótulo de la segunda cajita. |
| Tus horas | Tu saldo es información. No dice nada de tu valor. Cada pago que anotés trae horas de vuelta a casa. | Tu saldo es información, no tu valor. Cada pago trae horas de vuelta a casa. | Your balance is information, not your worth. Every payment brings hours back home. | De 20 a 15 palabras. Misma idea: el saldo es información, no tu valor. Es un texto tuyo: ver preguntas. |
| Tus horas | {name}, tu saldo es información. No dice nada de tu valor. Cada pago que anotés trae horas de vuelta a casa. | {name}, tu saldo es información, no tu valor. Cada pago trae horas de vuelta a casa. | {name}, your balance is information, not your worth. Every payment brings hours back home. | Igual que la anterior, con el nombre. (21 a 16 palabras.) |
| Tus horas | Arrancamos con un solo total y una tasa de 20 % al año. En Deudas podés separar cada deuda con su tasa real, y en Ajustes, lo básico. | Empezamos con un solo total y una tasa de 20 % al año. Después lo separás en Deudas. | We start with one total and a 20% yearly rate. You can split it later in Debts. | De 28 a 18 palabras. Se queda lo que decide: un solo total y una tasa supuesta de 20 % al año. Se quita «y en Ajustes, lo básico». |
| Armá tu plan · intro | Anotamos tus deudas una por una y vemos la mejor forma de pagarlas. Son 4 pasos, unos 5 minutos. | 4 pasos, unos 5 minutos. | 4 steps, about 5 minutes. | De 19 a 5 palabras; el título «Vamos paso a paso» ya dice lo demás. |
| Armá tu plan · intro | Tené a mano la app o los estados de cuenta de tu banco. | Tené a mano tu estado de cuenta. | Keep your statement at hand. | De 13 a 7 palabras. |
| Armá tu plan · intro | Si salís antes de terminar, no se cambia nada. | Si salís antes, no se cambia nada. | If you leave early, nothing changes. | De 9 a 7 palabras. Se queda: que salir no cambia nada ayuda a decidir. |
| Paso 1 · tus deudas | Una por una. Números redondos están bien. | Una por una. Redondeado sirve. | One at a time. Rounded is fine. | De 7 a 5 palabras. |
| Paso 1 · tus deudas | Tocá una deuda para editarla. | Tocá una para editarla. | Tap one to edit it. | De 5 a 4 palabras. |
| Paso 1 · tus deudas | Tarjeta: el banco te pide un pago mínimo cada mes. Préstamo: pagás una cuota fija. Compra a cuotas: tasa cero o crédito de tienda, sin intereses. | Tarjeta: pago mínimo. Préstamo: cuota fija. Compra a cuotas: sin intereses. | Card: minimum payment. Loan: fixed installment. Installment purchase: no interest. | De 26 a 11 palabras: una idea por tipo. Las otras dos ayudas del tipo («Compra a cuotas», «Préstamo») ya eran cortas. |
| Paso 1 · tus deudas | En la app o el estado de cuenta aparece como «saldo actual» o «saldo total». | Aparece como «saldo actual» o «saldo total». | It shows as “current balance” or “total balance”. | De 15 a 7 palabras. |
| Paso 1 · tus deudas | Lo menos que el banco te pide pagar este mes. | El mínimo que te piden este mes. | The minimum they ask this month. | De 10 a 7 palabras. |
| Paso 1 · tus deudas | Lo que pagás cada mes por este préstamo. | Tu cuota de cada mes. | Your installment each month. | De 8 a 5 palabras. |
| Paso 2 · tu pago al mes | Tus pagos suman {mins} al mes. Eso ya está contado. | al mes, ya está contado | a month, already counted | La frase «Tus pagos suman ₡X al mes. Eso ya está contado.» pasa a una cajita (rótulo «Tus pagos», el monto y esta línea). Con una sola deuda el rótulo es «Tu mínimo» o «Tu cuota» (claves que ya existían). (10 a 5 palabras.) |
| Paso 2 · tu pago al mes | ¿Cuánto más podés pagar cada mes, además de esos {mins}? | ¿Cuánto más podés pagar cada mes? | How much more can you pay each month? | Se quita «además de esos ₡X»: la cajita de arriba ya lo muestra. (10 a 6 palabras.) |
| Paso 2 · tu pago al mes | Lo que pongás de más va a una sola deuda a la vez, y así terminás antes. Si ahora no podés, poné 0: está bien para empezar. | Va a una sola deuda a la vez y terminás antes. Si ahora no podés, poné 0. | It goes to one debt at a time, so you finish sooner. If you can't right now, enter 0. | De 27 a 17 palabras. Se queda «poné 0»: es lo que deja avanzar a quien no puede. |
| Paso 2 · tu pago al mes | Lo que pongás de más baja tu deuda más rápido. Si ahora no podés, poné 0: está bien para empezar. | Baja tu deuda más rápido. Si ahora no podés, poné 0. | It pays your debt down faster. If you can't right now, enter 0. | De 20 a 11 palabras. |
| Paso 2 · tu pago al mes | Lo que pongás de más va a una sola deuda a la vez, y así terminás antes. | Va a una sola deuda a la vez y terminás antes. | It goes to one debt at a time, so you finish sooner. | De 17 a 11 palabras (cuando 0 no deja pasar). |
| Paso 2 · tu pago al mes | Lo que pongás de más baja tu deuda más rápido. | Baja tu deuda más rápido. | It pays your debt down faster. | De 10 a 5 palabras. |
| Paso 3 · ahorro | Es plata guardada para un imprevisto, para que no se vuelva deuda nueva. Empezá con poco: una semana de lo básico, después un mes. Cero también vale por ahora. | Plata guardada para un imprevisto, para que no se vuelva deuda nueva. Empezá con poco; cero también vale. | Money kept for a surprise, so it does not turn into new debt. Start small; zero is fine too. | De 29 a 18 palabras. Se quita «una semana de lo básico, después un mes» (queda «Empezá con poco»). |
| Paso 3 · ahorro | Te quedan {free} al mes para todo lo demás. | (cajitas) |  | La frase «Te quedan ₡X al mes para todo lo demás.» pasa a una cajita con claves que ya existían: «Lo que te queda», el monto, «al mes». Se pierde «para todo lo demás» (el rótulo ya lo dice). |
| Paso 4 · cómo pagar | Es la que cobra más intereses ({apr} % al año). Te ahorra {amount} de intereses frente a empezar por la más pequeña. | Cobra más intereses ({apr} % al año). Ahorrás {amount} de intereses frente a empezar por la más pequeña. | It charges the most interest ({apr}% a year). You save {amount} in interest compared with starting with the smallest. | De 22 a 18 palabras. Se queda la cifra que decide (lo que ahorrás). |
| Paso 4 · cómo pagar | Es la que cobra más intereses ({apr} % al año). Da casi igual por cuál empecés. | Cobra más intereses ({apr} % al año). Da casi igual por cuál empecés. | It charges the most interest ({apr}% a year). It hardly matters which one you start with. | De 16 a 13 palabras. |
| Paso 4 · cómo pagar | Es la que cobra más intereses ({apr} % al año). Aun así, empezar por la más pequeña te ahorraría {amount} de intereses. | Cobra más intereses ({apr} % al año), pero empezar por la más pequeña te ahorraría {amount} de intereses. | It charges the most interest ({apr}% a year), but starting with the smallest would save you {amount} in interest. | De 22 a 18 palabras. |
| Paso 4 · cómo pagar | Es la más pequeña: la ves en cero en {m}. Empezar por la más cara te ahorraría {amount} de intereses, menos de una semana de tu trabajo. | Es la más pequeña: la ves en cero en {m}. La más cara te ahorraría {amount} de intereses, menos de una semana de tu trabajo. | It is the smallest: you see it at zero in {m}. The most expensive would save you {amount} in interest, less than a week of your work. | De 27 a 25 palabras: «Empezar por la más cara te ahorraría» pasa a «La más cara te ahorraría». |
| Paso 4 · cómo pagar | Es la más pequeña: la ves en cero en {m}. Empezar por la más cara te ahorraría {amount} de intereses. | Es la más pequeña: la ves en cero en {m}. La más cara te ahorraría {amount} de intereses. | It is the smallest: you see it at zero in {m}. The most expensive would save you {amount} in interest. | De 20 a 18 palabras. |
| Paso 4 · cómo pagar | Es la más pequeña y además te ahorra {amount} de intereses frente a empezar por la más cara. | Es la más pequeña y además te ahorra {amount} de intereses frente a la más cara. | It is the smallest and it also saves you {amount} in interest compared with the most expensive. | De 18 a 16 palabras. |
| Paso 4 · cómo pagar | Da casi igual por cuál empecés. Es la más pequeña: la ves en cero en {m}. | Da casi igual por cuál empecés. Es la más pequeña: la ves en cero en {m}. | It hardly matters which one you start with. It is the smallest: you see it at zero in {m}. | De 16 a 16 palabras. |
| Paso 4 · cómo pagar | Es la más pequeña y también la que cobra más intereses. | Es la más pequeña y la que cobra más intereses. | It is the smallest and the one that charges the most interest. | De 11 a 10 palabras. |
| Paso 5 · tu plan | Podés cambiar todo esto cuando querás en Deudas. | Todo se cambia después, en Deudas. | You can change all of this later in Debts. | De 8 a 6 palabras. |
| ¿Cuál me conviene? | Primero la que cobra más intereses: casi siempre pagás menos. | Primero la más cara: casi siempre pagás menos. | Most expensive first: you usually pay less. | De 10 a 8 palabras, y las dos líneas quedan paralelas («Primero la más cara» / «Primero la más pequeña»). |
| ¿Y si…? | Nada se guarda. Solo mirás qué pasaría. | Nada se guarda. | Nothing is saved. | De 7 a 3 palabras: el título «¿Y si…?» ya dice que es mirar. |
| ¿Y si…? pago extra | Si te cae esa plata, anotala en Hoy, debajo de tu próximo pago («¿Te cayó plata extra?»), así, una vez por deuda: {parts}. | Anotalo en Hoy, en «¿Te cayó plata extra?», una vez por deuda: {parts}. | Log it on Today, under “Did extra money come in?”, once per debt: {parts}. | De 23 a 13 palabras. |
| ¿Y si…? pago extra | Esa plata va a {name}. Terminás {months} antes y pagás {interest} menos de intereses. | Va a {name}. | It goes to {name}. | La frase larga con dos cifras («Terminás X antes y pagás Y menos de intereses») pasa a dos cajitas, y queda una línea: a qué deuda va. (14 a 3 palabras.) |
| ¿Y si…? pago extra | Con {need}, {name} queda pagada. | {name} queda pagada. | {name} gets paid off. | Cuando alcanza para una deuda: una línea corta más las cajitas. (5 a 3 palabras.) |
| ¿Y si…? pago extra | Con {need} quedan pagadas {names}. | Quedan pagadas {names}. | {names} get paid off. | Igual, para varias. (5 a 3 palabras.) |
| ¿Y si…? pago extra | Con {need}, {name} queda pagada. Los otros {rest} van a {next}. Terminás {months} antes y pagás {interest} menos de intereses. | Los otros {rest} van a {next}. | The other {rest} goes to {next}. | Dónde va el resto. (20 a 6 palabras.) |
| ¿Y si…? pago extra | Con {need} quedan pagadas todas tus deudas. Los otros {rest} son tuyos: ponelos en tu ahorro. | Quedan pagadas todas tus deudas. | All your debts get paid off. | Cuando alcanza para todas. (16 a 5 palabras.) |
| ¿Y si…? pago extra | Con {need} quedan pagadas todas tus deudas. Los otros {rest} son tuyos: ponelos en tu ahorro. | Los otros {rest} son tuyos: ponelos en tu ahorro. | The other {rest} is yours: put it in your savings. | Lo que sobra cuando alcanza para todas. (16 a 9 palabras.) |
| ¿Y si…? pago extra | Pagás {interest} menos de intereses. El mes en que terminás todo no cambia. | El mes en que terminás todo no cambia. | The month you finish everything stays the same. | Cuando el mes final no cambia, se dice una vez, en pequeño, debajo de las cajitas. (13 a 8 palabras.) |
| ¿Y si…? cajitas | (frases con cifras) | Terminás antes | You finish sooner | Rótulo de cajita: cuántos meses antes. |
| ¿Y si…? cajitas | — | Menos intereses | Less interest | Rótulo: intereses que te ahorrás. |
| ¿Y si…? aumento | Un {pct}% son {amount} más al mes. Si la mitad va al plan ({half}), terminás {months} meses antes. La otra mitad es tuya. | Más al mes | More a month | La frase de 27 palabras pasa a cuatro cajitas: más al mes, va al plan, para vos, terminás antes. |
| ¿Y si…? aumento | — | Va al plan | Goes to the plan |  |
| ¿Y si…? aumento | — | Para vos | For you |  |
| ¿Y si…? gasto sorpresa | Tu ahorro de emergencia lo cubre completo. Te quedan {left} ({months} de lo básico) y el plan no se mueve. | Tu ahorro lo cubre entero. El plan no se mueve. | Your savings cover it all. The plan does not move. | Cuando el ahorro lo cubre: una línea y dos cajitas («Te quedan», «Alcanzan para»). (20 a 10 palabras.) |
| ¿Y si…? gasto sorpresa | — | Te quedan | You have left |  |
| ¿Y si…? gasto sorpresa | — | Alcanzan para | Enough for |  |
| ¿Y si…? gasto sorpresa | — | de lo básico | of essentials |  |
| ¿Y si…? gasto sorpresa | Tu ahorro cubre {cover}. Los otros {rest} salen de lo que pagás a tus deudas: unos {months} meses más al final. Para eso está el ahorro. | Tu ahorro cubre | Your savings cover | Cuando no alcanza: tres cajitas («Tu ahorro cubre», «Sale de tus pagos», «Terminás después»); se quita «Para eso está el ahorro». (26 a 3 palabras.) |
| ¿Y si…? gasto sorpresa | — | Sale de tus pagos | Comes out of your payments |  |
| ¿Y si…? gasto sorpresa | — | Terminás después | You finish later |  |
| ¿Y si…? pierdo el trabajo | Sin salario, tu ahorro de emergencia cubre lo básico y tus pagos por {months}. Mientras tanto pagás solo eso, sin nada de más, y nada de lo que trajiste a casa se pierde. Hablá con el banco antes de fallar un pago: casi siempre quedan más opciones. | Pagás solo lo básico y tus pagos, sin nada de más. Hablá con el banco antes de fallar un pago: casi siempre quedan más opciones. | You pay only essentials and your payments, nothing extra. Talk to your bank before you miss a payment: there are almost always more options. | De 47 a 25 palabras; se queda lo que ayuda a decidir (hablar con el banco antes de fallar un pago). El tiempo que dura el ahorro pasa a una cajita. |
| ¿Y si…? pierdo el trabajo | — | lo básico y tus pagos | essentials and your payments |  |

**Palabras que se quitan sin reemplazo en la bienvenida** (las tres opciones): «Tu compañero financiero», «Entendé tu deuda, planeá según tu vida y mirá tu progreso. Sin juicios, sean como sean tus números.» y «Un plan puede cambiar. Tu valor no.». La idea de «tu valor no» vuelve en la pantalla de las horas («tu saldo es información, no tu valor»). Ver preguntas 2 y 3.

**Lo que no se acortó a propósito:** que Homecoming no mueve plata (no sale en estas pantallas), la tasa supuesta de 20 % (queda en «Tus horas»), el texto de «No la sé» y la tasa tope de la ley (paso 1; el encargo lo dejó como está), y las advertencias del paso 2 y del paso 3 cuando no alcanza (`wz2_need`, `wz3_gap*`, `wizNeedHtml`).

## 5. Lo que no se pudo

- **Paso 4:** solo 8 de las 26 frases de «por qué esa deuda» se acortaron (las más comunes). Quedan como hoy las de «Después de {prev}…», «Con los meses otra queda más pequeña…» y las de compras a cuotas. Si el tono te gusta, se sigue con el resto.
- **Paso 5 y «¿Cuál me conviene?»** casi no bajan (70 → 68 y 31 → 29): es lo que hace falta para decidir. «¿Cuál me conviene?» no lleva cajitas: no tiene números.
- **«Cambiar» del paso 5** mide 26 px de alto (ya en v7.57): no se tocó porque «los botones no cambian».
- **Revisión independiente (regla 12):** no pasó por el agente `revisor-entrega`; este agente no puede lanzar otros. Hay que pasarlo antes de mostrar.
- **Los textos en inglés** no los revisó nadie con inglés nativo.
- **Cajitas con `subgrid`** (Safari 16 en adelante, Chrome 117): en un navegador más viejo se apilarían con alturas distintas; no comprobado en ninguno.
- **`text-wrap: balance`** (la línea de privacidad): Safari lo ignora antes de 17.5; solo cambia dónde se corta el renglón.
- **Noche:** una sola captura (la opción 2). A 320 solo de día.
- **Arte en las hojas (`hoja-franja`)** no es de L: va en J y K. En la bienvenida no se usó arte nuevo: es la casa animada aprobada, solo cambia dónde va y de qué tamaño (opción 1: 390 de ancho; opción 2: franja; opción 3: abajo, 320).
- **Skills:** ninguno cargué; esto son maquetas HTML en copias del scratchpad, no una página, informe ni gráfico publicados. Los de artefactos, dataviz y documentos no aplican. No usé Artifact.
- Sin WebKit (el encargo lo pidió así) y sin nombres de modelos en archivos.

## 6. Preguntas para Wilmer

1. **¿Cuál bienvenida?** Si hay que probar solo una con 5 personas, yo probaría la 2 contra la de hoy: tiene el lenguaje de Hoy (cajitas) y dice qué viene. La 3 es la única que cambia el mensaje y la que pone «Empezar» más arriba; la 1 es la más limpia. Es criterio mío, no dato.
2. **El lema y la promesa.** La 3 quita el lema «Tu ritmo. Tu plan.»; las tres quitan «Un plan puede cambiar. Tu valor no.» y «Sin juicios». ¿Alcanza con que «tu valor no» vuelva en la pantalla de las horas, o querés esa frase en la primera pantalla?
3. **Horas en la primera pantalla (opción 3).** En la ronda F rechazaste las horas como cifra gigante. Acá la palabra «horas» va en una pregunta, sin cifra. ¿Va?
4. **«2 minutos» (opción 2).** Es una estimación mía; no la medí con personas. ¿La cronometramos con 3 personas o dejamos solo «3 preguntas»?
5. **La línea de privacidad.** Pasa de «No necesitás cuenta. Tus datos financieros se quedan con vos.» a «Sin cuenta. Tus datos se quedan en tu teléfono.» («en tu teléfono» es más concreto que «con vos»). ¿Está bien?
6. **Cajitas que no se tocan.** Las de la bienvenida, el paso 2, el paso 3, «Tus horas» y «¿Y si…?» se ven como las de Hoy pero sin «›», porque no hacen nada. ¿Te parece bien, o preferís que se vean distintas para que nadie las toque esperando algo?
7. **Siempre o solo con menos texto.** Las cajitas de «Tus horas», paso 2 y paso 3 van siempre (reemplazan frases con las mismas palabras de hoy); las de «¿Y si…?» solo con `menos-texto`, porque necesitan frases nuevas. ¿Esa línea te sirve?
8. **«Tu saldo es información, no tu valor.»** Acorté tu frase de «Tu saldo es información. No dice nada de tu valor.». ¿Preferís la larga?
9. **Paso 1: «Redondeado sirve» y «Tarjeta: pago mínimo. Préstamo: cuota fija. Compra a cuotas: sin intereses.»** ¿Se entiende para quien no sabe qué es un «mínimo»?
10. **Paso 4:** ¿seguimos con las otras 18 frases?
11. **La tasa supuesta** («Usamos {tasa} %, el máximo que permite la ley…»): no se tocó. ¿Se puede acortar, o queda tal cual?
12. **«Cambiar» del paso 5** (26 px): ¿lo subimos a 44 px de alto de toque, aunque se vea más grande la pastilla?
13. **Paso 2:** la cajita «Tus pagos» queda arriba de la pregunta, donde antes iba la frase. El orden de los pasos no cambia. ¿Bien?

## 7. No comprobado en iPhone ni en Safari real

Todo salió de Chromium (Playwright de Python, 390 × 844 y 320, reloj fijo `2026-10-05T15:00:00`, `loadDemo('base')`; el paso 4 con `loadDemo('cards')` porque con «base» no hay que elegir camino). No se probó el teclado, el gesto de atrás, el modo reducir movimiento, la letra grande del iPhone ni la casa animada en movimiento (las capturas son fijas). La estimación «2 minutos» no está medida con personas. Las 71 frases nuevas no las vio ninguna persona.

## Revisión (7 oct)
**L no pasó por `revisor-entrega`.** El workflow se paró en 1,4 millones de tokens, el límite que puso Wilmer, mientras el revisor de L trabajaba.

**Lo revisó el autor de la página** (otro modelo que el constructor):
- miró las 9 imágenes;
- comprobó que las tres opciones de bienvenida conservan «Empezar» y «Ver con datos de ejemplo»;
- comprobó que la tasa supuesta no se tocó;
- comprobó que lo quitado sin reemplazo («Tu compañero financiero», la frase larga, «Un plan puede cambiar. Tu valor no.») está en la tabla y en las preguntas;
- comprobó que «2 minutos» va marcado como estimación.

**No midió con un guion propio** los desbordes ni la paridad de L: queda la medida del constructor.
