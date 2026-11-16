# v7.96 · revisión independiente 3: los arreglos después de las dos revisiones (3 nov 2026)

Revisor: `revisor-entrega` (otro modelo). Solo informa; no cambié nada del repo ni de los worktrees. Lo único que escribí es este informe y mis sondas en el scratchpad (`/tmp/claude-0/-home-user-Homecoming/c43a8b4e-cb5a-503e-9624-ffde2cc8914c/scratchpad/rev796c/`: `sonda3.py` y los `.log`).

Qué revisé: `proto/v796`, worktree `/tmp/claude-0/w796`, commits 1e3660c9..c0c9189a (7: spec 5bfc8297, código 4540c0ce, prueba 46a2a480, spec de7bbe7e, código 30a6815c, hoytest 1ebe0e16, prueba c0c9189a). Código: `app/index.html` línea 2947 (`toast()`), 3556–3561 (`checkAchievements`, `achToast`, `achFlush`), 2675 (`startTour`) y 2849 (`endTour`). Spec: 6at.1. Copias congeladas: `/tmp/claude-0/s796b` = 1e3660c9 y `/tmp/claude-0/s796c` = 46a2a480 (verificadas con `git show … | diff`: `index.html` y `sw.js` iguales). Todo en Chromium 1243; **no comprobado en iPhone ni en WebKit.**

## Veredicto

**Se puede entregar diciendo X.** X = hallazgo 1 (deshacer y volver a anotar el mismo pago en menos de ~2 s muestra «Logro nuevo: Un mes al día» dos veces seguidas; en la v7.95 salía una; es un camino corto y raro, el logro queda bien) y los puntos de «Lo que no pude revisar» (iPhone; la tanda completa sobre c0c9189a todavía corriendo).

Los cuatro hallazgos anteriores quedan arreglados como lo dice el spec:

| Hallazgo anterior | Qué dice ahora el spec 6at.1 | Código | Comprobado |
|---|---|---|---|
| Revisor 1 #1: el recorrido convertía el logro tapado en aviso común y lo dejaba marcado en `achVuelve` | «sale como aviso de logro … Si llegó a la fila sin haberse visto, conserva su vuelta» | `toastLater.push([m,!!ach])` (2947) y `toast(m[0],m[1])` en `endTour` (2849) | `at1c` pasa en HEAD y **falla en 1e3660c9** caso a (`_ach: [null]`, `achVuelve` 1) |
| Revisor 2 #1: «Logro nuevo: Un mes al día» después de deshacer el último pago | «Antes de salir, el aviso mira que el logro siga ganado» | `achId` (texto → id, 3557) y la primera condición de `toast()` | `at1d` pasa en HEAD; **falla en 46a2a480** caso a (`veces_logro: 1`) |
| Revisor 2 #2: `hoytest` en rojo por los pares | — (prueba) | `toastLater.some(x=>x[0]==='prueba')` | `hoytest` rc=0 en HEAD, 59 claves, ninguna `false`, sin errores |
| Revisor 2 #3: 3 o 4 veces con el recorrido de por medio | «Si el recorrido lo cortó a la vista, esa espera cuenta como su vuelta … dos veces como máximo, tres si ya lo habían tapado antes del recorrido» | `if(e._ach)achVuelve.add(e._ach)` en `startTour` (2675) | `at1d` caso c pasa en HEAD y **falla en 46a2a480** (`volvio_tras_Y: 1`). Mi sonda E (el recorrido corta la **segunda** salida): sale 3 veces y después de «Y» no vuelve (`vuelve_tras_Y: 0`, `achVuelve: []`). El camino de 4 veces que el revisor 2 leyó en el código ya no existe. |

Revisor 2 #5: la mitad de «Borrar todo» **sí queda cubierta** por la mirada a `S.earned`: mi sonda B (último «Ya pagué» → «Pago anotado» tapa el logro → Más → «Borrar todo» → confirmar) da **0** avisos de logro en HEAD y **1** en 46a2a480; `S=sample()` deja `S.earned` vacío y `toast()` lo descarta. «Cargar un ejemplo» (sonda D): 0 con el ejemplo base, porque ese ejemplo no cumple «Un mes al día»; si el ejemplo que se carga sí lo cumple, el aviso viejo saldría (sería uno de los que el ejemplo gana de todos modos). La recarga de `swGo` en el hueco sigue sin cubrirse: el aviso se pierde y el logro queda ganado; viene de antes y es raro. #6 y #7 son información y no se tocaron, como se dijo.

## Hallazgos, del más grave al menos grave

### 1. Baja · deshacer y volver a anotar el mismo pago en seguida: el logro se anuncia dos veces (nuevo en la v7.96, no lo arregla la mirada a `S.earned`)
Sonda U (`sonda3.py`, reloj fijo 31 oct, 390 × 844): «Ya pagué» del último pago del mes desde Hoy («Pago anotado» tapa a «Un mes al día») → Progreso → «Deshacer el último pago» → confirmar → Hoy → «Ya pagué» otra vez, todo seguido (~1,5 s de esperas reales). Salen **dos** «Logro nuevo: Un mes al día», 2,8 s aparte: el de la fila (`achLater`, puesto por 6at.1) y el nuevo de `checkAchievements`. Los dos pasan la mirada a `S.earned` porque al salir el logro ya está ganado otra vez.

| copia | veces |
|---|---|
| v7.95 (`s795`) | 1 |
| 1e3660c9 (`s796b`) | 2 |
| 46a2a480 (`s796c`) | 2 |
| HEAD (c0c9189a) | 2 |

Con 2 s de espera entre deshacer y volver a pagar (sonda U2) sale una sola vez; con 3,5 s también. O sea, la ventana es corta: hay que abrir «Ya pagué» antes de que «Último pago deshecho» se vaya y la fila revise el logro. El spec dice «Un logro que se gana de nuevo después de deshacer cuenta como nuevo»: cuenta como nuevo, pero el viejo no se descarta. Arreglo pequeño si se quiere (spec primero): en `achToast` no encolar un texto que ya está en `achLater` (`if(achLater.includes(m))return;`), o vaciar de `achLater` lo que ya no está ganado en `undo-pay`. Lo decide quien construye; no bloquea.

### 2. Información · cambiar de idioma entre ganar y mostrar: sale en el idioma viejo, no se descarta
Sonda L: logro tapado por «Pago anotado», `S.lang='en';save();render(true)` (lo mismo que el botón de Ajustes), después sale **«Logro nuevo: Un mes al día»** en español, una vez; `achId` lo tiene con `ontime1` y `S.earned` lo incluye. No se descarta mal (la pregunta del encargo) y no se pierde. El texto se arma con `t()` al ganarlo (3557) y se guarda armado: eso es así desde que existe `achLater` (v7.83) y `toastLater` (v7.29); `achId` no lo cambia. En la v7.95 este mismo camino perdía el aviso del todo (sonda L sobre `s795`: 0 avisos), así que no es comparable y no es de esta entrega.

### 3. Bien · `achId`: memoria y textos iguales
- Crece como mucho a un registro por texto distinto de «Logro nuevo: …»: 26 logros × 2 idiomas. Acotado. Después de mis sondas tenía 3 registros.
- No hay dos logros con el mismo nombre en español ni en inglés (56 claves `ach_*`, sin valores repetidos; el único texto igual en los dos idiomas es «No. {n}», que no es un logro). Si dos logros se ganan a la vez, solo `fresh[0]` se anuncia, como antes; `achId.set` con el texto de ese.
- Un texto que no está en `achId` (las pruebas llaman `achToast('Logro nuevo: Prueba A')`) sale sin mirar `S.earned`: por eso at1c funciona con un logro inventado. En la app real todo pasa por `checkAchievements`, el único que llama `achToast` (dos llamadas, ambas ahí).

### 4. Bien · las pruebas pueden fallar y prueban lo que dicen
- `at1c`: pasa en HEAD (a1 `_ach` = texto del logro, `achVuelve` 0; a2 y b2 vuelven exactamente una vez; c común con `_ach null`). En 1e3660c9 falla en a1 con el error que busca. Rc y JSON en `at1c-head.log` y `at1c-s796b.log`.
- `at1d`: pasa en HEAD (a 0 veces y no ganado; b 1 vez; c vuelve tras el recorrido, «Y» lo tapa y no vuelve). En 46a2a480: **a falla** (`veces_logro: 1`), **b pasa** (control), **c falla** (`volvio_tras_Y: 1`). Es justo lo que dice su cabecera.
- `hoytest` nuevo contra código viejo: `toastLater` guardaba textos, `'prueba'[0]` es `'p'`, da `false`; lo vi al revés en la revisión 2 (viejo contra nuevo, rc=1). Puede fallar.
- Los tres pasan sin errores de consola (`errores: []`).
- Autoría: los commits dicen «Claude»; no se puede saber si fue otro agente. Las pruebas fallan con la versión anterior, que es lo que pide la regla 12.

### 5. Bien · spec contra código
Leí la frase nueva de 6at.1 contra `toast()`, `startTour`, `endTour` y `achFlush`: lo que se ve a la vista y lo corta el recorrido → `achVuelve.add` (cuenta como vuelta); lo que llega a la fila durante el recorrido → `toastLater` sin tocar `achVuelve` (conserva su vuelta); al final, `toast(m[0],m[1])` mira `S.earned` antes del `tourI` (si se deshizo durante el recorrido, no sale). «Dos veces como máximo, tres si ya lo habían tapado»: at1d c (2) y mi sonda E (3, y no 4). Lo del hallazgo 1 el spec no lo dice ni lo niega.

### 6. Reglas de CLAUDE.md
Spec antes que código en los dos cambios (5bfc8297 → 4540c0ce; de7bbe7e → 30a6815c). Un commit por cambio (7 commits, un archivo cada uno). Caché `homecoming-v7.96` sin cambio: es la misma versión no publicada. Sin lookbehind, sin texto nuevo, sin claves nuevas en I18N, sin `esc()` que aplique, sin datos privados. Worktree limpio. Nada en `main`.

## Lo que no pude revisar
- iPhone real y WebKit: el aviso que vuelve, el recorrido y VoiceOver.
- La tanda completa sobre c0c9189a (`/tmp/claude-0/v787s/todas796/`): al cerrar esta revisión llevaba achtest, anillotest, botonestest, campostest en verde y seguía (cambiartest, cuotastest, etiquetadtest en curso). Yo corrí aparte at1c, at1d y hoytest sobre HEAD, más las sondas.
- `docs/ESTADO.md` no está en el worktree; en el repo principal el registro de errores tiene las dos filas de 6at (3 nov) y ninguna de los hallazgos de las revisiones 1 y 2, que se atajaron antes de entregar, así que no hace falta.

## Cómo llegué aquí
Supuse que las copias `s796b` y `s796c` eran los commits que dicen y lo verifiqué con diff. Pesé más lo que corrí (at1c, at1d, hoytest y seis sondas propias en HEAD y en tres versiones anteriores) que la lectura del código. Duda principal: la gravedad del hallazgo 1, porque la ventana depende de tiempos reales (toasts de 2,6 s y reintentos de 400 ms) que en un iPhone pueden ser otros; lo marco como baja porque el logro queda bien y solo se repite el aviso. Sesgo posible: busqué con más ganas caminos alrededor de `achId` y la fila porque me lo pidieron; el cambio de hoytest y el spec los revisé más rápido.
