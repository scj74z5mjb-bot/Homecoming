# Arreglos de la revisión de v7.55 · proto/l-cambiar

**Estado:** la rama `proto/l-cambiar` está en **980269d**, con push después de cada commit. El caché sigue en `homecoming-v7.55`: `app/sw.js` no se tocó.

En la carpeta `revq/arreglos/` de este scratchpad está:
- `antes-<caso>.txt`: la salida de cada caso nuevo fallando contra 475c08b (copia sacada con `git archive` en `v475/`).
- `suite/`: la suite completa con el código final.
- `base/`: la misma suite con 475c08b, para comparar.

## Commits (13; cada caso se subió antes que su arreglo)

| Commit | Qué hace |
|---|---|
| dbc59c3 | qtest q22–q26 (k22-01 A/B, k22-03, k22-04, indep 2). Fallan con 475c08b. |
| b396e79 | **Arreglo 1**: Armá tu plan cuenta «Faltan de anotar». Por error de staging entraron también q27–q36 (las pruebas de los arreglos 2 y 3), antes de sus arreglos. |
| 050d158 | **Arreglo 2**: «Revisar mi plan» trae lo de más guardado (k22-02). |
| 3559c97 | **Arreglo 3a**: b0 se corrige por la diferencia, el error de dedo solo salta si lo anotado bajó, y las deudas nuevas de Armá tu plan quedan con b0 (k22-05, k22-06, e23-01, e23-02, indep 1). |
| fc43228 | **Arreglo 3b**: lo pagado a deudas quitadas sigue contando como anotado (`paidGone`) (k22-07, e23-03). |
| ad8e948 | **Arreglo 3c**: marca `onbNo` al quitar a mano «Faltan de anotar»; viaja en el respaldo y gana (e23-05). |
| 528bb7a | qtest q37–q39 (k22-08, indep 6). |
| ca04b4b | **Arreglo 4**: nombre viejo hacia afuera y nombre nuevo en pantalla (k22-08, indep 6). |
| 63be423 | qtest q40–q42 (indep 3, w12-03, indep 8). |
| 2764338 | **Arreglo 5**: paso 2 sin «Nada por ahora» cuando 0 no alcanza; frase para el lector de pantalla; paso 5 nunca vacío. |
| 87fde67 | qtest q43–q46 (iPhone 1 y 2, a16-01, a16-02). |
| cb81170 | **Arreglo 6**: `.set-rows{clear:both}`, `cueCheck` cuenta la frase, día de pago y horas, `wrapv` en todas las filas. |
| 980269d | **Arreglo 7**: pruebas. Nombre inventado en q16, la espera de campostest, q14 campo por campo, cabecera de qtest y CLAUDE.md. **Error en el mensaje:** dice «campostest a12»; el caso de la línea 142 es **a5**. |

## Qué fallaba con 475c08b y qué da ahora

Todos estos casos fallaban con 475c08b y ahora pasan.

### Arreglo 1: Armá tu plan cuenta «Faltan de anotar»

| Caso | Con 475c08b | Ahora |
|---|---|---|
| q22 (k22-01 A) | El paso 5 decía ₡35,000 y abril de 2028; se guardaban ₡50,000 y diciembre de 2028; lo de más quedaba en 0 | El paso 5 dice ₡60,000 con «Faltan de anotar ₡25,000» en fila fija; se guarda lo mismo, con la fecha del paso 5 y lo de más en 10 000 |
| q23 (k22-01 B) | Lo de más bajaba de 40 000 a 15 000 y la fecha pasaba de 9 a 19 meses | ₡90,000, 13 meses, lo de más 40 000; todo igual al paso 5 |
| q24 (k22-03) | Con 0 avanzaba y el plan guardado no terminaba (`ok:false`) | 0 no pasa; sale «Usar ₡1,000» y el plan guardado termina |
| q25 (k22-04) | No había paso 4 y la Tarjeta tenía 58 000 en el paso 5 contra 28 000 guardados | Sale el paso 4; filas, total y fecha iguales |
| q26 (indep 2) | El paso 5 decía ₡5,000 y se guardaban ₡19,000 | ₡19,000 en los dos, con «Faltan de anotar» 14 000 en fila fija |

- **cambiartest c21** vuelve a la bienvenida de 3 500 000. Ahora espera 357 857 (antes 345 000) y que «Faltan de anotar» quede entre las deudas guardadas. Con 475c08b falla (guardaba 345 000; `antes-c21.txt`).
- **q21:** la bienvenida pasa a 10 000. Con 100 000, «Faltan de anotar» se quedaba con su pago, 0 ya alcanzaba y el caso dejaba de probar el redondeo a $10.

### Arreglo 2: «Revisar mi plan»

| Caso | Con 475c08b | Ahora |
|---|---|---|
| q27 (k22-02) | El campo salía vacío y el plan bajaba de 65 000 a 50 000 | El campo trae 40000 y el plan queda igual |

### Arreglo 3: lo pagado no vuelve como deuda

| Caso | Con 475c08b | Ahora |
|---|---|---|
| q28 y q29 (k22-05, por la hoja y por Armá tu plan) | Total 1 000 000 | Total 900 000; «Faltan de anotar» 495 000 con pago 24 750 |
| q30 (k22-06) | «Volvió … ₡95,000» | Sin aviso; total 405 000 |
| q31 (k22-07) | Total 1 000 000 y «Faltan de anotar» 700 000 | Total 800 000; «Faltan de anotar» sigue en 500 000 con pago 25 000 |
| q32 (e23-01) | Volvía con 29 000 | 71 000 (69 000 con 19 000), sin aviso |
| q33 (e23-02) | Volvía con 40 000 | Vuelve con 20 000, total 80 000, igual que el control |
| q34 (e23-03) | Volvía con 39 000 / 41 000 | 61 000 / 59 000, sin aviso |
| q35 (e23-05, dos teléfonos) | Volvía con 44 000 | No vuelve en ninguno; el plan es el mismo |
| q36 (indep 1) | Caso A: total 100 000. Caso B: total 100 000 | Caso A: 5 000 sin aviso. Caso B: 80 000 |

Sobre q31 y el pago proporcional de K: no se rebaja o0, como proponía el revisor. Con o0 rebajado, el pago de «Faltan de anotar» subía a 31 250 sin que cambiara su saldo. `paidGone()` lo saca de los pagos guardados y no guarda nada nuevo.

### Arreglo 4: un teléfono con la versión anterior

| Caso | Con 475c08b | Ahora |
|---|---|---|
| q37 | Salía «Faltan de anotar» en localStorage, en el respaldo y en el archivo | Sale «Lo que falta anotar»; en pantalla y al recargar sigue «Faltan de anotar» |
| q38 (a74c4c9 con los mismos datos) | 120 000 | 100 000, ida y vuelta |
| q39 (dos teléfonos, B con a74c4c9) | 1 700 000 | 1 000 000 en los dos |

**Por qué así:** lo que sale del teléfono lleva el nombre viejo (`restOut`) y lo que entra pasa al nuevo (`restIn`, en load, applyShared y al restaurar). No toca ninguna pantalla (el nombre se dibuja en decenas de lugares) y también cubre abrir los datos con la versión anterior. En inglés el nombre no cambió.

**Efecto en otra prueba:** iniciotest c1 y c3 ahora leen lo guardado con `nombres_guardados()`.

### Arreglo 5: paso 2, lector de pantalla y paso 5

| Caso | Con 475c08b | Ahora |
|---|---|---|
| q40 (indep 3) | Salía «Nada por ahora» y «poné 0» aunque 0 no deja pasar | No salen; queda la primera frase de la misma pista (claves `wz2_b_nz` y `wz2_b_one_nz`, ES y EN, sin texto nuevo). El control con 0 suficiente sigue igual |
| q41 (w12-03) | Ninguna región viva | La frase va en #wErr (role=alert, `.sr`) con clic e Intro y se borra al escribir |
| q42 (indep 8) | Paso 5 sin texto ni botón | Plan con «Empezar mi plan»; lo guardado cubre los mínimos |

- **w12-03:** no usé aria-live en #wBudgetR porque anunciaría cada tecla.
- **q18:** ya no toca «Nada por ahora». Escribe 0 a mano y además comprueba que el botón no está.

### Arreglo 6: Ajustes y paso 2 a la vista

| Caso | Con 475c08b | Ahora |
|---|---|---|
| q43 (iPhone 1) | De la raya al texto: 31 px contra 9 en los cuatro tamaños | 9 px en todas las filas |
| q44 (iPhone 2) | En SE la píldora tapaba la frase | No la tapa en ningún tamaño |
| q45 (a16-01) | «Día de pago null» | «Día de pago 1» y «Horas … —» |
| q46 (a16-02) | Rótulo de 0 px a 320 y de 33 px a 360 | Rótulos de 60 px o más |

En `shots/` hay capturas de Ajustes, del paso 2 en SE y de 1e21 a 320.

### Arreglo 7: pruebas

- **q14:** ahora cada campo en su propia hoja. Con una copia de la app donde `setSave` escribe sin mirar `edited()`, los cinco fallan (`q14-mutante.txt`).
- **campostest:** se repuso la espera; los valores no cambian contra la base.

## Suite completa con el código final

Corrí v751 sin APP y leí cada salida comparándola con 475c08b.

**Pasan:**
- qtest 46/46.
- cambiartest 38/38 e iniciotest, ntest, v751test (38/38), tourtest, botonestest, seguridadtest y stktest.
- mathcheck: 0 diferencias en 240, 400 y 88 escenarios.
- presupuestocheck: 512 escenarios OK; quedan pendientes D2, D7 y D9, como antes.

**Iguales a 475c08b**, salvo tiempos: v725, v727, v729, v734, v710, journey, wiztest, onbtest, nametest, hoytest, anillotest, etiquetadtest, margenestest, cuotastest, synctest, syncfix, campostest y presupuestotest.

**Diferencias esperadas:**
- Diccionario: 862/862 (antes 860).
- index.html: 5 443 936 bytes (antes 5 437 208).
- achtest: «ajustes_abajo» pasa de 96 a 97 px por el `clear:both`; sus comparaciones de igualdad siguen bien.

**Falla:** primerusotest, igual que con a74c4c9 (espera #onbIn y ahora está la pantalla del nombre).

**Para la base no comparable:** v740test y stktest no corrieron en la copia 475c08b porque les faltan `arte/` y `herramientas/`. Con el código final pasan.

## Lo que no arreglé y por qué

1. **cambiartest (los demás casos), campostest a1 y v751/v750-9 no vuelven a sus valores de a74c4c9.** Con esos valores, lo anotado no alcanza la bienvenida y «Faltan de anotar» se queda (regla 22). Lo probé: fallan 16 casos de cambiartest, a1 y el control de v750-9. Esperan solo las deudas anotadas, el total sin su pago y todas las filas del paso 5 tocables. Son casos de L y de nombres, no de K. Solo c21 vuelve, con lo que espera actualizado.
2. **k22-04, a quién va lo de más:** el paso 4 ahora se ofrece y el paso 5 dice adónde va lo de más. Con bola de nieve puede ser «Faltan de anotar» (q25: «Faltan de anotar queda en cero en 8 meses»). Mandarla al final de `rank` cambia el motor y mathcheck: **lo decide Wilmer.**
3. **El 23 por diseño:** corregir un saldo **hacia abajo** después de pagar sigue trayendo la diferencia, con aviso, porque es la fórmula de 6l Q.
   - q36 B: «Volvió … ₡1,000».
   - Variante del verificador (500 000; Préstamo pagado y quitado; Tarjeta de 300 000 a 290 000): vuelve con 10 000, total 300 000. El verificador esperaba 290 000.
   - Lo pagado ya no vuelve. Si Wilmer no quiere que montos chicos traigan el aviso, hay que decidir un umbral.
4. **El spec no lo toqué** (vive en claude/dreamy-faraday-wt46rh). Falta anotar en «Reglas que salieron…»:
   - lo pagado a deudas quitadas cuenta como anotado y o0 no cambia;
   - la marca `onbNo`;
   - el nombre viejo hacia afuera;
   - las claves `wz2_b_nz` y `wz2_b_one_nz`;
   - en los pasos 4 y 5, el pago sube a pagos + lo de más;
   - con «Faltan de anotar» y una deuda tuya hay paso 4.
5. **Gusto del revisor-iphone (3 a 8), indep 4 y a16-05:** no tocados; los decide Wilmer o se resuelven solo en el spec.
6. **mathcheck no cubre** dropOnb, onbBack, wizRest ni paidGone. Es un hueco de v7.54 (k22-10, descartado). K-2 la cubren ntest (fórmula independiente) y q28 y q31.

## No comprobado

- **No comprobado en iPhone ni en Safari:** todo corrió en Chromium. Incluye el teclado sobre las hojas chicas y la píldora con el teclado abierto.
- **VoiceOver:** no comprobado. Solo verifiqué el árbol del DOM: role=alert con texto `.sr`.
- **Visor de claude.ai, bóveda real de Netlify y service worker activo:** no comprobados. Las pruebas usan SW bloqueado y `servidor/local.mjs`.
- **Un teléfono que ya tenga v7.55 sin estos arreglos:** no existe publicado, así que no lo probé.
- **revisor-entrega (regla 12):** no lo corrí, porque no tengo cómo lanzar agentes. Le toca a quien junte esto antes de mostrarlo a Wilmer.

## Skills

No cargué ninguno: son arreglos de código y pruebas, y ninguno de la lista aplica. Este informe no es un artefacto publicado.

## Cómo llegué aquí

- **Lo que más pesé:**
  - Que cada caso nuevo copiara el guion del revisor y fallara con 475c08b, con números iguales a los suyos.
  - Leer la salida de toda la suite contra 475c08b, en vez de fiarme del código de salida.
- **Supuestos:**
  - Que `restOut`/`restIn` en el borde de lo guardado es más seguro que cambiar cómo se dibuja el nombre.
  - Que sacar lo pagado de los pagos guardados (`paidGone`) es mejor que rebajar o0, porque el pago proporcional no salta.
  - Que subir el pago del mes a pagos + lo de más en los pasos 4 y 5 no contradice a Wilmer: es lo mismo que hacen `wizRet` y «Usar».
- **Dudas:**
  - El aviso del 23 con montos chicos.
  - Que el paso 4 ofrezca «Faltan de anotar» como primera deuda.
  - El texto «Con ₡0 al mes…» si el motor no es monótono: es un caso raro y no lo vi por clics.
- **Sesgo posible:** las pruebas de los arreglos 1 y 3 las adapté yo desde los guiones. Los valores esperados del 23 (q33: 20 000; q36 B: total 80 000) siguen la fórmula del spec, no lo que daba la versión vieja.

## Cierre (3 oct, después de las tres verificaciones de los arreglos)

**Estado:** `proto/l-cambiar` quedó en **e6f8b37**, con push después de cada commit. Hay 17 commits nuevos sobre 980269d. El caché sigue en `homecoming-v7.55` (ver «Lo que no arreglé»). No toqué `main` ni `claude/dreamy-faraday-wt46rh`.

La evidencia está en `revq/cierre/`:
- `antes-q47.txt` … `antes-q50.txt`: cada caso fallando antes de su arreglo.
- `run/q47-52-v980.out`: q47–q52 contra una copia de 980269d (`v980/`).
- `mut/`: los dos mutantes de q51 y q52, y `run/q51-m10.out` y `run/q52-m11.out`.
- `antes-esperas.txt` y `flake.py`: las esperas del respaldo con la bóveda lenta.
- `run/cazatest-*.out`: el modelo independiente contra la punta, 980269d y 475c08b.
- `suite/`: la suite completa con d6bc2b9; tourtest y cazatest, otra vez con e6f8b37.

### Commits nuevos

Cada prueba entró en su propio commit antes de su arreglo.

| Commit | Qué hace | Hallazgo |
|---|---|---|
| d5c8650 | qtest q47 | caza 1 |
| 9317623 | **Deshacer** el pago que dejó «Faltan de anotar» en cero la trae de vuelta, con lo que falta y su pago | caza 1 |
| cff7e5c | qtest q48 | verificación, cosas nuevas 1 |
| 60286d0 | Una deuda guardada **sin b0** por una versión anterior cuenta con su saldo más lo que ya le pagaste | verificación 1 |
| 4dba6b6 | qtest q49 | verificación 5 |
| 553b056 | Lo guardado de la que se fue (`onbGone`) también pasa al **nombre nuevo** al abrir | verificación 5 |
| 05d1296 | qtest q50 | caza 3 |
| e4defbd | En dólares, lo de más guarda sus **céntimos** en «Revisar mi plan» y en «Cambiar mi pago» | caza 3 |
| fff0fa8 | qtest q51: subir un saldo no trae «Faltan de anotar». Solo prueba | Sonnet 5 (m10) |
| 8dbc7a9 | qtest q52: llega un pago más alto de otro teléfono con Armá tu plan abierto. Solo prueba | Sonnet 5 (m11) y 7 |
| 1aa72c9 | Pruebas de dos teléfonos sin esperas fijas (`respaldo_y_codigo`, `unirse`) | verificación 6 |
| a8612ba | q16 con un nombre que se nota inventado | Sonnet 4 |
| 84a609a | primerusotest con la pantalla del nombre (6l N) | Sonnet 6 |
| 0e66302 | **cazatest**: «Faltan de anotar» y Armá tu plan contra un modelo que escribió otro agente | Sonnet 3 |
| d6bc2b9 | CLAUDE.md y la cabecera de qtest | — |
| e6f8b37 | cazatest guarda el detalle en `CAZA_OUT`, no en `OUT`. El corredor de la suite exporta `OUT` con su carpeta, y la prueba caía al final aunque pasaba | — |

### Qué fallaba y qué da ahora

| Caso | Con 980269d | Ahora |
|---|---|---|
| q47 a | Bienvenida 100 000; Tarjeta 60 000; «Ya pagué» 40 000 a «Faltan de anotar»; Deshacer: queda solo la Tarjeta, total 60 000 | Vuelve con 40 000 y pago 8 000, total 100 000; igual al recargar |
| q47 b | La que ya no le faltaba nada (le pagaste los 100 000): Deshacer deja la app sin deudas | Vuelve «Todas mis deudas» 100 000 con pago 20 000 |
| q48 a | Préstamo sin b0 al que pagaste 20 000; corregir la Tarjeta: vuelve con 40 000, total 100 000 | Vuelve con 20 000 (pago 4 000), total 80 000. Es lo que esperaba el verificador |
| q48 b | Datos de antes de K con la Tarjeta pagada en parte: «Faltan de anotar» 70 000, total 100 000 | 50 000 (pago 25 000), total 80 000 |
| q49 | En inglés, después de recargar volvía como «Still to write down»; sin recargar, «Faltan de anotar» | «Faltan de anotar» en los dos casos (el nombre no cambia de idioma, 6l N) |
| q50 | En $: el campo traía 5 y lo guardado pasaba de 65.41 a 65, tanto en «Revisar mi plan» como en «Cambiar mi pago» | 5.41 y 65.41 en los dos |
| q51 | Pasa | Pasa. Con el mutante m10 (el error de dedo con cualquier corrección) vuelve con 19 000 y falla |
| q52 | Pasa | Pasa. Sin la subida de `renderWiz` (m11) el paso 4 dice «Con ₡0 al mes ya empieza a bajar. Usar ₡0» y falla |

Sobre q52: es el camino que ni el revisor ni el constructor encontraron para la frase con ₡0. Pasa así: otro teléfono le cambia el pago a «Faltan de anotar» mientras este tiene Armá tu plan abierto, y se toca «‹ Atrás». La subida de lo del mes a pagos + lo de más en los pasos 4 y 5 lo evita. Por eso no la quité; ahora una prueba la exige.

### Las otras pruebas que arreglé

- **Esperas del respaldo (q10, q35, q39 y k3 de iniciotest):** ahora esperan la primera subida, el código y que el otro teléfono tenga el plan, hasta 60 s.
  - Con la bóveda respondiendo 3 s más lento, la espera fija de 3,5 s dejaba al segundo teléfono sin conectar: `"B_unido": false`. Con las nuevas conecta.
  - Frenar la CPU con CDP no lo reproduce, porque PBKDF2 corre fuera de JavaScript.
  - synctest tiene el mismo patrón y no lo toqué.
- **primerusotest:** fallaba desde 62c6c0e, cuando volvió la pantalla del nombre. Los pasos corren uno, y la parte «nombre» ahora mide 6l N: sale después de «Empezar», trae «Saltar» y saltarla lleva a «Paso 1 de 3».
  - Con 5a8901a (sin la pantalla) la parte nueva falla por valor.
  - Con la punta pasan todas sus partes: idioma, nombre, q3, recorrido, consejos y «Más abajo».
- **q16:** el nombre ahora es «Fulanita de Tal Menganita Zeta», de 30 letras (el tope). Pasa a 320, 360 y 390, de día y de noche.
- **cazatest (`pruebas/cazatest.py` + `cazamodelo.py`):** el modelo y el arnés son del agente cazador.
  - Lo que cambié al traerlos:
    - rutas, tres tandas por defecto (40 normales, 20 con pagos chicos que obligan a «Usar», 20 que terminan con «Revisar mi plan» sin tocar nada) y `assert`;
    - la regla de Deshacer (R10);
    - el control de lo de más en dólares, que ahora mira los céntimos;
    - tres diferencias que eran del arnés y no de la app: con todas las deudas en cero no hay plan (aparece dos veces), y la de la bienvenida sigue llamándose «Todas mis deudas» si nada anotado cuenta.
  - Resultados:
    - **Con la punta:** 0 de 80, dos veces.
    - **En tandas de exploración (270 escenarios):** 1 diferencia, que era del arnés (todo en cero) y ya está arreglada.
    - **Con 980269d:** 5 de 80, todas por los céntimos.
    - **Con 475c08b:** 7 de 12.
  - Arma los escenarios con clics por JavaScript (los mismos `data-action`), no con el mouse.

### Lo que no arreglé y por qué

1. **El caché (verificación 4).** Lo dejé en v7.55:
   - 475c08b nunca se publicó: ESTADO dice que el enlace de prueba tiene 5a8901a, y la tarea de publicar 6l Q sigue abierta.
   - El prototipo se publica sin service worker.
   - Subir a v7.56 choca con el nombre que el spec ya le da a la tanda de la lista 6l.
   - **Antes de publicar:** si alguna versión de v7.55 ya llegó a un enlace, hay que subirlo.
2. **Dos teléfonos: «lo borrado gana» se come lo que falta (caza 2).** Es real y viene de 475c08b, no de los arreglos.
   - **Con los números del cazador:** bienvenida 1 000 000 y Tarjeta 600 000; A paga 400 000 a «Faltan de anotar» y B corrige la Tarjeta a 100 000. Después de juntarse el total queda en 100 000, y tendría que dar 600 000: la Tarjeta más 500 000 de «Faltan de anotar».
   - No lo arreglé por tres razones:
     - cambia la regla de fusión de 6j (v7.43, syn-09) para una deuda que se calcula, y la regla 1 pide el spec primero (no puedo tocar la rama del spec);
     - el respaldo todavía no se ofrece a la beta;
     - pide dos teléfonos cambiando a la vez sin internet.
   - **Propuesta:** en la fusión, «Faltan de anotar» no se fusiona como una deuda más. Si un lado la dejó ir sola (no a mano, sin `onbNo`) y el otro la cambió, se queda, y `dropOnb` la recalcula con los pagos y lo anotado ya juntos. Si lo anotado la alcanza, se va igual. En el caso del cazador da 500 000.
   - Reproducción: `revq/trabajo-caza/sonda_sync.py`.
3. **`paidGone` dentro de `onbBack` (Sonnet 5b).** No lo quité.
   - Hace que `onbBack` decida con la misma cuenta que `dropOnb`. Sin él, la mete, `dropOnb` la saca otra vez y reescribe `onbGone` con un saldo que no es.
   - En pantalla no cambia nada; por eso ninguna prueba lo distingue.
4. **«Con ₡0…» (Sonnet 7).** Ver q52. Con la subida, la frase solo podría salir si el motor no fuera monótono; el verificador no lo vio en 4000 planes. No agregué otra guarda.
5. **El nombre en el historial (Sonnet 4).**
   - Sigue en 241cbc7, que solo está en `proto/l-cambiar`.
   - Reescribir la rama es un push forzado sobre historia ya publicada: no lo hice. Lo decide Wilmer (nunca `main`).
6. **Los 16 casos de cambiartest, campostest a1 y v750-9 (Sonnet 3).** No los revertí, por lo mismo que dijo el constructor: miden L y nombres con todas las filas tocables. En su lugar, cazatest compara Armá tu plan con «Faltan de anotar» contra un modelo independiente.
7. **El spec (Sonnet 1, verificación 7).** No toqué `claude/dreamy-faraday-wt46rh`. Abajo dejo el texto listo para pasarlo **antes** de mostrar esto a Wilmer.
8. **`revisor-entrega` (regla 12).** No puedo lanzar agentes; tiene que pasarlo quien junte esto.
9. **Puertos.** Mis servidores usaron puertos al azar entre 20 000 y 60 000. Los de la suite usan el puerto que da el sistema (`servir()` con 0: entre 32 768 y 60 999), que no choca pero puede pasar de 60 000. No lo cambié.
10. **`/home/user/Homecoming/mc2.py`.** Está sin seguimiento en la carpeta principal; no es mío y no lo toqué.

### Para Wilmer (necesitan decisión)

- **A qué deuda va lo de más (k22-04 y verificación 2).** Con bola de nieve puede ir a «Faltan de anotar», y el paso 4 dice «Te sugiero empezar por Faltan de anotar», aunque K la llama «una deuda que no existe». En la simulación de la verificación pasa en 524 de 1299 perfiles. Mandarla al final cambia el motor y mathcheck.
- **«Usar ₡1,000» puede dejar un plan de 153 meses (verificación 3).** Cumple «ya empieza a bajar». ¿Se le muestra a alguien así?
- **El error de dedo con montos chicos.** q36 B trae ₡1,000, y la variante del verificador ₡10,000. ¿Hace falta un umbral?
- **El 23 después de quitar una deuda.** Corregir la Tarjeta ₡1,000 abajo trae «Faltan de anotar» con ₡21,000, que incluye el Préstamo quitado (N 1 b dice que al quitar no vuelve).
- **900 000 o 905 000 (k22-05).** Está construido «por la diferencia», como dice el spec: 900 000.
- **Lo que se ve distinto y no tiene visto bueno (Sonnet 2).** Va primero al enlace de prueba:
  - una fila fija «Faltan de anotar» en el paso 5;
  - el paso 4 cuando hay «Faltan de anotar» y una deuda tuya;
  - «Nada por ahora» ya no sale cuando 0 no alcanza;
  - la primera fila de Ajustes baja unos 22 px;
  - «Día de pago 1» y «Horas … —»;
  - Deshacer trae de vuelta «Faltan de anotar».
- **El aviso del 23 en inglés.** Dice «“Still to write down” is back», pero la deuda conserva «Faltan de anotar» si se creó en español (el nombre no cambia de idioma). Ya era así antes del cierre.
- **El historial de la rama con un nombre que puede ser el suyo.**
- **La propuesta de fusión** del punto 2 de arriba.

### Texto para el spec

Va en 6l Q, debajo de «Arreglos de la revisión de v7.55». Hay que pasarlo antes de mostrar esto:

- **Reglas que salieron al arreglar la revisión de v7.55 (`proto/l-cambiar`, 980269d y cierre e6f8b37; esperan el visto bueno de Wilmer):**
  - Lo que le pagaste a una deuda tuya que después quitaste sigue contando como anotado. Lo de la bienvenida no cambia, así que el pago de «Faltan de anotar» en proporción tampoco.
  - Si quitás «Faltan de anotar» a mano, queda una marca que viaja en el respaldo: no vuelve en ningún teléfono.
  - Lo que sale del teléfono (lo guardado, el respaldo y el archivo) lleva el nombre de antes, «Lo que falta anotar», para que una versión anterior no la tome como deuda tuya. Al abrir pasa a «Faltan de anotar», también lo guardado de la que se fue.
  - Paso 2 cuando 0 no alcanza: la pista queda en su primera frase, sin «Si ahora no podés, poné 0». No hay texto nuevo.
  - Pasos 4 y 5: si lo que pagás al mes quedó por debajo de los pagos (llegó algo de otro teléfono con Armá tu plan abierto), sube a los pagos más lo de más.
  - Con «Faltan de anotar» y una deuda tuya hay paso 4. Lo de más puede ir a «Faltan de anotar»; queda abierto.
  - «Deshacer» el pago que dejó «Faltan de anotar» en cero la trae de vuelta con lo que falta y su pago (6e5). Si la quitaste a mano, no.
  - Una deuda guardada sin lo anotado por una versión anterior cuenta con su saldo más lo que ya le pagaste. Una deuda en 0 sigue sin contar (K1, K4).
  - En dólares, lo de más guarda sus céntimos: «Revisar mi plan» y «Cambiar mi pago» sin tocar nada no cambian el plan.
  - Ajustes: sin día de pago dice el que usa la app (1); sin horas, «—»; el valor de cualquier fila baja de renglón si no cabe.
- **Corregir** en «Reglas que salieron al construir 6l Q»: «el paso 5 puede decir ₡15,000 y guardarse ₡19,000» ya no pasa. El paso 5 cuenta «Faltan de anotar» y se guarda lo que dice; solo puede subir si llega algo de otro teléfono con Armá tu plan abierto.

### Para el registro de errores de ESTADO (regla 12)

Va en `claude/dreamy-faraday-wt46rh`, que no toqué:

| Fecha | Error | Por qué se escapó | Regla que lo evita |
|---|---|---|---|
| 3 oct | Deshacer no devolvía «Faltan de anotar» cuando el pago la dejaba en cero (desde v7.54) | Ningún caso de Deshacer probaba con la de la bienvenida | Cada regla de 6e5 (Deshacer exacto, horas, logros) se prueba también con «Faltan de anotar» |
| 3 oct | primerusotest en rojo desde 62c6c0e | Se aceptó «falla desde antes» en dos entregas | Si un cambio aprobado rompe una prueba, la prueba se pone al día en el mismo commit |
| 3 oct | Pruebas de dos teléfonos con esperas fijas (q39 cayó con la máquina cargada) | Se copió el patrón de synctest | Esperar la condición (el código, `SY.ver`), no un tiempo |

### Suite completa

La corrí con d6bc2b9, de a 3 en paralelo, y repetí tourtest y cazatest con e6f8b37. Leí cada salida y comparé todos los pares `"clave": true/false` contra la suite de 980269d (`arreglos/suite/`), con `compara.py` y `compara2.py`.

**Todas pasan:** 34 de 34 con código 0.
- **qtest:** 52 de 52.
- **cazatest:** 80 de 80. La primera vez cayó al final por `OUT`; ver e6f8b37.
- **primerusotest:** pasa. Antes fallaba.
- **Pasan también:** cambiartest, iniciotest, ntest, v751test, tourtest, todas las de v7.xx, synctest, syncfix, seguridadtest, margenestest y botonestest.
- **mathcheck:** 0 diferencias en 240, 400, 88 y 288 escenarios.
- **Diccionario:** 862 de 862, sin texto nuevo.

**Iguales a 980269d**, par por par: todas las demás. Sus «false» son los mismos que en la base; son valores que se esperan en false, como `"tapa": false`. Errores de consola: ninguno.

**Diferencias:** qtest solo suma los casos nuevos, q47–q52, y primerusotest pasa.

Otros datos:
- `achtest` «ajustes_abajo»: 97, igual que antes.
- `index.html`: 5 449 368 bytes; antes 5 443 936.
- No se corrió en esta suite: el modelo de dos teléfonos del cazador (`sync_caza.py`), que no traje.

### Correcciones a lo de arriba

- En «Arreglo 6», la primera fila de Ajustes mide **10 px** en la punta, no 9: la prueba tolera 3.
- El mensaje de 980269d dice «campostest a12»; el caso es **a5**.

### No comprobado

- **iPhone y Safari:** no comprobado. Todo corrió en Chromium.
- **VoiceOver:** no comprobado.
- **Visor de claude.ai, bóveda real de Netlify y service worker activo:** no comprobado.
- **El inglés:** solo q49 y la parte de idioma de primerusotest.
- **cazatest:** con 80 escenarios fijos por corrida. La fecha cambia cada día, así que los meses del plan cambian. Si un día falla, hay que leer el guion que guarda en `CAZA_OUT` antes de culpar a la app: así salieron las tres diferencias del arnés.

### Skills

No cargué ninguno. Son arreglos de código y pruebas, y ninguno de la lista aplica. Este informe no es un artefacto publicado.

### Cómo llegué aquí

- **Lo que más pesé:**
  - Que cada prueba nueva fallara por valor antes de confiar en que pasara: q47–q50 y cazatest con 980269d, cazatest también con 475c08b, y q51 y q52 con un mutante.
  - Los números del spec, no los de la versión de antes: Deshacer vuelve exacto (6e5) y lo pagado nunca vuelve.
- **Supuestos:**
  - Que guardar `onbGone` también cuando ya no le faltaba nada no cambia el 23. Lo que falta da 0 o menos, y q06–q10 pasan.
  - Que con el interruptor SW_DEDO apagado Deshacer puede quedarse como antes: q07 exige que no se guarde nada nuevo.
  - Que en los datos sin b0, lo pagado a una deuda en 0 no cuenta (K1, K4), aunque «lo pagado nunca vuelve» diría lo contrario. Elegí no tocar esa regla.
- **Dudas:**
  - La propuesta de fusión del punto 2.
  - Si Wilmer quiere que Deshacer funcione también con el 23 apagado. Hoy depende de `onbGone`.
- **Sesgo posible:** traje el arnés del cazador y yo mismo corregí tres de sus diferencias. Lo que corregí es solo el nombre y el caso de todo en cero; el modelo de la matemática no lo toqué, salvo R10.
