# Ajustes — propuesta (5 oct)

Base: el prototipo que probaste (v7.55, `proto/l-cambiar` @ e6f8b37). Nada de esto toca la app ni el repo: son dos copias en esta carpeta. **Nada está comprobado en iPhone**; todo se midió en Chromium con toque emulado.

## En corto

1. **Dato en blanco:** el valor va en el color del texto (blanco de noche, tinta de día); el rótulo sigue azul. Una línea, sin tocar colores.
2. **«Atrás» bajo «Guardar»:** en cada hoja de un dato, también en Idioma y Tema. Usa el «Atrás» que ya existe: cero texto nuevo.
3. **Lo de atrás ya no se mueve:** la causa es que Ajustes cabe entero y Safari le pasa el dedo a Progreso. Lo reproduje y lo arreglé en Chromium; falta tu iPhone.
4. **Pantalla completa:** la recomiendo (opción 2). 1–3 sirven para las dos y se pueden hacer ya.

## Lo que se ve en tu video (be6e4039, 10 s, mirado a 6 y a 20 cuadros por segundo)

- Tu iPhone mide 440 px de ancho (grabación 1320×2868) y la app corre dentro de claude.ai, en Safari.
- Todas las filas de Ajustes, rótulo y dato, van en el mismo azul.
- 0–2,7 s: cada vez que bajás el dedo, la hoja baja un poco y vuelve (es «bajar para cerrar»).
- 3–6 s: la hoja se queda quieta y **Progreso baja detrás**: del título al tarrito y a «58 h».
- 6–8 s: la hoja baja (bajar para cerrar) mientras Progreso sigue bajando hasta «Logros».
- 8 s: la hoja se cierra y Progreso **salta arriba de golpe**. En Chromium no pasa (queda donde estaba). No sé la causa en el iPhone. Con el arreglo 3, Progreso no se mueve mientras Ajustes está abierto, así que al cerrar debería seguir donde estaba (no comprobado en iPhone).

## 1 · El dato en blanco

- Rótulo: azul, como hoy (`--accent`). Dato: `--text`, que ya existe. De noche es #F6F1E7 (el blanco de la app); de día, #252B3A (la tinta), porque blanco sobre papel no se lee. La flecha «›» sigue azul.
- Es una línea de CSS: `.set-rows .door .val{color:var(--text)}`. No cambia ningún token.
- Contraste medido (colores calculados por el navegador):

| | Rótulo azul | Dato antes | Dato después |
|---|---|---|---|
| Hoja, noche | 8,1 : 1 | 8,1 : 1 | **12,1 : 1** |
| Hoja, día | 6,9 : 1 | 6,9 : 1 | **13,3 : 1** |
| Pantalla completa, noche | 9,1 : 1 | — | **13,6 : 1** |
| Pantalla completa, día | 6,5 : 1 | — | **12,6 : 1** |

  Todo pasa el mínimo (4,5 : 1).
- **Pregunta:** ¿lo mismo en Progreso («Cuánto del camino llevás 3 %», «Tu álbum 8 de 26»)? Usan la misma fila. Recomiendo que sí, por parejo. No lo hice.
- Maquetas: `01` y `02` (390, noche y día), `03` y `04` (320).

## 2 · «Atrás» bajo «Guardar»

- **Texto:** «Atrás» / «Back». Ya existe (`ob_back`, el de la bienvenida y Armá tu plan). **Cero texto nuevo.**
- **Estilo:** botón suave de borde a borde (`btn soft wide`), el mismo de «Ahora no» bajo «Empezar» en Armá tu plan. 10 px bajo «Guardar».
- **Qué hace:** vuelve a Ajustes sin guardar. Es lo mismo que bajar la hoja o el atrás del teléfono. Si la hoja se abrió desde el recibo («Lo que te llega», «Ahorro»), vuelve al recibo. Lo escrito y no guardado se pierde sin preguntar, igual que hoy al bajar la hoja.
- **Idioma y Tema** no tienen «Guardar» (se aplican al tocar). Hoy no tienen ningún botón; con esto, «Atrás» es el único (`09`).
- **«Más» y «Tu respaldo»:** también se lo puse al final, porque dijiste «cada una de las opciones» (`17`, `18`). Dos cosas para que decidás: en «Más» queda debajo de «Borrar todo» (que sigue siendo la última fila de la lista, en rojo; tocarla igual pregunta antes de borrar). En «Tu respaldo» se parece a los otros botones suaves. Recomiendo dejarlo en las dos: es la misma regla en todas partes, «lo último es Atrás».
- Maquetas: `05`–`08` (hoja de un dato, 390 y 320, noche y día), `09`, `17`, `18`.

## 3 · El scroll que mueve lo de atrás

**Qué pasa.** La hoja tiene `overflow:auto` y `overscroll-behavior:contain`. Ese «contain» solo frena cuando la hoja tiene algo que desplazar. En tu teléfono Ajustes cabe entera (mide 584 px y se ven 584), así que la hoja no se desplaza y Safari le pasa el dedo a la página de atrás. Lo mismo pasa con la parte oscura de arriba y con todas las hojas chicas. Nada más lo frena: no hay `overflow:hidden`, ni `body` fijo, ni guardia del dedo. `inert` solo bloquea el foco y los toques, no el desplazamiento.

**Reproducido** en Chromium con toque (`repro-antes.json`):

| Tamaño | Dedo en la hoja ×2 | Dedo en lo oscuro | Rueda | Hoja de un dato |
|---|---|---|---|---|
| 440×700 (el tuyo en claude.ai) | 0 → 242 → 447 px | 462 | 862 | 899 |
| 390×844 | 0 → 254 → 518 px | 533 | 762 | 762 |
| 320×568 | **0** (ahí Ajustes no cabe y la hoja sí se desplaza) | — | 0 | 222 |

Coincide con tu video. La especificación nueva dice que un «contain» sin nada que desplazar también debería frenar, pero ni Chromium (medido) ni tu Safari (video) lo hacen todavía.

**Arreglo** (en los dos prototipos; unas 8 líneas):

1. Con una hoja o una confirmación abierta, `html` lleva la clase `hoja-lock` con `overflow:hidden`. Solo `html`: como `html,body` tienen `height:100%`, ocultar también `body` manda la página arriba (medido: de 300 px a 0, y ahí se queda al cerrar).
2. **Guardia del dedo:** un `touchmove` no pasivo en el documento, que solo existe mientras algo está abierto (como el del recorrido; sin hoja, el desplazamiento de la app no espera a JavaScript). Si el dedo no está sobre una caja que de verdad se desplaza, `preventDefault()`. Los campos quedan libres (para mover el cursor). Bajar la hoja para cerrarla sigue igual.
3. Se queda `overscroll-behavior:contain` para el borde de las hojas largas (Safari 16 en adelante).

La clase se pone y se quita en `navSync()`, que ya corre al abrir y cerrar hojas y confirmaciones, y con el atrás del teléfono. Un solo lugar.

**Por qué tres capas:** según WebKit, Safari respeta `overflow:hidden` en la raíz desde la versión 16, pero varias guías dicen que el dedo se lo salta en iPhone. La guardia del dedo funciona en cualquier versión. Medido: solo con la guardia, el dedo ya no movía nada; solo la rueda movía 400 px, y eso lo frena la capa 1.

**Descartado:** fijar el `body` (`position:fixed`, la receta vieja de iOS). Funciona, pero al cerrar hay que devolver la página a mano a su lugar, y es la causa típica de «saltó arriba».

**Resultado** (`repro-hoja.json`): 0 px en los tres tamaños, con dedo, con lo oscuro, con rueda y en la hoja de un dato. A 320 la hoja se sigue desplazando por dentro, y bajar para cerrar sigue cerrando. Abrir y cerrar con la página bajada a 300 px la deja en 300. Maqueta: `16` (antes y después del mismo gesto, a 440×700).

## 4 · ¿Hoja o pantalla completa?

Hice las dos como prototipo, las dos con 1–3:

- **Opción 1 · hoja:** la de hoy con 1–3.
- **Opción 2 · pantalla completa:** Ajustes entra desde la derecha y tapa todo, también las pestañas, como Armá tu plan. Arriba, «‹ Atrás» (el mismo de Armá tu plan) y el título grande «Ajustes», como «Progreso». Cada dato sigue abriendo su hoja chica, que sube **sobre Ajustes**, así se ve de dónde vino. «Más» y «Tu respaldo» también suben como hoja. El atrás del teléfono cierra primero la hoja y después la pantalla. Recorrido, ejemplo y «Borrar todo» cierran la pantalla.

| | Opción 1 · hoja | Opción 2 · pantalla completa |
|---|---|---|
| ¿Se confunde con lo de atrás? | Sí: Progreso se ve detrás | **No:** es un lugar aparte, con título y «‹ Atrás» |
| ¿Se cierra sin querer? | Sí, al bajar el dedo (pasó en tu video) | **No** |
| Parecido a WhatsApp o Instagram | No (ahí Ajustes es pantalla) | **Sí** |
| A 320 px | Hay que bajar dentro de la hoja | Igual hay que bajar, pero es la pantalla normal |
| Igual al resto de la app | **Sí:** las otras 14 son hojas | No: Ajustes sería la única pantalla así (además de Armá tu plan) |
| Trabajo | **Chico:** 16 líneas | Más: 37 líneas. Hay que reescribir journey, nametest, márgenes y 11 casos de qtest, que tratan Ajustes como hoja; márgenes y botones no miden la pantalla nueva (la medí aparte) |
| Bajar para cerrar | Se queda | Se pierde en Ajustes (quedan «‹ Atrás» y el atrás del teléfono) |

**Recomiendo la opción 2, con 1–3.** Pediste que no se confunda con lo de atrás, y es justo lo que la hoja no puede dar. Ajustes es un lugar al que uno va, no una acción rápida; las hojas chicas sí son acciones rápidas y se quedan como hojas. Además, tus ejemplos (WhatsApp, Instagram) usan pantalla completa para esto.

**Orden:** 1–3 sirven con cualquiera de las dos. Se pueden construir ya. La 4 conviene que la probés en el teléfono antes de decidir.

Maquetas: `10`–`13` (hoja antes contra pantalla después, 390 y 320, noche y día), `14` (la hoja de un dato sobre la pantalla), `15` (opción 1 contra opción 2, las dos ya arregladas).

## Textos (ES / EN)

No hay texto nuevo. Se reusan: «Atrás» / «Back» (`ob_back`), «Ajustes» / «Settings» (`sh_settings_h`), «Guardar» / «Save» (`save`). La paridad del diccionario no cambia (862 = 862).

## Visto de paso (no lo pediste)

- En la hoja de un dato, el título y el rótulo dicen lo mismo («Lo que te llega al mes» dos veces, `05`). Se puede esconder el rótulo a la vista y dejarlo para el lector de pantalla: menos palabras.
- El campo muestra «1450000» sin comas. Ya está decidido (6l M), falta construirlo.

## Cómo se probó

- `scripts/verifica.py`: colores, página quieta (dedo y rueda), «Atrás» debajo de «Guardar» y del mismo ancho, que no guarde, que vuelva a Ajustes o al recibo, «Más» y «Tu respaldo» con «Atrás» al final, y la página en su lugar al abrir y cerrar. **Falla con la versión que probaste** (14 fallas, día y noche) y pasa con las dos opciones.
- `scripts/bordes.py`: atrás del teléfono (hoja → Ajustes → nada), recorrido desde «Más», cargar un ejemplo, «Borrar todo», idioma (la pantalla pasa a «Settings» y «‹ Back»), tema y guardar un dato. Pasa con las dos opciones.
- `scripts/medir_pagina.py` (solo opción 2): la pantalla a 320, 360, 390 y 430, día y noche, español e inglés, con un nombre largo: nada fuera de pantalla, filas de borde a borde, «‹ Atrás» de 44 px. Pasa; con un margen roto a propósito, falla.
- Suite de la app (nueve pruebas: invariantes, journey, nametest, v710, v727, v729, márgenes, botones y qtest), leída valor por valor contra la versión que probaste:
  - **Opción 1:** las ocho primeras dan exactamente lo mismo. En qtest pasan 49 de 52: cambia q12, que pide «un solo botón» en la hoja del nombre (6l Q); con «Atrás» son dos. Si lo aprobás, se cambian esa línea del spec y de la prueba. q38 y q39 no pueden correr en esta copia (buscan la versión anterior en git) y no dicen nada de esto.
  - **Opción 2:** invariantes, v710, v727, v729 y botones, igual. Fallan journey, nametest y márgenes, porque buscan las filas de Ajustes dentro de la hoja o la miden como hoja; no es la app, pero son pruebas que habría que reescribir. En qtest pasan 39 de 52: 11 casos buscan las filas dentro de la hoja (`#sheetBody .door`) y fallan por eso; q38 y q39, igual que arriba.
- **No comprobado en iPhone:** la guardia del dedo dentro de claude.ai (Safari, en un marco), el salto arriba del segundo 8, la entrada desde la derecha y el atrás con el gesto del borde en la app instalada.
- No pasó por `revisor-entrega` ni por `revisor-iphone`: eso lo hace el workflow con sus revisores.
- Skills: ninguno aplicaba (no publiqué página ni hice gráficos).

## Para probar en tu iPhone (2 minutos), cuando se publique en un enlace de prueba

1. En Progreso, abrí Ajustes. Pasá el dedo arriba y abajo sobre Ajustes y sobre lo oscuro: Progreso no se mueve.
2. Tocá «Lo que te llega», después «Atrás»: volvés a Ajustes, sin cambios.
3. Tocá «Tema»: el único botón es «Atrás».
4. (Opción 2) Deslizá desde el borde izquierdo: se cierra la hoja; otra vez: se cierra Ajustes.

## Cómo llegué aquí

- **Supuse** que «blanco» de día significa el color normal del texto (blanco sobre papel no se lee) y que «cada opción» incluye «Más» y «Tu respaldo».
- **Pesé más** lo que se ve en tu video que lo que dice el código: el código ya tenía `overscroll-behavior:contain` y aun así fallaba. Lo reproduje antes de arreglarlo.
- **Dudas:** no sé por qué la página saltó arriba al cerrar (en Chromium no pasa). Y no puedo saber si Safari dentro de claude.ai respeta la guardia del dedo hasta que lo probés.
- **Sesgos:** recomiendo la opción 2 en parte porque es lo que vos sugeriste; la tabla trae sus contras para que no decida solo eso. Chromium no es Safari: lo que pasa en las pruebas puede no pasar igual en el iPhone.

## Fuentes

- [MDN, overscroll-behavior](https://developer.mozilla.org/en-US/docs/Web/CSS/overscroll-behavior): referencia confiable. Dice que un «contain» sin nada que desplazar debería frenar y que tiene «disponibilidad limitada». Coincide con lo medido: Chromium todavía no lo hace.
- [caniuse, overscroll-behavior](https://caniuse.com/css-overscroll-behavior): datos de soporte, confiables. Safari e iOS Safari desde la 16.0.
- [WebKit, bug 153852](https://bugs.webkit.org/show_bug.cgi?id=153852): fuente primaria sobre `overflow:hidden` en `body` en iPhone, marcada como arreglada. **No la pude abrir** (la red la bloquea): sé lo que dice por el resumen del buscador. Por eso no confío solo en esa capa.
- [OpenReplay, cómo frenar el scroll con un diálogo abierto](https://blog.openreplay.com/stop-page-scrolling-dialog-open/): guía secundaria. Dice que en iPhone el dedo se salta `overflow:hidden` y que `overscroll-behavior` no frena el scroll sobre el fondo. No dice la versión. La uso solo como razón para la doble capa.

## Archivos

- Propuesta: `PROPUESTA.md` (este).
- Maquetas (una por cosa, «Antes» arriba y «Después» abajo, legibles sin zoom): `maquetas/01`–`18`.
- Prototipos: `app-hoja/` (opción 1) y `app-pantalla/` (opción 2); `app-antes/` es la que probaste. Cambios: `cambios-hoja.diff`, `cambios-pantalla.diff`; parches que se pueden volver a correr: `scripts/parche_hoja.py`, `scripts/parche_pantalla.py`.
- Pruebas: `scripts/repro.py`, `scripts/verifica.py`, `scripts/bordes.py`, `scripts/medir_pagina.py` (y `medir_pagina_roto.py`, que demuestra que falla); resultados `repro-antes.json`, `repro-hoja.json`, `suite-antes/`, `suite-hoja/`, `suite-pantallaf/` (opción 2 final; `suite-pantalla/` es la primera versión).
- Cuadros del video: `video/` (6 por segundo, y 20 por segundo alrededor del cierre en `video/z`).
