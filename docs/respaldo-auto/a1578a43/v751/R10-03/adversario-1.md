# R10-03 · Adversario 1 · Veredicto: APROBADO

Parche: `scratchpad/v751/R10-03/parche.diff` (mi copia idéntica: `adversario-1.diff`).
Worktree: `/home/user/Homecoming/.claude/worktrees/wf_781f4aea-675-48`, puesto en `claude/dreamy-faraday-wt46rh` (`7e2ce8c`).

## Aplica limpio
- El worktree venía en `f4146a1` («Add files via upload»), no en la rama pedida; ahí el parche NO aplicaba (contexto de la línea 143 distinto). Sobre `claude/dreamy-faraday-wt46rh` tal como está hoy: `git apply --check` OK, `git apply` OK. Toca solo `app/index.html` (2 líneas) y agrega `pruebas/v751/r10-03.py`.

## 1 · ¿Arregla lo del hallazgo? Sí
- Sin parche, la prueba nueva falla en c1 (`[None, None]`: sin role ni aria-live), c2 (tras irse: `['toast','visible','0',…]`, `aria_snapshot: True`, `nodos_cdp: 2`, también después de cambiar a Hoy) y c4 (los dos avisos quedan `visible` con opacidad 0). c3 (control) pasa en lo suyo; su único error fue `ERR_FILE_NOT_FOUND` por mi copia del HTML sin `sw.js` al lado, no por el toast.
- Con parche: c1–c4 pasan, `errores_consola: []`.

## 2 · ¿Rompe algo alrededor? No
- `invariantes.py`: i1–i8 true, `i18n es 779 / en 779 ok`, undo ok, tour `hidden: False` (es el panel del recorrido, como siempre), errors `[]`.
- `v729test.py` (recorrido con avisos en espera, hojas, ¿Y si…?): 88 valores `true`, todos los `errors_*` `[]`; las únicas líneas no-true son el DeprecationWarning de Pillow y `exit 0`.
- `achtest.py` (logros con toast): `toast_after_pay: "Logro nuevo: Primer pago anotado"`, errors `[]` a 390/360/320 y reduce-motion, `layout: []`.
- Medida del toast con y sin parche a 320 y 390, día y noche: fondo, letra, tamaño, z-index y posición idénticos (p. ej. 390 claro: x 156, y 703, 77,9×41, z 30).

## 3 · Reglas
- `grep -c '(?<' app/*.html` → 0 en los 4.
- Anclajes únicos: `class="toast" id="toast"` 1 vez; `.toast:not(.on)` 1 vez.
- I18N: el diff no toca el diccionario (solo 1 línea CSS y 1 atributo). Ningún texto visible nuevo. esc() no aplica: no hay texto de usuario nuevo. mathcheck no aplica: no toca números.
- `app/sw.js` sigue en `homecoming-v7.50`: el parche no sube el caché. Esperable en un parche parcial de v7.51, pero quien junte la versión tiene que subirlo (regla 3).

## 4 · Casos borde del arreglo (mi script `adv1/borde.py`)
- Bienvenida (sin deudas), 320×568, noche: el aviso aparece (visible a los 50 ms, dentro de 0–320 px).
- Reduce motion (línea 186 pone `transition:none` a todo): aparece `visible/1` al instante y a los 2,65 s queda `hidden/0` al instante.
- Recargar con el aviso puesto: tras recargar `hidden` y vacío; otro aviso después sí sale.
- Recorrido: un aviso puesto al empezar el recorrido queda `hidden`; los de durante esperan en `toastLater` (`['Guardado antes','Durante']`) y al terminar vuelven a salir visibles abajo (comportamiento previo, no del parche).
- «El otro teléfono»: dos `t('sy_done')` seguidos con el mismo texto: el segundo vuelve a mostrarse visible.
- Datos de ejemplo (`loadDemo('base')`) en todos los casos; cero errores de consola.

## Dudas (sin evidencia, no frenan)
- Justo en el mismo tick de `classList.add('on')`, `getComputedStyle` da `hidden` (p=0 de la transición); al primer cuadro real ya es `visible`. Es idéntico a `.sheet:not(.open)`.
- VoiceOver en iPhone: hay reportes de que una región viva que pasa de `visibility:hidden` a visible en el mismo cuadro en que cambia su texto a veces no se anuncia. No lo puedo probar aquí (solo Chromium). Si en el iPhone real no se oye el aviso, la alternativa es esconder un `<span>` interno y dejar el contenedor `role=status` siempre en el árbol. Vale probarlo en el iPhone de Wilmer con VoiceOver (2 minutos).

## Cómo llegué aquí
Supuse que la rama de referencia es `claude/dreamy-faraday-wt46rh` (el worktree estaba en otro commit y lo moví). Pesé más la reproducción sin parche y la comparación de medidas con/sin parche que la lectura del CSS. Dos fallos de mi propio script fueron mediciones mías (rAF falseado por el reloj fijo; espera de 300 ms contra una transición de 300 ms), no del parche; los corregí y lo digo. Sesgo posible: el patrón ya existe en `.sheet`, lo que me inclina a aprobar; por eso dejo anotada la duda de VoiceOver.
