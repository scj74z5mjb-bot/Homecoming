# Tanda 2 · Hojas sobre hojas (fila W9 de la revisión externa)

Maqueta para que Wil decida, viéndolo, si la app deja de abrir hojas sobre hojas y confirmaciones encima de hojas. No decide este agente: recomienda.
Base: la 7.114 servida en local (`$HC_SCRATCH/w114`), con la maqueta «final» de la v8 en las dos columnas (la misma configuración de `ejemplo-del-hilo.js`: 12 CSS, 4 JS y los cuatro `dataset` de `<html>`). `hc-campos.css` **no** se usó: los formularios de los ejemplos no lo necesitaron (0 fuera, cortado o encimado sin él).
Columnas: izquierda **«Como funciona hoy»** (la `PANT` de la 7.114, confirmación encima); derecha **«Sin hoja sobre hoja»** (`PANT` + 3 nombres, confirmación dentro de la hoja). Solo cambia la navegación.

## 1. Inventario (la 7.114 corriendo + lectura de `idx-nowebp.html`)

Cómo se hizo: `inventario.js` recorre la app a lo ancho desde Hoy, Deudas, Tu plata, Progreso y Ajustes; toca cada cosa con `data-action` y, si abre una hoja, sigue adentro hasta 5 capas. Envuelve `openSheet` y `ask` para anotar qué había abierto. Nunca toca «Sí» de una confirmación.
Corridas: ejemplo «base» (373 toques, 89 hojas distintas, 0 errores), Ajustes (43 toques, 12 hojas), PRO prendido con 5 grupos (140 toques, 30 hojas) y `inventario-pro-gasto.js` (PRO con 3 gastos anotados a mano). Datos crudos en `datos/inventario-*.json`.
Lo que necesita condiciones que el ejemplo no tiene (respaldo prendido, calendario, archivo, fecha de gracia) sale de leer el código y va marcado **«solo código»**.
«Capas» = cuántas cosas quedan abiertas encima de la pestaña (hojas, pantallas y la confirmación).

Ojo con un hallazgo de cómo funciona hoy: cuando una hoja abre otra hoja, la de abajo **no se ve** detrás (la app no deja la «foto» de abajo si ninguna de las dos es pantalla): se ve la pestaña o la pantalla de más abajo. Ejemplo A, paso 3: detrás de «Gasto del año» se ve Tu plata, no Marchamo ni «Gastos del año». Al cerrar, Marchamo vuelve.

### (a) Una hoja abre encima de otra hoja

| Camino en la app | Función | Capas |
|---|---|---|
| Progreso › ¿Querés ahorrar? Acá te ayudo › Agregué | `shAhorrar` → `shFund('add')` | 2 |
| Tu plata › Gastos del año › (Riteve, Marchamo o Regalos) › Cambiar | `shYearlyView` → `shYearly` (encima de `yrlist`, que es pantalla) | 3 |
| Tu plata › Gastos del año › un gasto › Ya lo pagué → «¿De cuál cobro?» o «¿Es otro pago?» | `shYearlyView` → `shYearlyWhich` / `shYearlyAgain` (solo código: necesita la fecha de gracia o un pago anterior) | 3 |
| Tu plata (PRO) › Casa (o cualquier grupo) › un gasto | `shBgGroup` → `shGasto` | 2 |

### (b) Una hoja abre encima de una pantalla completa

| Camino en la app | Función | Capas |
|---|---|---|
| Hoy › Pagos de este mes › Ya pagué | `shMonth` → `shPay` | 2 |
| Deudas › una deuda › el color («Color Azul ›») | `shHist` → `shDCol` | 2 (3 si se llega por Pagos de este mes, Lo que debés o Historial de pagos) |
| Tu plata › Gastos del año › un gasto | `shYrList` → `shYearlyView` | 2 |
| Progreso › Tu álbum › un sticker de cerca | `shAlbum` → `shStk` | 2 |
| Tu plata › Presupuesto PRO › Cuánto va a cada grupo › Color y emoji de un grupo | `shBgSplit` → `shBgColor` | 2 |
| Tu plata (PRO) › Casa › Ver los 3 gastos › un gasto | `shBgList` (pantalla, encima de la hoja `bg`) → `shGasto` | 3 |
| Ajustes › cada dato (Cómo te llamo, Horas, Lo básico al mes, Día de pago, Ahorro al mes, Idioma, Tema), Moneda, Contanos, Tu respaldo | Ajustes es pantalla en `#view` → `shSetField`, `shCurrency`, `shFb`, `shSync` | 1 sobre Ajustes |
| Armá tu plan › paso 4 › «¿Qué es?» | `shWhy` (solo código) | 1 sobre Armá tu plan |

(Tres casos más **reemplazan** la hoja en vez de abrir encima y no cuentan: Ya pagué › Anotar el pago, Lo básico › Presupuesto por grupo, Lo que te llega al mes › Cambiar.)

### (c) Una confirmación abre encima de una hoja o pantalla

| Camino en la app | Función | Capas |
|---|---|---|
| Deudas › una deuda › Cambiar › Quitar de mi plan | `debtRemove` | 3 |
| … lo mismo desde Hoy › Pagos de este mes, Hoy › Lo que debés o Progreso › Historial de pagos | `debtRemove` | 4 |
| Tu plata (PRO) › Casa › un gasto › Quitar | `pfRemove` | 3 (4 por «Ver los 3 gastos») |
| Progreso › Historial de pagos › Deshacer el último pago | `undo-pay` | 2 |
| Progreso › Entradas y salidas › Deshacer el último | `fund-undo` | 2 |
| Ajustes › Más › Borrar todo y empezar de cero | `reset` | 2 sobre Ajustes |
| Ajustes › Más › Datos de ejemplo (solo si cambiaste datos) · Restaurar · Borrar los recordatorios del calendario | `demo-load`, `restoreFromFile`, `cal-off` (solo código) | 2 sobre Ajustes |
| Ajustes › un dato › Atrás con algo escrito → «¿Salir sin guardar?»; Lo que te llega al mes › Atrás con algo escrito | `setBack`, `ingBack` (solo código) | 2–3 |
| Ajustes › Tu respaldo › Cambiar la clave · Apagar · Borrar el respaldo | `sync-rot`, `sync-stop`, `sync-del` (solo código: respaldo prendido) | 2 sobre Ajustes |
| Bienvenida › Ya uso Homecoming en otro teléfono › Conectar (si ya hay datos) | `syncJoin` (solo código) | 2 |

### Totales

| | Lugares | Comprobados corriendo | Solo código | Más capas |
|---|---|---|---|---|
| (a) hoja sobre hoja | 4 | 3 | 1 | 3 |
| (b) hoja sobre pantalla | 8 | 7 | 1 | 3 |
| (c) confirmación sobre hoja o pantalla | 10 | 5 | 5 | **4** |
| Total | 22 | 15 | 7 | 4 |

Lo más hondo: **4 capas** sobre la pestaña. Hay dos: «Hoy › Pagos de este mes › Tarjeta › Cambiar › Quitar» (pantalla, pantalla, pantalla y confirmación) y «Tu plata (PRO) › Casa › Ver los 3 gastos › un gasto › Quitar» (hoja, pantalla, hoja y confirmación). El ejemplo C usa el segundo porque es el único que mezcla las dos cosas que la regla cambia.

## 2. La regla que propongo (en palabras de la app)

1. **Pantalla**: ocupa todo, entra de lado y sale con «‹ Atrás». Una pantalla puede abrir otra pantalla.
2. **Hoja**: sube desde abajo, tapa una parte y se cierra con su botón o bajándola con el dedo.
3. **Hay una sola hoja abierta a la vez.** Una hoja no abre otra hoja: si tiene que abrir algo, esa hoja pasa a ser pantalla.
4. **Las preguntas «¿Seguro?» salen dentro de la hoja o pantalla**, en el lugar del botón que las abrió (no encima).

Nombres que entran a `PANT`: **`yv`** (un gasto del año), **`ahorrar`** («¿Querés ahorrar? Acá te ayudo») y **`bg`** (un grupo del PRO). Son **3**; `PANT` pasa de 17 a **20**.
`yvw` y `yva` no hace falta sumarlos: con `yv` como pantalla quedan como hojas encima de una pantalla (la regla lo permite).
Lo que la regla deja como está: las hojas encima de pantallas (b) siguen siendo hojas (una sola a la vez).

### Dónde la regla queda peor que hoy (ejemplo D y medidas de `vacio.js`)

- **«¿Querés ahorrar?» como pantalla tiene dos «Atrás»**: el «‹ Atrás» de la barra y su propio botón «Atrás» abajo, al lado de «Agregué» (`vacio.js`: `["‹ Atrás","Atrás"]` en los 3 anchos medidos). Quitar uno es cambiar la hoja, y eso vuelve a Wil. Es el ejemplo D.
- **Las tres dejan de cerrarse bajándolas con el dedo**: una pantalla no se arrastra (spec 6v.2 d). Hoy Marchamo, «¿Querés ahorrar?» y Casa se bajan con el dedo.
- **Pantallas con aire abajo** (alto de lo que hay ÷ alto de la ventana, de día): Marchamo 61 % a 440, 69 % a 390; Casa 61 % / 69 %; «¿Querés ahorrar?» 69 % / 84 %. No es nuevo: «Gastos del año», que ya es pantalla, llena 34 % a 440. A 320 las tres pasan de 100 % (se desliza).
- **No suma toques**: los caminos tienen los mismos pasos en las dos columnas (lo comprueba `medir.js`: el mismo estado paso por paso).
- **No hace falta ningún título nuevo**: las tres ya tienen su `h3` («Marchamo», «¿Querés ahorrar? Acá te ayudo», «Casa») y con la v8 el título va grande bajo la barra.
- La confirmación **dentro** queda al final de lo que se ve y a veces junto a otro botón fuerte: en Marchamo (lámina de las tres opciones) quedan «Ya lo pagué» albaricoque y «Quitar» rojo en la misma vista.

## 3. Ejemplos (capturas en `capturas/` y `lado/`)

| Ejemplo | Camino | Qué cambia en «Sin hoja sobre hoja» |
|---|---|---|
| A | Tu plata › Gastos del año › Marchamo › Cambiar | Marchamo es pantalla; «Cambiar» sube como hoja encima de Marchamo (hoy, encima de una hoja, con Tu plata detrás) |
| B | Deudas › Tarjeta › Cambiar › Quitar de mi plan | Nada en los pasos 1–2 (ya son pantallas); la confirmación va dentro, en el lugar de «Quitar de mi plan» |
| C | Tu plata (PRO) › Casa › Ver los 3 gastos › un gasto › Quitar | Casa es pantalla; la confirmación va dentro, debajo de la fila «Quitar · Listo» (Quitar se esconde mientras pregunta, «Listo» queda solo en su fila) |
| D | Progreso › ¿Querés ahorrar? Acá te ayudo › Agregué | «¿Querés ahorrar?» es pantalla con dos «Atrás» (lo que queda peor) |

`lado/`: 64 pasos (4 ejemplos × sus pasos × 440 y 390 × día y noche), dos capturas por paso, pantalla entera: `<ej>-<paso>-<ancho>-<tema>-1-como-funciona-hoy.png` y `…-2-sin-hoja-sobre-hoja.png`, y `<ej>-<paso>-<ancho>-<tema>.json` con el ejemplo, el paso, el camino en palabras, qué hay abierto en cada columna, si es pantalla, dónde está la confirmación y cuántas capas.

## 4. Pruebas (`medir.js`, sale con 1 si algo falla)

4 ejemplos × 9 anchos × día y noche × 2 columnas = 144 corridas; 288 pasos comparados entre columnas.

| Prueba | Resultado | La vi fallar con |
|---|---|---|
| Mismo estado en las dos columnas (capas por nombre, confirmación, pestaña, datos `S`) | 288 de 288 | `FALLA=estado` (+₡2 en una deuda): 8 renglones «estado distinto» |
| `textos-lib.js` igual en las dos columnas (con la lista de permitidos de abajo) | 288 de 288 | `FALLA=textos` (fila de botones escondida): faltan «Ya lo pagué», «Quitar de mi plan» |
| Nada fuera, cortado ni encimado (cada capa aparte) | 576 de 576 pasos (288 por columna) | `FALLA=fuera` (título 120 px más ancho): `sheetT 22→538` |
| 0 errores de consola | 144 de 144 corridas | `FALLA=consola`: 4 corridas con «falla a propósito» |
| «‹ Atrás» / botón de la hoja / «Cancelar» vuelve al paso anterior | ver total abajo | `FALLA=atras` (los botones de volver no hacen nada): «‹ Atrás no volvió a Tu plata» |
| El atrás del navegador (`pg.goBack()`) vuelve al paso anterior | ver total abajo | `FALLA=navegador` (el popstate no cierra nada): «pg.goBack() no volvió a Tu plata» |
| Arrastrar la hoja 220 px la cierra y deja la de abajo como estaba | ver total abajo | `FALLA=arrastre` (soltar el dedo no cierra): «arrastrar 220 px no volvió a … Marchamo» |

Total de vueltas atrás comprobadas: **1026 de 1026** (botón, navegador y arrastre en cada paso donde aplica; arrastre solo en hojas que suben). «Como estaba» = mismas capas, mismo título, mismos datos y los mismos textos que cuando se llegó a ese paso.
Las fallas a propósito se corrieron con A y B a 440 y 320 de día; cada una salió con código 1. Salidas en `datos/medir-falla-*.json`.

### Lista de permitidos (`permitido.json`), con su porqué
1. `txt: ‹ Atrás` y 2. `toca: full-back | ‹ atrás`: una hoja que pasa a pantalla gana el «‹ Atrás» de la barra de las pantallas. Es el botón que la app ya tiene; en la hoja no se pinta.
3. `txt: Quitar de mi plan`, 4. `toca: debt-remove | quitar de mi plan`, 5. `txt: Quitar`, 6. `toca: pf-rm | quitar el gasto de ₡14,000`: con la confirmación dentro, el botón que la abrió se esconde mientras se pregunta (la confirmación toma su lugar). Al contestar vuelve (lo comprueba la vuelta atrás con «Cancelar»).
Riesgo de la 5: es un renglón genérico; podría esconder la pérdida de otro «Quitar» en el mismo paso. En los 4 ejemplos solo hay uno por paso.

### Qué ajusta la prueba (igual en las dos columnas)
- Los consejos de cada pestaña no salen solos (`S.tips` vistos), si no tapan la pestaña al volver.
- Espera a que terminen los números que ruedan (la app los cambia por texto fijo a los 1,9 s) antes de leer.
- La revisión de fuera/cortado/encimado es la de `revisar5.js` copiada en `motor.js` (`revisarEn`), pero por capa: lo de la hoja de abajo que tapa la confirmación encima no cuenta como encimado.

## 5. Si Wil dice que sí: qué cambiar en la app de verdad (no hecho)

1. **Spec primero** (regla 1): 6v.2 (qué es pantalla y qué es hoja: la regla de arriba), 6v.2 e (hoy: «las confirmaciones abren sobre la hoja»), 6bq.4 S4 (la confirmación deja la hoja inerte) y una nota en 6v.3 con los 3 nombres nuevos.
2. **`PANT`**: sumar `yv`, `ahorrar`, `bg` (17 → 20).
3. **«¿Querés ahorrar?»**: decidir qué pasa con su «Atrás» propio (es un texto que se quita o se cambia: vuelve a Wil).
4. **La confirmación**: `ask()` tiene que colocar `#confirm` dentro de `#sheetBody` en el lugar del botón que la abrió y devolverla al contestar (`answer()`); hoy la pone fija abajo con el fondo encima (`body.asking .shade{z-index:22}`) y deja la hoja inerte (`askInert`). Con la pregunta dentro, la hoja no puede quedar inerte, pero Tab tiene que seguir sin salir de la pregunta (6bq.4 S4): hay que inertizar el resto de la hoja menos `#confirm`. La maqueta (`dentro.js`) no resuelve eso. Sobre una pestaña sin hoja la confirmación sigue encima (no hay hoja donde ponerla).
5. **Atrás**: no cambia la cuenta de niveles (`navLevels` cuenta hoja y confirmación igual). Comprobado: con la confirmación dentro, el atrás del navegador la cierra primero y después la hoja, como hoy.
6. **El recorrido**: los 17 selectores de los pasos (`sel:` en el código) son todos de la pestaña o de la barra de pestañas (`#bgCard`, `#fundTop`, `#view .pf-paste`…); ninguno apunta dentro de una hoja. Lo que sí toca: al tocar lo iluminado se abre una hoja y el recorrido sigue al cerrarla (`tourBack`); si esa hoja pasa a pantalla (por ejemplo un grupo del PRO desde `#bgCard`), se cierra con «‹ Atrás» en vez de bajarla. No lo probé corriendo.
7. **Hojas que guardan lo escrito** (`shTyped`/`shRetype`, 6ah B3): `bg` tiene el campo «¿Cuánto gastaste?». Hoy, si se escribe y se abre un gasto encima, lo escrito vuelve al cerrar. Como pantalla sigue en la pila igual (lo guarda `openSheet` al apilar), pero **ya no se puede cerrar arrastrando**, y el arrastre era el que no cerraba con algo escrito (6aw.2 a). Con «‹ Atrás» se cierra aunque haya algo escrito: hay que decidir si pregunta.
8. **La foto de la pantalla de abajo** (`scrCopy`) no lleva la maqueta del título (nota 3 del pase): en la columna derecha, detrás de una hoja, la barra de la pantalla de abajo muestra el título chico. Es de la maqueta, no de la regla.
9. **Pruebas viejas del repo que buscan hoja donde habría pantalla** (leídas en `$HC_SCRATCH/w114/pruebas/`, sin correrlas):
   - `v799/_v799.py` + `v799/aw-a.py`: `grupo_casa` (`shBgGroup('casa')`) está en `HOJAS` («hoja = no es pantalla») y se arrastra con el dedo: fallaría.
   - `v790/arreglos.py`: el caso `casa` pide `abierta and not full` (`control_…_hoja_de_abajo`): fallaría.
   - `v7114/revext.py` (S4): mide que con la confirmación abierta la hoja quede inerte: fallaría con la confirmación dentro.
   - Con `yearly-view` (19 archivos) y `ahorrar` (21 archivos): `botonestest.py`, `margenestest.py` (miden márgenes de hojas), `v727test.py` (lee `#fullT` si es pantalla), `v7662/k21-arte-chico-nuevo.py` (mira `classList.contains('full')`), `v7101test.py`, `v7112/igual7111.py`, `v7113/igual7112.py` e `igual7113.py` (comparan contra la versión anterior: cambiarían todas las capturas de esas hojas). No leí cada aserción: hay que correrlas.
   - Las que cierran tocando afuera (`_pant781.py` explica que una pantalla no tiene afuera): cualquier prueba que cierre Marchamo, «¿Querés ahorrar?» o Casa tocando el fondo dejaría de cerrar.

## 6. Pedido aparte del hilo de diseño: tres formas de la confirmación

Ver el informe y `conf/`. Láminas: `conf/lamina-confirmaciones-440-dia.png` y `-noche.png`. Medidas: `conf/contraste.json` (con `conf-contraste.py`), capturas por caso en `conf/<superficie>-<opción>-<ancho>-<tema>.png`.

Medido con los píxeles de la captura (440 y 320, día y noche; el anillo de foco del teclado se quita antes de medir). Mínimos: texto 4,5:1; botón contra la confirmación y confirmación contra lo de abajo 3:1.

| | Texto | «Cancelar»: letra · se separa (relleno o borde) | «Quitar» rojo: letra · relleno contra la confirmación | Confirmación contra lo de abajo |
|---|---|---|---|---|
| Crema, encima (hoy) · sobre la hoja | 12,08–13,33 | 5,78–6,16 · **1,20 día / 1,31 noche** | 6,54 día, 4,52 noche · 6,16 día / 3,01 noche | 12,54–12,74 día · **1,25–1,27 noche** |
| Crema, encima (hoy) · sobre Hoy | 12,08–13,33 | igual | igual | 3,52 (440) y 10,79 (320) día · **1,16–1,27 noche** |
| **Oscura, encima** · sobre la hoja | 9,36–12,16 | 10,65–12,16 · borde 3,47–3,71 | 6,54 / 4,52 · **1,81–1,83 día, 2,94–2,99 noche** | **1,28–1,35** |
| **Oscura, encima** · sobre Hoy | 9,36–12,16 | igual · borde 3,47–3,71 | igual | **1,12–1,43** |
| Dentro de la hoja | 9,04–11,21 | 5,78–6,16 · 7,85 día / **1,12–1,14 noche** | 6,54 / 4,52 · **1,51–1,63 día, 2,54–2,87 noche** | **1,24–1,27** (el bloque contra la hoja) |

Lectura:
- **La oscura no se separa de la hoja oscura de abajo: 1,28–1,35:1** (sobre Hoy 1,12–1,43:1). Lo que la separa es el fondo oscurecido y la sombra, no el color. No lo arreglé con un color nuevo.
- De día, el rojo de «Quitar» contra la confirmación oscura baja a 1,81:1 (contra la crema, 6,16:1). La letra blanca del botón sigue en 6,54:1, así que se lee; lo que pierde es la forma del botón.
- «Cancelar» callado (sin relleno, con la línea de la hoja) se separa por su borde, 3,47–3,71:1. En la crema de hoy el relleno celeste contra la crema da 1,20:1 (eso ya es así en la 7.114).
- La crema de hoy **de noche** tampoco se separa de la hoja (1,25:1): de noche la «crema» ya es el bloque oscuro #272E3D.
- 0 fuera, cortado o encimado y 0 errores de consola en los 20 casos (`confirmaciones.js`).

## Qué se mueve (de dónde a dónde)
| Qué | Hoy | Con la regla |
|---|---|---|
| Un gasto del año (Marchamo…) | hoja que sube sobre «Gastos del año» | pantalla con «‹ Atrás», entra de lado |
| «¿Querés ahorrar? Acá te ayudo» | hoja sobre Progreso | pantalla con «‹ Atrás» (y su «Atrás» propio abajo) |
| Un grupo del PRO (Casa…) | hoja sobre Tu plata | pantalla con «‹ Atrás» |
| La pregunta «¿Seguro?» (`#confirm`) con una hoja o pantalla abierta | fija abajo, encima de todo, con la hoja oscurecida | dentro de la hoja, debajo del bloque del botón que la abrió; ese botón se esconde mientras pregunta |
| La pregunta sobre una pestaña sin hoja | fija abajo | igual (no hay hoja) |

Ninguna función cambia de pestaña. Ningún texto ni cifra cambia.

## Archivos
`inventario.js`, `inventario-pro-gasto.js`, `estado-pro.js` (estado del ejemplo C) · `motor.js` (lo común) · `dentro.js` (la confirmación dentro) · `medir.js` (prueba + capturas) · `lado.js` · `vacio.js` · `permitido.json` · `confirm-oscura.css`, `confirmaciones.js`, `conf-contraste.py`, `conf-lamina.py` (pedido aparte) · `capturas/`, `lado/`, `conf/`, `datos/`.
No hay `falla.css`: las fallas a propósito están en `medir.js` (`FALLA=textos|fuera|consola|atras|navegador|arrastre|estado`).
No hice la competencia (a)–(e) del LEEME: esta tanda no cambia tamaños, rellenos, pesos ni acciones; solo qué es hoja y qué es pantalla, y dónde sale la pregunta.
Error mío que se escapó a una corrida: en el ejemplo C la confirmación dentro quedaba metida en la grilla de «Quitar · Listo», apretada al lado de «Listo» (`.pf-two`). Ninguna prueba lo marcó (no hay nada fuera ni encimado); lo vi mirando la captura. Arreglado en `dentro.js` (va debajo del bloque de primer nivel) y corrida otra vez toda la prueba.

## No comprobado
- **No comprobado en iPhone ni en Safari**: todo es Chromium (gesto de borde, arrastre real con el dedo, `inert`, el foco de VoiceOver dentro de la confirmación).
- El arrastre se simula con eventos `touchstart/move/end` armados a mano sobre `#sheet` (como `v799/_v799.py`), no con un dedo.
- Los 7 casos «solo código» del inventario (respaldo, calendario, archivo, fecha de gracia, «¿Qué es?» de Armá tu plan, salir sin guardar, conectar en la bienvenida).
- El recorrido con la regla puesta: no lo corrí.
- En la lámina de las confirmaciones, «Quitar Marchamo» la abre el código (en la 7.114 quitar un gasto del año no pregunta).
