# Requisitos de los stickers 09, 13, 15 y 16

Hoja para que el hilo de Diseño arme los prompts del modelo de imagen.
Repo `/home/user/Homecoming`, rama `claude/dreamy-faraday-wt46rh`, leído el 14 oct 2026. No se cambió nada del repo.

Los cuatro:

| No. | id en el código | Texto en el sticker (ES) | Logro |
|---|---|---|---|
| 09 | `fund0` | PRIMER AHORRO | Primer colchón: la primera plata en el ahorro de emergencia |
| 13 | `extra1` | PLATA EXTRA | Primer pago extra a una deuda |
| 15 | `h8` | 8 HORAS | Una jornada completa: 8 horas de vida de vuelta |
| 16 | `h40` | 1 SEMANA | Una semana de trabajo: 40 horas de vuelta |

El número es la posición en la lista `ACH` más uno. Fuente: `herramientas/integrar_stickers.py:13-19` (ORDEN), `app/index.html:1754-1775` (ACH), `docs/HOMECOMING-v7-SPEC.md:622`. Una prueba verifica que el orden no cambie (`pruebas/stktest.py:60`).

Abreviaturas de las fuentes: SPEC = `docs/HOMECOMING-v7-SPEC.md`; IDX = `app/index.html`; INT = `herramientas/integrar_stickers.py`; PROMPT = el archivo de prompts de stickers en `arte/prompts/` (el que tiene «stickers» en el nombre); STK = `pruebas/stktest.py`.

---

## 1. Medidas y formato del archivo

| Dato | Valor | Fuente |
|---|---|---|
| Formato | PNG, con canal de transparencia | INT:40-41 (rechaza lo que no sea PNG), INT:45-46 (rechaza sin alfa) |
| Medida pedida al modelo | 1024×1024 | PROMPT:30, SPEC:621 |
| Medida mínima que acepta el script | cuadrado y de al menos 1024×1024 | INT:21, INT:43-44 |
| Medida que llegó en los 8 que ya hay | 1254×1254 (comprobado con Pillow en `arte/stickers/stk-01..08.png`) | SPEC:623 lo dice; medido hoy |
| Fondo | transparente. Sin mesa, sin superficie, sin sombra afuera del sticker (la sombra la pone la app) | PROMPT:27 |
| Esquinas | las 4 esquinas de 16×16 px sin opacidad (se tolera hasta 8 de 255) | INT:23-24, INT:50-52 |
| Parte transparente | al menos 10 % de la imagen (descarta fondos blancos) | INT:25, INT:54-56 |
| Margen al borde | nada del sticker a menos de 16 px de un borde | INT:22, INT:62-63 |
| Tamaño del sticker dentro de la imagen | al menos 30 % del ancho y del alto (el script); el prompt pide que llene cerca del 85 % y que no se corte | INT:26, INT:64-65; PROMPT:30 |
| Nombre del archivo | `stk-09.png`, `stk-13.png`, `stk-15.png`, `stk-16.png` (dos dígitos, `stk-NN.png`). Un PNG con otro nombre hace que el script pare sin integrar nada | INT:113-119 |
| Dónde se deja | `arte/stickers/` | SPEC:621; `arte/stickers/LEEME.md` |
| Uno por imagen | un sticker por archivo, no una hoja con varios | PROMPT:30 |

Lo que se ve en los 8 que ya hay (medido hoy con Pillow, caja de lo opaco, en fracción del lado de la imagen):

| No. | Ancho × alto | Distancia mínima al borde (px de 1254) |
|---|---|---|
| 01 | 84 % × 79 % | 102 |
| 02 | 87 % × 86 % | 84 |
| 03 | 89 % × 85 % | 71 |
| 04 | 93 % × 69 % | 45 |
| 05 | 88 % × 64 % | 74 |
| 06 | 82 % × 77 % | 112 |
| 07 | 86 % × 84 % | 87 |
| 08 | 96 % × 67 % | 24 |

El 08 queda a 24 px del borde; el límite del script es 16. Para los cuatro nuevos conviene dejar más aire (al menos 5 % del lado, como en 6 de los 8 que ya hay; 04 queda a 3,6 % y 08 a 1,9 %). Eso es una recomendación mía, no una regla del repo.

Qué hace el script con el archivo (INT:69-81, INT:150-151, INT:158-161):

- Copia chica: 288×288, webp, calidad 90, dentro del mapa `WEBP` de `app/index.html` con la clave `stk_<id>` y solo la versión `day`.
- Copia de cerca: 960×960, webp, calidad 85, en `app/stk/stk-NN.webp` (fuera de `index.html`).
- Reduce con alfa premultiplicado para que no salgan bordes oscuros. Un archivo malo detiene todo el lote.

---

## 2. Reglas de forma y estilo

- **El código no dibuja ilustraciones.** El arte lo hace un modelo de imagen con prompt y referencias; el código solo integra, convierte a noche y verifica. (`CLAUDE.md:32`, regla 8)
- **Nada del contorno de las etiquetas de Chiquita** (marca registrada). Formas propias, estilo Frutopia. (`CLAUDE.md:33`, regla 9; SPEC:614)
- **Cada sticker puede tener una forma distinta** (círculo, óvalo, cuadrado redondeado, estrella, hexágono…). Decisión de Wilmer del 27 sep 2026. Reemplaza la regla vieja de «una forma recortada a mano por grupo». Se mantienen: borde crema grueso, brillo, letra y pie «homecoming / No. XX». (SPEC:629)
  - Formas vistas en los 8 que ya hay: estrella de cinco puntas (03), cuadrado redondeado (06) y hexágono (08). Los otros cinco no los miré uno por uno.
  - El prompt viejo pedía una de seis formas por sticker (PROMPT:15-16, PROMPT:44-51: 09 píldora, 13 mancha, 15 estrella de puntas, 16 estrella de puntas). El spec posterior lo cambió (SPEC:629). Hoy esas formas son una guía, no una obligación.
- **Paleta del arte generado** (gobierna los píxeles del arte, no el CSS): línea de tinta `#252B3A`; índigo `#304DB5`; celeste `#DBE5F1`; albaricoque `#F2A97E`; durazno `#F8DCC8`; papel `#F6F1E7`. Sin degradados dentro del dibujo y sin otros colores. (`CLAUDE.md:45`; PROMPT:12)
- **Color de sticker y de texto por grupo**, según el prompt (PROMPT:44-51) y según el código de hoy (IDX:1783):

| No. | Sticker | Texto |
|---|---|---|
| 09 | celeste `#DBE5F1` | tinta `#252B3A` |
| 13 | índigo `#304DB5` | papel `#F6F1E7` |
| 15 | albaricoque `#F2A97E` | tinta `#252B3A` |
| 16 | albaricoque `#F2A97E` | tinta `#252B3A` |

- **Lo que hace que se vea real** (PROMPT:17-21): borde crema `#F6F1E7` alrededor de toda la forma, de más o menos 3 % del ancho del sticker y un poco desparejo; vinilo brillante con reflejo arriba a la izquierda, una raya diagonal fina y oscurecido leve hacia abajo a la derecha; el texto y el dibujo quedan debajo del brillo.
- **Desgaste por sticker** (PROMPT:44-51): 09 «lifted» (una esquina levantada con el papel blanco de atrás y una sombrita bajo el doblez); 13, 15 y 16 «shiny» (impecables).
- **Adentro de cada sticker** (PROMPT:23-27):
  - Arriba: el texto en español, mayúsculas bold hechas a mano, 1 o 2 renglones cortos, escrito exacto y con tildes.
  - Al medio: UN objeto grande en estilo Homecoming (línea de tinta fina, rellenos planos).
  - Abajo: «homecoming» chico en serif de libro y «No. XX» diminuto debajo.
  - Nada más: sin palabras extra, sin emoji, sin frutas, sin caras.
- **Objeto de cada uno** (PROMPT:44-51):
  - 09: un frasco de vidrio chico con tres monedas.
  - 13: una moneda bajando con un paracaídas chico.
  - 15: el reloj de arena de referencia, con la arena al 5 % en la bombilla de abajo.
  - 16: el mismo reloj de arena, arena al 15 %.
- **Referencias de dibujo**: `arte/referencias-stickers/2-homecoming-arte/` trae `hourglass-day.png`, `piggy-day.png`, `wings-day.png`, `house-day.png`, `key-day.png`. El reloj de 15 y 16 sale de `hourglass-day.png`. El arte de los 8 que ya hay son la referencia directa de borde, brillo, letra y escala. (`arte/referencias-stickers/LEEME.txt`)
- **Colección**: mismo grosor de borde, misma dirección de luz, misma escala en todos (PROMPT:31). Los 4 nuevos tienen que parecer parte del grupo de 01 a 08.

---

## 3. Texto, y a qué tamaño se ve

### Textos

| No. | Texto en el sticker, ES (`stk_<id>`) | Texto en el sticker, EN | Nombre del logro ES / EN | Frase del logro ES / EN |
|---|---|---|---|---|
| 09 | PRIMER AHORRO (IDX:429) | FIRST SAVINGS (IDX:783) | Primer colchón / First cushion (IDX:428, 782) | Guardaste tu primer ahorro de emergencia. / You put away your first emergency savings. (IDX:430, 784) |
| 13 | PLATA EXTRA (IDX:441) | EXTRA CASH (IDX:795) | Primer pago extra / First extra payment (IDX:440, 794) | Un pago extra a tus deudas. / An extra payment toward your debts. (IDX:442, 796) |
| 15 | 8 HORAS (IDX:447) | 8 HOURS (IDX:801) | Una jornada completa / A full day (IDX:446, 800) | 8 horas de tu vida de vuelta. / 8 hours of your life back. (IDX:448, 802) |
| 16 | 1 SEMANA (IDX:450) | 1 WEEK (IDX:804) | Una semana de trabajo / A week of work (IDX:449, 803) | 40 horas de vuelta a casa. / 40 hours back home. (IDX:451, 805) |

- **Idioma del sticker de imagen**: solo español por ahora. El set en inglés viene después, y mientras no exista la app en inglés muestra los stickers en español (SPEC:630). Cómo se nombran e integran los de inglés «se define en el spec antes de generarlos»: hoy no está definido. Los textos EN de arriba son los del sticker de código, no se han pedido para imagen.
- La imagen lleva «alt» vacío (decorativa): el nombre del logro está escrito al lado en la fila (SPEC:626; IDX:1792, 1830-1832). Así que el texto del sticker es adorno; el que se lee de verdad es el de la fila.
- «No. XX» va dentro de la imagen y tiene que coincidir con el número: «No. 09», «No. 13», «No. 15», «No. 16» (PROMPT:25; en los 8 que ya hay el número está dibujado en la imagen, se vio en 03, 06 y 08).
- «Plata extra» en 13: el sticker dice PLATA EXTRA aunque el logro se llame «Primer pago extra»; así está en el prompt y en el código.

### Tamaño en pantalla

Medido hoy con Chromium (390 px de ancho, datos de ejemplo, todos los logros ganados), y leído del CSS:

| Dónde | Caja que ocupa la imagen | Fuente |
|---|---|---|
| Álbum (Progreso, lista de logros) | la cajita mide 96×68 px (2 px de borde incluidos); el sticker va en una caja de **104×80 px** (`inset:-8px -6px`), que se pasa de la cajita. Rotado entre −6° y +6° según el número. La imagen cuadrada se ve a **80×80 px** (`object-fit:contain`) | IDX:318, 320, 323; medido con `offsetWidth` |
| Cajita «homecoming No. NN» (vacía, todavía sin ganar) | no lleva sticker: es una cajita punteada de 96×68 con el texto «homecoming» y «No. NN» en gris. En la hoja de la cajita vacía es una caja de 320 de ancho con borde punteado | IDX:318, 338-339, 343, 1817 |
| Sticker de cerca (al tocar uno ganado) | hoja con una caja de `min(100%, 320px)` cuadrada: la imagen se ve hasta **320×320 px**. Primero se muestra la de 288 y cuando carga se cambia por la de 960 (`app/stk/stk-NN.webp`) | IDX:341, 344, 1819-1822; SPEC:632 |

Nota: el spec (SPEC:624) dice que la caja es de 108×84 y que el sticker se ve a 84×84. Medido hoy da **104×80 y 80×80**. La diferencia es de 4 px; no cambia nada de fondo, pero el número del spec está desactualizado. `SALIDA = 288` en INT:27 se calculó con 84 (3×84 = 252, así que sobra).

### Tamaño de la letra

- **Tamaño mínimo de letra para la imagen del sticker: no encontrado** en el spec, en `CLAUDE.md`, en el prompt ni en el script. El script no mide la letra.
- Solo hay un mínimo para el sticker de código: el título se achica hasta 4 unidades de un dibujo de 160 de ancho como mínimo, con tope de 11 / 9.5 / 8 unidades según tenga hasta 8, hasta 11 o más de 11 letras (IDX:1798, la parte `cap=label.length>11?8:label.length>8?9.5:11` y `while(s>4`). Eso es del código, no del arte.
- **Cuánto mide la letra de los stickers que ya hay**, para que sirva de vara. Medido a ojo sobre 03, 06 y 08 (1254 px de lado), no con herramienta de medir letras. Valores aproximados:

| Pieza | Alto aproximado en la imagen | En el álbum (imagen de 80 px) | De cerca (320 px) |
|---|---|---|---|
| Título de 1 renglón (por ej. «3 MESES», «52 SEMANAS»), mayúscula | ~10 % del lado (~125–135 px) | ~8 px | ~32 px |
| Título de 2 renglones (por ej. «PRIMER / PAGO»), cada renglón | ~7 % del lado (~85 px) | ~5,5 px | ~22 px |
| «homecoming» (altura de la letra minúscula sin palos) | ~3,5 % (~45 px) | ~3 px | ~11 px |
| «No. NN» (alto del número) | ~1,8 % (~22 px) | ~1,4 px | ~6 px |

- Lo que se sigue de eso: en el álbum solo el título de un renglón se lee bien; el de dos renglones apenas; «homecoming» y «No. NN» no se leen, son textura. De cerca se lee todo menos «No. NN», que se lee a duras penas.
- Para los cuatro: «8 HORAS» (7 letras) y «1 SEMANA» (8) caben en un renglón grande. «PLATA EXTRA» (11) y «PRIMER AHORRO» (13) son largos: en un renglón quedan chicos; a dos renglones cada uno queda como «PRIMER / PAGO» de 03. El prompt acepta «1–2 renglones cortos» (PROMPT:24). Qué se elige lo decide Diseño; el costo es el que muestra la tabla.
- **Forma y legibilidad**: la imagen es cuadrada y el sticker se ve a 80 px de alto como máximo. Un sticker bajito y ancho (óvalo o píldora, como 04, 05 y 08, que ocupan 64–69 % del alto) se ve de 51–55 px de alto en el álbum, y la letra baja con él. La forma de 09 en el prompt es una píldora (la más baja de las seis); si se quiere letra más legible conviene una forma que llene más el cuadrado.
- **15 y 16 se tienen que distinguir por el texto, no por la arena**: con el reloj a 80 px la arena al 5 % y al 15 % casi no se diferencia. Eso lo digo yo, no está en las fuentes; se puede comprobar viendo los PNG cuando lleguen. Las fuentes solo piden 5 % y 15 % (PROMPT:50-51).

---

## 4. Cómo pasa a noche

- **No hay versión de noche de los stickers de imagen, a propósito.** El sticker es un objeto físico y no cambia de noche: una sola imagen para claro y oscuro. (SPEC:624)
- **El script solo escribe la versión `day`**: `mapa['stk_' + sid] = {'day': uri}` (INT:151). No hay `night`.
- **La app usa solo `day`** al dibujarlo y al abrirlo de cerca (IDX:1792, 1819). Aunque estuviera `night` en el mapa, `stickerFR` no lo lee.
- **Ningún script de noche toca stickers**: de `herramientas/*.py` solo `integrar_stickers.py` menciona «stk». Los `noche_*.py` son de ilustraciones y papel, no de stickers.
- **Lo que sí cambia de noche alrededor del sticker**: el fondo de la cajita (`var(--bg)`, IDX:319), el borde y la tarjeta. La sombra del sticker es `drop-shadow(0 1.5px 0 rgba(37,43,58,.25))` (IDX:320) y de noche casi no se ve. Mirando capturas de hoy con el sticker de código: de noche el borde crema y los colores se ven bien sobre el fondo oscuro. Para 09 (el celeste, el más claro de los cuatro) de día: no se midió el contraste del celeste contra la tarjeta clara. Pendiente de mirar con la imagen real.
- **Consecuencia para el pedido al modelo**: el borde crema `#F6F1E7` y los colores tienen que funcionar sobre fondo claro y sobre fondo oscuro con la misma imagen. No hay que pedir una versión de noche.
- Con la hoja de detalle abierta, la app oscurece lo de atrás (se vio en la captura de noche); no es del sticker.

---

## 5. Qué hay hoy en el código y qué cambia al integrar

### Lo que hay hoy (los cuatro son de código, no de imagen)

Hoy la carpeta `arte/stickers/` tiene solo `stk-01..08.png` y `app/stk/` tiene solo `stk-01..08.webp`. Para 09, 13, 15 y 16 no hay imagen, así que `stickerFR` dibuja un sticker en SVG (IDX:1792-1810):

| No. | Forma de código (de `SHAPES`, índice) | Colores | Dibujo del círculo del medio | Desgaste |
|---|---|---|---|---|
| 09 | píldora (2) | fondo `#DBE5F1`, letra `#252B3A` | `piggy` (el chanchito) | esquina levantada |
| 13 | mancha (3) | fondo `#304DB5`, letra `#F6F1E7` | `wings` (el avioncito) | impecable |
| 15 | estrella de puntas (0) | fondo `#F2A97E`, letra `#252B3A` | `hourglass` | tocaría esquina levantada, pero la estrella no la lleva: queda impecable |
| 16 | estrella de puntas (0) | fondo `#F2A97E`, letra `#252B3A` | `hourglass` | impecable |

Fuentes: forma por grupo, IDX:1793 (`cushion:2, extra:3, hours:0`); colores, IDX:1783 (`STK_FILL`); dibujo, IDX:1785 (`STK_ART`); desgaste = `i%3` y esquina levantada solo si no es estrella (IDX:1793-1794).

- El de código lleva: contorno crema de 7 unidades, degradado de brillo, reflejo, el título arriba, círculo crema con el dibujo, «homecoming» en serif y «No. NN» (solo si el sticker es lo bastante alto).
- Los de código de 15 y 16 usan el mismo dibujo de reloj; **no** muestran la arena al 5 % ni al 15 %. Los de imagen sí (eso es lo que pide el prompt).
- Los de código de 09 y 13 no coinciden con el objeto del prompt: 09 muestra el chanchito (el prompt pide un frasco con tres monedas) y 13 el avioncito (el prompt pide una moneda con paracaídas).
- Es la regla 8 vista desde el otro lado: lo de código es un «mientras llega la imagen» y se descarta cuando llega (SPEC:620, 626).
- Logros: ya están definidos y se ganan solos, nada que cambiar en la lógica (IDX:1754-1775). 09: `S.fund.balance>0`. 13: al menos un pago marcado como extra. 15: `hoursFloor()>=8`. 16: `hoursFloor()>=40`.
- Textos: ya están en ES y EN con paridad (IDX:428-451, 782-805).

### Qué cambia al integrar

Pasos, según SPEC:625-628 y `arte/stickers/LEEME.md`:

1. Dejar los 4 PNG en `arte/stickers/` con sus nombres.
2. `python herramientas/integrar_stickers.py --revisar` (solo revisa), después `python herramientas/integrar_stickers.py` (revisa e integra).
   - Entran `stk_fund0`, `stk_extra1`, `stk_h8`, `stk_h40` al mapa `WEBP` de `app/index.html`. Volver a correr reemplaza, no duplica. Lo que ya estaba en el mapa no cambia ni un byte (INT:150-152).
   - Se escriben `app/stk/stk-09.webp`, `stk-13.webp`, `stk-15.webp`, `stk-16.webp` (960×960).
   - Crecimiento de `index.html`: los 8 que ya hay pesan 18–25 KB cada uno en el mapa (medido hoy, ya decodificado), así que los 4 nuevos sumarían unos 80 KB, si pesan parecido (no medido con estos cuatro). Las copias de 960 de los 8 pesan 76–106 KB cada una y van fuera de `index.html`. El peso total de `index.html` ya es una decisión pendiente (SPEC:631; `CLAUDE.md`, sección Pendientes: ~5,3 MB).
3. **Subir el caché** en `app/sw.js` (`CACHE`), regla 3 de `CLAUDE.md`; SPEC:628 («cada lote integrado es una versión nueva»). En esta rama `app/sw.js:2` dice `homecoming-v7.51`. Las ramas `proto/v760`, `proto/v7601`, `proto/v7602` y `beta-prueba` están más adelante (`v7.60`, `v7.60.1`, `v7.60.2`) y también tienen los 8 stickers. **El número que toca depende de en qué rama se integre.** No lo decidí.
4. Correr las pruebas.
   - `pruebas/stktest.py`: el script y la lista `ACH` en el mismo orden (STK:60); cada `stk_<id>` del mapa tiene su `stk-NN.webp` de 960 y no sobra ninguno (STK:50-51); los logros ganados usan imagen si hay `stk_<id>` y código si no (STK:64). **Nada de eso necesita cambios al sumar 4**: leen el mapa del repo. La parte de «4 stickers integrados» usa una copia con imágenes falsas, independiente de la carpeta real.
   - `pruebas/achtest.py`: recorrido del álbum a 390, 360 y 320 (desbordes, `docW`), cae y se asienta el sticker nuevo, errores de consola. No dice nada del contenido de la imagen.
   - Otras que tocan stickers: `v725test.py` (sticker de cerca; la prueba abre el 01 y el primero de código que encuentra, `v725test.py:196-215`) y `v729test.py:115` (cajita vacía).
   - Correr también con la letra angosta (`FONTCONFIG_FILE=$PWD/letra-angosta.conf`, regla de las dos letras de `CLAUDE.md`) las que miden. Para stickers de imagen la letra del teléfono no importa (es parte de la imagen).
5. Anotar la versión en el spec (SPEC:628; `arte/stickers/LEEME.md`).
6. Regla 12 de `CLAUDE.md`: revisión independiente (agente `revisor-entrega`) antes de mostrarle algo a Wilmer, y la ortografía del texto de cada sticker se revisa mirando la imagen (el script no la verifica).

Qué verifica el script y qué no: tamaño, transparencia, esquinas, margen, nombre del archivo. No verifica: ortografía, que el número «No. XX» sea el correcto, el estilo, la paleta, la forma, ni que el objeto sea el pedido.

---

## 6. Lo que no pude confirmar

- **Tamaño mínimo de letra del arte de sticker**: no hay uno escrito. Las medidas de letra de la sección 3 las leí a ojo en 03, 06 y 08; no medí las letras con herramienta ni miré 01, 02, 04, 05 y 07 de cerca.
- **Hoy los 8 que ya hay están en `arte/stickers/`**, pero no los vi todos con Read; vi 03, 06 y 08 (más las capturas del código de 09, 13, 15 y 16). Las formas de los otros cinco no las describo.
- **El 96×68 / 104×80 del álbum**: medido en Chromium de escritorio con `offsetWidth`. No comprobado en iPhone ni en el visor de claude.ai. En iPhone la letra del sistema cambia el texto de la fila, no la imagen.
- **Contraste del celeste (09) contra la tarjeta clara y contra la oscura**: no medido con la imagen real, solo visto con el sticker de código.
- **Si los colores reales de los 8 stickers de imagen coinciden con la paleta**: no los medí en píxeles. Solo comprobé la paleta que piden el prompt y el código.
- **EN en imagen**: no hay regla escrita de cómo se nombran e integran los stickers en inglés (SPEC:630 dice que se define antes de generarlos). Si los 4 deben salir también en inglés, falta decisión.
- **Prompt borrador existente**: el hilo de tablero tiene un prompt para estos mismos cuatro (`docs/tablero/prompts/stickers-09-13-15-16.md`, en la rama `claude/tablero`, según `/mnt/project-files/prompts/chatgpt-arte-2026-10-13.md`). Esa rama **no existe** en este repo local (`git show claude/tablero:...` falla), así que no lo leí y no sé si usa otras reglas (por ejemplo, el aviso de que quitó las letras de las formas A, C y D). Conviene compararlo con esta hoja.
- **Número de versión del caché que toca**: depende de la rama donde se integre (v7.51 en esta rama, v7.60.2 en `beta-prueba`/`proto/v7602`).
- **Peso en KB de las 4 copias**: no calculado (las imágenes no existen todavía).
- **Si el modelo de imagen respeta «arena al 5 % / 15 %» y «No. XX» exacto**: solo se puede ver cuando lleguen las imágenes. El script no lo verifica y `stktest.py` tampoco.
- **Letra de la sección 3 al ancho 320 y 360 px**: medí el álbum a 390 y 320 (la caja de 96×68 y la de 104×80 son fijas, no cambian con el ancho). La caja de 320 px del sticker de cerca puede ser más angosta en pantallas de 320 px (la hoja tiene `min(100%,320px)`); no medí cuánto.

## 7. Nota del hilo de App (14 oct)
- La integración la hace App en la rama de código vigente (hoy la que sigue a `proto/v7602`, v7.60.2), con una versión nueva y su caché. No se integra en la rama `claude/dreamy-faraday-wt46rh` (ahí el código está en v7.51).
- El prompt viejo de estos stickers también está en la rama de Tablero: `arte/prompts/stickers-astra.md` y `.scratch/rediseno-a-beta/issues/20-stickers-astra.md` (no los leí para esta hoja).
- Las medidas de letra del álbum (~8 px) se leyeron a ojo en 3 stickers; tomalas como aproximadas.
