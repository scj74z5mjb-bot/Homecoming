# Grupo UI de 6l T (T4, T5, T8 y 6l S 6–7) · informe del constructor

Worktree `/home/user/Homecoming/.claude/worktrees/t-ui`, rama `proto/t-ui`, base 1ab6204 (v7.56). Todo con push.
Sin caché nuevo (`app/sw.js` no se tocó). No toqué el spec, `main` ni `claude/dreamy-faraday-wt46rh`.

**No comprobado en:** iPhone, Safari de iPhone, visor de claude.ai.

## Resultado en una línea

Las 17 pruebas de `pruebas/tui/` pasan (Chromium con dedo y WebKit); la suite completa de CLAUDE.md pasa sin regresiones valor por valor contra 1ab6204 (38 programas con código 0 en la corrida final de 81e7d02; detalle en «Suite contra 1ab6204» y en «Segunda ronda»); mathcheck igual a la base (240 + 400 escenarios, 0 diferencias).

## Commits (en orden)

| Commit | Qué |
|---|---|
| f8598c7 | Pruebas `pruebas/tui/` u01–u17 y `tuitest.py`, copiadas sin cambiar aserciones; línea en CLAUDE.md debajo de listatest.py |
| 2c57795 | **T4a** `.door .val` en `--text` (Ajustes y Progreso); botones secundarios de las hojas de Ajustes en `--text` |
| d0e82f0 | **T4b** «Atrás» bajo «Guardar» (y bajo el selector en Idioma y Tema); «¿Salir sin guardar?» con «Salir» y «Seguir aquí» (textos nuevos ES/EN); compara el número (`numS`); rótulo escondido a la vista (`.sr`); «Atrás» antes de «Borrar todo» en «Más» y de «Borrar mi respaldo» en «Tu respaldo»; q12 de qtest |
| 8561534 | **T4c** un solo candado (body `position:fixed; top:−Y`, `scrollTo(Y)` al soltar), contador sacado de lo abierto, seguro en `visibilitychange`/`pageshow`, try/catch; `pgY/pgTo/pgH` |
| 17a92ac | **T4d** opción 2: Ajustes es pantalla dentro de la página; pruebas reescritas (journey, nametest, margenestest, qtest 11 lugares, helpers y selectores de otras) |
| 2a212ca | **T5 SW_QUIETA** el recorrido usa el candado; sin `touchmove`+`preventDefault`; tourtest «final» mide con `pgY` |
| d46f959 | **T5 SW_VIAJE** «Siguiente»: apaga (120 ms) → viaja oscuro → enciende (0,2 s); «Saltar» con fundido de 220 ms; tourtest «animacion» cambia en el mismo commit |
| d0a8fe3 | **T5** texto `ct_today2_b` ES/EN |
| 89a3204 | **T5 SW_ACLARA** paso 2 ilumina `.focus-card` entera |
| d1dc893 | **T5 SW_PUNTITO** círculo gris translúcido que toca (A, siempre) |
| b192d4e | **6l S 6 SW_APOYADO** no abre con un dedo; abre al soltar o a los 6 s |
| d908611 | T5 viaje: curva suave (después reemplazada en 6ad31a6) |
| 8a38233 | **6l S 7 SW_BRINCO** al volver de la hoja abierta desde el recorrido, la página se queda |
| a55e5af | T5 viaje: hasta 700 ms si el camino es largo (después reemplazado en 6ad31a6) |
| 17f20f9 | **T8 E01** `transition()` no anima con hoja, confirmación o recorrido abiertos |
| 1e0d556 | **T8 E14** «Logro nuevo» espera a que se cierre la hoja |
| 6db4ba0, b66854d, 656d561, ecad35e, 39bd4ec, a4ad797 | Pruebas existentes adaptadas al cambio aprobado (v710, hoytest, v725test, v727test, v751 v750-7/8, primerusotest, ntest); solo pruebas |
| 20b0a4b | **T8 E14** el logro que esperó no tapa otro aviso a la vista (lo vio qtest q28/q30/q32/q36); `corregir_saldo` de qtest quita el aviso viejo antes de guardar |
| 6ad31a6 | **T5** viaje final: «Siguiente» 550 ms fijos con velocidad en trapecio; 650 ms solo al abrir lejos (>400 px) |

## Qué falló antes (contra 1ab6204) y ahora

- `ui/antes.txt`: los 17 casos fallan por valor, ninguno por excepción ni consola, todos los controles en verde (igual que la crítica).
- Ahora: los 17 pasan (`ui/suite1/tuitest.txt`). u10 dio un rojo una vez en Chromium con la máquina cargada (dos suites a la vez); `REPETIR=1` lo marcó «inestable» y pasó en las corridas siguientes.

## Reglas que salieron al construir (para el visto bueno de Wilmer)

**Ajustes (T4)**
1. En la opción 2, cada dato, Idioma, Tema, «Tu respaldo» y «Más» siguen siendo hojas encima de la pantalla de Ajustes (T4b dice «la hoja de cada dato»; maquetas 06 y 07). «Ajustes y sus pantallas» (T4a) se leyó como Ajustes y esas hojas.
2. Con la hoja de un dato abierta, las filas de Ajustes de atrás se esconden: si no, el rótulo se ve dos veces (el de la fila oscurecida y el título de la hoja). Arriba quedan «‹ Atrás», el dibujo y «Ajustes».
3. Lo de una hoja cerrada se borra a los 400 ms (al terminar de bajar); antes quedaba escondido en la página.
4. «‹ Atrás», el atrás del navegador y Escape vuelven a la pestaña y al lugar donde estabas; si entraste con el engranaje, el foco vuelve a él. El engranaje se esconde en Ajustes (como en Armá tu plan); el tema del encabezado sigue y no te saca de Ajustes; cambiar el idioma tampoco.
5. «Cerrar todo» (`closeSheet(true)`: restaurar un respaldo, conectarse a otro teléfono, activar el respaldo, cargar un ejemplo, «Ver el recorrido otra vez», el logo) sale también de Ajustes, como cuando Ajustes era la hoja de abajo. Así restaurar vuelve a la pestaña, como antes.
6. Con Ajustes abierto se anotan los logros igual (antes la pestaña de atrás lo hacía). Sin esto, dos teléfonos quedaban distintos mientras uno estuviera en Ajustes (lo vio v751 r4-02).
7. Con Ajustes abierto no se recarga sola la versión nueva (como con una hoja abierta).
8. «Seguir aquí» y «Salir» van en la confirmación de siempre (colores de la confirmación, no `--text`).
9. Recargar con Ajustes abierto vuelve a Hoy (Ajustes no se guarda); comprobado en Chromium y WebKit.

**Candado (T4c)**
10. El «contador» se saca de lo que de verdad está abierto (la hoja y las de su pila, la confirmación y, con SW_QUIETA, el recorrido) cada vez que pasa `navSync`; no se suma y resta en cada apertura. Así una hoja sobre otra o un cierre perdido no dejan la página fija.
11. Mientras está fija, la página se mueve cambiando el `top` del body (`pgTo`); `render()` sube con `pgTo(0)`.

**Recorrido (T5)**
12. «Saltar» con fundido va bajo SW_VIAJE (no tenía interruptor propio). «Listo» (el último «Siguiente») cierra como antes, sin fundido: el spec solo nombra «Saltar».
13. El viaje de «Siguiente» dura 550 ms fijos con velocidad en trapecio (arranca y frena en el primer y último 20 %, en el medio 1,25 veces el promedio). Al abrir un paso lejos (más de 400 px; volver de «Ya pagué» al paso 3 son unos 630 px) dura 650 ms y abre ya oscuro. Con 700 ms, pruebas que esperan 0,7–0,9 s tocaban el paso a medio viaje; con la curva de 300 ms, WebKit saltaba 60–80 px por cuadro.
14. #tourVeil (pieza nueva de la capa) oscurece lo de adentro de la caja mientras el paso está apagado: así «todo oscuro» incluye el hueco claro.
15. Con SW_QUIETA el primer intento de gesto sigue sacudiendo la tarjeta (touchmove pasivo, sin `preventDefault`).
16. SW_ACLARA: tocar cualquier cosa de la tarjeta iluminada («Ver los 3 pagos del mes» incluido) cuenta como hecho, igual que antes «Ya pagué».
17. El círculo vive dentro de «Ya pagué» (46 px, `rgba(140,144,152,.55)`, `pointer-events:none`); «primer toque» = el primer `pointerdown` en cualquier lugar; después queda quieto y a la vista (como con «reducir movimiento»).
18. SW_APOYADO se aplica a los consejos de pestaña (`tipsMaybe`), no al recorrido que vuelve después de una hoja (`tourBack`).
19. SW_BRINCO: solo `tourBack` (volver de la hoja) llama `startTour` sin redibujar ni subir; las otras entradas suben arriba como antes.

**T8**
20. E14: «Logro nuevo» espera también a la confirmación, sale 350 ms después de cerrar y, si hay otro aviso a la vista (por ejemplo «Volvió “Faltan de anotar”»), espera a que se vaya.

## Pruebas existentes que cambiaron (y por qué)

Lo mandado por el spec: q12 de qtest (T4b), tourtest «animacion» (T5), journey, nametest, margenestest y 11 lugares de qtest (T4d). Además, por el mismo cambio aprobado (selectores de Ajustes en `#sheet`, o leer `scrollY` con el candado, o esperar 0,3 s al viaje):
`cerrar_hoja` de iniciotest y lista6l (sale de Ajustes con «‹ Atrás»), `fila_ajustes` de lista6l, achtest, cambiartest, hoytest, ntest, v725test, v727test, v710, primerusotest, lista6l/l30, v751 (r4-02, r7-03, r7-04, r7-08, r10-04, r10-06, v750-1, v750-2, v750-7, v750-8), tourtest «final» (`pgY`), qtest `corregir_saldo` (quita un logro viejo antes de leer el aviso). Ninguna aserción se aflojó salvo donde lo dice el commit: r7-08 ahora pide el foco en «‹ Atrás» de la pantalla (antes «no en el fondo»), y la parte nueva de tourtest «animacion» (se vio fallar con un mutante que viaja encendido: 9 de 12 casos; los 3 que no lo ven no tienen viaje).

Las pruebas `pruebas/tui/` no se tocaron.

## Suite contra 1ab6204, valor por valor

Corrida final sobre 81e7d02 (`ui2/suite/`, comparada con `ui/suite-base/` por `ui/comparar.py`; salida en `ui2/suite-cmp/_comparacion.txt`):
los 37 programas que tienen corrida base salen con código 0 y **ningún valor que era `true` en la base dejó de serlo** (true→no-true: 0 en todos). Único «false nuevo»:
qtest q39 `B_tras_abrir`/`A_tras_volver` (`d.onb===true` de una deuda; dato informativo, no una clave `ok_`; en la base q38/q39 no corrían porque esa copia no era un repositorio git).
tuitest (17 casos) no tiene base: falla entera con 1ab6204 por diseño (`ui/antes.txt`). mathcheck: 240 + 400 escenarios, 0 diferencias.

## Humo en WebKit (lo que toqué)

`ui/humo_wk.py` → `ui/humo_wk.json`, de día y de noche: Ajustes en pantalla (sin pestañas, 10 filas), «¿Salir sin guardar?» con «Salir»/«Seguir aquí» y «Salir» no guarda, «Más», «‹ Atrás» vuelve a Progreso, candado con la hoja del mes (top −200), pago desde la hoja y cierre suelto en Y, paso 2 con texto nuevo y círculo, «Saltar» suelta. Sin errores de consola. Capturas en `ui/capturas/wk-*.png`. Además u06–u12 y u15–u17 corren en WebKit dentro de tuitest. Tema e idioma dentro de Ajustes y recargar: `ui/tema.py` (Chromium y WebKit).

## Dudas

- **u03 «rótulo repetido»** cuenta también la fila de Ajustes que queda oscurecida detrás de la hoja. Lo resolví escondiendo las filas de atrás (regla 2). Si Wilmer prefiere ver las filas detrás, esa aserción es más estricta que el spec y habría que hablarlo con quien escribió la prueba.
- **Opción 2 con hojas encima** (regla 1): si «sus pantallas» quería decir que cada dato también es pantalla completa, es otro cambio (y muchas pruebas más).
- **E05/E08** (salta arriba al cerrar en el iPhone): no hice la versión de diagnóstico; el spec la pide solo si sigue después de T4c, y eso solo se ve en el iPhone.
- **Fragilidad de tiempos:** u10 (encendido), u15 en WebKit (saltos por cuadros espaciados) y tourtest dependen de la carga de la máquina. Corrí con `REPETIR=1` donde hizo falta.
- **qtest q38/q39 en la base:** fallan en mi copia de 1ab6204 porque la copia no es un repositorio git (sacan a74c4c9 de git); en el worktree pasan. No es regresión.
- **revisor-entrega y revisor-iphone:** no los corrí; no tengo la herramienta de agentes en esta sesión. Le toca al que me lanzó.
- **E01 con una confirmación abierta:** sigue sin prueba (no hay camino natural), como dijo la crítica.

## No comprobado

iPhone, Safari de iPhone, visor de claude.ai. En particular: el candado (barra de Safari, salto al soltar), el dedo apoyado (SW_APOYADO), el viaje y el círculo, y Ajustes en pantalla completa.

## Archivos

- Corrida de las pruebas nuevas contra la base: `ui/antes.txt`
- Suite de la base: `ui/suite-base/`; suite en HEAD: `ui/suite1/` y `ui/suite2/` (copiadas juntas en `ui/suite/`); corrida intermedia (antes de los últimos arreglos): `ui/suite-intermedia/`
- Comparación: `ui/comparar.py`, salida en `ui/suite/_comparacion.txt`
- Parches aplicados: `ui/parches/`


---

## Segunda ronda (otro constructor, 6 oct, después de 420a7ca): qué pasó con 420a7ca y con la suite

**No comprobado en:** iPhone, Safari de iPhone, visor de claude.ai. Rama `proto/t-ui`, push hecho. Commit nuevo: **81e7d02** (solo una prueba).

### 420a7ca (SW_VIAJE: el viaje a oscuras al abrir solo si la página va lejos): se queda, ni se revierte ni se cambia

La premisa era «con 420a7ca falló u15». Lo medí en vez de aceptarlo:
- La escena de u15 (paso 2 → «Ya pagué» → cerrar o anotar) recorre **617–641 px** en los tres tamaños y en las dos variantes (sin pagar y anotando). Eso es más de 400 px, así que 6ad31a6 y 420a7ca toman **el mismo camino** (viaje a oscuras, 650 ms): `DV=abre?650:TMV` y `abre&&dist>400?650:TMV` dan 650 en esa escena. 420a7ca solo cambia lo que abre con **menos** de 400 px, que u15 no recorre.
- u15 con la máquina quieta, una prueba a la vez, cinco corridas por motor y por commit (`ui2/u15rep.txt`): **420a7ca** Chromium 5/5, WebKit 3/5 (fallas de 81 y 63 px); **6ad31a6** Chromium 5/5, WebKit 3/5 (fallas de 66 y 62 px). Igual. Además, en el arnés propio (`ui2/brinco.py`, la escena de u15 repetida): Chromium 40/40 con 24 px o menos; WebKit solo, 420a7ca 8/8 entre 44 y 59 px y 6ad31a6 4/8 por encima de 60.
- Las fallas son tirones sueltos del reloj falso de Playwright (cuadros que llegan a ráfagas: 1–50 ms entre muestras y saltos de hasta 150 px; `ui2/brinco-wk-traza.txt`), no del camino de 420a7ca. Con el recorrido a velocidad de 1,23 px/ms (641 px en 650 ms con el trapecio), un cuadro de WebKit de 50 ms ya pasa de 60 px. En el teléfono, a 60 cuadros por segundo, son ~20 px.
- **u15 queda inestable en el borde de sus 60 px (WebKit ~40 %, Chromium raro: un 165 px en una de tres corridas enteras de u15 sueltas, nada en 10 corridas de solo Chromium, y un 310 px en la tanda con carga del constructor anterior), con 6ad31a6 y con 420a7ca por igual.** No lo arreglé: bajar la velocidad pico más de lo ya hecho (700 ms es el tope del spec) no lo cierra, y limitar el avance por cuadro cambiaría cuánto dura el viaje, que u10 mide. Si se quiere que u15 pase siempre: o `REPETIR=1` en la tanda, o subir su tope en WebKit a ~90 px, o limitar el avance por cuadro (cambia el código y hay que pasar u10, u11, tourtest otra vez). Decide quien escribió u15 / Wilmer.
- Por qué se queda: el spec T5 pone el viaje de 0,5 s en «Siguiente» (que 420a7ca no toca: apaga, viaja 550 ms, enciende); abrir cerca como en v7.56 (aparece y sube con la página, 300 ms) es lo más cercano a lo aprobado y se ahorra 0,75 s a oscuras cuando solo hay que subir un poco. Revertirlo no mejoraba ni u15 ni tourtest «girar» (los dos pasan con las dos variantes con la máquina quieta).
- Lo que no pude reproducir: el motivo escrito en el mensaje de 420a7ca («un consejo de Deudas seguía animándose a los 0,9 s») con la máquina quieta; con las dos variantes el último fundido de la capa termina a ~0,9 s y «girar» pasa. Es una ventana de 0,9 s justa, no un efecto del cambio.
- Regla que salió al construir (para el visto bueno de Wilmer): al abrir un paso o un consejo, el viaje a oscuras (650 ms) se usa solo si la página tiene que ir a más de 400 px; si es menos, abre como en v7.56.

### Lo que sí falló y arreglé: primerusotest «consejos» (commit 81e7d02)

En la tanda sola (máquina quieta) primerusotest dio código 1: `Page.click('#confirmNo')` con la confirmación sin abrir (línea 215). Causa medida (`ui2/pu_dbg.py`): la prueba tocaba «Deshacer el último pago» 500 ms después de «Siguiente»; con T5 el paso tarda ~870 ms (apaga 120 + viaja 550 + enciende 200) y a los ~530 ms `tourVjOn` es true y la página va a ~1,2 px/ms, así que el toque cae en lo oscuro (`tourB1`): en 16 repeticiones, 11 no abrieron la confirmación. Con 500 ms fallaba 2 de 6 corridas de esa sección; con 1,1 s pasa 8 de 8 y la prueba completa dio código 0 (314 s). Es la misma clase de arreglo que b66854d (hoytest): una espera de la prueba que suponía los 300 ms de antes. No cambia ninguna aserción.

### La suite

- Tanda 1 (a solas, en orden): tuitest con `REPETIR=1` **17/17 en la primera pasada** (inestables: []), tourtest 0 (1245 s), hoytest 0, v729test 0; primerusotest 1 → arreglado y vuelto a correr: 0.
- Tanda 2 (dos carriles): rtest, v751test, listatest, invariantes, journey, onbtest, wiztest, v710, achtest, mathcheck, stktest, nametest, v725test, v727test, v734test, synctest, v740test, presupuestocheck, presupuestotest, syncfix, seguridadtest, botonestest, margenestest, campostest, cuotastest, iniciotest, etiquetadtest, anillotest, cazatest, qtest, cambiartest, ntest: **todos código 0**. Valores leídos con `comparar.py` (arriba), no solo el código de salida.
- Búsqueda de `(?<=`/`(?<!` en `app/index.html` y en el diff contra 1ab6204: 0.

### Lo que no hice
- No pasé el entregable por `revisor-entrega` ni `revisor-iphone`: esta sesión no tiene la herramienta de agentes. Le toca a quien me lanzó.
- Intenté cargar la máquina con procesos de CPU para probar la hipótesis del tirón bajo carga; el sistema lo negó y no lo repetí por otro camino. La hipótesis queda apoyada por las ráfagas del reloj falso y por las corridas sueltas, no por una carga forzada.
- Los trailers de mis commits dicen `Claude Sonnet 5.5` (el modelo con el que corro y lo que pide la instrucción de atribución de esta sesión), no `Claude Opus 5.5` como en los commits de la primera ronda.

### Archivos de la segunda ronda
`ui2/` : `suite/` (corrida), `suite-cmp/` (comparación), `u15rep.txt` (inestabilidad), `brinco*.txt` y `brinco.py` (escena de u15 repetida), `pu_dbg.py` (toque a los 500 ms), `app-6ad/`, `app-420/`, `app-1ab/` (copias para comparar), `suite757.sh` (el script de las tandas).
