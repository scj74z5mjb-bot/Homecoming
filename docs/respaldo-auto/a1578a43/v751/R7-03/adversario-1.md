# R7-03 · adversario 1 · veredicto: APROBADO

Parche: `parche.diff` (una línea en `app/index.html`, `navLevels`, + `pruebas/v751/r7-03.py`).
Worktree: `/home/user/Homecoming/.claude/worktrees/wf_781f4aea-675-40`, puesto en `claude/dreamy-faraday-wt46rh` (7e2ce8c).

## Aplica limpio
- `git apply --check` y `git apply`: sin ruido. `git diff --stat`: `app/index.html | 2 +-` (1 línea). Ojo: el worktree venía en un commit viejo (f4146a1) donde el parche NO aplicaba; sobre la rama de hoy sí.

## ¿Arregla lo del hallazgo?
- Sin el parche, `pruebas/v751/r7-03.py` falla exactamente donde dice: `('la hoja no creó su entrada en el historial', {'onb': 0, 'sheet': True, 'h': 0, 'state': 0})`. Es decir, atrás con la hoja «Ya uso Homecoming en otro teléfono» abierta sacaba de la app.
- Con el parche pasa: hoja en paso 0 crea entrada (h=1), atrás la cierra y queda en la bienvenida (h=0, misma URL); cerrar sin atrás baja el historial; paso 1 con hoja (h=2 → 1 → 0); confirmación durante la bienvenida; control desde Ajustes igual que antes. `errores_consola: []`.

## Pruebas existentes (leídas valor por valor, todas con el parche)
- `onbtest.py`: todo true, `errors_es/en: []`, `reload_stays_in_app`, `reset_back_to_welcome`.
- `v727test.py` (atrás con historial): `back_onboarding_step`, `back_closes_sheet`, `x_lowers_history`, `back_cancels_confirm`, `forward_ignored`, `history_does_not_grow`, `reload_at_base` true; errores vacíos.
- `journey.py`: todo true, `toggle_failures: []`, `errors: []`.
- `invariantes.py`: 8 invariantes true, I18N es=en=779 ok, `errors: []`.
- `synctest.py`: 41 claves, ninguna falsa; `welcome_link`, `joined`, `joined_toast` true; `errors: []`.

## Reglas
- `grep -c '(?<' app/*.html` = 0 en los cuatro.
- `function navLevels` aparece 1 vez (edición no ambigua).
- El diff no toca I18N (único hunk en la línea 1512, fuera del diccionario 383–1087): ningún texto nuevo ni cambiado. Paridad 779/779.
- Sin texto de usuario nuevo a HTML: no aplica esc(). Sin números: mathcheck no aplica (motor intacto).
- `sw.js` sigue en `homecoming-v7.50`: el parche no sube el caché. Es lo esperado si el caché se sube una vez por versión al cerrar v7.51; que no se olvide.

## Casos borde propios (`adv1-bordes.py`, servidor local en puerto al azar)
- 320 px de noche: hoja abierta h=1, sin desborde horizontal, atrás la cierra (h=0, en la app).
- Código mal formado y código inexistente: la hoja sigue con el error, h se mantiene en 1 (no duplica entradas); atrás la cierra.
- Recargar con la hoja abierta en paso 0: la app arranca en base (h=0, hoja cerrada); el primer atrás se queda en la app. Igual que cualquier otra hoja.
- Dos atrás seguidos en paso 1 con hoja: cierra la hoja y vuelve al paso 0, sin salir.
- Conectar de verdad desde la bienvenida (teléfono A activa, código, teléfono B lo mete): tras el join `onb=null, sheet=false, h=0, state=0, tab=today`, toast «Listo: tus datos llegaron». Atrás ahí sale de la app: es la base, correcto.
- Borrar todo desde Ajustes (hoja + confirmación, h=2) → bienvenida con h=0; la hoja de la bienvenida vuelve a crear su entrada y atrás la cierra.
- Dos «Failed to load resource 404» en consola vienen del código inexistente contra el servidor (respuesta esperada del servidor), no de la app.

## Observaciones menores (no bloquean)
- La prueba nueva vive en `pruebas/v751/`, carpeta nueva que no está en la lista de CLAUDE.md. Al cerrar v7.51 habría que sumarla a la lista o moverla a `v751test.py`.
- La rama de `ask()` en la bienvenida no tiene ruta real hoy (la propia prueba lo dice); el término es inofensivo y evita un hueco futuro.

## Cómo llegué aquí
Supuse que lo que importa es que el parche aplique sobre la rama de hoy, no sobre el commit viejo del worktree; por eso lo moví a `claude/dreamy-faraday-wt46rh`. Pesé más la reproducción sin/con parche y la lectura de cada valor de las cinco suites que la lectura del código, aunque también seguí a mano `navSync`/`popstate`/`answer`/`syncJoin` para ver el orden en que `onboarded` cambia respecto a `navSync` (no hay carrera: en el peor caso baja el historial en dos pasos silenciosos y termina en 0). Dudas: no probé el gesto real del iPhone (solo `go_back` de Chromium); eso ya está como pendiente de CLAUDE.md. Sesgo posible: el parche es de una línea y las pruebas verdes invitan a aprobar rápido; lo compensé con seis casos borde propios y el flujo de conexión real.
