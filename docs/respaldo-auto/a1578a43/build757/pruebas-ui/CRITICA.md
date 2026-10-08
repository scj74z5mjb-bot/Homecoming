# Crítica de las pruebas de interfaz (u01–u17, `pruebas/tuitest.py`)

Crítico: otro agente, que no escribió las pruebas ni construye. Fecha: 6 oct 2026. Base: 1ab6204 (`base/`, igual byte a byte a `git show 1ab6204:app/index.html`).
Archivos de la crítica: `critica/` (corridas, sondas, copias mutantes `m1`–`m3`, y `pruebas-antes/`, la copia de las pruebas antes de tocarlas).
**No comprobado en:** iPhone, Safari de iPhone, visor de claude.ai.

## 1. Corrida contra 1ab6204

- Corrida completa (`critica/corrida1.json`, `.txt`): **los 17 fallan por valor**, ninguno por excepción ni por la consola; ningún control falla.
- Después de los cambios (sección 3) se volvieron a correr contra 1ab6204 u04, u06, u07, u10, u16 y u17 (`critica/corrida2.*` y la corrida de u07): siguen fallando por valor, con los controles en verde.
- Contra la copia con los parches del autor (`parche/app`): u06, u07, u16 y u17 pasan con los cambios, así que lo nuevo **se puede cumplir**. u04 sigue fallando porque el parche no lo trae.
- Lo nuevo se vio fallar con el error que busca:
  - `m1` (1ab6204 con `touchmove`+`preventDefault` en `window`): u06 `ok_control_la_hoja_larga_se_desliza_por_dentro` falla (scrollTop 0; con 1ab6204 llega a 340).
  - `m2` (1ab6204 sin el `endTour()` de `openSheet()`): u16 `ok_guarda_no_anima_con_el_recorrido_abierto` falla (la llamada se hace con `recorrido: true`).
  - `m3` (el parche con un contador que suma en cada `openSheet()`/`ask()` y resta una vez): u07 falla, también en los dos `anidadas` nuevos.
  - u10 `ok_todo_oscuro_a_mitad_del_viaje` falla con 1ab6204: 2,2 % de puntos claros en Chromium y 2,0 % en WebKit, con un tope de 1 %.

## 2. ¿Lo que se afirma es lo que dice el spec?

En general sí. Cada `ok_*` cita bien T4a–d, T5, T8 y S 6–7. Las «reglas que salieron» del autor son razonables y quedan para que Wilmer las vea. Hay tres matices:

- **u01 «‹ Atrás» en `--text`:** la maqueta 08 lo trae azul. El autor siguió la decisión del 6 oct («revisá otros textos como Atrás, que esté en blanco también»), que es posterior. Correcto.
- **u05 control «fuera de Ajustes sigue en `--cta`»:** T4a dice «en Ajustes y sus pantallas», así que el control está bien leído. Si Wilmer quería el cambio en toda la app, este control se cambia.
- **u10 «marco y tarjeta apagados durante todo el viaje»:** pide que se apaguen **antes** de que la página se mueva. Un apagado en paralelo con el viaje falla. El spec dice «se apagan… la página viaja… y después se enciende» y la maqueta 10 dice «todo oscuro, sin marco», así que la lectura estricta es la correcta. Regla que salió: primero se apaga y después viaja.

## 3. Lo que corregí (en esta carpeta)

| Caso | Cambio | Por qué |
|---|---|---|
| u04 | `seguir_aqui_deja_lo_escrito` compara `num('sSal')` (o solo los dígitos), no el texto `'1600000'` | M (coma de miles al escribir, 6l S) está aprobado: con M el campo diría «1,600,000» y la prueba daría un rojo falso |
| u06 | control nuevo `ok_control_la_hoja_larga_se_desliza_por_dentro` (hoja de «Tarjeta BAC» con dos pagos, 320×568, dedo por CDP; rueda en WebKit) | un candado que corta todo `touchmove` o pone `touch-action:none` congela las hojas largas, y nada lo atrapaba |
| u07 | `ok_anidadas_pagando_fija_y_suelta_en_Y` y `ok_anidadas_sin_pagar_…` (hoja del mes → «Ya pagué» encima → anotar o cerrar) | es el camino más común de hoja sobre hoja. Un contador que se escapa deja la página fija para siempre |
| u10 | `ok_todo_oscuro_a_mitad_del_viaje`: captura de día ~180 ms después de «Siguiente» (`TUI_MEDIO_MS`), en otro contexto; ≤ 1 % de puntos con luminancia ≥ 200, y solo cuenta si la página se estaba moviendo | el marco se medía solo por `.tour-e/.tour-c`. Si se apagan las rayas pero el hueco claro (el hueco entre los `.tour-block`) sigue viajando, se repite E02 y la prueba pasaba |
| u16 | escena nueva: recorrido paso 2 → «Ya pagué» → «Anotar el pago», con `ok_guarda_no_anima_con_el_recorrido_abierto` | T8 E01 nombra el recorrido y no se probaba. Con T4c el recorrido puede quedar abierto detrás de la hoja, y entonces `payConfirm` llamaría `startViewTransition` con el recorrido abierto. **Pasa con 1ab6204** (es guarda); su caída se vio con `m2` |
| u17 | la hoja del mes queda abierta 6 s (antes 3,5) | un aviso atrasado con un tiempo fijo de 4–5 s, que no mira la hoja, pasaba |

La tabla de `pruebas/tui/LEEME.md` tiene un apartado nuevo con estos cambios.

## 4. Dos implementaciones equivocadas por grupo: ¿se atrapan?

| Grupo | Implementación equivocada | ¿Se atrapa? |
|---|---|---|
| T4a (u02, u05) | `.door{color:var(--text)}`: el rótulo también queda en `--text` | Sí (control: rótulos en `--accent`) |
| | `#fff` fijo en vez de `--text` | Sí (de día, u02 y u05 corren claro y oscuro) |
| | `.btn.soft` en `--text` en toda la app | Sí (u05 control en Deudas) |
| T4b (u03, u04, u05) | «Atrás» arriba de «Guardar» | Sí |
| | el rótulo con `display:none` (el lector no lo lee en VoiceOver) | Sí (`rotulo_sigue_para_el_lector`) |
| | «sucio» que compara el texto con formato («1,450,000» ≠ «1450000») y siempre pregunta | Sí (u03: sin cambios no abre `#confirm`) |
| | reusar `sy_go` / «Continue» | Sí (u04, textos exactos ES y EN) |
| T4c (u06–u09) | `overflow:hidden` en vez de `position:fixed` | Sí |
| | soltar con `scrollTo(0)` | Sí (`suelto_en(Y)`) |
| | contador que se escapa (suma en cada `openSheet`) | Sí (u07 original y `anidadas`, `m3`) |
| | seguro que suelta siempre en `visibilitychange` | Sí (u08) |
| | sigue con `touchmove`+`preventDefault` | Sí (u09 y el control nuevo de u06) |
| T4d (u01) | Ajustes como `#sheet` a pantalla completa | Sí (`sin_hoja`) |
| | pantalla sin entrada en el historial: el atrás del navegador sale de la app | Sí |
| | «Atrás» vuelve siempre a Hoy | Sí (se abre desde Progreso) |
| T5 (u10–u15) | se apagan las rayas pero el hueco claro viaja | **Antes no; ahora sí** (u10 imagen) |
| | viaje de 300 ms | Sí |
| | el círculo late 3 veces (B) | Sí (a los 6,5 s) |
| | el círculo para solo al tocar «Ya pagué» o el círculo | Sí (toque en lo oscuro) |
| | el círculo late con «reducir movimiento» | Sí |
| | dedo apoyado sin el respaldo de los 6 s | Sí (u14 b) |
| | interruptor declarado y nunca leído | Sí (u13 y u14/u15: la copia con `false` se comporta nuevo) |
| T8 (u16, u17) | la guarda solo mira `#sheet` | Hoja: sí. Recorrido: guarda nueva. Confirmación: **no** (no hay un camino natural que llame `transition()` con `#confirm` abierto; se queda sin probar) |
| | el logro se descarta en vez de esperar | Sí (`logro_sale_al_cerrar`) |
| | el logro sale con un tiempo fijo | **Antes no; ahora sí** (6 s) |

## 5. Lo que falta (sin arreglar; decide el constructor o Wilmer)

1. **Tema o idioma dentro de Ajustes en pantalla completa:** si `render()` vuelve a la pestaña, tocar el tema saca a la persona de Ajustes. u03 abre Tema y vuelve sin cambiarlo. Sugerido: cambiar el tema y el idioma desde la pantalla y comprobar que sigue en Ajustes. CLAUDE.md lo pide solo para la bienvenida y Armá tu plan, así que es lo más cercano a lo aprobado y no una regla escrita.
2. **Recargar con Ajustes abierto** (atrás del navegador después de recargar): no se prueba.
3. **Ajustes y sus pantallas a 320, 360 y 390 px** (márgenes, botones de borde a borde): queda para `margenestest` y `botonestest`, que el spec manda reescribir con la opción 2 (journey, nametest, márgenes y 11 casos de qtest). Estas pruebas no lo cubren.
4. **T8 E01 con una confirmación abierta:** no hay escena (ver la tabla).
5. **E05/E08 (salta arriba al cerrar en el iPhone):** no se reproduce en WebKit de escritorio. El spec manda un diagnóstico solo en el enlace de prueba. Sin prueba.
6. **WebKit no tiene dedo:** en u06 la parte de dedo y rueda de WebKit pasa ya con 1ab6204 (la rueda sobre la hoja no mueve lo de atrás). En WebKit solo cuenta `position:fixed` y la vuelta a Y. Lo de Safari de iPhone (la barra que se mueve, el salto al soltar) solo se ve en el teléfono.
7. **u14 c con 1ab6204** no prueba «lo trae»: la precondición ya falla, porque abre con el dedo. Con SW_BRINCO, `startTour` puede dejar de hacer `scrollTo(0)` y entonces «lo trae» sí importa: hay que mirarlo cuando exista el cambio.
8. **u13** no tiene control con 1ab6204, porque no hay copias que probar. El autor lo dice.

## 6. Fragilidad

- **Tiempos:** u10 (450–700 ±34 ms; encendido 120–340 ms), u11 (150–400 ms, ≥ 3 cuadros intermedios), u14 (reloj de pared, 5,5–7,5 s), u17 (≤ 3 s) y ahora u10 imagen (la captura a ~180 ms tiene que caer en el viaje; si no cae, falla con `moviendo: false` y se ajusta con `TUI_MEDIO_MS`). Con la máquina cargada: `REPETIR=1`. Entre la corrida guardada del autor y las mías, las claves de tiempo que fallan son las mismas en u10, u12, u14, u15 y u17. En u11 hay cuatro claves de más (`fundido_no_mas_corto_que_150_ms`), pero es porque la corrida guardada es anterior a esa clave, no porque la prueba sea inestable. La corrida guardada (`corrida-1ab6204.*`) **está vieja**: no trae esa clave ni los cambios de la sección 3. Las mías están en `critica/`.
- **Reloj:** `page.clock.install` falsea también `requestAnimationFrame` y `performance.now`. Los «cuadros» del muestreo son pasos del reloj falso (~16 ms) y no pintadas reales, aunque el tiempo corre a ritmo real. Las animaciones CSS corren con el reloj real y se leen bien con `getComputedStyle`. Si el constructor mueve la página con rAF propio, también corre con el reloj falso. Funciona, pero conviene saberlo si algo da raro.
- **Puertos:** al azar entre 20000 y 60000, probado libre, y se reintenta si se ocupa entre la prueba y el uso. Bien. Cada copia con interruptor levanta su propio servidor.
- **Nombres internos de los que dependen las pruebas** (si se renombran, la prueba da falso, no excepción): `tourI`, `startTour`, `tourEl`, `tab`, `S`, `I18N`, `num`, `answer`, `KEY`, `#tourNext`, `#tourSkip`, `#tourHole`, `#tourLayer`, `#tour`, `#tourB`, `#tourT`, `#sheet`, `#shade`, `#confirm`, `#confirmText`, `#confirmNo`, `#toast.on`, `.focus-card`, `#hoursCard`, `#planHead`, `header [data-action=settings]`, `.brand`, `.door .val`/`.dl`, `.btn.soft`, `[data-action=month|pay|pay-confirm|reset|undo-pay|edit|debt-remove|budget]`, `#sSal` y los demás ids de campos de Ajustes.
- **El círculo** se busca por su forma: redondo de 14–100 px, centrado sobre `#view [data-action=pay]`, fondo gris translúcido y `pointer-events:none`. Un anillo con fondo transparente no cuenta como «gris translúcido» (la maqueta 11 lo trae relleno).
- La corrida completa tarda unos 9 minutos.

## 7. Lista final de casos

u01 Ajustes en pantalla completa · u02 valores en `--text` · u03 «Atrás» bajo «Guardar» y rótulo oculto · u04 «¿Salir sin guardar?» (comparación por número) · u05 «Más» y «Tu respaldo» · u06 candado con una hoja (+ hoja larga que se desliza) · u07 contador (+ hojas una sobre otra) · u08 seguros · u09 candado en el recorrido · u10 «Siguiente» (+ todo oscuro a mitad del viaje) · u11 «Saltar» · u12 paso 2 y círculo · u13 interruptores · u14 dedo apoyado · u15 brinco · u16 E01 (+ guarda del recorrido) · u17 E14 (6 s con la hoja).

## 8. Lo que el constructor tiene que saber

1. Interruptores escritos así: `const SW_QUIETA=true` (también `SW_VIAJE`, `SW_ACLARA`, `SW_PUNTITO`, `SW_APOYADO`, `SW_BRINCO`), junto a `SW_DEDO`. Con `let` o leídos de otro lado, u13–u15 no los encuentran.
2. Con el interruptor en `false` la app vuelve a lo de v7.55/1ab6204 en eso: viaje de 250–350 ms con el marco encendido, el hueco solo en el botón, sin círculo, sin candado en el recorrido, abre con el dedo y brinca.
3. El candado es uno solo y mira lo que de verdad está abierto (hoja, confirmación o recorrido). La hoja de adentro se sigue deslizando con el dedo. Hoja sobre hoja no puede dejar la página fija.
4. Durante el viaje de «Siguiente», la pantalla queda **toda oscura**: sin rayas y sin hueco claro, con la capa oscura puesta. Primero se apaga y después viaja. Se enciende con un fundido de 0,2 s al llegar.
5. `transition()` no anima con hoja, confirmación ni recorrido abiertos, aunque el recorrido siga abierto detrás de «Ya pagué».
6. El aviso de logro espera a que se cierre la hoja, sin tiempo fijo, y sale a ≤ 3 s del cierre.
7. «Atrás» de los datos compara el **número**, no el texto con formato (M viene).
8. En el mismo commit cambian qtest q12, tourtest «animacion», y (con la opción 2) journey, nametest, márgenes y 11 casos de qtest (spec T4b, T4d y T5).
9. Correr `CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome python pruebas/tuitest.py`. Si algo de tiempos falla, correr `REPETIR=1` antes de creerlo.
