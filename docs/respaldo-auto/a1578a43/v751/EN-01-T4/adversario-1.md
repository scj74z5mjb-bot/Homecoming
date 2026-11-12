# EN-01-T4 · adversario 1 (segunda corrida) · veredicto: APROBADO

Parche: `parche.diff` (app/index.html, 2 líneas en `case 'theme'`; prueba nueva `pruebas/v751/en-01-t4.py`).
Worktree `wf_781f4aea-675-60`, en 9666926 (= `claude/dreamy-faraday-wt46rh` hoy). `git apply --check` limpio; `git apply` limpio. El diff que guardé (`adversario-1.diff`) es idéntico byte a byte a `parche.diff`: no cambié nada.
Logs y script de bordes: `adv60/`.

## 1. ¿Arregla el hallazgo? Sí
Hallazgo (`docs/investigacion/2026-09-30/ingles/01-bienvenida.md`, T4): aviso de pago > salario → tocar tema → `#onbErr` vacío con `onbWarned=true`.
- Sin parche (copia de la versión de antes en `app/_sin.html`, ya borrada; `APP=` y `SOLO=`): t4a `despues_tema: ''`, paso 4, campo «300000»; t4b `['', 2]`; t4c `['', 1, 'Tarjeta']`. Reproducido. t4d pasa sin parche (la hoja no se redibuja), como dice el arreglador.
- Con parche: es-CR y en-US con el aviso igual antes y después, paso 4, campo «300000», `al_escribir: ''`; t4b «Poné un monto mayor que cero.» paso 2; t4c «Falta cuánto debés.» + «Tarjeta», con «No la sé» marcada también; t4d `tapa: shade`, error y campo se quedan; `errores_consola: []`.

## 2. ¿Rompe algo alrededor? No (leí cada valor)
- onbtest: todo true; `errors_es []`, `errors_en []`, `underwater_errors []`.
- journey: `welcome_theme_x1`, `x2_fast`, `en_theme`, `reload_after_theme_still_welcome`, `typed_value_kept`, `wiz_form_kept`, `wiz_budget_kept "90000"` true/iguales; `toggle_failures []`, `errors []`.
- wiztest: `errors_390/360/320 []`, `layout_problems []` (los `false` son `unk` de las deudas de ejemplo).
- invariantes: i1–i8 true, `i6_leaks []`, I18N 779/779 ok, `errors: []`.
- mathcheck: 240 escenarios, 0 mismatches; 400 nuevos `{}`; `split_sum_bad 0`.

## 3. Reglas
- `grep -c '(?<'` en app/*.html: 0 en los cuatro.
- Edición única: `case 'theme':{const keep={};` aparece 1 vez.
- I18N: el diff toca solo las 2 líneas del `case 'theme'`; ninguna clave nueva ni cambiada. Sin texto visible nuevo.
- esc(): lo repuesto es texto de la app (`t()`), y vuelve por `textContent`. Los tres avisos siempre se ponen con `textContent` (revisé todas las asignaciones a `onbErr`, `wErr`, `syErr`), así que reponer con `textContent` no pierde formato.
- `sw.js` sigue en v7.50: correcto para un parche suelto; se sube en la tanda (regla 3).

## 4. Casos borde (`adv60/bordes.py`, con parche)
- a · 320×568, empezando de noche, tres toques rápidos del tema: el aviso igual en los tres, `scrollWidth 320`, borde derecho 300; el siguiente toque pasa al paso 5 (igual que si no hubiera tocado el tema). Sin errores.
- b · sin aviso en pantalla: el tema no inventa nada (`''`).
- d · cuatro pestañas, dos toques del tema en cada una: ancho 390 en todas, sin errores (con `kerr` vacío no hace nada).
- e · Armá tu plan con error → tema (se queda) → recargar: vuelve a Armá tu plan, el error ya no está. Igual que antes del parche (los avisos nunca se guardan); no es del parche.
- El otro teléfono: `#syErr` vive en una hoja que `render(true)` no redibuja; t4d lo mide. La guarda es inocua.

## Residuo (no rechaza; fuera del hallazgo)
- c · tema «automático» y el sistema cambia de día a noche con el aviso en pantalla: el listener de `matchMedia` (línea 2093, `applyTheme();render(true);`) no pasa por `kerr`. Medido: antes «Lo que pagás a deudas es más d…», después `''`, `onbWarned true`. Mismo síntoma, otro disparador (iPhone que cambia solo al atardecer, ventana de segundos). El hallazgo dice «tocar el tema» y el parche cubre eso. Lo coincido con la primera corrida. Propuesta para la tanda: sacar el guardar/reponer a una función y llamarla también desde ese listener. Sin texto nuevo.

## Cómo llegué aquí
- Supuse que la rama de hoy es la base; el worktree ya estaba ahí.
- Pesé más lo medido (JSON con y sin parche) que los dos informes anteriores; ya había una corrida mía y no la copié: volví a medir todo.
- Revisé algo que la primera corrida no miró: si algún aviso se pone con `innerHTML` (reponerlo con `textContent` le quitaría negritas). Ninguno; todos usan `textContent`.
- Duda: si el residuo del tema automático merece rechazo. No lo rechazo porque está fuera de lo que nombra el hallazgo y no hay regresión; sí lo dejo anotado con la medida.
- Sesgo posible: tener a la vista el informe anterior pudo empujarme a coincidir. Por eso rehíce los casos con otro script y otros datos (salario 2 000 contra pago 5 000, recarga en Armá tu plan, cada pestaña).
