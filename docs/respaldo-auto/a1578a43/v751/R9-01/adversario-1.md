# R9-01 · adversario 1 · APROBADO

Parche: `scratchpad/v751/R9-01/parche.diff` (8 líneas en `app/index.html`, prueba nueva `pruebas/v751/r9-01.py`).
Worktree: `wf_781f4aea-675-55`, puesto en `claude/dreamy-faraday-wt46rh` (9666926). Nota: el worktree venía en f4146a1 y ahí el parche NO aplicaba; sobre la rama de hoy aplica limpio (`git apply --check` sin quejas).

## 1 · ¿Arregla lo del hallazgo?
Sí. `pruebas/v751/r9-01.py` contra la app sin parche (copia de `app/` con el `index.html` de HEAD):
- c1: `navegaciones: 0`, `pidio_sw: False`, título viejo → falla (es exactamente R9.md: 0 pedidos al volver).
- c2 y c3: `pend: False` → fallan. c4 pasa (control).
Con el parche los 4 casos pasan; `errores_consola: []`. c1: al volver, el servidor recibe `/sw.js`, el SW nuevo toma la página, una sola navegación, título «Homecoming V1», 3 deudas y «Tarjeta BAC» siguen ahí.

## 2 · ¿Rompe algo alrededor?
Corrí 4 suites de la lista (las más cercanas al arranque, al historial y al respaldo) y leí cada valor:
- `invariantes.py`: 8 invariantes `true`, i18n es=en=779 `ok: true`, deshacer ok, confirmación ok, recorrido ok, `errors: []`.
- `journey.py`: todo `true` (recargar en bienvenida, nombre y valores tecleados, Armá tu plan tras recargar, .ics, borrar todo, ejemplo sobrevive recarga), `toggle_failures: []`, `errors: []`.
- `v727test.py` (atrás con historial, hojas): sin ningún `false`, `errors_safety: []`, salida 0 (usa assert).
- `syncfix.py` (respaldo: subida cortada, SW con errores, redirecciones): `errores: []`, salida 0 (usa assert).

## 3 · Reglas
- `grep -c '(?<' app/*.html` → 0 en los 4 archivos. El `/^(INPUT|TEXTAREA|SELECT)$/` nuevo no tiene lookbehind.
- Diccionario I18N: sin cambios (diff solo toca las líneas 1513–1515 y 2103–2105, fuera del diccionario; conteo 779/779 igual que antes). Ningún texto visible nuevo.
- esc(): no entra texto de usuario a HTML en el parche.
- Ediciones: las dos cadenas reemplazadas (`function navSync(){if(NAV.quiet` y `navigator.serviceWorker.register('./sw.js')`) aparecen una sola vez; las nuevas (`swFresh();if(NAV.quiet`, `let swHad`) también.
- Matemática: no toca números; no corrí mathcheck.
- `sw.js` sin tocar: el caché sigue en `homecoming-v7.50`. **Antes del commit de v7.51 hay que subirlo** (regla 3); lo doy por tarea del cierre, no de este parche.

## 4 · Casos borde propios (`scratchpad/v751/R9-01/adv1.py`, servidor local igual al de la prueba)
- B · Bienvenida (usuario nuevo con SW ya instalado): con versión nueva publicada y al volver, no recarga (`onb: true`, `pend: true`); al terminar la bienvenida recarga y `S.name='Ana'` sigue. OK.
- C · Confirmación abierta: no recarga (`ask: true`, `pend: true`); al contestar, recarga. OK.
- D · Recorrido abierto: no recarga (`tour: 0`); al terminarlo, recarga. OK.
- E · Noche, 320 px, pestaña Deudas, sin deudas: recarga, sigue de noche, sin desborde horizontal, sin errores. La pestaña vuelve a Hoy, pero eso pasa con cualquier recarga (`let tab='today'`, no se persiste); no es del parche.
- G · Dos pestañas: la otra navega y trae la versión nueva; esta, con Ajustes abierto y el cursor en «Tu nombre», no recarga (`pend: true`). Al tocar el fondo para cerrar, recarga. OK.
- H · Sin servidor al volver: `update()` falla en silencio, `pend: false`, 0 navegaciones, 0 errores de consola. OK.
- A · Recarga normal con versión nueva publicada (abrir la app después de un deploy): con el parche hay **2 navegaciones** (la del usuario, que ya trae el HTML nuevo porque la navegación es «red primero», y una segunda cuando el SW nuevo reclama la página); sin parche, 1. La segunda es un 304 con ETag y no cambia nada visible más que un parpadeo al abrir. Lo anoto; no es motivo de rechazo, pero si Wilmer nota un doble parpadeo al abrir tras cada versión, viene de aquí. Se podría evitar ignorando el `controllerchange` que llega en los primeros segundos de la carga, pero eso ya es afinar.
- F · Cursor en un campo de la vista (Tu plata) al llegar el SW: queda pendiente; `blur` solo no dispara nada, la recarga llega con el siguiente `navSync` (tocar una pestaña, abrir o cerrar una hoja). Coherente con lo que dice el arreglador.

## Lo que no probé
- iPhone real (Safari): `controllerchange` tras `update()` + `skipWaiting` + `claim` existe en WebKit, pero no lo vi en un teléfono.
- Netlify real; el servidor local imita `max-age=0, must-revalidate` y ETag.

## Veredicto
Aprobado. Pendientes para el cierre de v7.51 (no de este parche): subir el caché en `app/sw.js`; nota en el spec (R9.md decía «va al spec primero»).

## Cómo llegué aquí
- Supuse que Chromium con servidor local representa el SW de Safari; es la misma suposición de R9.md.
- Pesé más que la recarga nunca pierda lo que el usuario escribió o guardó: en todos los casos (hoja, Armá tu plan, bienvenida, confirmación, recorrido, otra pestaña) lo probé con un valor concreto que sobrevivió.
- Dudas: el doble parpadeo al abrir tras un deploy (caso A) es un costo real pero pequeño; decidí no rechazar por eso porque no es el caso del hallazgo y no pierde datos. Si el criterio es «sin cambio visible» estricto, Wilmer debería saberlo.
- Mis dos primeros intentos de C, F y G fallaron por errores míos (promesa sin `void`, nombre de pestaña, cerrar la hoja por código en vez de tocar el fondo); los arreglé y los repetí antes de opinar.
- Sesgo posible: después de ver pasar 4 suites, la tentación es aprobar rápido; por eso agregué los casos A, G y H que no estaban en la prueba del arreglador.
