# F2 · R7-08: el foco no vuelve después de GUARDAR una hoja

**Veredicto: confirmado (en Chromium, con teclado).** No es regresión de v7.51: en v7.50 el foco también caía en `<body>` al guardar (v7.50 no devolvía el foco nunca). R7-08 lo arregló solo para cerrar sin guardar (X, Escape, tocar el fondo, arrastrar, atrás) y para Ajustes (el botón está en el encabezado, que no se vuelve a dibujar).

Worktree: `/home/user/Homecoming/.claude/worktrees/wf_9fce0d22-9d9-2`, `git checkout --detach 67d7f8b`. Sin commits.

## 1 · Código (67d7f8b, app/index.html)
- `openSheet` (l. 1518): `if(!sheetOpen())SHFOC=document.activeElement;`
- `closeSheet` (l. 1519): `const fb=SHFOC&&SHFOC.isConnected?SHFOC:(SHFOC&&SHFOC.id?$(SHFOC.id):null);…fb.focus({preventScroll:true})`
- Quien guarda llama `closeSheet()` y **después** `render(true)` (`budget-save`, `ess-save`, `fund-save`, `yearly-save`, `debtSave`, `debtRemove`, `yearly-remove`; `payConfirm` lo hace 260 ms después con `transition(()=>render(true))`). `render` hace `v.innerHTML=…`: el botón al que se le acaba de dar el foco desaparece y el foco cae en `<body>`.
- El respaldo por id solo sirve si el render pasó **antes** del cierre y el botón tiene `id` (solo `#untilCard`). Las filas de Deudas (`data-action=dhist`) no tienen id.
- Introducido en `f31bfc5` («Arreglo: con teclado, la hoja guarda el foco…», R7-08). Su prueba `pruebas/v751/r7-08.py` solo cubre cerrar con Escape/fondo y Ajustes; ningún Guardar.

## 2 · Reproducción (`repro.py`, Chromium 1194, 390×844, reloj fijo 2026-09-30, `loadDemo('base')`)
Enter sobre el botón que abre, Enter sobre Guardar. `foco_final` después de 500–900 ms:

| caso | v7.50 (9666926) | v7.51 (67d7f8b) | v7.51 justo al cerrar |
|---|---|---|---|
| Escape en «Hasta que te paguen» (control) | hoja no cierra | `untilCard` | `untilCard` (sigue en página) |
| «Ya pagué» → Confirmar | BODY | **BODY** | `pay` (ya no está en la página) |
| «Cambiar mi pago» → Guardar | BODY | **BODY** | `budget` (ya no está) |
| Lo básico → Guardar | BODY | **BODY** | `ess` (ya no está) |
| Hasta que te paguen → Cambiar lo básico → Guardar → Escape | BODY (Escape no cierra) | `untilCard` (por id) | `untilCard` |
| Fila de deuda (`dhist`) → Cambiar → Guardar → Escape | BODY (Escape no cierra) | **BODY** | `#sheet` (sin id: no encuentra) |
| Agregar deuda → Guardar | BODY | **BODY** | `edit` (ya no está) |
| Ajustes → Guardar (control) | BODY | `settings` | `settings` |

Cero errores de consola en ambas. Salidas: `repro_v750.out`, `repro_v751.out`.

Lo de Safari («SHFOC ya es body al abrir porque los botones no toman el foco al tocar»): cierto para quien toca con el dedo (WebKit no enfoca `<button>` al hacer clic o tocar), pero ahí no hay foco de teclado que perder. Con teclado en Safari (Tab o Acceso total con teclado) el botón sí toma el foco y pasa lo mismo que en Chromium. Con VoiceOver en iPhone, si `document.activeElement` sigue al cursor de VoiceOver no lo pude verificar: el contenedor no tiene WebKit. Esa parte queda como plausible.

## 3 · Arreglo (sin cambio visible, sin textos nuevos) — `parche.diff`
- `focKey(el)`: al abrir, guarda cómo reconocer al que abrió: el elemento, la pestaña, su `id` o sus `data-action/id/k/f/m/p` (con su posición entre los iguales) y su posición entre los botones visibles de `#view`.
- `focTwin(k)`: si el elemento sigue en la página, él; si no (y la pestaña es la misma), su gemelo; si ya no existe (la deuda quedó pagada este mes), lo que quedó en su lugar. Nunca un campo (`input/select/textarea`), para no abrir el teclado. No busca dentro de la hoja, la confirmación ni el recorrido.
- `closeSheet`: usa `focTwin(SHFOC)` (cubre el render antes del cierre, con o sin id) y anota en `SHRET` a quién le dio el foco.
- `render`: si el foco sigue en `SHRET`, después de `v.innerHTML=…` lo pasa al gemelo (`preventScroll`). Se usa una sola vez; un render que no viene de cerrar una hoja no toca el foco.
- 8 líneas agregadas, 4 cambiadas. Sin `(?<`, sin texto de usuario en HTML, sin I18N nuevo. No toqué `sw.js` (el caché lo sube quien cierre la versión).

## 4 · Prueba (`prueba.py`)
Teclado, mouse y dedo (`has_touch`), siete casos (cambiar mi pago, lo básico, poner en el ahorro, gasto del año nuevo, Ya pagué, deuda → Cambiar → Guardar → Escape, Hasta que te paguen → lo básico → Guardar → Escape), más Escape solo y un render sin hoja.
- **HEAD (67d7f8b): falla** (exit 1), 6 fallas: `cambiar_mi_pago`, `lo_basico`, `ahorro_poner`, `gasto_del_ano_nuevo`, `ya_pague`, `deuda_cambiar_guardar_cerrar` → «el foco cayó en BODY».
- **v7.50: falla** (exit 1), las mismas 6 más las dos de Escape (en v7.50 Escape no cerraba).
- **Con el parche: pasa** (exit 0). Teclado: el foco vuelve al mismo botón (`budget`, `ess`, `fund/add`, `yearly`, `dhist/d1`, `untilCard`); después de «Ya pagué» (el botón ya no existe) va a la tarjeta «Hasta que te paguen», lo que quedó en su lugar. Mouse y dedo: `:focus-visible` = false en todos (ningún anillo nuevo), `scrollY` igual antes y después, cero errores de consola. Render sin hoja: el foco sigue en BODY, como antes.

## 5 · Suites con el parche
Corridas con `correr.sh` (salidas en `suite/`). Las mismas pruebas contra una copia de HEAD sin parche (`base/`, salidas en `suite_base/`) y comparadas con `comparar.py`, que quita rutas y tiempos:

| prueba | exit con parche | salida contra HEAD |
|---|---|---|
| invariantes.py | 0 | igual (i1–i8 true, I18N 784/784, errors []) |
| v751/r7-08.py, r7-06.py | 0 | igual |
| v751/r7-03, r10-04, en-10-t1, r4-03 | 0 | (no corridas en base) sin fallas, errores [] |
| v729test.py (88 true) | 0 | igual |
| v727test.py, hoytest.py, journey.py | 0 | igual |
| v751test.py (38 ok) | 0 | igual salvo etag y bytes de index.html (+1626 bytes del parche; R9 los mide) |
| syncfix.py, v734test.py, v710.py, campostest.py | 0 | igual |
| botonestest.py, wiztest.py, nametest.py | 0 | igual |
| seguridadtest.py | 0 | igual salvo el código de conexión al azar («46C…»/«6JP…») |

La primera corrida de seguridadtest en base falló al levantar el servidor (las dos copias lo levantaron al mismo tiempo); sola pasó. No corrí mathcheck ni las de arte o presupuesto: el parche no toca el motor, el arte ni `presupuesto.html`.

## Cómo llegué aquí
- Supuse que «arreglado» significa que el foco termina en el botón que abrió la hoja o, si desapareció, en algo cercano de la misma pantalla (lo que pide la guía de diálogos de WAI-ARIA), no en `<body>`.
- Pesé más no cambiar nada para quien toca con el dedo: en iPhone el código ni corre (el botón no toma el foco); en Chromium con mouse y dedo lo medí (`:focus-visible` apagado, página quieta).
- Primero hice un arreglo solo dentro de `render` (gemelo después de Guardar). La prueba mostró dos huecos: «Ya pagué» (el botón desaparece) y la fila de deuda (render antes del cierre, sin id). Por eso quedó `focKey/focTwin` en los dos lugares.
- Dudas: el lugar de respaldo después de «Ya pagué» (la tarjeta «Hasta que te paguen») es «lo que quedó en esa posición», no algo pensado. Es razonable, pero Wilmer o quien use teclado podría preferir otro. VoiceOver en iPhone sin probar.
- Sesgo: solo datos de ejemplo `base` y Chromium.
