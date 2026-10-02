# EN-06-T6 · adversario 1 · APROBADO

Parche: `parche.diff`. Aplica limpio (`git apply --check` y `git apply` OK). El que guardé (`adversario-1.diff`) es idéntico byte a byte (`cmp`).

## 1. ¿Arregla el hallazgo?
Sí.
- Sin parche (`git checkout -- app/index.html`): `pruebas/v751/en-06-t6.py` falla con `dDue.inputmode = "decimal"` y `nueva_dDue = "decimal"`. El navegador tira el segundo `inputmode` (veces = 1 en el DOM). Hallazgo reproducido.
- Con parche: `dDue = numeric` en «Cambiar» y en deuda nueva, es-CR y en-US; `dMin`, `dBal`, `dApr`, `dIns` siguen `decimal`; guardar «15,5» sigue dando 16; sin errores de consola.
- Única llamada a `field()` con `extra`: `field('dDue',t('f_due'),d.due,'inputmode="numeric"')`. Ninguna otra cambia de comportamiento.
- `wDue` (Armá tu plan) no usa `field()` y ya era `numeric`.

## 2. ¿Rompe algo alrededor?
Corrí con parche y sin parche. Todas salen con código 0. Leí los valores y la salida es idéntica en ambas corridas (`diff` vacío):
invariantes.py (i1–i8 true, i18n 779/779 ok, errors []), v710.py (layout_problems [], errores 390/360/320 []), campostest.py (a14 [16,16,true], errores_consola []), margenestest.py (sin `fuera`/`dos`; dDue sigue de 48 px), botonestest.py (fuera/cortado vacíos), mathcheck.py (0 mismatches de 240 y de 400), v729test.py y wiztest.py (todos los errores en [] y layout_problems []).
Ojo: la primera corrida salió sin parche porque el segundo `git apply` falló entero (la prueba nueva ya existía). La repetí después de aplicar solo `app/index.html` (`grep -c EN-06-T6` = 1).

## 3. Reglas
- `grep -c '(?<' app/*.html` → 0 en los cuatro.
- Regla 4: la línea original `function field(id,label,val,extra=` aparece 1 vez en HEAD.
- I18N: el diff toca solo la línea 1537 (JS, fuera del diccionario). No hay texto visible nuevo ni cambiado. Paridad 779/779.
- `esc(val)` no se toca. `extra` sigue siendo un literal de código, no texto que escribe el usuario.
- No toca el motor ni `debtSave`. mathcheck pasa igual.

## 4. Casos borde (`adv1-borde.py`)
- 320 px de noche y 360 px de día; sin deudas (deuda nueva, valor 1) y con datos de ejemplo («Cambiar», valor 15): `inputmode` numeric, un solo atributo, campo dentro de pantalla (166–297 de 320) y de 48 px. Sin errores.
- Al recargar con la hoja abierta, la hoja se cierra (antes también). Al reabrirla sale el mismo HTML.
- El otro teléfono: no aplica. Es un atributo de la vista y no viaja en los datos.

## Lo que no es un fallo pero conviene saber
- Cuando `extra` trae `inputmode`, el HTML queda con dos espacios (`id="dDue"  value=`). No se ve.
- El parche no sube el caché de `app/sw.js`. Le toca al cierre de v7.51 (regla 3) y no a cada arreglo.
- `sPay` (día de pago en Ajustes) también es un día y sigue con teclado decimal. Está fuera del alcance de EN-06-T6. Cambiarlo es otro hallazgo.

## Cómo llegué aquí
Supuse que el atributo duplicado era la causa y lo comprobé corriendo la prueba sin el parche. Lo que más pesé fue la lista de llamadas a `field()`, porque el arreglo solo cambia algo donde `extra` existe. Duda: no lo probé en Safari del iPhone. Que el navegador se quede con el primer atributo repetido lo pide el estándar de HTML y Chromium lo cumple. Sesgo posible: el parche es tan pequeño que invita a aprobar. Por eso repetí la suite cuando vi que la primera corrida no tenía el parche.
