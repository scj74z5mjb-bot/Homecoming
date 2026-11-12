# R7-08 · adversario 1 · APROBADO

Parche: `parche.diff` (app/index.html, 6 líneas cambiadas en 5 lugares; prueba nueva `pruebas/v751/r7-08.py`). Mi copia idéntica: `adversario-1.diff`.
Base: `claude/dreamy-faraday-wt46rh` en `9666926` (v7.50). El worktree venía en un commit viejo (v7.16); lo puse en la rama antes de aplicar.

## Aplicación
- `git apply --check` y `git apply`: limpio. Solo toca `app/index.html` y agrega la prueba. `sw.js` sin tocar (lo bumpea el integrador de v7.51).
- Las 5 ediciones son hunks de contexto único (CSS `#sheet:focus`, el `<div id="sheet">`, la línea `let SH=…`, `openSheet`/`closeSheet`, el `keydown`). No hay edición ambigua.

## 1 · ¿Arregla el hallazgo?
Reproducido el caso original con la prueba nueva (`python v751/r7-08.py`, todo `true`, 0 errores de consola):
- abrir «Hasta que te paguen» con Enter: el foco entra a `#sheet`;
- Tab ×20: nunca cae en `.app` ni en `.tabs` (va hoja → BODY → hoja; el BODY es el ciclo del navegador, no el fondo);
- Escape cierra la hoja, `navLevels()===0`, foco de vuelta en `#untilCard`;
- cerrar tocando el fondo también devuelve el foco;
- Ajustes: foco termina en el campo; Escape devuelve el foco al botón `settings`;
- Escape con confirmación abierta responde «no» (`[askOpen,resultado]=[false,false]`);
- Escape cierra el recorrido; Escape sin nada abierto no toca `tab`.

## 2 · ¿Rompe algo alrededor?
Corrí 18 scripts de la lista de CLAUDE.md con el parche aplicado, leyendo cada valor (logs en `adv1-logs/`):
invariantes (8 invariantes true, i18n es=en=779 ok), journey, v727test (atrás con historial, 10 bloques `errors: []`), v729test (pila de hojas), botonestest, wiztest, v725test, hoytest, onbtest, nametest, campostest, v710, achtest, v734test, seguridadtest, synctest, margenestest, syncfix (hojas abiertas mientras llega lo del otro teléfono: todo true). Todos rc=0, ningún `errors` con contenido. Los `false` que aparecen son los esperados de cada prueba (okShared de datos malos, pólizas no mostradas en tarjetas, banner del plan ya ido).
Nota: Playwright hace clic en elementos inertes de fondo igual que antes porque la cortina ya los tapaba; ninguna prueba vieja dependía de tocar el fondo con hoja abierta.

## 3 · Reglas
- `grep -c '(?<' app/*.html` → 0 en los cuatro.
- Diccionario I18N: el diff no toca las líneas 383–1087; cero claves nuevas, cero textos cambiados. Paridad ES/EN: 779/779.
- `esc()`: el parche no mete texto de usuario en HTML (solo `innerHTML=html` que ya existía).
- Matemática: no toca números; no corrí mathcheck (no aplica).
- Visual: `#sheet:focus{outline:0}` medido → `outline none/0px` de día y de noche, 320 y 390 px. Nada que se vea cambia.

## 4 · Casos borde propios (`adv1-bordes.py`, `adv1-onb.py`; 320 px noche y 390 px día; 0 errores)
- Bienvenida: hoja «Ya uso Homecoming en otro teléfono» (`shSyncJoin()`; el botón solo sale con API https) → `.app` inerte; código malo da el error de siempre dentro de la hoja; Escape cierra, la bienvenida sigue en el paso 0, inert fuera; se avanza y se escribe el nombre («Ana», paso 2). Escape sin hoja no retrocede el paso.
- Confirmación desde la hoja (Ajustes): Escape cierra solo la confirmación, la hoja sigue abierta y el fondo sigue inerte; Escape otra vez cierra la hoja y limpia inert; las pestañas vuelven a responder.
- Pila: deuda → «Cambiar» (SH=1) → Escape vuelve a la hoja de la deuda (inert sigue true, como debe) → Escape cierra, foco en el botón `dhist` que la abrió.
- Armá tu plan paso 4, «¿Qué es?» → Escape cierra la hoja sin salir del paso; Escape otra vez no retrocede; la opción sigue tocable (`wiz.method='snowball'`).
- Recargar con Ajustes abierto: nada inerte después.
- Tema: el botón de tema queda inerte con hoja abierta (lo tapaba la cortina igual) y responde al cerrar (auto → dark).
- «Ya pagué» → confirmar (re-dibuja Hoy): hoja cerrada, inert fuera, foco en BODY porque el botón «pay» no tiene id (no es regresión; el comentario del parche ya dice «si tiene id»). Lo anoto, no lo rechazo.
- Abrir/cerrar 3 veces: `SHFOC` queda null, `SH=0`.
- `render()` con hoja abierta (lo del otro teléfono): la hoja sigue, inert sigue; al cerrar se limpia.
- Solo `closeSheet()` quita la clase `open` (grep); arrastrar, cortina, popstate, reset, syncJoin y restaurar pasan todos por ahí, así que no queda `.app` inerte huérfano.
- `inert` en Safari < 15.5: la propiedad no hace nada, no rompe.

## Observaciones menores (no bloquean)
- Tras cerrar una hoja cuyo opener se re-dibujó sin id, el foco cae en BODY (igual que en v7.50).
- Tab desde la hoja pasa por el BODY del documento antes de volver; no es trampa de foco completa, pero el fondo nunca recibe foco, que era el hallazgo.

## Cómo llegué aquí
Supuse que la base correcta era la rama `claude/dreamy-faraday-wt46rh`, no el commit viejo del worktree. Pesé más las pruebas de atrás/historial (v727, v729, syncfix) porque Escape pasa por `navBackOne` y `.app` inerte podía quedar pegado si algo cerrara la hoja por otro camino; verifiqué con grep que no existe ese otro camino. Dudas: no probé Safari real (inert y focus de un elemento con `visibility` en transición), solo Chromium. Sesgo posible: la prueba del arreglador era buena y pude haberme apoyado en ella; por eso escribí dos scripts propios con casos que él no cubría (bienvenida, pila, paso 4, recarga, noche a 320).
