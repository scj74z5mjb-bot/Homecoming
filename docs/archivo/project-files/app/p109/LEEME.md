# P109 · Emojis que aparecen en «Cuánto va a cada grupo» sin escogerlos

Diagnóstico, 6 nov 2026. No toqué la app ni el spec. El arreglo de la imagen 6 es un prototipo hecho en una copia aparte.

## Qué imágenes son de quién

Todas miden 440×956 px CSS, a 2× (880×1912), de noche. El rótulo va escrito dentro de cada imagen.

| Imagen | De quién | Qué muestra |
|---|---|---|
| `1-wilmer-1003-antes.png` | **Wilmer** (iPhone 17 Pro Max, 10:03) | Los 5 círculos con «?» y los montos vacíos |
| `2-wilmer-1004-despues.png` | **Wilmer** (10:04) | Comida y Familia con ⛽; Pasajes y Gustitos con ❤️ |
| `3-repro-antes.png` | **Mía** (v7.107 en Chromium) | Lo mismo que la 1: el PRO recién activado |
| `4-repro-rueda.png` | **Mía** | Un deslizón en la rueda de Comida. No se tocó ningún emoji y ⛽ ya está escogido: sale arriba y en la muestra |
| `5-repro-despues.png` | **Mía** | Después de deslizar y tocar «Listo» en 4 grupos: el mismo patrón ⛽ ❤️ ⛽ ❤️ que en la captura de Wilmer |
| `6-arreglo-despues.png` | **Mía** (prototipo en una copia) | Los mismos toques con el arreglo: los 5 círculos siguen con «?» |

Las imágenes 1 y 2 son las capturas de Wilmer. Solo las achiqué y les puse el rótulo.

## La causa

En la v7.107, `app/index.html`, línea 2551 (`bgPkInit`), cada vez que la fila se desliza, el emoji que queda en el centro se escoge: `mark(k)` escribe `bgCSel.e` (línea 2549). Se escoge sin tocar el emoji. El texto de la hoja además dice «Emoji · deslizá». Después, «Listo» (`bgColorOk`, línea 2541) lo guarda en el borrador. «Atrás», arrastrar la hoja o tocar afuera no lo guardan.

Entonces la secuencia es esta: tocar el círculo, deslizar la rueda una vez para ver los emojis, y tocar «Listo», el único botón de la hoja. Con eso el grupo queda con un emoji que nadie tocó.

¿Por qué ⛽ y ❤️? La fila mide 438 px y cada emoji ocupa 56 px. Un pasada del pulgar de un lado al otro de la fila recorre unos 280 a 340 px, o sea 5 o 6 lugares. En el lugar 5 está ⛽ y en el 6 está ❤️. Con 290 px salió ⛽ y con 330 px salió ❤️.

En el iPhone, la inercia de iOS lleva la fila más o menos a la mitad de la velocidad del dedo, en px por segundo. Ese número es un cálculo, no lo medí. Con un dedo a unos 500 a 730 px/s, la fila también cae en 5 o 6.

## Lo que descarté

El código escribe el emoji de un grupo en un solo lugar: `bgColorOk`. Lo revisé con grep en todo el archivo. Además, cada grupo necesita su propio «Listo».

En Chromium y en WebKit 27.2 (de escritorio) probé estas cosas, y ninguna puso un emoji:
- abrir y cerrar la hoja con «Listo», «Atrás» y tocando afuera;
- abrir la hoja con el foco en un monto (como con el teclado abierto);
- tocar dos veces el círculo, con 60 a 450 ms entre toques;
- deslizar en vertical o en diagonal sobre la fila;
- arrastrar la hoja para cerrarla.

En ningún caso hubo un desplazamiento ni un emoji escogido. Todo eso queda **no comprobado en iPhone**.

Un dato más: el código del selector es igual desde la v7.90 hasta la v7.107. Lo comparé con md5. En la captura de Wilmer los nombres tienen línea punteada y no tienen lápiz, así que puede ser otra versión publicada. Igual el selector es el mismo.

## La prueba

`/tmp/claude-0/-home-user-Homecoming/c43a8b4e-cb5a-503e-9624-ffde2cc8914c/scratchpad/p109/repro.py`

La prueba pide lo correcto: si no se tocó ningún emoji, ningún grupo queda con emoji. También pide que tocar un emoji sí lo escoja.
- Con la v7.107 **falla**: `comida:⛽, pasajes:❤️, familia:⛽, gustos:❤️`, con 0 toques en emojis.
- Con el prototipo **pasa**.

La prueba la diseñé yo solo, y todavía no pasó por `revisor-entrega`.

## El arreglo que propongo (decide Wilmer y va primero al spec 6ac)

1. **Deslizar solo mueve la fila. Se escoge tocando un emoji.** En la línea 2551 sale `mark(k)` del evento de desplazamiento. El toque, las flechas, el lector y «Otro emoji» siguen escogiendo, como hoy.
2. **El círculo de color va con el emoji escogido.** Hoy el círculo está fijo en el centro y hace creer que lo del centro ya está escogido. En el prototipo, `.bg-pkw` se esconde y el botón con `aria-pressed="true"` lleva el fondo del color.
3. **El texto «Emoji · deslizá» cambia**, por ejemplo a «Emoji · tocá uno». Va en español y en inglés.

**No hace falta volver a los puntitos de antes de 6ac.** Los datos, la muestra y los círculos están bien. El problema está solo en cómo se escoge.

Al aplicar el arreglo, `pruebas/v789/emoji.py` tiene que cambiar, porque prueba que deslizar escoge. Con el prototipo fallan 4 de sus 7 casos.

## Fuera de P109

En la captura de las 10:04, entre «Guardar» y el teclado se ve la pantalla de abajo («Lo básico −₡800,000», «Tus deudas»). Es el «se parte» del otro mensaje y no lo investigué.
