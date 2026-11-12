# Unión de proto/t-ui y proto/t-txt sobre v7.56 · informe

Worktree `/home/user/Homecoming/.claude/worktrees/l-cambiar`, rama `proto/l-cambiar`. Base 1ab6204 (v7.56). Punta: **717332f** (push hecho; `origin/proto/l-cambiar` = 717332f, comprobado con `git fetch`).
Uní `origin/proto/t-ui` (81e7d02) y `origin/proto/t-txt` (22965fc) con merge commits, sin rebase ni force. No toqué `main`, `claude/dreamy-faraday-wt46rh` ni el spec.

**No comprobado en: iPhone, Safari de iPhone, visor de claude.ai.** Todo se midió en Chromium 1194 y en WebKit de escritorio (Playwright); WebKit de escritorio no es el Safari de iPhone.

## Resultado en una línea

Las 38 pruebas (las de CLAUDE.md más `tuitest`, `ttxttest`, `tourtest`, `primerusotest`, `iniciotest`, `cambiartest`, `ntest`) salen con código 0 sobre la unión; contra la rama de textos no se perdió ni un valor que era `true`; contra la de interfaz solo se pierden los que T6 quitó a propósito (el recibo); `mathcheck` igual (240 + 400 escenarios, 0 diferencias); la interacción que ninguna rama tenía sola (paso 3 del recorrido → «Tu mes») se probó y pasa en las dos motores.

## Commits

| Commit | Qué |
|---|---|
| 031420e | Merge de `proto/t-ui` (81e7d02). Sin conflictos (la rama sale de 1ab6204 y `l-cambiar` no tenía nada nuevo) |
| 26b4fd5 | Merge de `proto/t-txt` (22965fc). 4 conflictos, resueltos abajo |
| 717332f | `app/sw.js`: `homecoming-v7.57` (commit aparte). Es la única línea que cambia |

## Conflictos y cómo se resolvieron

1. **`app/index.html`, acción del clic (`case 'home'`, `'set-close'`, `'until'`, `'tab'`).** t-ui puso `setScr=null` (Ajustes es pantalla) en `home` y `tab` y agregó `set-close`; t-txt agregó `case 'until':` (cae a `'tab'`) y `block:b.dataset.block==='start'?'start':'center'` en el desplazamiento. Quedó: `home` y `set-close` de t-ui; `until` de t-txt; **un solo `tab`** con las dos cosas. Lo comprobé con un script: la línea resultante es exactamente la de t-txt más `setScr=null;` (la aserción falla si difiere en algo más). Sin marcadores `<<<<<<<` en ningún archivo; sin `(?<=` ni `(?<!` en `app/index.html` (0 en HEAD y 0 en el diff contra 1ab6204).
2. **`CLAUDE.md`:** las dos líneas (`tuitest.py` y `ttxttest.py`), una tras otra.
3. **`pruebas/margenestest.py`:** la lista `SHEETS` de t-ui (Ajustes como pantalla; su hoja chica de un dato y de Idioma sí es hoja) sin `shUntil()`, que t-txt quitó (el recibo se fue).
4. **`pruebas/v751/r10-04.py`:** la lista `HOJAS` de t-ui (`shSetField` por `shSettings();shSetField('sal')`) sin `shUntil`.

Lo que se unió solo, sin conflicto, pero donde las dos ramas tocaron cosas vecinas, lo revisé a mano (hunks de las dos ramas a menos de 25 líneas uno de otro: 8 lugares). Son la línea `const WEBP=` (T3, las imágenes de noche del tarrito; al lado, CSS de t-ui), las dos líneas `eb_until/until_open` del diccionario (ES y EN, al lado de las claves del recorrido de t-ui), la tarjeta «Hasta que te paguen» de Hoy, `transition()` y la acción del clic. No hay choque de significado. Las pruebas que cambiaron las dos ramas (`primerusotest`, `qtest`, `v727test`, `v751/r7-08`) quedaron con los dos cambios y pasan.

## Suite (valor por valor)

Corrida sobre 717332f, en `union/suite/` (38 programas, todos código 0; `union/suite/_resumen.txt` trae los segundos). Tanda 1 sola y en orden (`tuitest` con `REPETIR=1`, `ttxttest`, `tourtest`, `hoytest`, `primerusotest`, `v729test`); tanda 2 en dos carriles. Leí los valores con `union/comparar.py` (no solo los códigos): cada hoja de cada JSON, los booleanos que eran `true` y dejaron de serlo, los `false` nuevos.

- **tuitest:** 17/17 a la primera (`inestables: []`, `fallaron_*: []`). **ttxttest:** 28/28 (Chromium). **primerusotest:** código 0 (con la espera de 1,1 s de 81e7d02). **tourtest:** código 0 (1249 s).
- **Contra 22965fc (rama de textos), `txt/suite/nuevo/`:** true→no-true **0** en todas las pruebas. Las diferencias de valor son medidas de la interfaz que cambia T4 (p. ej. `achtest` `ajustes_abajo` 97 → 0, `qtest` q43/q46 con Ajustes y botones) y las 3 frases nuevas de T4b (`invariantes` i18n 850 → 853 por idioma, paridad 1:1 verificada).
- **Contra 81e7d02 (rama de interfaz), `ui2/suite/`:** true→no-true **55**, todos de lo que T6 y 6l Q cambiaron adrede (el recibo se quitó; `l08`/`l14` pasan a las claves de Q1; q36 pasa a ₡79,000). Son exactamente los mismos 55 que salen al comparar la rama de textos sola contra 1ab6204: la unión no pierde nada que la rama de textos no hubiera perdido ya. Desglose: listatest 18 (l08, l14 y las 16 de l32 con el recibo), rtest 19, v729test 7, v727test 6, v734test 3, qtest 2 (q16 `ok_vuelve_al_recibo`, q36 `ok_B_total_sigue_80000`). Comprobado con `diff` del conjunto de claves: igual. (En esa comparación `primerusotest` sale 1 → 0 porque la corrida de `ui2/suite` era la que 81e7d02 arregló.)
- **Contra 1ab6204, `ui/suite-base/`:** los mismos 55 (los de T6/Q) y nada más. Único «false nuevo»: `qtest` q39 `B_tras_abrir[1][2]` / `A_tras_volver[1][2]` (dato informativo `d.onb===true`; en la base q38/q39 no corrían porque esa copia no era un repositorio git; en el worktree sí corren y pasan).
- **tourtest vs 81e7d02:** 0 true→no-true. Una diferencia con sentido: «Ver de dónde sale» a 320 px queda 21 px más arriba (`chica/ver_de_donde_sale_320`), porque Hoy ya no lleva la billetera (T6). El resto son conteos de cuadros.
- **mathcheck:** `scenarios` 240, `mismatches` 0, `new_scenarios` 400, `new_mismatches` {}, `faltan_scenarios` 240 con `faltan_mismatches` 0, `faltan_first_in_rank` 0 y `faltan_extra_while_own_debts` 0, `plan_end_mismatches` 0.

## Lo que ninguna rama probaba sola: paso 3 del recorrido → «Tu mes»

El spec 6l T6 lo deja pendiente («probar el paso 3 del recorrido, que cambia de pestaña en medio»), y T5 (candado, viaje a oscuras, recorrido quieto) y T6 (el clic cae a `'tab'`) vivían en ramas separadas. Escribí `union/paso3.py` (no está en el repositorio): con clic de verdad en «Ver de dónde sale ›» desde el paso 3, a 390, 360 y 320, de día y de noche, con mouse y con toque (Chromium) y en WebKit. Mide: terminó en Tu plata; recorrido cerrado y sin hoja; **candado suelto** (`body` sin `position:fixed`, `LK.on` falso); el título «Tu mes» a la vista con el criterio de `t6a` (bajo el encabezado y en el tercio de arriba); `S.tourStep={t:'today',i:3}` guardado; y el atrás del navegador vuelve a Hoy sin candado. Más un control sin recorrido.
- **18 de 18 pasan** (14 casos con recorrido + 4 controles). Nota: mi primera versión midió mal (miré la tarjeta, no el título) y dio 14 «malos»; lo corregí a mano y lo dejé con el criterio de `t6a`.
- **Puede fallar:** con un mutante (`'until'` sin cerrar el recorrido) fallan 10 de 10 (recorrido abierto, candado puesto); con otro (`block:'center'` en vez de `start`, solo Chromium) fallan 3 de 10, todos a 320 px (con recorrido, de día y de noche, y el control sin recorrido); a 390 y 360 el título cae igual dentro del tercio de arriba, así que a esas alturas la prueba no ve ese desplazamiento (en `ttxttest` t6a, a 390 × 700, sí lo mide).
- Además `union/ingreso.py`: desde «Tu mes», tocar «Te llega al mes» abre la hoja del sueldo directo sobre Tu plata (no pasa por la pantalla de Ajustes), con el candado puesto y la página en el mismo `y` (454); Escape la cierra y la página no salta. Igual en Chromium y WebKit.

## Humo en WebKit (motor de Safari de escritorio)

- `ttxttest` completo con `MOTOR=webkit`: 28/28 (`union/webkit-ttxttest.txt`).
- `union/humo_wk.py` (el de la rama de interfaz apuntado a la unión): Ajustes en pantalla (sin pestañas, 10 filas), «¿Salir sin guardar?» con «Salir»/«Seguir aquí», «Más», candado con la hoja del mes, pago desde la hoja, paso 2 con el texto nuevo, «Saltar» suelta el candado; de día y de noche, sin errores de consola.
- `tuitest` incluye casos en WebKit (u06–u12, u15–u17): pasaron.
- Capturas de la unión (WebKit): `union/capturas/u-tour3-390-light.png`, `u-tumes-390-light.png`, `u-tumes-320-dark.png` (paso 3 con «Ver de dónde sale ›» iluminado; «Tu mes» con «−» en las salidas). A 320 de noche, «Apartá tu ahorro de emergencia» pasa a 3 renglones (lo anotó el grupo de textos: WebKit usa otra letra; en Chromium son los renglones de 1ab6204).

## Reglas que salieron al construir (para el visto bueno de Wilmer)

1. **Una sola entrada del clic para «Ver de dónde sale ›» de Hoy:** `until` cae a `tab` y por eso hereda los dos cambios (sale de Ajustes si estabas ahí, y termina el recorrido). Con el recorrido abierto, tocar esa puerta en el paso 3 termina el recorrido y lo deja guardado en el paso 3 (`S.tourStep`), como ya había decidido el grupo de textos; con el candado de T5 se suelta antes de bajar a «Tu mes».
2. **Las dos listas de pruebas (`margenestest`, `v751/r10-04`) no tienen `shUntil` y sí tienen Ajustes como pantalla.** Ninguna de las dos aserciones se aflojó.
3. **Caché `homecoming-v7.57`**: la unión sube un número aunque trae dos ramas; las dos entregaron sin tocar `sw.js` (como pedía la tarea).

## Lo heredado que sigue abierto (de los informes de las dos ramas, sin cambios)

- **u15** (tope de 60 px en WebKit) es inestable (~40 %) con y sin 420a7ca; en esta corrida pasó a la primera con `REPETIR=1`. Decide quien escribió u15 / Wilmer (informe de t-ui, segunda ronda).
- **420a7ca** (el viaje a oscuras al abrir solo si la página va a más de 400 px) se quedó como estaba.
- De t-txt: lo de más cuando ya no queda ninguna deuda tuya va a «Faltan de anotar» (q1a lo informa; decide Wilmer); frases del paso 4 con dos o más deudas tuyas y «Faltan de anotar» más pequeña o más cara pueden ser falsas (falta texto de Wilmer); atrás desde «Tu mes» vuelve a Hoy arriba, no a la tarjeta; el error de dedo solo se dispara desde la hoja de la deuda; el «−» de «Tu mes» cuelga entre columnas (`margin-left:-.6em`), no comprobado en iPhone.
- De t-ui: la opción 2 de Ajustes (pantalla dentro de la página, con hojas encima para cada dato); E05/E08 (salta arriba al cerrar en el iPhone) sin versión de diagnóstico; el candado y el dedo apoyado solo se ven en el iPhone.

## Lo que falta

- **Un error mío contra las reglas de la tarea:** al revisar los hunks vecinos imprimí, por descuido, los primeros 260 caracteres de la línea `const WEBP=` (base64, sin significado; la regla pide no imprimirla nunca). No imprimí más ni la escribí en ningún archivo. Lo anoto para el registro de errores de `docs/ESTADO.md` (la regla que lo evita: usar siempre `cut -c1-N` sobre un `grep` que excluya `^const WEBP=` o filtrar la línea antes de imprimir un `git diff`).

- **Revisión independiente (regla 12):** no pasé la unión por `revisor-entrega` ni `revisor-iphone`. Esta sesión no tiene la herramienta para lanzar agentes (solo existe para listarlos y escribirles). Le toca a quien me lanzó, antes de mostrarle nada a Wilmer. Lo que hice en su lugar: comparar todo contra tres referencias, un mutante por cada prueba nueva que escribí y la lectura de cada línea que resolví a mano; no sustituye a un revisor de otro modelo.
- **Enlace de prueba aparte:** no publiqué nada. Esto va primero a un enlace de prueba, no al que Wilmer ya usa (regla 12).
- **`paso3.py` e `ingreso.py` no están en el repositorio.** `paso3.py` cubre el pendiente del spec (paso 3 del recorrido) y se vio fallar con dos mutantes; si se quiere en la suite hay que agregarlo a `pruebas/` y a CLAUDE.md (no lo hice: no era lo pedido).
- **El Safari de iPhone** (barra del navegador al fijar el `body`, salto al soltar, dedo apoyado, viaje del recorrido, círculo del paso 2, Ajustes en pantalla completa) no se probó.
- **Trailers de commit:** los tres commits que hice dicen `Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>` (el modelo con el que corro y lo que pide la instrucción de atribución de esta sesión), no `Claude Opus 5.5` como decía la tarea; la línea `Claude-Session:` es la pedida. Los commits de las dos ramas traen `Opus 5.5` o `Sonnet 5.5` según la ronda y no los toqué.
- La comparación contra las referencias usa corridas hechas por otros constructores en otro momento (`ui/suite-base`, `ui2/suite`, `txt/suite/nuevo`); lo que cambia solo (tiempos, puertos, códigos al azar) se separa, y lo que aparece como cambio de valor sin ser booleano lo revisé en `achtest`, `invariantes` y `qtest`; `listatest` (326), `rtest` (137), `tuitest` (637) y `margenestest` (88) tienen muchas diferencias numéricas de medidas de pantalla que **no** leí una por una (los booleanos sí).

## Archivos

Todo en `/tmp/claude-0/-home-user-Homecoming/a1578a43-80b8-53b9-834a-5835530c6961/scratchpad/build757/union/`:
`suite/` (salidas y `_resumen.txt`), `suite.sh` (el script de las tandas), `comparar.py` y `cmp-*.txt` (comparaciones contra `ui/suite-base`, `ui2/suite`, `txt/suite/nuevo`, y base contra cada rama), `paso3.py` + `paso3.txt` + `paso3-mut1.txt`/`paso3-mut2.txt`, `ingreso.py`, `humo_wk.py` + `humo_wk.json`, `webkit-ttxttest.txt`, `cap.py` + `capturas/`.
