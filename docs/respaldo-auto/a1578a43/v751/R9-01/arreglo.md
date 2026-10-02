# R9-01 · Con la app en segundo plano ahora sí llega la versión nueva (v7.51)

**Estado:** listo. Sin cambio visible, sin texto nuevo, sin tocar el motor ni `sw.js`.

## Qué pasaba
La app solo llamaba `register('./sw.js')`. El navegador revisa `sw.js` al navegar; una PWA instalada en iPhone vuelve del fondo sin navegar y puede quedarse días con la versión vieja. Y si otra pestaña sí navegaba, `clients.claim()` ponía el SW nuevo debajo de la página vieja sin que la página se enterara.

Reproducido con Playwright (caso c1 sin parche): al volver a la app con otra versión publicada, título viejo, **0 pedidos** al servidor (ni `sw.js` ni `/`).

## Qué cambié (`app/index.html`, dos lugares)
1. Al arranque, junto a `register`: en `visibilitychange` visible se pide `registration.update()`; en `controllerchange` se marca `swPend=true` y se llama `swFresh()`. La primera instalación (no había `controller`) no recarga.
2. Antes de `navSync`: `swFresh()` recarga solo si no hay bienvenida, Armá tu plan, hoja, confirmación, recorrido ni un campo con el cursor. Si hay, queda pendiente; `navSync` corre al cerrar hoja, confirmación, recorrido y en cada `render`, así que la recarga llega cuando la persona termina lo que estaba haciendo. La recarga va en `setTimeout(…,0)`: en el mismo tick `navSync` hace `pushState`, y eso cancela una recarga en vuelo (lo vi en la prueba: la recarga salía y el navegador la descartaba).

La recarga va por la navegación «red primero» del SW, así que trae el HTML nuevo. Lo guardado está en localStorage; la prueba confirma que deudas y nombre siguen.

## Prueba nueva: `pruebas/v751/r9-01.py` (assert, reloj fijo, `APP`/`CHROME` del entorno, JSON, `SOLO=c1`)
Levanta un servidor local (puerto al azar 20000–59999, ETag por contenido y `max-age=0` como Netlify) con una copia de `app/`, publica otra versión (título «Homecoming V{n}» y caché de `sw.js` subido) y simula volver a la app (`visibilitychange` oculto → visible).
- c1 · al volver, la versión nueva se aplica sola; una sola navegación; deudas iguales; se pidió `sw.js`.
- c2 · con Ajustes abierto y «Prueba R9» escrito en el nombre: 6 s después sigue la versión vieja, la hoja abierta y el texto; al guardar, recarga y `S.name` queda «Prueba R9».
- c3 · con Armá tu plan a medias (paso 1, nombre escrito): no recarga; al salir, sí.
- c4 · control: la primera instalación del SW no recarga (1 navegación, nada pendiente).

Sin parche (`APP=` copia de `HEAD:app/`): c1, c2 y c3 fallan con `AssertionError`; c4 pasa (control). Con parche: los 4 pasan, `errores_consola: []`. Salidas: `sin_parche_c*.out`, `con_parche.out`.

Ojo para quien escriba pruebas del SW: `SimpleHTTPRequestHandler` contesta 304 por `Last-Modified` en segundos enteros; si se publica en el mismo segundo devuelve el HTML viejo. Por eso el servidor de la prueba usa ETag.

## Pruebas existentes con el parche (valores leídos)
- journey: 27 claves, ningún `false`, `errors: []`.
- invariantes: 8 invariantes en true, i18n 779/779 ok, `errors: []`.
- v734test: 48 claves, ningún `false` (incluye `reload_keeps_wizard`).
- syncfix: todo true, incluidos `sw_art04_art05` y `sw_redireccion`, `errores: []`.
- wiztest: `errors_390/360/320: []`, `layout_problems: []`; los 3 `false` son los mismos que en la corrida del hermano R7-01.
- mathcheck: 240 escenarios, 0 desajustes; `split_sum_bad: 0`.

## Para quien integre
- `app/sw.js` no se toca; el caché lo sube quien junte los parches (regla 3). Con este arreglo, subir el caché es lo que dispara la recarga en los teléfonos abiertos.
- Spec: la conducta nueva es «al volver a la app, si hay versión nueva se aplica sin perder lo abierto»; si se agrega la nota v7.51, este arreglo va ahí como R9-01. No hay texto nuevo.
- Parche: `parche.diff` (8 líneas en `app/index.html` + `pruebas/v751/r9-01.py`); aplica limpio sobre `claude/dreamy-faraday-wt46rh` (6ed1d74), comprobado con `git apply --cached --check` sobre un índice temporal.
- El worktree venía en `f4146a1`; lo moví a `6ed1d74` antes de tocar nada.
- El pedido relevado del usuario («necesito que tengan scroller y zoom, porque si lo hago con el navegador no sirve») no habla de este hallazgo; no lo toqué. Parece ser de otra conversación (capturas o artefactos).

## Cómo llegué aquí
- Supuse que recargar en cuanto la persona cierra lo que tenía abierto es aceptable (el hallazgo lo propone); la otra opción, esperar a la próxima apertura, dejaba la versión vieja más tiempo. Pesé más no perder nada escrito: por eso también se respeta un campo con el cursor fuera de hojas.
- Duda: una recarga mientras se lee Hoy (sin nada abierto) es un parpadeo sin aviso. Un texto tipo «Hay una versión nueva» sería mejor, pero es texto nuevo: decisión de Wilmer.
- No probé en iPhone; el volver del fondo lo simulé con `visibilitychange` en Chromium, igual que el revisor.
- Sesgo: la prueba la escribí viendo el arreglo funcionar; c4 y la parte de «lo escrito sigue» los agregué para cubrir lo que podía romper, no lo que ya sabía que pasaba.
