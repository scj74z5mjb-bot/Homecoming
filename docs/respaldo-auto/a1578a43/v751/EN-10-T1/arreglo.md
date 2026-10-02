# EN-10-T1 · una hoja abre con el scroll de la anterior

Hallazgo: `docs/investigacion/2026-09-30/ingles/10-diseno-320-noche.md`, T1 (media, confirmado).

## Reproducido
320×568, datos de ejemplo, reloj fijo 2026-09-30 10:00. Ajustes bajado al fondo (scrollTop 2003 ES / 1946 EN), cerrar tocando afuera, abrir «Hasta que te paguen»: la hoja abre en scrollTop 199 (ES) y el título queda en y=−85. Ajustes al fondo → «Debés en total» sin cerrar: 306 / −192. Igual que en el hallazgo.

## Arreglo (una línea, sin cambio visible)
`app/index.html`, `openSheet()`: después de poner el HTML en `#sheetBody`, `$('sheet').scrollTop=0`, con el comentario `/* v7.51 · EN-10-T1 · … */`. Es lo que `shHist` ya hacía por su cuenta. Como va antes del `setTimeout` que enfoca el campo, «Cambiar» al campo exacto (v7.29) sigue bajando hasta el campo (control en la prueba: scrollTop 431 ES / 391 EN con el foco en `sPay`).

No toqué `app/sw.js`: si cada arreglador de v7.51 sube el caché, los parches chocan. Subirlo una vez a `homecoming-v7.51` al armar el commit (regla 3).

## Prueba nueva
`pruebas/v751/en-10-t1.py` (APP y CHROME del entorno, assert, reloj fijo, JSON). Sin el parche falla en la línea 49 con scroll 199 / título −85; con el parche pasa: scroll 0, título en y=114, en ES y EN, cero errores de consola.

## Pruebas existentes (leídas, no solo el código de salida)
- `v729test.py`: 0 falsos, listas de errores vacías.
- `v727test.py`: 0 falsos, `errors_safety: []`.
- `v710.py`: `layout_problems: []`, `errors_320/360/390: []`; los `false` son los de póliza en tarjetas (esperados).
- `journey.py`: `toggle_failures: []`, `errors: []`.
- `botonestest.py`: ningún `fuera` ni `cortado`, errores vacíos en 320/360/390 día y noche.
- `mathcheck.py`: 240 escenarios, 0 mismatches; 400 nuevos, 0.

## Cómo llegué aquí
Supuse que reiniciar el scroll también al volver a una hoja desde otra (historial) es correcto: el spec 6e8 dice que se vuelve a la hoja, no a su posición de scroll, y `shHist` ya lo hacía. Pesé más no romper «Cambiar al campo exacto»; por eso el control. Duda: en iPhone real el `scrollTop=0` antes de `classList.add('open')` debería comportarse igual que en Chromium, pero no lo probé en Safari. El worktree arrancó en v7.16; lo moví a la rama destino antes de tocar nada, y la rama avanzó (solo docs) mientras corría; el parche aplica limpio sobre 7e2ce8c.
