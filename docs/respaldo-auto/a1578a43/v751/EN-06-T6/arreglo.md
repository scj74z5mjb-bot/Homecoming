# EN-06-T6 · el día de cobro en «Cambiar» abría el teclado decimal (v7.51)

**Hallazgo:** `docs/investigacion/2026-09-30/ingles/06-hojas-formularios.md`, T6. `shDebt()` pide `field('dDue',…,'inputmode="numeric"')`, pero `field()` escribía `inputmode="decimal"` antes del `extra`. Con dos atributos iguales el navegador se queda con el primero: `dDue` salía con `decimal`. Mismo campo en «Cambiar» y en deuda nueva desde Deudas (Armá tu plan no pasa por `field()` y ya estaba bien).

**Reproducido** con Playwright (Chromium 1194, es-CR y en-US, reloj fijo 2026-09-30): sin el parche `getAttribute('inputmode')` de `#dDue` = `decimal`.

**Arreglo mínimo** (`app/index.html`, `function field`, una sola edición, comentario `/* v7.51 · EN-06-T6 · … */`): si `extra` ya trae `inputmode=`, `field()` no pone el decimal. Los otros campos siguen con `decimal`. Sin texto nuevo, sin cambio visible, sin tocar el motor ni `debtSave` (sigue redondeando el día: `15,5` → 16). Sin lookbehind.

**Prueba nueva:** `pruebas/v751/en-06-t6.py` (APP y CHROME del entorno, assert, reloj fijo, JSON). En es-CR y en-US: «Cambiar» de una deuda → `dDue` numeric y un solo `inputmode`; `dBal`, `dApr`, `dMin`, `dIns` decimal; guardar con `15,5` deja `due=16`; deuda nueva → `dDue` numeric; sin errores de consola.

**Con y sin parche:** FALLA sin él (`dDue: decimal`, `nueva_dDue: decimal`) y PASA con él.

**Suite existente (leída):** v710 (errors_390/360/320 [], layout_problems []), campostest (a1–a14 sin assert fallido, a14 [16,16,true], errores_consola []), invariantes (i1–i8 true, I18N 779/779 ok, errors []), mathcheck (240 escenarios, 0 mismatches; 400 nuevos, 0), margenestest (5 tamaños × día/noche: fuera/anchos/dos vacíos, alturas 48, errores vacío).

**Parche:** `parche.diff` (2 archivos), hecho sobre `claude/dreamy-faraday-wt46rh` en 7e2ce8c (el worktree estaba en un commit viejo; lo moví a la rama antes de tocar nada). Falta subir el caché en `app/sw.js` cuando se junte la tanda v7.51 (regla 3; no lo hice para que los parches no choquen).

## Cómo llegué aquí
- Supuse que el arreglo va en `field()` y no en la llamada de `shDebt`: así cualquier `extra` futuro con `inputmode` gana, y la llamada ya decía lo correcto.
- Pesé más la medida en página (`getAttribute`) que la lectura del código; Chromium y Safari resuelven igual los atributos repetidos (el primero gana), pero el teclado real solo se ve en iPhone.
- Duda: no probé en iPhone; el hallazgo tampoco lo necesitaba porque el atributo es lo que decide el teclado.
- Sesgo: elegí la forma más chica (un ternario) en vez de reordenar los atributos, para que el cambio se lea solo.
