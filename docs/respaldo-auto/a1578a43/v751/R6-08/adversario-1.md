# R6-08 · adversario 1 · manifiesto con `lang: es-CR` y descripción en inglés

**Veredicto: aprobado.** El parche aplica limpio sobre `claude/dreamy-faraday-wt46rh` (9666926, v7.50), hace lo que dice y no toca nada más.

## Ojo con el worktree
El worktree me lo cortaron en `f4146a1` (v7.16, `homecoming-v7.16`, siete scripts de prueba con comillas rotas). No es la base del parche. Lo moví a `claude/dreamy-faraday-wt46rh` con `git reset --hard` antes de probar. Todo lo de abajo es contra v7.50.

## 1) ¿Arregla el hallazgo?
- `git apply --check`: limpio. El diff cambia **una línea** de `app/manifest.webmanifest` (la descripción) y agrega `pruebas/v751/r6-08.py`. `index.html`, `sw.js` y el diccionario I18N quedan idénticos (`git diff --stat HEAD`: solo el manifiesto).
- Sin el parche (solo la prueba): falla en el assert 2 con `description: "Your debt in hours…"`, `tiene_ingles: true`. Reproducido.
- Con el parche: pasa. `tiene_ingles: false`, `tiene_espanol: true`, `calzan: true`, `lang: es-CR`, 3 íconos, `errores_consola: []`.
- La frase es la de `README.md` línea 3 (verificado con grep); solo cambia la mayúscula inicial porque ahí va a media oración. No es texto inventado. JSON válido (`json.load` con utf-8), sin BOM, «colchón» con tilde bien codificada.

## 2) ¿Rompe algo alrededor?
- `pruebas/invariantes.py`: i1–i8 `true`, `i6_leaks: []`, I18N es 779 = en 779 `ok`, undo `ok`, `errors: []`.
- `pruebas/syncfix.py` (el service worker tiene el manifiesto en `CORE`): todos los valores `true`, cero `false` en la salida, `errores: []`.
- Prueba propia por HTTP con el service worker activo, a 320 px y de noche: `fetch('manifest.webmanifest')` por la red devuelve la frase nueva y `lang: es-CR`; la copia en la caché del SW también devuelve la frase nueva; recargar sin errores de consola.

## 3) Reglas
- `grep -c '(?<' app/*.html`: 0 en los cuatro.
- Paridad ES/EN: 779 = 779 (no cambia porque el manifiesto no está en I18N).
- `esc()`: no aplica, no entra texto de usuario.
- Edición ambigua: no aplica (el texto reemplazado aparece una vez en el manifiesto).
- Texto visible: el manifiesto no se ve dentro de la app; la descripción solo la muestra Android al instalar, y la frase ya existe en el repo. Ningún texto nuevo en pantalla.
- mathcheck: no toca números.

## 4) Casos borde
Recargar, noche, 320 px: cubiertos arriba. Sin deudas, datos de ejemplo, otro teléfono: el manifiesto es estático, no depende del estado; invariantes y syncfix (dos teléfonos, sin internet) pasan igual.

## Notas que no bajan el veredicto
- Los Android ya instalados no bajan el manifiesto nuevo hasta que suba el caché (`homecoming-v7.51`). El arreglador lo dejó para el cierre de la tanda; está bien, pero no se puede olvidar.
- La prueba lee el JSON con `document.body.innerText` tras navegar al `href`; funciona con `file://` y con http. Si algún día el manifiesto se sirve con otro content-type, habría que leerlo con `fetch`. Hoy no pasa.
- El comentario de la prueba apunta a `docs/investigacion/2026-09-30/revision-codigo/R6.md`; la carpeta existe en la rama.

## Parche
Idéntico al del arreglador (`cmp` sin diferencias): `/tmp/claude-0/-home-user-Homecoming/a1578a43-80b8-53b9-834a-5835530c6961/scratchpad/v751/R6-08/adversario-1.diff`.

## Cómo llegué aquí
Supuse que la base correcta era la rama y no el commit viejo del worktree; si me equivoco, lo único que cambia es que las corridas de v7.16 no servían (allí ni siquiera corren los scripts). Pesé más la reproducción directa (falla sin, pasa con) y que el diff sea de una línea. Dudas: no puedo verificar en Android real que el instalador muestre la descripción; confío en que lee `description` del manifiesto. Sesgo posible: un cambio tan chico invita a aprobar rápido; por eso corrí también la lectura por HTTP y por la caché del SW.
