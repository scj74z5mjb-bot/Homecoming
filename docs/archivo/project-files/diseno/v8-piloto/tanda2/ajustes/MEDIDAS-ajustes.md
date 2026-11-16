# Ajustes agrupado · tanda 2 (12–13 nov 2026)

Maqueta sobre la 7.114 servida en local (puerto 8127). No se tocó la app ni ningún archivo fuera de esta carpeta. Todo es Chromium: **no comprobado en iPhone ni en Safari.**

## Cambio del hilo de diseño (13 nov 00:31Z): el «Atrás» de abajo se queda

La pantalla «Datos de ejemplo» conserva el botón «Atrás» de abajo que tenía «Más» (además del «‹ Atrás» de la barra). Motivo: el spec dice que las hojas de Ajustes lo llevan al final (6l T4b), y Wil pidió ese mismo botón en otra hoja (6bj.4). `ajustes-agrupado.js` ya no lo quita; `permitido.json` pasa de 12 renglones a 10 (salen `txt: Atrás` y `toca: sheet-back | atrás`); la diferencia real que imprime `medir.js` pasa de 11 a 9. Donde este archivo dice que ese «Atrás» sale (lista de permitidos, toques, «qué se mueve», punto 5 de lo que habría que cambiar), ya no vale. La corrida nueva está en `datos/` y su salida en el scratchpad del hilo (`aj/medir-r2.log`). Capturas nuevas de esa pantalla: `segunda-atras.js`. Copias de antes del cambio: scratchpad `aj/*.antes`. También nuevo: `con-llave.js` (la versión agrupada con el dibujo de las llaves, solo captura).

## Qué hay en la carpeta

| Archivo | Para qué |
|---|---|
| `ajustes-estilo.css` | «Vidrio, solo estilo»: Ajustes como hoja oscura de pantalla completa, también de día; nombre #B5C6FF, valor crema; misma lista, mismo dibujo. Va sobre la maqueta final (la de `$HC_SCRATCH/ajustes/ver.js`). |
| `ajustes-agrupado.css` + `ajustes-agrupado.js` | «Vidrio, agrupado»: cuatro grupos, «Más» desaparece, sin el dibujo de las llaves. Se carga encima de `ajustes-estilo.css`. |
| `comun.js` | arnés: las tres versiones, los estados, abrir Ajustes y la segunda pantalla |
| `armar.js` | capturas de pantalla entera (`capturas/`, 228) y competencia (`datos/armar.json`) |
| `medir.js` + `permitido.json` + `rojo.py` | la prueba (sale con 1 si falla); `falla.css` para verla fallar |
| `toques.js` | cuántos toques desde Hoy, con clics reales (`datos/toques.json`) |
| `vuelta.js` | los grupos aguantan: volver de «Datos de ejemplo», cambiar tema e idioma, salir de Ajustes |
| `lado.js` | recortes «Antes · Vidrio, solo estilo · Vidrio, agrupado» con sus cajas (`lado/*.png` + `.json`) |

Nombres de capturas: `capturas/<app|estilo|agrupado>-<ancho>-<dia|noche>-<normal|largos|propios>-<ajustes|segunda>.png`. «segunda» es «Más» en app y estilo, y «Datos de ejemplo» en agrupado. Las de `lado/`: `antes-*`, `vidrio-solo-estilo-*`, `vidrio-agrupado-*`, a 440 y 320, día y noche, y `*-segunda`.

## La propuesta (agrupado), medida

- Rótulo de grupo 12/600, mayúscula por CSS, `.08em`, tinta suave #D3D6DF; 8 px hasta la primera fila. 32 px entre grupos. Sin cajas: filas con línea fina (la de la hoja oscura, `rgba(255,255,255,.16)`).
- Filas de 52 px o más (14 arriba y abajo), 17/500, nombre #B5C6FF, valor crema #F6F1E7, «›» #D3D6DF 20/400.
- «Tus datos»: su frase (15/20, tinta suave), tres filas de acción sin «›» (bajan un archivo o abren el selector: no llevan a otra pantalla), y «Borrar todo y empezar de cero» al final, separada 16 px, en #F47C7C (el rojo de noche del sistema).
- «Ayuda»: «Ver el recorrido otra vez» (sin «›», empieza el recorrido), «Datos de ejemplo ›» (abre la pantalla nueva), «Contanos ›» con su frase.
- Título «Ajustes» como el de las hojas de pantalla completa: 22/600 desde 390, 17/600 más angosto.
- Pantalla «Datos de ejemplo»: la misma hoja de pantalla completa de «Más» (la app la pinta con `shMore()`), con solo el título «Datos de ejemplo», su párrafo y los 7 ejemplos. La barra lleva «‹ Atrás».
- Alto de Ajustes (pantalla entera, ejemplo «base»): 440 → 7.114 956 (cabe en la ventana) · estilo 956 · agrupado **1327**. 320 → 876 · 745 · **1371**. Agrupado es más largo porque sube todo «Más» menos los ejemplos y las filas pasan de 44 a 52.

## Cómo está armada (y qué toques funcionan de verdad)

`ajustes-agrupado.js` mueve los `button.door` que pinta `vSettings()` (los mismos nodos, con su `data-action`). Lo de «Tus datos» y el recorrido sale del HTML que pinta `shMore()` en ese momento (se toma cambiando `openSheet` por un instante, sin abrir la hoja), así respeta `S.demo`, `SY` y `CAL`. Envuelve `shMore` para que abra la misma hoja sin el título «Más», sin «Tus datos» y sin el «Atrás» de abajo. Un `MutationObserver` vuelve a agrupar cada vez que la app pinta Ajustes (tema, idioma, volver de una hoja).

**Funcionan de verdad en la maqueta** (comprobado con clics reales, `toques.js` y `vuelta.js`): las 10 filas de dato, Moneda y Contanos abren su hoja; «Datos de ejemplo» abre la lista de 7; elegir un ejemplo lo carga (`S.demo` cambia); «Descargar respaldo» y «Exportar pagos (CSV)» bajan su archivo; «Restaurar un respaldo» abre el selector de archivo; «Ver el recorrido otra vez» empieza el recorrido; «Borrar todo» abre su confirmación; «‹ Atrás» de «Datos de ejemplo» vuelve a Ajustes agrupado; cambiar tema e idioma deja los grupos; «‹ Atrás» de Ajustes vuelve a Hoy.
**No probado:** confirmar el borrado (no se borró nada), restaurar con un archivo de verdad, «Tu respaldo» (`SW_RESPALDO` apagado en la beta) y «Dejar de recordarme» del calendario (`CAL`): esos dos, si existen, la maqueta los pone en «Tus datos», pero en el estado de prueba no salen.
**Ajustes como hoja** (cuando se abre desde Armá tu plan, `shSettings` con `openSheet`) **no se agrupa** en la maqueta: solo la pantalla `#view`.

## Pruebas

| Prueba | Resultado |
|---|---|
| `medir.js` (9 anchos × día y noche × normal y largos, más «propios» a 320 y 390 de día) | **38 de 38 casos pasan** (`datos/medir.json`, salida en `datos/medir-salida.txt`) |
| · no se pierde nada: estilo contra 7.114, lista vacía | 38 de 38 iguales |
| · no se pierde nada: agrupado contra 7.114, solo la lista exacta | 38 de 38: la diferencia real es exactamente la lista (11 renglones), con sus cuentas |
| · fuera, cortado o encimado (Ajustes entero y la segunda pantalla) | 0 en estilo y agrupado |
| · toques menores de 44 × 44 | 0 |
| · contraste de texto, peor píxel | agrupado **5,10:1** («Borrar todo», 320 día largos) · estilo 4,70:1 («Borrar todo» en «Más», 414 día) · 7.114 5,19:1 |
| · «Borrar todo», peor por versión | agrupado 5,10 · estilo 4,70 · 7.114 5,19 |
| · errores de consola | 0 |
| `medir.js` con `falla.css` (390 día) | **sale con 1**, 26 fallas (`datos/medir-falla-salida.txt`) |
| `toques.js` (390 día) | 17 de 17 funciones llegan y hacen lo mismo que en la 7.114, en las dos versiones |
| `vuelta.js` (390 día) | 5 de 5 pasos |
| `armar.js` | 114 de 114 casos con 0 fuera/cortado/encimado y 0 errores (228 capturas) |
| `lado.js` | 12 de 12, 0 errores |

**Lo que imprimió con `falla.css`** (las cuatro fallas, en estilo y en agrupado):
- fila escondida: `«txt: Ahorro al mes» falta 1 (no está en la lista)`, `«txt: ₡60,000» falta 1`, `«toca: set-f | ahorro al mes ₡60,000 ›» falta 1` (en estilo: `faltan: ["txt: ›","txt: Ahorro al mes","txt: ₡60,000","toca: set-f | ahorro al mes ₡60,000 ›"]`);
- fila corrida: `fuera: ["door wrapv 80→430","val 396→412","chev 424→430"]`;
- toque chico: `cur-sheet «Moneda ₡ ›» w 350 h 30`;
- rojo apagado: `agrupado-390-dia-normal-ajustes: contraste «Borrar todo y empezar de cero» 1.46:1 (mín 4.5)` y `estilo-…-segunda: 1.35:1`.
- Primera corrida de la falla: el rojo de agrupado NO falló (mi regla de `ajustes-agrupado.css` ganaba a la de `falla.css`). Se corrigió el selector de `falla.css` (no la prueba) y se volvió a correr: ahí falla.

**Lo que no es texto (3:1).** Lo único que no es texto en estas pantallas es la línea fina entre filas (el «›» y la ✓ son letras y se miden como texto). Medida: agrupado 1,63:1 · estilo 1,62:1 · 7.114 1,39:1. **No pasa 3:1 en ninguna versión, tampoco en la 7.114.** `medir.js` la mide y la imprime pero no la cuenta para la salida: es el filo de la hoja oscura que ya usan las hojas aprobadas y la línea no es lo único que dice dónde está una fila (el texto la nombra y el toque es toda la fila). Si el hilo de diseño quiere que cuente, es cambiar una línea; con la línea de hoy fallarían las tres versiones.

## «No se pierde nada»: la lista exacta de permitidos (agrupado)

Bolsa de (Ajustes + «Más») de la 7.114 contra (Ajustes agrupado + «Datos de ejemplo»). `medir.js` exige que la diferencia sea **exactamente** esta, con sus cuentas (`permitido.json`):

| Renglón | Cuenta | Por qué |
|---|---|---|
| `txt: Más` | −2 | sale la fila «Más» y el título «Más» de la pantalla |
| `txt: Ejemplos, archivos y recorrido` | −1 | sale la frase de la fila «Más» |
| `toca: more \| más ejemplos, archivos y recorrido ›` | −1 | la fila «Más» (`data-action=more`) cambia de nombre… |
| `toca: more \| datos de ejemplo ›` | +1 | …a «Datos de ejemplo ›»: misma fila, mismo `data-action` |
| `txt: Atrás` | −1 | sale el botón «Atrás» de abajo de «Más» (el «‹ Atrás» de la barra se queda) |
| `toca: sheet-back \| atrás` | −1 | el mismo botón, como cosa que se toca |
| `dibujo: img \| 85379-7j0fg9` (día) | −1 | el dibujo de las llaves sale de Ajustes |
| `dibujo: img \| 93699-i0xj83` (noche) | −1 | el mismo dibujo en su versión de noche (la app pinta otra imagen) |
| `txt: Tus números` | +1 | texto nuevo permitido |
| `txt: La app` | +1 | texto nuevo permitido |
| `txt: Ayuda` | +1 | texto nuevo permitido |
| `txt: Datos de ejemplo` | +1 | el título que ya existía se reusa como nombre de la fila; el título de la pantalla se queda (1 → 2) |

«Tus datos», su frase, los cinco botones de «Más» y los 7 ejemplos están en las dos bolsas con la misma cuenta. **¿«Datos de ejemplo» sale igual sin datos de ejemplo cargados?** No del todo: con datos propios la app cambia el párrafo a «Cargar un ejemplo reemplaza tus datos: antes tocá «Descargar respaldo», más abajo. …» y no pone ✓. La maqueta lo muestra igual que la 7.114 (mismo texto), pero **en agrupado «más abajo» ya no es cierto**: «Descargar respaldo» quedó en Ajustes, no debajo de los ejemplos. Ver «Dudas».

## Cuántos toques desde Hoy (medido, `toques.js`)

| Función | 7.114 | agrupado |
|---|---|---|
| Lo que te llega al mes · Día de pago · Horas a la semana · Lo básico · Ahorro al mes | 2 | 2 |
| Cómo te llamo · Idioma · Tema · Moneda | 2 | 2 |
| Contanos | 2 | 2 |
| Ver la lista de ejemplos («Más» / «Datos de ejemplo») | 2 | 2 |
| Cargar un ejemplo | 3 | 3 |
| Descargar respaldo | 3 | **2** |
| Exportar pagos (CSV) | 3 | **2** |
| Restaurar un respaldo | 3 | **2** |
| Ver el recorrido otra vez | 3 | **2** |
| Borrar todo y empezar de cero (hasta la confirmación) | 3 | **2** |
| «Atrás» de abajo de «Más» | 3 | ya no existe |

Toque 1 es siempre el engranaje. Ninguna función pide más toques; cinco piden uno menos.

## Competencia (a–e), pantalla entera, ejemplo «base», día (noche da lo mismo salvo b de «Más» en la 7.114: 5 de día, 6 de noche)

a tamaños · b rellenos · c negrita o acento · d acciones · e mayor ÷ siguiente.

| | Ajustes 440 | Ajustes 320 | 2.ª pantalla 440 | 2.ª pantalla 320 |
|---|---|---|---|---|
| 7.114 | 4 · 1 · 33 · 12 · 1,56 (34,4 «Ajustes» ÷ 22 «›») | 4 · 1 · 33 · 12 · 1,56 | «Más»: 3 · 5 · 11 · 14 · 1,29 | 3 · 5 · 11 · 14 · 1,29 |
| estilo | 5 · 1 · 12 · 12 · 1,10 (22 «Ajustes» ÷ 20 «›») | 4 · 1 · 12 · 12 · 1,18 (20 «›» ÷ 17 «Ajustes») | «Más»: 4 · 6 · 11 · 14 · 1,10 | 3 · 6 · 11 · 14 · 1,18 |
| agrupado | 6 · 0 · 21 · 17 · 1,10 | 5 · 0 · 21 · 17 · 1,18 | «Datos de ejemplo»: 4 · 1 · 3 · 8 · 1,10 | 3 · 1 · 3 · 8 · 1,18 |

- El relleno de la 7.114 y de estilo en Ajustes es el dibujo de las llaves; en agrupado no hay ninguno. En la 2.ª pantalla, los 5 botones suaves de «Más» (más la barra en la v8) contra solo la barra en «Datos de ejemplo».
- agrupado suma un tamaño, el 12 de los rótulos (el del sistema). c sube de 12 a 21 porque las cinco acciones de «Más» suben a Ajustes en #B5C6FF y se suman los 4 rótulos a 600. d sube de 12 a 17 por lo mismo; sumando las dos pantallas baja de 26 a 25.
- e: Ajustes es una lista y no tiene un dato que mande; lo más grande es el título (22) o, a 320, el «›» (20, viene de la base v8). Igual en estilo y agrupado.
- En la 7.114 el título «Ajustes» va a 34,4 (serif de la 7.114); en estilo y agrupado, a 22/17 como las hojas de pantalla completa.

## Qué se mueve (de dónde a dónde)

| Qué | 7.114 | agrupado |
|---|---|---|
| Lo que te llega al mes | Ajustes, fila 2 | Tus números, 1 |
| Día de pago | Ajustes, fila 5 | Tus números, 2 |
| Horas que trabajás a la semana | Ajustes, fila 3 | Tus números, 3 |
| Lo básico al mes | Ajustes, fila 4 | Tus números, 4 |
| Ahorro al mes | Ajustes, fila 6 | Tus números, 5 |
| Cómo te llamo | Ajustes, fila 1 | La app, 1 |
| Idioma · Tema · Moneda | Ajustes, filas 7–9 | La app, 2–4 |
| «Tus datos» (título) y su frase | «Más», a media hoja | Ajustes, rótulo del grupo «Tus datos» y su frase |
| Descargar respaldo · Exportar pagos (CSV) | «Más», dos botones lado a lado | Tus datos, filas 1–2 |
| Restaurar un respaldo | «Más», botón | Tus datos, fila 3 |
| Borrar todo y empezar de cero | «Más», lo último, después de «Atrás» | Tus datos, al final, separado |
| Ver el recorrido otra vez | «Más», botón | Ayuda, 1 |
| Datos de ejemplo (párrafo y 7 ejemplos) | «Más», arriba | pantalla «Datos de ejemplo», desde Ayuda, 2 |
| Fila «Más ›» | Ajustes, fila 10 | es la fila «Datos de ejemplo ›» (mismo `data-action=more`) |
| Contanos | Ajustes, fila 11 | Ayuda, 3 |
| «Atrás» de abajo de «Más» | «Más» | sale |
| Dibujo de las llaves | Ajustes, arriba a la derecha | sale |
| (si existen) «Tu respaldo» y «Dejar de recordarme» del calendario | Ajustes / «Más» | Tus datos (no se ven en el estado de prueba) |

## Qué habría que cambiar en la app de verdad (buscado en `$HC_SCRATCH/idx-nowebp.html` y `$HC_SCRATCH/w114/`; nada arreglado)

1. **Spec, antes que el código.** `docs/HOMECOMING-v7-SPEC.md` 6m.13 a (17 oct, P24, C26, «9 · C, cambiada por Wilmer»): «Ajustes queda con sus filas y "Más ›"», «Ajustes no pasa a una sola página». Esta propuesta revierte esa decisión de Wil; también 6m.13 b («Moneda» justo encima de «Más», Q15), 6m.13 c (`set_more_sub`), 6m.13 d («Contanos» debajo de «Más») y la regla 6l T4b / l. 1159 («Atrás» antes de «Borrar todo» en «Más»).
2. **Código.** `vSettings()` y `shSettings()` (las dos pintan las filas: la pantalla y la hoja que se abre desde Armá tu plan); `shMore()` (sin título «Más», sin «Tus datos», sin «Atrás»; mejor una función nueva para «Datos de ejemplo»); `PANT` trae `'more'`; `case 'more'` y `case 'sheet-back'` («Atrás» de «Más» y «Tu respaldo»); `openSheet` marca `set-sh` con `/^(settings|more|sync|cur|set:)/`; `door()` sirve para las filas pero las acciones de «Tus datos» hoy son `.btn.soft`.
3. **Textos (I18N, regla 7).** Tres claves nuevas en español y en inglés («Tus números», «La app», «Ayuda»: el inglés no existe). `set_more` y `set_more_sub` quedan sin uso. `set_demo_hint_own` dice «más abajo» y deja de ser cierto (ver Dudas).
4. **Recorrido.** Ningún paso de `TIPS` apunta a Ajustes ni a «Más» (los selectores son de las pestañas). «Ver el recorrido otra vez» hace `closeSheet(true)` y luego `startTour`: desde Ajustes sale de Ajustes y empieza en Hoy (comprobado en la maqueta).
5. **Atrás.** «‹ Atrás» de la barra de «Datos de ejemplo» (`full-back` = atrás del teléfono) vuelve a Ajustes (comprobado). El «Atrás» de abajo sale: 6l T4b y `pruebas/tui/u05.py` lo exigen.
6. **Pruebas que buscan «Más»** (`action=more`, `shMore`, `set_more`, `'more'`): 55 archivos en `w114/pruebas/`, entre ellos `journey.py`, `botonestest.py`, `margenestest.py`, `synctest.py`, `nametest.py`, `onbtest.py`, `achtest.py`, `tui/u01.py`, `tui/u03.py`, `tui/u05.py`, `lista6l/l30.py`, `v7112/u4_contanos.py`, `v7112/csv_pagos.py`, `v7113/igual7113.py`, `v7114/color.py`, `v764/q15.py` (Moneda encima de «Más»), `v764/textos_v763.json`, `v7662/k20-ajustes-fondo.py`, `v792/aj.py`. Lista completa con `grep -rln "action=more\|shMore\|set_more\|'more'\|\"more\"" pruebas/`.

## Arreglos de la base v8 que van en `ajustes-estilo.css` (no son de Ajustes, pero sin ellos «Más» no se lee en estilo)

- Botones suaves de «Más» y de las hojas de cada dato (`#sheet.set-sh .btn.soft`): de día quedaban #DBE5F1 con letra crema. Relleno del bloque de la hoja oscura (`rgba(255,255,255,.08)`).
- ✓ del ejemplo cargado: verde de día #285F55 sobre la hoja oscura, **1,76:1** → #A8D4C8 (verde de noche).
- «Borrar todo» en «Más»: rojo de día #B3261E, **1,89:1** → #F47C7C (como `vidrio-gasto-estados.css`).
- «Más» en estilo sigue mostrando dos títulos («Más» 22 y «Datos de ejemplo» 22, misma letra). No lo toqué: es de la base.

## Dudas

1. **«más abajo»** (`set_demo_hint_own`, solo con datos propios): en agrupado «Descargar respaldo» ya no está debajo de los ejemplos. Es un texto que habría que cambiar o la frase miente; no lo cambié (regla: ningún texto cambia). Decide Wil.
2. **Se revierte 6m.13 a** (Wil, 17 oct: «Ajustes queda con sus filas y "Más ›"»). Wil pidió el 12 nov reordenar; conviene que la tarjeta lo diga para que vote sabiendo que deshace lo del 17 oct. (Fecha corregida por el hilo de diseño el 13 nov: el 8 oct es la aj-2, que Wil descartó; spec 8f 9.)
3. Filas de 44 en estilo (como la imagen que vio Wil) y de 52 en agrupado: la diferencia de alto entre las dos versiones no es solo por los grupos.
4. Las tres acciones de «Tus datos» y «Ver el recorrido otra vez» van sin «›»: hacen algo en el acto. Si Wil las quiere como las otras filas, es una línea de CSS.
5. La línea entre filas no llega a 3:1 en ninguna versión (arriba).
6. Los tres rótulos nuevos no tienen inglés: con la app en inglés quedan en español (comprobado en `vuelta.js`).

No comprobado en iPhone ni en Safari. No comprobado: Ajustes como hoja (desde Armá tu plan), «Tu respaldo» y el calendario encendidos, confirmar el borrado, restaurar un archivo real, lector de pantalla.

## Cambio del hilo de diseño (13 nov 01:06Z): una raya menos sobre «Borrar todo»

`.aj-borrar` llevaba raya arriba y abajo, con 16 px de margen. Con la raya de abajo de «Restaurar un respaldo» se veían dos rayas con un hueco: parecía una fila vacía (hallazgo de la revisión de la página). Se quitó la raya de arriba. Ajustes agrupado a 440 px mide 1326 px (antes 1327). Copia de antes: scratchpad `aj/ajustes-agrupado.css.antes-raya`. Se volvieron a correr `toques.js` y `vuelta.js` (PASA, scratchpad `aj/toques-vuelta-r3.log`) y `medir.js` completo (scratchpad `aj/medir-r3.log`). Las capturas `agrupado-440-dia-normal`, `agrupado-440-noche-normal`, `agrupado-320-dia-normal` y `agrupado-440-dia-largos` son de después del cambio; las demás de `capturas/agrupado-*` son de antes.

Alto real de Ajustes en la 7.114 a 440 px: 751 px (`lado/antes-440-dia.json`; fin de `.set-scr` más 24). El «956» de arriba es el alto de la ventana, no el del contenido.

## Grupos que se abren (encargo del 13 nov, 01:59Z → 03:30Z)

Base: «agrupado» de arriba + `plegable.css` + `plegable.js`. Copias del ejemplo del hilo de diseño: `plegable.css.antes-encargo`, `plegable.js.antes-encargo`, `plegable-toque.js.antes-encargo`. No se tocó `ajustes-agrupado.css/js`, `comun.js` ni nada fuera de esta carpeta. Todo en Chromium: **no comprobado en iPhone ni en Safari; no comprobado en VoiceOver.**

### Qué cambió en la maqueta
| Qué | Antes (ejemplo) | Ahora |
|---|---|---|
| Al entrar a Ajustes | recordaba lo abierto mientras viviera la página | siempre solo «Tus números» abierto. Visita nueva = objeto `setScr` nuevo de la app (lo crea `shSettings` al entrar, lo pone en `null` al salir). Mientras dura la visita, lo abierto se respeta aunque la app vuelva a pintar Ajustes |
| Rótulos | los de `ajustes-agrupado.js`, solo español; «La app» | UN lugar, `ROT` arriba de `plegable.js`, en español e inglés: «Tus números / Preferencias / Ayuda», «Your numbers / Preferences / Help». «Tus datos» lo pone la app. Cambiar un nombre = una línea |
| Encabezado | `button` con `aria-expanded` en el h2 | igual + `id` y `aria-controls` hacia su cuerpo |
| Anillo de foco | el de Chromium | **visible nuevo, solo con teclado**: 2 px #B5C6FF (el índigo de la hoja oscura, ya existe), separado 2 px, radio 4. Con el dedo no se ve |
| Cerrar un grupo con la página deslizada hasta abajo | la página se achicaba, el navegador la subía y todo lo de arriba saltaba 108 px (hallado por `plegable-toque2.js`) | la pantalla guarda su alto al cerrar (`min-height`) y lo suelta solo a medida que la persona desliza hacia arriba. **Se ve:** queda espacio vacío abajo hasta que desliza hacia arriba o la app vuelve a pintar Ajustes |
| Reducir movimiento | sin animación | sigue sin animación; regla que apaga cualquier transición o animación en encabezado, flecha y cuerpo |

Nada más cambia de cómo se ve (mismos tamaños, colores, flecha, filas). Textos nuevos: solo los tres rótulos aprobados (con «Preferencias»).

### Pruebas (salidas en `datos/`)
| Prueba | Resultado | Vista fallar con |
|---|---|---|
| `plegable-medir.js`: 9 anchos × día y noche × normal, largos y propios = 54 casos; formas entrada, «Preferencias», «Tus datos», «Ayuda», ninguno y todos abiertos | **54 de 54**, 0 fallas (`plegable-medir-salida.txt`, `plegable-medir.json`; 02:33–02:54Z, con el `plegable.js` final) | `plegable-falla.css` (7 fallas a propósito), 390 día: **sale con 1, 24 fallas**: `6 elementos de un grupo cerrado se pintan`, `fuera ["ajCab-app 80→430"]`, `toque menor de 44 × 44 BUTTON «Ayuda» w 350 h 32`, no se pierde nada `faltan ["txt: ›","txt: Contanos","txt: ¿Algo no se entiende? Escribinos.","toca: fb-sheet | …"]`, `contraste «Tus números» 1.32:1`, `anillo … 0:1 (0 de 0 píxeles)`, `flecha de «Tus datos» cerrado 1.43:1 (0 de 168 píxeles a 3:1)` (`plegable-medir-falla-salida.txt`) |
| · forma de entrada 1000 y 0 elementos de un grupo cerrado pintados | 54 de 54 | arriba |
| · fuera, cortado, encimado (revisar5.js), en las 6 formas | 0 en 324 formas | arriba |
| · toques ≥ 44 × 44 (encabezados de 56 px) | 0 menores | arriba |
| · texto, peor píxel (contraste8.py), entrada y todo abierto | peor **7,32:1** («Contanos» #B5C6FF sobre #2C344D, 390 día largos) | arriba |
| · lo que no es texto (`plegable-graf.py`: píxeles que cambian con y sin la cosa) | flecha peor **7,81:1** (320 día largos); anillo de foco **8,27:1** | arriba |
| · no se pierde nada: todo abierto contra agrupado sin plegar (mismo estado, su 2.º rótulo pasado a «Preferencias») | 54 de 54. Diferencia: **ninguna en textos, campos y dibujos**; en toques solo los 4 encabezados (`toca: button | tus números`, `… | preferencias`, `… | tus datos`, `… | ayuda`), que son el botón nuevo de abrir y cerrar. El encargo pedía «ninguna»: esos 4 no se pueden evitar | arriba (Contanos) |
| `plegable-toques.js` (390 día, clics reales desde Hoy; en plegable el camino lo arma la prueba: si lo que hay que tocar está en un grupo cerrado, toca su encabezado) | **17 de 17 funciones** llegan y hacen lo mismo que en la 7.114 en las 3 versiones | `sordo.js` (encabezado sin manejador): sale con 1, 12 funciones `NO LLEGA · no se pudo tocar` (las 5 de «Tus números» sí llegan) |
| `plegable-toque2.js` (puntos 1–7 del encargo, clics y teclado) | **49 de 49** | ver abajo |
| `plegable-armar.js` (capturas) | 18 de 18, `capturas-plegable/` (36 archivos: ventana y alto completo) | — |

`plegable-toque2.js` visto fallar (cada uno en `datos/plegable-toque2-falla-*.txt`):
- punto 1, `recuerda.js` (no vuelve a la forma de entrada): `volver a entrar (today, después de salir con atras): NO · 0101`.
- punto 2, `reabre.js` (vuelve a la entrada cada vez que la app pinta): `Tema → Oscuro y volver: NO · {"forma":"1000",…}`.
- punto 3, `mueve.js` (al abrir cierra los otros y sube la página): `tocar «datos» (abrir): NO · encabezado 570→289, 37 elementos SE MOVIERON`; `sin-sostener.js` (el `plegable.js` de antes del arreglo del alto): `tocar «datos» (cerrar): NO · scrollY 108→0`.
- punto 4, `plegable-falla.css` + `ANIMA=1`: `Tab no entra en un grupo cerrado: NO`, `anillo de foco con teclado (estilo): NO`; con el ejemplo de antes (`plegable.js.antes-encargo`): `button dentro de h2 con aria-expanded y aria-controls que existe: NO`, `Tab llega a los 4 encabezados: NO` (2 de 12).
- punto 5, `sin-ingles.js`: `rótulos en inglés: NO · ["Tus números","Preferencias","Your data","Ayuda"]`.
- punto 6: la primera versión de la comprobación (pedía encabezados en la hoja) dio `NO · no se llega`; ver abajo por qué se cambió.
- punto 7, `ANIMA=1` (animación de 400 ms): `sin «reducir movimiento»: ninguna animación ni transición de más de 200 ms: NO`.

### Los 7 comportamientos (lo que dio `plegable-toque2.js`)
1. Entrar desde Hoy, Deudas, Tu plata y Progreso: 1000. Abrir «Preferencias» y «Ayuda», cerrar «Tus números», salir con «‹ Atrás», con el logo y con el atrás del navegador, volver: 1000 las tres veces.
2. Con 1101 abierto, se queda 1101 al volver de Tema (con y sin cambiar a Oscuro), de Idioma (→ English y → Español), Moneda, Día de pago, «Datos de ejemplo» (‹ Atrás de la barra y «Atrás» de abajo). El botón de tema de arriba **no se ve dentro de Ajustes** (base v8 / `body.set-mode`), así que el cambio de tema «de afuera» se probó llamando a la app (`S.theme`, `applyTheme`, `render`) sin salir: 1101.
3. Tocar abre o cierra solo ese grupo; scrollY y el encabezado no se mueven; los elementos de arriba quedan quietos (6 casos, también cerrando «Tus datos» con la página deslizada).
4. Árbol de accesibilidad de Chromium (`datos/plegable-arbol-accesibilidad.txt`): `heading "Tus números" [level=2]` → `button "Tus números" [expanded]`; los otros tres `button "…"` sin `[expanded]` (cerrado). Lo de un grupo cerrado no está en el árbol («Moneda» no aparece). Lo que diría un lector: «Tus números, botón, expandido, encabezado nivel 2» — **deducido del árbol de Chromium, no comprobado en VoiceOver**. Tab: ‹ Atrás → Tus números → 5 filas → Preferencias → Tus datos → Ayuda. Enter abre, Espacio cierra y abre, la página no se desliza con Espacio.
5. En inglés: «Your numbers», «Preferences», «Your data», «Help»; ningún rótulo en español.
6. **Ajustes desde Armá tu plan no se alcanza en la 7.114**: con el botón real «Revisar mi plan paso a paso» de Deudas, dentro de Armá tu plan el engranaje no se ve (ni en la 7.114 ni en la maqueta). El código de la hoja (`shSettings` con `openSheet`) existe para `onb() || wiz`, pero no hay botón que llegue. La comprobación quedó: «se alcanza igual que la 7.114; si se alcanza, trae los grupos». **La maqueta no agrupa ni pliega esa hoja**: si algún día se alcanza, saldría la lista plana con «Más».
7. Con `prefers-reduced-motion`: 0 animaciones, 0 transiciones. Sin él: 0 animaciones; 4 transiciones de 150 ms de la app en los botones de «Tus datos» (`transform`, el apretón de `.btn`), no son de la maqueta.

### Toques desde Hoy (medido, `plegable-toques.js`)
| Fila de la tabla que vio Wil | a mano (7.114 / agrupado / solo «Tus números» abierto) | medido |
|---|---|---|
| Los 5 de «Tus números» | 2/2/2 | 2/2/2 |
| Los 4 de «La app» (ahora «Preferencias») | 2/2/3 | 2/2/3 |
| Respaldo, exportar, restaurar y borrar | 3/2/3 | 3/2/3 |
| Ver el recorrido otra vez | 3/2/3 | 3/2/3 |
| «Datos de ejemplo», «Contanos» | 2/2/3 | 2/2/3 |
| Cargar un ejemplo | 3/3/4 | 3/3/4 |

**Ninguna cuenta a mano está mal.** Las columnas «Todo cerrado» de la página no se midieron (no es la forma elegida).

### Alto de Ajustes en la forma de entrada (fin de `.set-scr` + 24; `plegable-medir.json`)
| Ancho | 320 | 360 | 375 | 390–440 |
|---|---|---|---|---|
| Alto | 752 (ventana 568: **hay que deslizar**) | 704 (728 con ₡1,116,220,000) | 704 | 708 |
| Cabe | no | sí (780) | sí (812) | sí (844–956) |

Mismo alto de día y de noche, y con datos propios. La página que vio Wil decía 684 a 440: es el mismo fin sin los 24 de abajo.

### Defectos y hallazgos
1. **Cerrar con la página deslizada hacia abajo hacía saltar la pantalla** (108 px a 390). Arreglado con el alto guardado; a cambio queda espacio vacío abajo hasta deslizar hacia arriba. Decide el hilo si se acepta o se prefiere otra cosa.
2. **A 320 × 568 los otros tres grupos quedan debajo del borde** (captura `plegable-entrada-320-dia.png`): se ve la raya de arriba de «Preferencias» y nada más. Quien no deslice no sabe que hay más.
3. El botón de tema de arriba no se ve en Ajustes (es así en la base, no lo cambia esta maqueta).
4. Ajustes como hoja (Armá tu plan / bienvenida): no se alcanza hoy; la maqueta no la cubre.
5. El anillo de foco es visible nuevo (solo teclado). Si el hilo no lo quiere, quedaría el de Chromium, que no se midió.
6. «no se pierde nada» no puede dar «ninguna diferencia»: los 4 encabezados son toques nuevos.
7. Igual que en agrupado: «más abajo» de `set_demo_hint_own` sigue sin ser cierto; la línea entre filas sigue debajo de 3:1 (no se volvió a medir aquí).

### Qué habría que cambiar en la app de verdad (buscado en `$HC_SCRATCH/idx-nowebp.html` y `w114/`; nada arreglado)
1. **Spec.** `docs/HOMECOMING-v7-SPEC.md` l. 1370+ «8f» punto 9 (Wilmer, 17 oct: «escojamos la que tiene, la que dice más…»), y 6m.13 a–d (l. 2312–2319: «Ajustes queda con sus filas y "Más ›"», Moneda encima de «Más», `set_more_sub`, «Contanos» debajo de «Más»). Hay que escribir antes la regla nueva: grupos, forma de entrada (solo «Tus números»), que no se recuerda entre visitas, que sí se recuerda dentro de la visita, accesibilidad del encabezado, sin animación.
2. **I18N (regla 7).** Tres claves nuevas en los dos idiomas: «Tus números / Your numbers», «Preferencias / Preferences», «Ayuda / Help». «Tus datos» ya existe. `set_more` (l. 1344 es, 1764 en) y `set_more_sub` quedan sin uso.
3. **Código.** `vSettings()` (l. 4104) y `shSettings()` (l. 4107–4110: las dos pintan la lista; la hoja también tendría que agruparse o decidirse que no hace falta, porque hoy no se alcanza); `shMore()` (l. ~4169); el estado de los grupos tendría que vivir junto a `setScr` (l. 4103) para que «visita nueva» sea la misma regla; `setClose()` y `startTour()` ponen `setScr=null` (bien: eso ya resetea).
4. **Recorrido.** Ningún paso de `TIPS` (l. 2947) apunta a una fila de Ajustes; nada queda escondido por los grupos.
5. **Atrás.** El atrás del teléfono / «‹ Atrás» sale de Ajustes (no cierra un grupo); probado que al volver la forma es la de entrada. Abrir un grupo no deja entrada en el historial; si se quisiera que atrás cierre un grupo, sería regla nueva.
6. **Pruebas de la app que tocan filas que ahora entrarían cerradas** (`set-f` con `name/lang/theme`, `cur-sheet`, `fb-sheet`, `more`): **44 archivos** en `w114/pruebas/` (regex `data-k="?'?(name|lang|theme)|cur-sheet|fb-sheet|action=more|action="more"|'more'`), entre ellos `journey.py`, `nametest.py`, `achtest.py`, `cambiartest.py`, `iniciotest.py`, `qtest.py`, `v7109tour.py`, `lista6l/l21.py`, `l30.py`, `v751/r6-01.py`, `r7-04.py`, `r7-08.py`, `r10-06.py`, `en-03-t1.py`, `v7112/u4_contanos.py`, `csv_pagos.py`, `v7113/igual7113.py`, `v764/_v764.py`, `v792/aj.py`. Además 8 que miran `set-rows`/`set-scr` (`margenestest.py`, `qtest.py`, `v7662/k20-ajustes-fondo.py`, `v786/sin_dibujo.py`, `v7831/logros_raya.py`, `lista6l/_comun.py`, `v7112/igual7111.py`, `u4_contanos.py`). Con Playwright, tocar una fila escondida espera y falla: hay que abrir su grupo antes.

### Archivos nuevos
`plegable-comun.js` (arnés), `plegable-medir.js`, `plegable-graf.py` (3:1 de lo que no es texto), `plegable-falla.css`, `plegable-toques.js`, `plegable-toque2.js`, `plegable-armar.js`, `capturas-plegable/`, `tmp-pleg-falla-js/` (copias de `plegable.js` con una falla cada una: `recuerda`, `reabre`, `mueve`, `sin-sostener`, `sordo`, `sin-ingles`), `tmp-pleg/` y `tmp-pleg-falla/` (capturas de contraste). `plegable-toque.js` (el del hilo) no se cambió y no se volvió a correr: espera la forma «todo cerrado» de antes.

No comprobado en iPhone ni en Safari. No comprobado en VoiceOver. No comprobado: Ajustes como hoja (no se alcanza), el anillo de Chromium por defecto, «Tu respaldo» y el calendario encendidos, la línea entre filas.
