# R10-06 · adversario 1 · veredicto: APROBADO

Parche: `scratchpad/v751/R10-06/parche.diff`. Base: `claude/dreamy-faraday-wt46rh` en 9666926 (el worktree venía en f4146a1, lo puse en la punta de la rama antes de aplicar). Copia del parche aplicado: `scratchpad/v751/R10-06/adversario-1.diff`.

## Qué hace el parche (verificado leyendo el diff completo)
- `renderNav()`: la pestaña activa lleva `aria-current="page"`; las otras no llevan nada. Comentario `/* v7.51 · R10-06 · … */`.
- `aria-pressed="true|false"` en los 6 `.seg` (bienvenida idioma, `#wType`, `#dType`, `#yRep`, Ajustes idioma y tema) y en los 3 grupos `.chip` (orden de ataque, ¿Y si…?, moneda). En cada caso la expresión de `aria-pressed` es la misma que la de la clase `on` (lo leí uno por uno).
- Los tres `.seg` que cambian sin volver a dibujar (`wiz-type`, `yrep`, `dtype`) ponen `aria-pressed` junto al `classList.toggle`. Son los únicos lugares que mueven la clase `on` de un seg/chip (`grep classList.*'on'`: los otros dos son el toast). `wizFill` y el botón del tema en Armá tu plan pasan por `tb.click()`, o sea por el handler parcheado.
- 14 líneas cambiadas en `index.html`, todas las del diff. No hay más `.seg`/`.chip` sin cubrir (`grep class="seg|chips"`: 6 + 3).

## Reglas
- `git apply --check` y `git apply`: limpios.
- Lookbehind `(?<`: 0 en los 4 html.
- CSS (líneas < 374) idéntico. Diccionario I18N (383–1090) idéntico, 779 = 779 (invariantes.py). Ninguna clave ni texto nuevo.
- Quitando `aria-pressed`, `aria-current` y el comentario, el archivo queda byte a byte igual al original: el cambio es solo atributos.
- `esc()`: no entra texto de usuario en lo nuevo (valores son `true`/`false`, `page`).
- Matemática: no toca números; no corrí mathcheck.
- Caché `sw.js` sigue en v7.50: el parche no lo sube. Toca subirlo una vez al cerrar v7.51 con los demás R10 (no es motivo de rechazo del parche).
- Ningún texto `true`/`false` visible en pantalla (`body.innerText`, b6).

## (1) ¿Arregla el hallazgo?
- `pruebas/v751/r10-06.py` con parche: 5 casos pasan, sin errores de consola.
- Sin parche (copia de `index.html` anterior): c1 falla con `aria-current` = `None` en las 4 pestañas; c2, c3, c4 y c5 corridos uno por uno con `SOLO=` fallan todos con `[[True, None], [False, None]]`. La prueba discrimina.

## (2) ¿Rompe algo alrededor?
- `invariantes.py`: i1–i8 true, paridad 779/779, undo ok, confirm ok, tour ok, errors [].
- `botonestest.py`: exit 0; `fuera` y `cortado` vacíos en 320/360/390 día y noche; errores []. Las entradas `columnas` (Español/Claro en Ajustes, Bola de nieve/Avalancha en la línea de términos) son informativas y no dependen del parche: no hay CSS que mire `aria-pressed` ni `aria-current` (ni una regla en el CSS). Ojo: botonestest ignora `APP`, así que no pude correrlo contra la copia vieja; lo justifico por el CSS intacto.
- `v710.py`: todo true, `layout_problems` [], errores [] en 390/360/320.

## (4) Casos borde (script propio `bordes.py`, todo pasó)
- Sin deudas, 320 px, noche: nav con `aria-current` solo en Hoy; chips de orden coherentes; Ajustes con tema «Oscuro» marcado `[true,'true']`; sin scroll horizontal (320/318).
- Recargar en Progreso: una sola pestaña con `aria-current`, igual a la clase `on`. Recargar dentro de Armá tu plan con «Préstamo» elegido: vuelve el borrador y el seg queda coherente (clase y aria iguales).
- «Otro teléfono» simulado (`S.method`, `S.cur`, `S.lang` cambiados desde afuera + `render()`): orden, moneda e idioma reponen `aria-pressed` con el estado nuevo. Cambiar de ejemplo (`loadDemo`) igual.
- Editar las 3 deudas del ejemplo en Armá tu plan (`wizFill` → click): tipo real = botón marcado = aria.
- Hoja de un préstamo existente: `#dType` arranca en «Préstamo» con aria `true`.
- Cambiar tema con la hoja de Ajustes abierta: clase y aria vienen de la misma expresión en el mismo render, no pueden divergir.
- `aria-current` de las pestañas no choca con `sh.querySelector('[aria-current]')` (línea 1577): ese busca dentro de la hoja, el nav está fuera.

## Nada que rechazar
No encontré evidencia de regresión ni de texto nuevo. Pendiente para quien integre: subir el caché en `sw.js` al cerrar v7.51.

## Cómo llegué aquí
Supuse que la base correcta es la punta de `claude/dreamy-faraday-wt46rh` (el task lo dice) y moví el worktree ahí; si el integrador aplica sobre otra cosa, el `--check` hay que repetirlo. Pesé más la comparación byte a byte «sin atributos = original» que las pruebas visuales, porque demuestra que no hay cambio visible sin depender de capturas. Duda: botonestest no acepta `APP`, así que las `columnas` no las comparé contra la versión vieja; me apoyo en que no hay CSS para esos atributos. Sesgo posible: el parche es chico y uniforme, y eso invita a aprobar rápido; por eso busqué todos los lugares que mueven `on` y corrí casos fuera de la prueba del arreglador.
