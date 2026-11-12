# R7-03 · atrás con la hoja «Ya uso Homecoming en otro teléfono» en la bienvenida

**Estado:** listo. Sin cambio visible, sin textos nuevos, sin tocar I18N ni el motor.

## Qué pasaba
`navLevels()` salía temprano durante la bienvenida (`if(onb())return onbStep;`) y no contaba la hoja ni la confirmación. La hoja de «Ya uso Homecoming en otro teléfono» abría con `NAV.h=0` y `history.state.h=0`; atrás (gesto de borde, botón de Safari o de Android) sacaba de la app (`about:blank`). Reproducido con Playwright antes de tocar nada: `{"antes":{"sheet":true,"h":0,"state":0,"onb":0},"url_despues":"about:blank"}`.

## Arreglo (una línea, `app/index.html:1512`)
```
function navLevels(){if(onb())return onbStep+(sheetOpen()?1+SH.length:0)+(askOpen()?1:0);…} /* v7.51 · R7-03 · … */
```
Es el arreglo mínimo que propone R7.md. `navBackOne` ya sabía cerrar la hoja; solo faltaba que la bienvenida la contara. Cerrar la hoja sin atrás (arrastrando, X o al conectar) baja el historial en silencio por el camino que ya existía en `navSync`.

## Prueba nueva: `pruebas/v751/r7-03.py`
Convenciones de `campostest.py` (APP y CHROME del entorno, reloj fijo 2026-09-30 10:00 CR, assert, JSON). No levanta servidor: pone `window.HC_API` a un puerto al azar (20000–59999) solo para que salga el botón; nada toca la red.
1. Paso 0 → tocar el botón → `h=1,state=1` → atrás: misma URL, hoja cerrada, paso 0, `h=0`.
2. Abrir y cerrar con `closeSheet()`: `h=0,state=0` (no queda entrada de más).
3. Paso 1 con la hoja: `h=2` → atrás cierra la hoja y deja el paso 1 → atrás vuelve al paso 0.
4. Confirmación durante la bienvenida (hoy ninguna ruta real la abre; cubre el término `askOpen()` del arreglo): atrás la cancela con «no» y se queda.
5. Control fuera de la bienvenida: la misma hoja desde Ajustes se sigue cerrando con atrás.
- Sin parche (copia de HEAD en el scratchpad): falla en `('la hoja no creó su entrada en el historial', {'h': 0, 'state': 0, …})`.
- Con parche: pasa; `errores_consola: []`.

## Pruebas existentes (valores leídos, no solo el código de salida)
- `v727test.py`: todo `true`, `errors_*: []` (atrás con el historial, X baja el historial, historial no crece, recargar en la base).
- `onbtest.py`: todo `true`, `errors_es/en: []`.
- `synctest.py`: 40 claves `true`, `errors: []` (incluye `welcome_link` y `joined`).
- `journey.py`: todo `true`, `toggle_failures: []`, `errors: []`.
- `mathcheck.py`: `mismatches: 0`, `new_mismatches: {}`, `split_sum_bad: 0`.

## Notas para quien cierre v7.51
- No subí el caché en `app/sw.js`: en v7.50 se hizo una vez en el commit de cierre; si cada arreglo lo sube en paralelo, chocan.
- El spec no necesita texto nuevo: 6e7 A ya dice «una entrada por cada cosa abierta (hoja…)». Falta solo la nota de versión v7.51 que agrega el cierre.
- Observación, no cambio: desde Ajustes, «Tengo un código o una clave» reemplaza la hoja de Ajustes (no se apila; `h` queda en 1). Es de antes (`shSyncJoin` abre con `re=null`); no lo toqué.
- Truco de la prueba: `pg.evaluate("…ask(…).then(…)")` cuelga porque Playwright espera la promesa; va con `void`.

## Cómo llegué aquí
- **Supuse** que `history.back()` en Chromium representa el gesto de borde del iPhone y el botón de Safari (misma suposición que R7.md; no probé en Safari real).
- **Pesé más** hacer exactamente lo que el hallazgo propone y cubrirlo con una prueba que falle antes y pase después, que ampliar la cobertura a otras hojas de la bienvenida (no hay más: solo esta abre ahí).
- **Dudas:** incluí `askOpen()` aunque hoy ninguna confirmación se abre en la bienvenida; es un término más de la misma línea y evita el mismo fallo si mañana una ruta lo hace. Si se quiere lo estrictamente mínimo, se quita ese término y el caso 4 de la prueba.
- **Sesgos posibles:** el primer control lo escribí esperando apilado (h=2) y falló; revisé y era mi expectativa, no la app. Lo dejo dicho para que no se lea como regresión.
