# R9-02 · adversario 1 · APROBADO

Parche: `scratchpad/v751/R9-02/parche.diff` (solo `app/sw.js`, 4 líneas, y la prueba nueva `pruebas/v751/r9-02.py`).
Mi copia aplicada: `scratchpad/v751/R9-02/adversario-1.diff` (byte a byte igual al parche del arreglador; no cambié nada).

## Aplicación
- El worktree estaba en `f4146a1` (v7.16, rama vieja): ahí el parche no aplicaba. Lo puse en `claude/dreamy-faraday-wt46rh` (`9666926`) con `git reset --hard`.
- Sobre esa rama: `git apply --check` limpio, `git apply` limpio. `git status`: `M app/sw.js`, `?? pruebas/v751/`.

## 1 · ¿Arregla lo que dice el hallazgo? Sí
`pruebas/v751/r9-02.py` con parche (`adv1/r902.out`), 0 errores de consola:
- c1 · copia buena, red que tarda 12 s con «V2»: la app abre en **3,34 s** con la copia («Homecoming»); después la caché queda en «Homecoming V2» con **1** pedido de `/` (la red siguió por detrás y guardó); con red buena otra vez: 0,53 s y red primero.
- c2 · sin copia (caché borrada, SW vivo), red de 4 s: espera a la red, 4,47 s, app bien, SW controlando.
- c3 · servidor apagado: copia en 0,51 s.
El arreglador documentó el antes (12,35 s, `sin_parche.out`); coincide con el hallazgo (20,4 s con 20 s de retraso).

## 2 · ¿Rompe algo alrededor? No
- `syncfix.py` completo (puerto cambiado a 41820 solo para correr, archivo restaurado; `adv1/syncfix.out`): 16 casos, **ningún `false`**, `errores: []`, salida 0. En particular `sw_art04_art05` (instala_baja_la_app_una_vez, cache_con_la_version, guarda_index_una_vez, con_service_worker, error_503_muestra_la_app, error_503_no_se_guarda, sin_internet_abre_la_app: todos `true`) y `sw_redireccion` (guia_con_internet, guia_sin_internet: `true`).
- `invariantes.py` (`adv1/inv.out`): i1–i8 `true`, i6_leaks `[]`, I18N es 779 / en 779 `ok: true`, undo ok, confirm cancel ok, errors `[]`.
- `journey.py`: ningún `false`, `toggle_failures: []`, `errors: []`, `demo_survives_reload: true`.

## 3 · Reglas
- `grep -c '(?<' app/*.html`: 0 en los cuatro (encuesta, guia, index, presupuesto).
- `index.html` no se toca: diccionario I18N idéntico (779/779), ningún texto visible nuevo, esc() no aplica (no hay texto de usuario en el SW). Nada de números: mathcheck no aplica.
- Edición en `sw.js`: una sola línea reemplazada, sin ambigüedad.
- Regla 3 (subir el caché): `CACHE` sigue en `homecoming-v7.50`. El arreglador lo deja a quien integre v7.51, igual que los hermanos R9-05. Lo anoto para el integrador; no es motivo de rechazo. El SW igual se reinstala porque el archivo cambia byte a byte.

## 4 · Casos borde del propio arreglo (`adv1/adv.py`, 7 casos, 0 errores de consola)
- a1 · red de 2 s (menos de 3) con V2: **gana la red**, se ve V2 (2,55 s) y la copia queda V2. No se muestra la versión vieja sin necesidad.
- a2 · 503 que llega a los 6 s: copia a los 3,36 s; después la caché sigue 200 «Homecoming» (el 503 no pisa; art-04 intacto).
- a3 · redirección `/guia` → `/guia.html` que tarda 5 s: no hay copia de `/guia`, espera (5,07 s) y el navegador la sigue (`/guia.html`, título de la guía). v7.43 intacto.
- a4 · `presupuesto.html` nunca visitado, red de 5 s: espera a la red (5,03 s) y sale el presupuesto, no la app; `index.html` en caché sigue «Homecoming». (R9-03 queda como estaba.)
- a5 · `guia.html` en caché (CORE) y red de 8 s: sale la copia a los 3,03 s (la clave `k=r` funciona, no solo `index`).
- a6 · recargar dos veces seguidas con señal mala de 12 s: 3,29 s y 3,28 s, y al final la caché es V2. Chrome junta las dos peticiones iguales en vuelo (1 pedido al servidor): comportamiento del navegador, igual que antes del parche.
- a7 · 320 px, señal mala de 10 s: copia a los 3,32 s, `innerWidth` 320, sin desborde horizontal. La noche no la pude forzar (la app no guarda nada en localStorage antes del onboarding), pero el SW entrega el mismo HTML byte a byte: el tema, los datos de ejemplo, «sin deudas» y el otro teléfono viven en localStorage y en `index.html`, que el parche no toca.

## Lo que leí del código (sin hallazgo)
- `e.waitUntil(red)` va síncrono dentro del `fetch` handler; el `e.waitUntil(c.put)` de adentro corre mientras `red` sigue pendiente, por eso no tira `InvalidStateError` (lo confirma c1 y a6: la copia se actualiza aunque la respuesta ya salió por la caché).
- `fetch()` resuelve con las cabeceras, no con el cuerpo: los 3 s miden tiempo a la primera respuesta, no los 5,3 MB. En 4G normal gana la red (a1).
- Sin copia, `ok(h||red)` adopta la promesa de la red: mismo camino de antes (c2, a4).
- Costo aceptado en el hallazgo: con señal mala se ve la versión anterior una vez.

## Para quien integre
- Subir `CACHE` a `homecoming-v7.51` una sola vez al juntar los parches.
- `pruebas/v751/r9-02.py` tarda ~40 s; agregar a la lista de CLAUDE.md.

## Cómo llegué aquí
Supuse que la prueba del arreglador podía estar hecha a la medida del arreglo, así que escribí casos distintos (red menor a 3 s, 503 y redirección tardías, otra página con y sin copia, doble recarga, 320 px). Pesé más `syncfix.py` porque es la única prueba existente que ejercita el service worker con servidor real; las de `file://` no registran SW. Duda: no probé en Safari ni en iPhone (Playwright es Chromium); `Promise.race`, `setTimeout` y `waitUntil` son básicos, pero el comportamiento de iOS con la app instalada se confirma en el teléfono. Sesgo posible: tres arreglos de sw.js seguidos (v7.42, v7.43, este) me inclinan a confiar en la zona; por eso leí cada valor y no solo la salida 0.
