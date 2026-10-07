# Encargo J, K y L: hojas, bienvenida y Armá tu plan con el lenguaje nuevo y menos texto (7 oct)

## Lo que dijo Wilmer (respuestas a las 5 preguntas del inventario)
1. Datos en cajitas: «probemos».
2. Arte en las hojas, chico o en franja: «probemos opciones».
3. Barras de avance: «unos cuantos px más para que las personas lo noten».
4. «Ya pagué» albaricoque en «Pagos de este mes»: «enseñame».
5. «‹ Atrás» arriba en todas: «ok, enseñame».
6. «quiero que pensemos en esas pantallas no? al usar ese lenguaje nos puede servir para usar menos texto en esas pantallas, es parte de la mejora que tengo en mente. incluso la pagina inicial de bienvenida, quiero ver las posibilidades, no por nada pedí semejante research.»

Uso: «siempre y cuando no se gasten millones de tokens». Sé económico:
- capturas solo las pedidas;
- sin WebKit;
- sin rondas de medición de más.

## Leé primero
- `docs/investigacion/2026-10-05/finerd/maquetas/LENGUAJE.md`: las reglas, con las palabras de Wilmer. **Mandan.**
- `docs/investigacion/2026-10-05/finerd/imagenes/inventario-v757-1..4.jpg`: cómo están hoy las pantallas.
- Para copiar el cómo de las cajitas, las flechitas y el arte en franja: `scratchpad/maq-H2/app/index.html`. Ahí están las reglas `.e1-duo`, `.mini`, `.mini .chev`, el arte en franja de la tarjeta del pago y `body.h-compacta`. Buscá solo en una copia sin la línea WEBP (ver abajo).

## Base y archivos (igual para J, K y L)
- **Copia de trabajo:** `scratchpad/maq-<X>/` = `cp -r scratchpad/maq-v757 scratchpad/maq-<X>`. Es la v7.57 (`proto/l-cambiar` @ 10ded26). Trabajá solo en `maq-<X>/app/index.html`.
- **La línea `const WEBP=` nunca se imprime.** Buscá solo en `scratchpad/maq-v757/index.sinwebp.html` y en tu propia copia: `grep -v '^const WEBP=' maq-<X>/app/index.html > maq-<X>/index.sinwebp.html`, rehecha cuando la necesites. **Nunca** uses `grep`, `sed -n`, `cat` ni `head` sobre `app/index.html`.
- **Para editar:** Python, con reemplazos exactos (cada texto aparece una sola vez; si no, pará). Nunca imprimas el archivo.
- **Las variantes se prenden con una clase en `<body>`** para poder capturar las dos:
  - `hoja-franja`: arte en franja en las hojas;
  - `menos-texto`: textos cortos propuestos;
  - `yp-alba`: «Ya pagué» albaricoque en «Pagos de este mes»;
  - `atras-arriba`: «‹ Atrás» arriba en el respaldo.
  
  Para elegir entre dos textos según la clase, usá un `if` sobre `document.body.classList`.

## Reglas para todo
- **Del lenguaje (siempre puestas):**
  - las flechitas terminan en 347 px a 390 de ancho;
  - en las filas, sin íconos, salvo el «?» de «¿Cómo funciona…?»;
  - las barras de avance más gruesas: medí el alto de hoy y sumale unos 4 a 6 px, que se note;
  - los rótulos de las cajitas en minúscula y los demás como están;
  - botones azules, salvo lo que pide la variante `yp-alba`.
- **Cajitas 2 × 2** (componente de H2) donde haya bloques de 2 a 4 números para leer, no para editar. Lo que se edita con «Cambiar» sigue como lista.
- **Menos texto** (punto 6, variante `menos-texto`):
  - Proponé textos más cortos, o quitalos cuando el número, la cajita o el arte ya lo dicen.
  - **Cada texto nuevo va al diccionario en español y en inglés**, con clave que empiece con `px_` (de propuesta). Nada de frases armadas con pedazos, y voseo tico.
  - En NOTAS va una tabla: pantalla | texto de hoy | texto propuesto (es) | (en) | por qué.
  - Lo que se quita sin reemplazo también va en la tabla.
  - **No quites información que la persona necesita para decidir.** Ejemplos: que Homecoming no mueve plata, lo que pasa con los intereses o que el respaldo está cifrado. Esas se acortan, no se borran.
- **Arte:**
  - solo el que ya existe en la app (`ART` y las imágenes que ya trae);
  - nada nuevo ni dibujado con código (regla 8);
  - la casa animada de la bienvenida está aprobada: no se toca su dibujo, solo dónde y de qué tamaño va.
- **Lo que no se cambia:**
  - `:root`: sin colores nuevos.
  - El logo y la barra de pestañas.
  - La matemática.
  - Expresiones regulares: sin `(?<`.
- **Lo que tiene que cumplirse:**
  - `esc()` en todo lo que escribe el usuario.
  - Letra de 14 px o más y botones de 44 px de alto o más.
- **Lección de la ronda F:** construí solo lo de este encargo. Lo que no esté acá va como pregunta en NOTAS.
- **Repo:**
  - No toques `app/`, `pruebas/`, `servidor/` ni el spec del repo.
  - No hagas commit ni push.
  - Sin nombres de modelos en archivos.
  - No abras ningún `.xlsx`.
- Chromium: `/opt/pw-browsers/chromium-1194/chrome-linux/chrome` (Playwright de Python).

## Medidas (pocas, pero que puedan fallar: mostralas fallando una vez)
1. Sin desborde horizontal, a 390 y 320 de día, en cada pantalla tuya, con las variantes prendidas y apagadas.
2. Los `right` de las `.chev` a 390: todas en 347 ± 1.
3. Sin errores de consola.
4. Paridad del diccionario: cada clave `px_` está en español y en inglés.

## Capturas
- Formato: PNG a 390 × 844, `device_scale_factor=2`, reloj fijo `2026-10-05T15:00:00`, `loadDemo('base')`, `S.name='Wilmer'`, recorrido y consejos vistos, `.toast{display:none}`.
- Una de cada pantalla «como está» (de `maq-v757`) y una con cada variante.
- De noche, solo una pantalla representativa.
- Todo en `maq-<X>/capturas/`. Miralas una por una antes de entregar.

**Imágenes comparativas** en `docs/investigacion/2026-10-05/finerd/imagenes/<x>-*.jpg`:
- antes y después, lado a lado, con rótulo arriba;
- JPG, que se lean en un teléfono: máximo 3 columnas por imagen.

## Entrega
- `docs/investigacion/2026-10-05/finerd/maquetas/<X>/NOTAS.md`, con este orden:
  1. qué es;
  2. líneas tocadas;
  3. medidas;
  4. la tabla de textos;
  5. lo que no se pudo;
  6. preguntas para Wilmer;
  7. «No comprobado en iPhone ni en Safari real».
- Al lado va `index.html.patch` contra `maq-v757/index.sinwebp.html`. Comprobá con `patch --dry-run` que da la copia exacta.
- Un resumen final de 20 líneas como máximo.

---

## J · Hojas de deudas y pagos
Pantallas: «Ya pagué» (`shPay`), «Pagos de este mes» (`shMonth`), una deuda (`shDebt`, editar) y su historial (`shHist`), «Me cayó plata extra» (`shExtra`) y el historial de pagos (`shPays`).
- **Cajitas** en el historial de una deuda: los totales (pagaste en total, bajó la deuda, intereses, horas a casa). «Pagos anotados» puede ir como línea. «Sus datos» sigue como lista.
- **Arte en las hojas:** opción chica (como hoy) y `hoja-franja`. Usá el mismo dibujo que ya tiene cada hoja; si no tiene, no le pongas.
- **`yp-alba`:** las pastillas «Ya pagué» de «Pagos de este mes» en albaricoque, con el mismo color de Hoy.
- **Flechitas** en «Pagos de este mes»: hoy van pegadas al nombre («Tarjeta BAC ›»). Ponelas en la línea de 347 sin tapar la pastilla, o proponé otra forma y explicala.
- **Menos texto:** en las cinco.

## K · Hojas de plata, avance y ajustes
Pantallas:
- «Cuánto pago al mes / Tu mes» (`shBudget`);
- lo básico (`shEss`);
- ahorro, agregué y usé (`shFund`), y sus entradas y salidas (`shFundLog`);
- un gasto del año (`shYearlyView`);
- cuánto del camino llevás (`shWay`);
- el álbum (`shAlbum`);
- Ajustes (`shSettings`, que ahora es pantalla);
- «Más» (`shMore`);
- el respaldo (`shSync`).

Además:
- **Cajitas:** en el camino (pagado, semanas con pagos, pagos anotados) y en entradas y salidas (lo que ya tenías, tenés hoy). En un gasto del año, «Sus datos» sigue como lista.
- **Barras más gruesas:** camino, álbum y la barra del ahorro de Tu plata (`vSavings`). Mostrá antes y después.
- **`atras-arriba`:** en el respaldo, «‹ Atrás» arriba como en Ajustes, en vez del botón grande abajo.
- **Arte en las hojas:** chico y `hoja-franja`, como en J.
- **Menos texto:** en todas.

## L · Primera vez: bienvenida, primeras preguntas y Armá tu plan
Pantallas:
- la bienvenida (`S.onboarded=false`) y sus pasos (`onb*`): nombre, cuánto debés, etc.;
- Armá tu plan (`wizOpen()` y sus 4 pasos);
- «¿Cuál me conviene?» (`shWhy`);
- «¿Y si…?» (`shWhatIf`).

Además:
- **La bienvenida: «quiero ver las posibilidades, no por nada pedí semejante research».** Armá **3 opciones** de la pantalla de bienvenida, distintas entre sí, cada una con menos texto que la de hoy:
  - **Antes de diseñar, leé:** `docs/investigacion/2026-10-05/finerd/para-wilmer.md`, `SINTESIS.md`, `E-direcciones.md` y, en `capturas-wilmer/`, `B-funciones.md` y `D-interfaz.md`. Ahí está lo que se aprendió de finerd y de otras apps sobre la primera pantalla.
  - **En NOTAS, por cada opción:** qué hallazgo de la investigación la respalda, con archivo y línea.
  - **No copies** textos, marca ni imágenes de finerd ni de otras apps.
  - Con el arte que ya existe: la casa animada y las ilustraciones aprobadas. Sin arte nuevo.
  - Cada opción se prende con una clase: `bienv-1`, `bienv-2`, `bienv-3`. Las tres tienen que poder llevar a «Empezar» y a «Ver con datos de ejemplo». Si una opción quita uno de los dos, decilo como pregunta.
- **Primeras preguntas y Armá tu plan:** menos texto con `menos-texto`; flechitas; cajitas donde haya números para leer (por ejemplo «Te quedan ₡41,292 al mes» o el resumen del paso 2).
- **«¿Cuál me conviene?» y «¿Y si…?»:** menos texto y cajitas si hay 2 a 4 números.
- Los botones, los campos y el orden de los pasos no cambian. El texto de la tasa supuesta tampoco se quita.
