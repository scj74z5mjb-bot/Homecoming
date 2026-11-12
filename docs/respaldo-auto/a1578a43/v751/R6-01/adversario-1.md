# R6-01 · adversario 1 · APROBADO

Parche: `parche.diff` del arreglador. Aplica limpio sobre `claude/dreamy-faraday-wt46rh` (7e2ce8c). Mi copia del diff: `adversario-1.diff` (es el mismo parche; no cambié nada).

Ojo con el worktree: venía en un commit viejo (`f4146a1`, no es la rama); ahí `git apply --check` falla. Sobre la rama real aplica sin ruido.

## 1 · ¿Arregla lo del hallazgo?
Sí. Sin el parche, `pruebas/v751/r6-01.py` falla en la primera aserción con `{'tema': 'Tema', 'ajustes': 'Ajustes', 'oscuro': False, 'lang': 'es-CR'}` (y en inglés seguían «Tema»/«Ajustes»). Con el parche pasa: bienvenida ES/EN, 4 pestañas en EN, tocar el tema cambia «Theme: Light» ↔ «Theme: Dark», recargar, Armá tu plan, vuelta a ES, Auto con sistema de noche → «Tema: Oscuro», `i18nCheck` 781/781, `errores_consola: []`.

## 2 · Pruebas existentes (valores leídos)
- `invariantes.py`: i1–i6, i8 `true`; `i6_leaks: []`; i18n es 781 / en 781, `ok: true`; undo ok; confirm cancel `still: 3`; tour con textos; `errors: []`.
- `onbtest.py`: todo `true`; `en_lang: "en"`; `errors_es`, `underwater_errors`, `errors_en`: `[]`.
- `journey.py`: `welcome_theme_x1/x2_fast`, `welcome_en_theme`, `reload_after_theme_still_welcome` `true`; `toggle_failures: []`; `errors: []`.
- `botonestest.py`: 16 combinaciones; `fuera` y `cortado` vacíos en todas; `columnas` solo las permitidas (assert pasó); ninguna lista de errores con contenido; exit 0.
- `mathcheck.py` no lo corrí: el parche no toca números (solo atributos aria y el diccionario); el arreglador lo reporta en 0 mismatches.

## 3 · Reglas
- Lookbehind: `grep -c '(?<' app/*.html` → 0 en los cuatro.
- Paridad: 781 = 781. Claves nuevas `aria_theme` y `aria_settings` en ES y EN, usando `{state}` con `th_light`/`th_dark` ya existentes (nada pegado a mano).
- `esc()`: no hay texto de usuario en juego.
- Ediciones: las 5 líneas tocadas (dos del diccionario, `renderOnb`, `render`, `renderWiz`) eran únicas. El diff I18N antes/después muestra solo las 2 claves nuevas por idioma; ningún texto existente cambió.
- Texto visible: ninguno. Lo único que cambia es el `aria-label` (solo lo oye el lector). En español pasa de «Tema» a «Tema: Claro/Oscuro», que es lo que pedía R10-05 («idealmente “Tema: claro”»). Si Wilmer prefiere que diga «Tema» a secas o «Tema: Auto», es un cambio de una expresión; no bloquea.
- Caché `sw.js` sigue en `homecoming-v7.50`: el arreglador lo dice y lo deja para quien junte v7.51. Hay que subirlo al cerrar.

## 4 · Casos borde (mi script `adv-bordes.py`, 320 px, sistema de noche)
- Bienvenida 320/noche con tema Auto: «Tema: Oscuro» / «Ajustes». Después de la bienvenida igual.
- Elegir tema en la hoja de Ajustes (Claro → Auto → Oscuro): el botón detrás cambia cada vez («Tema: Claro», «Tema: Oscuro», «Tema: Oscuro»); ícono sol/luna coincide con la etiqueta en los tres temas.
- Cambiar idioma con la hoja abierta: «Theme: Dark» / «Settings».
- Sin deudas (`S.debts=[]`): etiquetas bien, la vista se dibuja, sin errores.
- Datos de ejemplo (`loadDemo('base')`): bien.
- Restaurar archivo (mismo camino `S=Object.assign(sample(),d); render()`): vuelve a «Tema: Oscuro» / «Ajustes».
- El sistema pasa de día a noche con Auto (listener `matchMedia` → `render(true)`): «Tema: Claro» ↔ «Tema: Oscuro».
- Recargar a 320/noche: bien.
- Otro teléfono: los dos caminos del respaldo (`render(true)` en el pull, `render()` al conectar con código) pasan por `headLabels()`; no levanté el servidor porque el parche no toca `okShared` ni la fusión.
- Diseño: los dos botones del encabezado siguen de 44×44 y dentro de 320 px.
- Pre-existente, no del parche: con una hoja abierta el `#shade` tapa los botones del encabezado (no se puede tocar el tema hasta cerrar la hoja).

## Veredicto
Aprobado. No encontré forma de romperlo.

## Cómo llegué aquí
- Supuse que «sin cambio visible» se refiere a lo que se ve en pantalla; el `aria-label` en español sí cambia de «Tema» a «Tema: Claro», lo dejo dicho por si Wilmer lo considera texto que decide él.
- Pesé más reproducir el fallo sin el parche y leer los JSON de las pruebas que confiar en el exit 0.
- Dudas: VoiceOver real en iPhone no lo probé (solo Chromium).
- Sesgo posible: el arreglo es pequeño y limpio, y eso inclina a aprobar; por eso agregué los bordes de Ajustes con la hoja abierta y el cambio de sistema con Auto, que la prueba del arreglador no cubría.
