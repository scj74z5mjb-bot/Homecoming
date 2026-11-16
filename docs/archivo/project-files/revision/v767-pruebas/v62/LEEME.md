# Pruebas del revisor · borrador v7.67 versión 6.2 (R2) · 21 oct 2026

Solo leen la app. Corren sobre el PRO (`proto/v770` @ `8c7d826`) y su servidor local (`servidor/local.mjs`, el mismo que usa `pruebas/synctest.py`). El informe está en `../../v767-revision-yapagaste-v62-2026-10-21.md`.

Chromium: `CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome`. Zona `America/Costa_Rica`. El respaldo se enciende con `window.HC_RESPALDO=true` y `window.HC_API` apunta al servidor local (puerto 8797). La app y el servidor salen de `git archive 8c7d826 app servidor`.

| Archivo | Qué hace | Cómo se corre |
|---|---|---|
| `marca_rev.py` | Emula la salida 2 de R2 (la marca `S.diaOk` dentro de `S` y en `SH_KEYS`) en copias temporales del PRO y la prueba por las dos puertas («Traer tus datos» con la clave y con un código de 10 caracteres; restaurar un archivo) y por la sincronización de siempre | `SERVIDOR=…/servidor/local.mjs APP_HTML=…/app/index.html CHROME=… python3 -I marca_rev.py` |

Copias (cada una cambia uno a tres textos del PRO; el script revisa que cada texto aparezca una sola vez):

| Copia | Qué cambia |
|---|---|
| `vieja` | nada: un teléfono sin la v7.67 |
| `s2_estricta` | la salida 2 como la escribe el borrador: `okShared` acepta `diaOk` solo ausente o `true` |
| `s2_normaliza` | la salida 2 sin rechazo: `normPlan` borra `diaOk` si no es `true` |
| `libre` | una versión futura que guarda otro valor (`'v2'`) |
| `fuera_sh` | mutante de K7: la marca dentro de `S` pero fuera de `SH_KEYS` |
| `s2_muestra` | mutante de K7: `sample()` trae la marca |

Casos: S1 unirse con la clave (bienvenida hecha, marca puesta, el respaldo trae el 30 sin marca); S2 dos teléfonos con la salida 2; S3 con un teléfono viejo; S4 un valor raro, al unirse y en la sincronización de siempre; S5 restaurar archivos sin marca, con `true`, `'v2'` y `false`; S6 unirse con un código; S6a la marca fuera de `S` (la salida 1 sin borrar); S6b un respaldo que trae la marca; los dos mutantes por las dos puertas.

En `salidas/marca_rev.json`, la salida. Los únicos mensajes de consola son de la prueba: `icon-192.png` (la copia temporal solo tiene `index.html`) y el 404 con que el servidor contesta la primera consulta de una bóveda nueva, que la app espera (:3484). Ningún error de página.
