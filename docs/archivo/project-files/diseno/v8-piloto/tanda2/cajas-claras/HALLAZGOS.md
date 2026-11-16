# Cajas claras dentro de la hoja oscura · hallazgos (13 nov 2026, 02:49–05:10 UTC)

Base: maqueta «final» de Vidrio como `tanda2/hojas-sobre-hojas/motor.js` (13 CSS con `vidrio-hoja-cajas.css`, PANT + yv/ahorrar/bg, confirmación crema encima). Ajustes con la maqueta de `tanda2/ajustes/` (estilo + agrupado + plegable, todos los grupos abiertos). Todas las cifras salen de `datos/` (nombre del archivo al lado).

## Qué se abrió (`descubrir.js` → `datos/rutas.json`, `datos/rutas-ajustes.json`)
- **90 caminos, 89 hojas o pantallas distintas abiertas, 0 que no abrieron** (`datos/barrido.json`, `resumen.total`): base 35, PRO 27 (`estado-pro.json`), sin deudas 16 (camino real de `lib.js`), Ajustes 12 (la pantalla y sus 11 hojas). Son 47 tipos de hoja distintos; de las familias que se repiten (deuda, color, gasto del año, grupo, sticker del álbum) se midieron 2.
- Cada una a 440 y 320, de día y de noche. Variantes «error» (campos vacíos y tocar Guardar: la app sacude y enfoca) y «menú» (`<details>` abiertos), solo a 440.
- **No abiertas**: Armá tu plan (tiene su propia maqueta en `tanda1/arma-tu-plan/`; no está en el orden de carga de motor.js), la bienvenida, las confirmaciones (excepción), las hojas que solo salen con «Sí» de una confirmación, los 22 stickers del álbum que no son los 2 medidos, «Carro» (3.ª deuda) y los grupos del PRO 3–5 (misma hoja que los medidos). «Descargar respaldo», CSV, calendario, idioma inglés: no se tocaron (descargan o cambian el idioma).

## Resultado (`barrer.js`; antes = `datos/barrido.json`, después = `datos/barrido-con-arreglo.json`)
| | antes | con `cajas-claras.css` |
|---|---|---|
| hallazgos (filas: hoja × ancho × tema × variante) | 741 en 65 hojas | 184 en 50 hojas |
| de las causas A–E (las que arregla el CSS) | **557 en 63 hojas, 229 distintos, todos de DÍA** | **0** |
| botón principal claro de noche (causa F, no arreglada) | 96 en 48 hojas | 96 |
| letra sobre las muestras de color (causa G, no arreglada) | 72 en 6 hojas | 72 |
| raya blanca de la fila o muestra elegida (falso positivo, ver abajo) | 16 en 8 hojas | 16 |
| excepciones a propósito (aparte) | 128: 36 botón albaricoque, 12 ficha `.cr-ficha`, 80 muestras de color y anillo | 128 |
| piezas oscuras sobre las pestañas de día | 0 (ver «no comprobado») | — |

## Causas (antes; filas / hojas)
La hoja oscura (`vidrio.css`, regla `#sheet{…}`) redefine solo `--text --muted --card --hair --line --accent`. Los demás tokens de la 7.114 siguen con su valor de **día** dentro de la hoja oscura cuando el tema es claro. De noche ya valen lo de noche: por eso todo lo de A–E sale solo de día.

| # | Causa | Qué se ve | Filas / hojas | Dónde (selectores) | Arreglo |
|---|---|---|---|---|---|
| A | `--accent-soft` (#DBE5F1) en 7 tipos de caja | caja celeste con letra clara | 130 cajas + 195 textos < 4,5:1 / 35 hojas | `.cajita` (Anotar un pago extra, Cuánto pago al mes, ¿Y si…?, Presupuesto PRO, Entradas y salidas, Color y emoji), `.btn.soft` (Atrás, Ahora no, Activar el PRO, Deshacer el último, Recordármelos, Copiar, Cerrar), `.chip.on`, `.mp-row.sel` | `--accent-soft:var(--cr-block)` en la hoja; letra `--cr-ink`, borde `--cr-field` |
| B | `--ink-2` (#ECE7DD) en el selector de opciones `.seg` | riel crema; opción elegida `--card` sobre crema | 12 + 12 cajas + 30 textos / 6 hojas | Nueva deuda y Deuda («Tipo»), Idioma, Tema | `--ink-2:var(--cr-block)`; opción elegida letra `--cr-ink`, borde `--cr-field` |
| C | `--cta` (#304DB5) como borde y como letra | borde índigo casi invisible (1,7:1) en el campo enfocado y la ficha elegida; letra índigo sobre oscuro | 92 bordes / 42 hojas; 74 textos / 3 hojas | `input:focus` (14 campos), `.chip.on`; textos `.ach-t em` del álbum («0 de 3 meses», «56 de 519 h»), «Quitar esta línea» (Contanos) | borde y letra `--cr-indigo` (el índigo de la hoja) |
| D | `--green` (#285F55) | «+₡60,000» verde oscuro sobre oscuro | 8 / 1 (Entradas y salidas) | | `--green:var(--cr-green)` (#A8D4C8, el de noche) |
| E | `--red-text` (#B3261E) | «Quitar de mi plan» rojo oscuro (1,9–2,1:1) | 4 / 2 (Deuda, base y PRO) | | `--red-text:#F47C7C` (el valor de noche de la 7.114; mismo modo que vidrio.css pone los suyos) |

Capturas recortadas de cada caja y raya: `capturas/` (310 archivos `<hoja>-<selector>-<ancho>-<dia|noche>[-estado][-variante].png`). Antes y después con el mismo nombre y la misma caja de recorte: `capturas/antes/` y `capturas/despues/` (96 pares a 440 de día; cajas en `capturas/cajas.json`; `capturas.js`, 0 fallas).

## No arreglado: espera decisión
- **F · El botón principal de las hojas (`.btn.wide`, «Guardar», «Listo», «Anotar», «Agregué») usa `--cta`.** De noche es una caja clara #B5C6FF (luminancia 0,57) con letra oscura: 96 filas en 48 hojas, todo de noche. De día es índigo #304DB5 sobre la hoja oscura. No lo toqué: pasarlo a `--cr-block` le quita el color al botón principal. Opciones: (1, recomendada) albaricoque, como «Ya pagué» y «Lo pagué» (un solo botón albaricoque por pantalla); (2) dejar el de la 7.114 y sumarlo a las excepciones. Ejemplo: `capturas/cuanto-pago-al-mes-button-btn-wide-440-noche.png`.
- **G · Letra «en Casa», «en Comida»… sobre las muestras de color** (Color de Tarjeta, Color y emoji de un grupo): 2,07–3,56:1 sobre los colores del anillo, día y noche (72 filas, 6 hojas). La muestra es excepción; la letra encima no pasa 4,5. Necesita decidir cómo se marca «ya lo usa otra».
- **Falso positivo**: el borde blanco #F6F1E7 de la fila elegida (`.mp-row.sel`) y de la muestra elegida (`.bg-ci`) es `--accent` de la hoja (vidrio.css); coincide por valor con `--ink` de día. A propósito. 16 filas.

## «Todo con su espacio» (`espacio.js`; mínimo 8 px; cajas que toca el arreglo, 156 hojas medidas a 440 y 320)
Sin la sección 6 del CSS: **15 a menos de 8 px** (`datos/espacio-sin-seccion6.txt`): las cajitas del ejemplo del PRO a 2 px de «Son 5 grupos…» (Presupuesto PRO, base, PRO y sin deudas, 440 y 320); «Vas bien…» (`.cah-why`) a 0 px de la fila «1. Apartalo el día de pago» (440 y 320); las fichas a 7 px de «¿Cada cuánto te pagan?» (Lo que te llega al mes, 440 y 320, caja de renglón). Con la sección 6: **0** (`datos/espacio-con-seccion6.txt`). Se midió la caja de renglón, no la tinta (más estricto). No corrí `espacio-lib.js`.

**Qué se mueve** (solo la sección 6, en los dos temas): las fichas de selección 2 px hacia abajo; lo que sigue a las cajitas del ejemplo del PRO, 8 px; lo que sigue a «Vas bien…», 8 px. Nada cambia de lugar ni de pantalla.

## Pruebas y cómo fallan
- `barrer.js` sin `vidrio-hoja-cajas.css` (`SIN_CAJAS=1`, solo «¿Querés ahorrar?», 440 de día; `datos/barrido-sin-cajas.json`): sale con 1 e imprime `caja clara | ¿Querés ahorrar? Acá te ayudo | p.cah-why | Vas bien: ya apartás ₡60,000 al mes | #DBE5F1` y además `button.btn.soft[data-action=close] | Atrás | #DBE5F1` (la que no arregló vidrio-hoja-cajas.css). La corrida de antes también sale con 1.
- «No se pierde nada» (`perdidas.js`, `textos-lib.js` sin cambiar, permitidos vacíos): con contra sin el arreglo, 180 comparaciones (90 caminos × 440 y 320, de día): **0 diferencias** (`datos/perdidas.json`). Con una falla a propósito que esconde `.cajita`: 30 con diferencia, p. ej. «Cuánto pago al mes: faltan Tus pagos, ₡435,500, al mes…» (`datos/perdidas-falla.json`).
- Contraste: `contraste8.py` sin cambiarlo, sobre capturas sin letra (para que los píxeles sean solo el fondo): `datos/contraste8-antes.txt` y `-despues.txt`.

## No comprobado
- **No comprobado en iPhone ni en Safari** (todo en Chromium de escritorio).
- `barrer.js` y `perdidas.js` corrieron con `cajas-claras.css` **sin la sección 6** (espacio), que llegó después; la sección 6 solo cambia márgenes, no colores ni textos, pero no volví a correr esas dos con ella.
- Piezas oscuras en las pestañas de día: el barrido solo mira `background-color` propio; la franja índigo (degradado y seudoelementos) no la mide, así que el «0» no prueba nada sobre degradados.
- Sombras de foco (`box-shadow` con `--accent-soft`) no se miden como raya; el arreglo igual las cambia (usan el mismo token).
- Las anchuras intermedias (360–430), el inglés, el lector de pantalla.
- Ajustes: mide la maqueta de `tanda2/ajustes/` (aprobada pero «esperá la maqueta probada»); la pantalla de Ajustes en sí no tuvo hallazgos, sus hojas sí (A, B, C).

## Archivos
`comun.js` (abrir y caminos), `descubrir.js`, `barrer.js` (+ `pixeles.py`), `juntar.js`, `capturas.js`, `perdidas.js`, `espacio.js`, `cajas-claras.css`; datos en `datos/`.
