# R9-05 · adversario 1 · APROBADO

Parche: `app/sw.js` (+3/−1) y prueba nueva `pruebas/v751/r9-05.py`. Base: `claude/dreamy-faraday-wt46rh` en 9666926.

## Aplica
- `git apply --check` y `git apply`: limpios sobre la rama tal como está hoy.
- Ojo: el worktree venía en una base vieja (v7.16); me pasé a la rama pedida (`adv-r905` desde `claude/dreamy-faraday-wt46rh`) antes de aplicar.
- La prueba del parche es idéntica a `wf_781f4aea-675-27/pruebas/v751/r9-05.py` (diff vacío).
- Mi parche guardado (`adversario-1.diff`) es byte a byte el mismo que `parche.diff`: no cambié nada.

## 1. ¿Arregla el hallazgo? Sí
- Con el parche, `pruebas/v751/r9-05.py`: la copia guardada queda en `vez=3` después de 3 recargas (servidor contestó 200, 200, 200 en un modo y 304, 304, 304 en el otro) → no se reescribe. Con versión nueva del servidor: pantalla y caché en versión 2, ETag distinto (`vez=18`), y sin internet abre la versión 2. `errores: []`. rc=0.
- Sin el parche (sw.js de HEAD): la misma prueba falla en `assert g1['vez']==g0['vez']` con `vez 3 → 15` y mismo ETag. La prueba sí detecta el defecto.

## 2. ¿Rompe algo alrededor? No
- `syncfix.py SOLO=sw_art04_art05`: instala una vez, caché con la versión, guarda index una vez, 503 muestra la app y no se guarda, sin internet abre. Todo `true`, errores `[]`.
- `syncfix.py SOLO=sw_redireccion`: guía con y sin internet `true`, errores `[]`.
- `journey.py`: tema en cada pantalla, recargar, borrar todo, datos de ejemplo (`demo_ok`, `demo_survives_reload`), `toggle_failures: []`, `errors: []`.
- `invariantes.py`: 8 invariantes `true`, I18N es 779 / en 779 `ok`, errores `[]`.
- `node --check app/sw.js`: sintaxis bien.

## 3. Reglas
- `grep -c '(?<' app/*.html`: 0 en los cuatro. En sw.js: 0.
- index.html no se toca (`git diff --name-only`: solo sw.js y la prueba). Diccionario I18N igual (779/779). Sin texto visible nuevo ni diseño.
- esc(): no aplica (no hay texto de usuario). mathcheck: no aplica (no toca números).
- Edición ambigua: no aplica (no es index.html; el diff reemplaza una línea única).

## 4. Casos borde del arreglo (lectura del código + pruebas)
- Sin ETag ni Last-Modified: `mismaCopia` devuelve false → se guarda como antes (sin regresión).
- Solo Last-Modified + Content-Length: compara ambos; con gzip Netlify suele no mandar Content-Length → se guarda como antes. Seguro por defecto.
- Copia vacía (`h` null, por ejemplo primera navegación antes de instalar): false → guarda.
- Otra página (guía, encuesta): `k` es el Request; `c.match(k)` funciona (prueba `sw_redireccion`).
- `/?x=1` o `/index.html`: misma llave `./index.html`, mismo ETag → no reescribe.
- Cancelar `copy.body` está guardado con `if(copy.body)` y `.catch` → no tumba Safari viejo sin streams.
- Recargar, noche, 320 px, sin deudas, datos de ejemplo: el SW no toca la interfaz; journey.py cubre tema/recarga/ejemplo. Otro teléfono: la línea `/api/` no cambió (el respaldo sigue sin pasar por la caché).

## Nota para quien integre (no es rechazo)
- El parche deja `CACHE='homecoming-v7.50'`. Regla 3: al cerrar v7.51 hay que subir a `homecoming-v7.51`. Funciona igual sin subirlo (el navegador detecta el sw.js cambiado y reinstala), pero la regla manda.
- La prueba nueva no está en la lista de CLAUDE.md; agregarla al integrar.

## Cómo llegué aquí
- Supuse que Netlify manda ETag por contenido (sí, por defecto) y que el 304 real lo convierte el navegador en 200 con cabeceras nuevas; el modo 304 de la prueba lo cubre.
- Pesé más la prueba sin parche (que falle) y las de SW existentes que la lectura del código.
- Duda menor: no medí en iPhone real; la comparación por ETag es la misma que haría cualquier navegador.
- Sesgo posible: al ver un parche chico y bien acotado tiendo a aprobar; por eso corrí la prueba en ambos sentidos y leí cada valor.
