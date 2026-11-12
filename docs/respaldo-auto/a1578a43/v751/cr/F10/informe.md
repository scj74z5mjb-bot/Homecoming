# F10 · stickerFR rehace el ajuste de la etiqueta en cada vista

**Veredicto: confirmado.** Gravedad **baja**. Es regresión de v7.51 (en v7.50 no se hacía este trabajo). El arreglo no cambia nada visible.

## Qué dice el hallazgo
`stickerFR` (app/index.html, línea 1788 en 67d7f8b) mide la etiqueta con `measureText` y barre la forma con `stkWide` para cada tamaño posible, en cada render de cada sticker de código. No guarda el resultado por forma, etiqueta e idioma.

## Código (HEAD 67d7f8b)
- Viene de b6862a3 («Arreglo: la etiqueta de los stickers de código ya no se sale de la forma», EN-05-T3). En 9666926 (v7.50) `stickerFR` no tenía `stkWide`, `stkTextW` ni `stkPoly`.
- `STK_POLY` guarda el polígono de cada forma y `STK_CTX` guarda el contexto del canvas. El resultado del ajuste (`ts`, `ty`) no se guarda: el doble ciclo `for y … while(s>4&&stkWide(...)<need(s)) s-=.25` corre otra vez en cada llamada.
- El resultado depende solo de `si` (forma → `SAFE[si]`, `cy`, `r`, polígono) y de `label` (`t('stk_'+id)`, o sea, del idioma). La fuente es la del sistema (`-apple-system,'Segoe UI',system-ui,sans-serif`) y la app no tiene `@font-face`, así que la medida no cambia cuando se cargan las fuentes.
- Llaman a `stickerFR` `achievementsHTML()` (cada render de Progreso, una vez por sticker ganado sin imagen de Astra) y `shStk()` (el zoom).

## Reproducción (`repro.py`, Chromium 1194, 390×844, `loadDemo('base')` con los 26 logros ganados; 18 son de código y 8 de Astra)
Cuento las llamadas envolviendo `stkWide`, `stkTextW` y `stickerFR`:

| | v7.50 (9666926) | v7.51 (HEAD) | con el parche |
|---|---|---|---|
| `stkWide` en la 1.ª vista de Progreso | 0 | 275 | 275 |
| `stkWide` en la 2.ª vista de Progreso | 0 | **275** | **0** |
| `stkWide` al cambiar el tema | 0 | 275 | 0 |
| `stkWide` en el zoom de h8 (cada vez) | 0 | 25 | 0 |
| `measureText` por vista | 0 | 18 | 0 después de la 1.ª |

Tiempo (promedio de 20 corridas; CPU frenada con `Emulation.setCPUThrottlingRate`). Son números con ruido, los doy como orden de magnitud:

| | v7.50 | v7.51 HEAD | parche |
|---|---|---|---|
| los 18 `stickerFR`, CPU x1 | 0,05–0,2 ms | 1,75–2,65 ms | 0,05–0,15 ms |
| los 18 `stickerFR`, CPU x4 | 0,1–0,15 ms | 5,5–13 ms | 0,05–0,15 ms |
| los 18 `stickerFR`, CPU x6 | 0,15–0,3 ms | 3,3–18,8 ms | 0,25–0,35 ms |
| `render()` de Progreso completo, x1 | 33–36 ms | 34–38 ms | 32–35 ms |
| `render()` de Progreso completo, x4 | 157–167 ms | 158–196 ms | 158–181 ms |

Conclusión: el trabajo repetido existe y es nuevo en v7.51. Cuesta unos 2 ms por vista de Progreso con CPU de escritorio y unos 10 ms con la CPU frenada 4 a 6 veces. Es del 5 al 7 % del render de Progreso, que cuesta mucho más por otras cosas (DOM, tarrito, historial). El zoom cuesta menos de 1 ms. La persona no lo nota; por eso la gravedad es baja. Lo que sí tiene sentido es guardar el resultado, porque cuesta una línea y deja la salida idéntica.

Archivos: `repro.out` (v7.50 contra HEAD) y `repro-3.out` (parche, HEAD y v7.50).

## Arreglo (`parche.diff`, solo app/index.html, sin texto nuevo)
- `const STK_POLY={},STK_FIT={};`
- En `stickerFR`, el ajuste se guarda en `STK_FIT[si+'|'+label]=[ts,ty]` y se reutiliza. La clave lleva la etiqueta, así que cambiar el idioma recalcula una sola vez por etiqueta nueva. Volver al idioma anterior no recalcula. Las etiquetas vienen de I18N y no tienen «|». Como mucho son unas 36 entradas.
- No usa `(?<`, no toca texto del usuario y no agrega frases. La desestructuración `let [ts,ty]=` ya se usa en la misma función (`[sx0,sy0,sx1,sy1]=SAFE[si]`).
- No sube el caché: `app/sw.js` ya dice `homecoming-v7.51` y v7.51 no está publicada. Si se publica aparte, hay que subirlo.

## Prueba (`prueba.py`)
- En HEAD (`python prueba.py v751.html`) **falla** (exit 1): `ok_segunda_vista_sin_medir`, `ok_zoom_sin_medir`, `ok_ingles_mide_una_vez` y `ok_volver_a_espanol_sin_medir` dan false (275, 25, 281 y 275 llamadas). Salida en `prueba-HEAD.out`.
- Con el parche **pasa** (exit 0, «PASA»). La primera vista mide (275), la segunda no (0), el zoom no (0), el inglés mide una vez (266, porque una etiqueta es igual en los dos idiomas) y volver al español no (0). Los 216 SVG comparados con los de HEAD (18 stickers × es→en→es × día y noche × álbum y zoom) salen **idénticos byte por byte**, y 68 difieren entre es y en (la comparación tiene sentido). Sin errores de consola. Salida en `prueba-parche.out`.

## Pruebas del repo con el parche
- `invariantes.py`: i1–i8 true, i18n es 784 / en 784 ok, undo ok, confirm ok, tour ok, `errors: []`.
- `pruebas/v751/en-05-t3.py` (la prueba del arreglo que introdujo esto): exit 0. Ninguna etiqueta queda fuera ni toca el borde, `cortados: []`, 26 cajitas con sticker, zoom de debt1 ok, sin errores. Los tamaños son los mismos de HEAD.
- `stktest.py`: todos true, `drop_ok` true, sin errores.
- `achtest.py`: `errors_*` vacíos, `layout: []`, `drop_anim` 4, «8 de 26».
- `v751test.py`: 38 de 38 ok. Las 32 primeras, hasta V750-3 y con EN-05-T3, están en `v751test.out`; esa corrida se cortó por mi tope de 600 s. V750-4…9 corrieron aparte con `SOLO`: 6 de 6 ok, `fallaron: []`, salida en `v751test-resto.out`. Ningún `errores` tiene algo adentro.

## Veredicto
Confirmado. Es regresión de v7.51 (b6862a3), de gravedad baja: unos 2 ms por vista de Progreso en CPU de escritorio, y la persona no lo nota. El arreglo es mínimo, no cambia nada visible (salida idéntica) y la prueba falla en HEAD y pasa con él.

Duda: no lo medí en un iPhone real. La CPU frenada de Chromium es una aproximación; un iPhone reciente está más cerca de x1–x2 que de x6.
