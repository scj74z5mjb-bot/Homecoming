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

Cada una se vio fallar una vez. Guiones en `herramientas/`.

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

