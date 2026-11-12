# R10-08 · adversario 1 · APROBADO

Parche: `parche.diff` (igual byte a byte, salvo las líneas `index`, al que guardé en `parche-adversario-1.diff`).
Rama: aplica limpio sobre `claude/dreamy-faraday-wt46rh` (9666926). Ojo: el worktree venía en f4146a1 («Add files via upload»), ahí NO aplica; lo moví a la rama meta antes de probar.

## 1 · ¿Arregla lo que dice el hallazgo?
Sí. R10.md pide exactamente `behavior: matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth'` en el `scrollIntoView` del `case 'tab'`; es lo que hace el parche, en una sola línea (2010), con la misma forma que ya usan `transition()`, `slotRoll()` y `jarBurst()`.
- `pruebas/v751/r10-08.py` con la app de la rama (sin parche): `AssertionError: ('con reducir movimiento el desplazamiento sigue suave', [[yearlyCard smooth],[payList smooth]])`.
- Con el parche: `reducir` → `yearlyCard: auto`, `payList: auto`; `normal` → `smooth` las dos; `errores: []`; `OK r10-08`.

## 2 · ¿Rompe algo alrededor?
Corrí 4 scripts de CLAUDE.md con el parche, leí cada valor:
- `hoytest.py`: todo `true`, todas las listas `errors_*` vacías (Hoy, recorrido, Armá tu plan, demo, chanchito).
- `v727test.py`: todo `true`, `errors_fixes` y `errors_safety` vacíos (recibo «Hasta que te paguen», atrás con historial, paso 4).
- `invariantes.py`: i1–i8 `true`, i18n es 779 / en 779 `ok: true`, `errors: []`. El único `False` es `tour.hidden`, que es lo esperado.
- `mathcheck.py`: 240 escenarios, 0 diferencias; 400 nuevos, `{}`; `split_sum_bad: 0`.

## 3 · Reglas
- `grep -c '(?<' app/*.html` → 0 en los cuatro.
- Diccionario I18N (líneas 383–1087) antes y después: idéntico (`diff` vacío). Ningún texto nuevo ni cambiado. El único cambio en index.html fuera de WEBP es la línea 2010.
- Regla 4: `case 'tab':` aparece una vez; `R10-08` una vez.
- Regla 6: no entra texto de usuario.
- Caché: `homecoming-v7.51` en sw.js; index.html no referencia el nombre del caché.
- No toca la matemática.

## 4 · Casos borde que probé (script propio `bordes.py` y `agui.py`, ningún error de consola)
- 320×568, noche, inglés, reducir, **recargar** antes de tocar, ejemplo `house`: tocar «Gastos del año» en el recibo → `auto`, pestaña `savings`, hoja cerrada, `#yearlyCard` queda a la vista (top 11, bottom 556 de 568). La misma fila desde la lista de Tu plata → `auto`, misma posición.
- Sin deudas (`S.debts=[]`) con un gasto del año, 360 px, reducir: el recibo sigue mostrando la fila, `auto`, tarjeta a la vista.
- «Aguinaldo» en próximos pasos (reloj 10 de noviembre; `mo` es 0-based, por eso con octubre no sale): reducir → `auto`, normal → `smooth`, misma posición final (top 643 de 844) en los dos.
- Control sin reducir, noche, 320: sigue `smooth` y llega al centro.
- El otro teléfono / datos de ejemplo: el cambio no toca estado ni respaldo; `loadDemo` ya está cubierto arriba. `matchMedia` se evalúa en cada toque, así que un cambio del ajuste del sistema se respeta sin recargar.

## Nada que objetar
No encontré forma de romperlo: una línea, mismo patrón que el resto de la app, sin texto, sin diseño, sin números. La prueba nueva falla sin el parche y pasa con él.

## Cómo llegué aquí
- Supuse que el worktree debía estar sobre `claude/dreamy-faraday-wt46rh` (el parche no aplica sobre f4146a1); lo moví con una rama local nueva, sin push ni stash.
- Pesé más la reproducción directa (espía de `scrollIntoView` con y sin parche) que las suites, porque el cambio es de una línea y las suites no miran `behavior`.
- Duda: no medí el movimiento píxel a píxel con reduce (Chromium con `auto` salta de una vez; en Safari iOS, `auto` respeta `scroll-behavior` del CSS, que aquí no se define en `html`, así que también salta). Queda `wizErr` (línea 1613) sin `behavior`, que ya es instantáneo por defecto.
- El nombre del caché puede chocar si otro arreglo de v7.51 ya lo subió; es un conflicto trivial, no un defecto del parche.
