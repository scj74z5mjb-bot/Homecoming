# Homecoming v8 (0ed1af8c) · memoria y velocidad con muchos datos

Auditoría de solo lectura. No se tocó el repo (`git status` limpio). Todo corre sobre una copia de `app/` en `datos/app/`,
servida en `http://127.0.0.1:8303/` (servidor de Python), con Chromium de Playwright a 440 × 956, DPR 3, sin service worker.

**Ojo con los tiempos.** La máquina tiene 4 núcleos y otros dos agentes corrían Chromium a la vez. Durante `medir.cjs` la carga
(1 min) fue mediana 4,1 (mín 0,57, máx 7,91, n = 31). `arranque.cjs` y `escala.txt` corrieron con carga 0,3–1,4. Cada número trae
mediana, mín–máx y n. **4× = `Emulation.setCPUThrottlingRate` 4**: es un sustituto grueso de un Android de gama media, no de un iPhone.

## Datos de prueba (`seed.cjs`)

Solo campos que la app ya guarda: deudas `S.debts`, pagos `S.payments` (como `demoData`, app/index.html:3248), ahorro `S.fund.log`,
gastos `S.pro.g` `{id,d,a,k,g,m,src}` (app/index.html:3863–3908), grupos `S.pro.grp`. La app los acepta: no vuelve a la bienvenida,
Hoy muestra cifras y no hay errores de consola (`sonda.cjs`).

| Conjunto | Deudas (con saldo) | Pagos | Gastos | Movimientos de ahorro | Tamaño en localStorage |
|---|---|---|---|---|---|
| normal (3 meses) | 5 (5) | 15 | 465 | 4 | 48 808 caracteres |
| pesado (24 meses) | 50 (45) | 1 163 | 5 072 | 29 | 611 259 caracteres |
| pesado-12m / 48m / 72m (`MESES=12,48,72 node seed.cjs`) | 50 (49 / 19 / 6) | 592 / 1 945 / 2 253 | 2 555 / 10 115 / 15 152 | — | 310 K / 1,18 M / 1,71 M |

- **No se pueden mezclar colones y dólares:** la moneda es una sola para toda la app (`S.cur`, app/index.html:3305). «Pesado» va todo en colones.
- Los montos de los gastos salieron altos (7 al día, ₡500–₡30 000): «Lo básico» queda en negativo. No cambia la velocidad, sí cómo se ve Tu plata.

## Tabla de números

### Arranque (navegación → Hoy pintado; vacío = bienvenida pintada)

| Caso | 1× | 4× |
|---|---|---|
| vacío | 482 ms (454–567, n 5) | 2 463 ms (2 269–2 770, n 5) |
| normal | 493 ms (436–601, n 5) | 2 252 ms (2 126–2 371, n 5) |
| pesado | 687 ms (603–742, n 5) | 3 152 ms (2 776–3 710, n 5) |
| pesado: tarea larga mayor | 380 ms (313–411) | 1 512 ms (1 351–1 806) |
| Carga baja, `arranque.cjs` 4×: index.html vacío / pesado | — | 2 286 (2 238–2 743) / 2 530 (2 362–2 680), n 5 |
| … sin WEBP (copia) vacío / pesado | — | 903 (854–993) / 1 395 (1 181–1 538), n 5 |
| … sin WEBP ni FLOTA (copia) vacío / pesado | — | 609 (579–689) / 1 147 (1 126–1 205), n 5 |

### Toque → siguiente pintado (ms, mediana (mín–máx), n 5; `medir.cjs`)

| Acción | normal 1× | normal 4× | pesado 1× | pesado 4× |
|---|---|---|---|---|
| Pestaña Deudas | 52 (38–60) | 230 (199–378) | 155 (136–353) | **770 (654–1 012)** |
| Pestaña Tu plata | 57 (34–71) | 168 (138–252) | 240 (219–347) | **961 (815–1 070)** |
| Pestaña Progreso | 25 (22–38) | 129 (95–240) | 219 (193–300) | **988 (799–1 050)** |
| Pestaña Hoy | 17 (17–19) | 85 (63–166) | 138 (102–167) | **590 (499–786)** |
| Hoja «Historial de pagos» (1 163 filas) | 16 (13–19) | 75 (51–83) | 186 (171–220) | **867 (759–1 219)** |
| Hoja «Tus logros» | 24 (18–27) | 84 (72–93) | 101 (95–132) | 467 (302–700) |
| Hoja «¿Y si pago más?» | 22 (21–28) | 77 (67–125) | 52 (47–60) | 287 (214–367) |
| Hoja «Tu deuda total» | 22 (21–38) | 156 (108–274) | 45 (38–69) | 251 (148–367) |
| Hoja «Lo que anotaste» (gastos) | 29 (23–43) | 103 (95–115) | 34 (28–52) | 158 (145–287) |
| Barra «Anotar» | 13 (12–22) | 35 (25–56) | 28 (25–34) | 127 (116–337) |
| Anotar un gasto (tocar «Anotar») | 31 (24–40) | 129 (113–206) | 206 (163–321) | **864 (786–1 078)** |
| Cada tecla en el monto de «Anotar a mano» (peor tecla) | 5 (3–9) | 19 (12–24) | 5 (3–9) | 21 (16–45) |
| Cada tecla en «¿Y si pago más?» (peor tecla) | 9 (7–14) | 40 (21–49) | 41 (35–70) | 165 (139–234) |

Event Timing (lo que Chrome reporta como duración del evento, incluye la espera) da números parecidos o un poco mayores: pesado 4×,
pestaña Progreso 1 008 ms (816–1 064); normal 4×, pestaña Deudas 304 ms (232–408). Todo en `resultados/medir.txt`.

Con más historia (pesado-12m / 48m / 72m, 4×, n 3, carga baja; `resultados/escala.txt`): pestaña Tu plata 457 / 1 327 / 1 201 ms;
Progreso 352 / 1 109 / 1 013 ms; Historial de pagos 392 / 1 231 / 1 278 ms; anotar un gasto 399 / 1 117 / 1 218 ms.

### Dentro de un cambio de pestaña (pesado, `medir.cjs` con funciones envueltas)

| | 1× | 4× |
|---|---|---|
| `render()` + capa v8, pestaña Tu plata | 232 ms (202–337) | 911 ms (771–1 010) |
| … de eso, la capa v8 (`__v8runs`, 12 funciones) | 8 ms | 47 ms (Deudas: 229 ms) |
| `checkAchievements()` en ese render | 89 ms | 317 ms |
| llamadas a `simulate` por render (Deudas / Tu plata / Progreso / Hoy) | 23 / 23 / 64 / 13 | igual |
| tiempo total de esas `simulate` | 7–17 ms | 19–62 ms |
| llamadas a `monthPayments` por render (Tu plata) | 23 | 23 |

Funciones sueltas, pesado (`motor.cjs`, n 30 a 1×, n 15 a 4×): `simulate` 50 deudas 0,5 ms (0,3–1,4) / 1,5 ms (0,3–4,0);
`monthPayments` 3,4 / 8,6 ms; `bgState` 9,7 / 27,9 ms; `checkAchievements` 30 / 115 ms; `save()` 11,2 (7,4–21,1) / 37,5 (33,4–45,4) ms
(`JSON.stringify(S)` solo 1,0 / 4,6 ms: el resto es `setItem` de 611 KB).

### Memoria (tras GC; `memoria.cjs`, n 3, 1×; RSS = proceso del renderizador)

| Escenario | Montón JS | Nodos DOM | Oyentes | RSS renderizador | Imágenes cargadas | Bitmaps decodificados (estimado) |
|---|---|---|---|---|---|---|
| Bienvenida (vacío) | 13,2 MB | 332 | 94 | 201,5 MB (201,2–201,9) | 119 | ~49 MB |
| normal (Hoy) | 13,5 MB | 241 | 92 | 171,3 MB (170,0–171,5) | 3 | ~3,4 MB |
| pesado (Hoy) | 14,3 MB | 468 | 92 | 178,4 MB (178,2–178,5) | 3 | ~3,4 MB |
| pesado + 20 vueltas (4 pestañas + 5 hojas cada una) | 17,1 MB | 2 547 | 106 | 316,8 MB (315,8–317,9) | 3 | ~5,5 MB |
| Bienvenida, copia sin WEBP | 2,8 MB | 332 | 94 | 174,5 MB | 119 | ~49 MB |
| pesado, copia sin WEBP | 3,8 MB | 496 | 92 | 148,6 MB | 0 | 0 |
| Bienvenida, copia sin WEBP ni FLOTA | 1,8 MB | 249 | 94 | 154,5 MB | 81 | ~30 MB |
| pesado, copia sin WEBP ni FLOTA | 2,9 MB | 496 | 92 | 144,4 MB | 0 | 0 |

«Bitmaps decodificados» = suma de ancho natural × alto × 4 de cada `<img>` cargada. Es un techo: el navegador puede no decodificar todas.

### localStorage (`cuota.cjs`)

- Cuota medida en Chromium: **5 241 856 caracteres** por origen (igual con «a» que con «ñ»: cuenta unidades UTF-16, no bytes).
- «pesado» usa 611 259 = **11,7 %**. Cada gasto ocupa ~99 caracteres y cada pago ~87.
- A ese ritmo (7 gastos al día y 50 deudas) se llena en ~15 años; una persona «normal» (5 gastos al día, 5 deudas), en más de 25.

---

## Hallazgos

### D1 · La racha «al día» se recalcula 5 o más veces en cada dibujo, y crece con la historia
- **Qué pasa:** cada `render()` llama a `checkAchievements()`, que llama a `achievements()`. Esa función evalúa `done()` de los 26 logros
  aunque ya estén ganados. Los cinco logros «al día» llaman cada uno a `onTimeStreak()`. Esa función recorre hasta 60 meses, y en cada mes
  cada deuda y cada pago (`S.payments.some`), y además llama a `monthPayments()`. En Progreso se calcula otra vez (`stkPick`, `achievementsHTML`).
  El costo crece con meses × deudas × pagos.
- **Evidencia:** en el perfil del recorrido con «pesado» a 4×, `onTimeStreak` se lleva **11,1 s de 34,4 s de CPU ocupada (32 %)**.
  `checkAchievements` cuesta 30 ms a 1× y 115 ms a 4× por llamada (`motor.cjs`), 317 ms dentro del render de Tu plata (`medir.cjs`).
- **Dónde:** app/index.html:5297 (`onTimeStreak`, `paidIn`), :5274–5278 (logros `ontime*`), :5330 (`achievements`), :5355 (`checkAchievements`), :3616 (`render` la llama siempre).
- **Cómo reproducir:** `cd datos && node perfil.cjs pesado 4 3` → `resultados/perfil-pesado-4x.json` (lista «incluido»).
- **Puede esperar** a después de la beta: con pocas semanas de datos no se nota (normal: 0,4 ms por llamada). Pero crece con el uso:
  con 1 año de 50 deudas, cambiar de pestaña ya toma 0,35–0,5 s a 4×.
- **Arreglo propuesto (sin cambiar ninguna cifra):** (a) en `achievements()`, mirar primero si el logro ya está ganado (`e.includes(a.id)||!!a.done()`);
  (b) calcular la racha una sola vez por dibujo (guardarla y borrarla al empezar `render()` y en `save()`); (c) dentro de `onTimeStreak`,
  armar una vez un conjunto «deuda|mes» con todos los pagos y consultar ese conjunto. Debe seguir pasando `achtest.py` y `invariantes.py`.

### D2 · «Los pagos de este mes» se calculan hasta 23 veces por dibujo
- **Qué pasa:** `monthPayments()` es pura (depende de `S` y del día), pero cada parte de la pantalla la vuelve a llamar. Por dentro filtra todos
  los pagos una vez por deuda (`monthRegular`), y `goneOf` y `d1State` vuelven a recorrerlos. `xcOf`, `recInt`, `advP` hacen lo mismo.
- **Evidencia:** 23 llamadas en el render de Tu plata y en «Anotar el gasto»; 3,4 ms cada una a 1× (`motor.cjs`). En el perfil, 6,9 s (20 % de la CPU ocupada).
- **Dónde:** app/index.html:3470 (`monthPayments`), :3434 (`monthRegular`), :3459 (`d1State`), :3467 (`goneOf`), :4908 (`xcOf`), :3437 (`recInt`).
- **Puede esperar** (misma razón que D1).
- **Arreglo propuesto:** memorizar el resultado de `monthPayments()` con los argumentos por defecto durante un dibujo (misma caché de D1),
  y un índice `pagos por deuda` armado una vez por dibujo para `monthRegular`/`xcOf`/`advP`. Correr `mathcheck.py` e `invariantes.py`: ningún número debe cambiar.

### D3 · «Historial de pagos» dibuja todas las filas de una vez
- **Qué pasa:** `shPays()` arma una fila por pago, sin límite. Con 1 163 pagos son ~5 800 nodos de golpe.
- **Evidencia:** pesado: 186 ms a 1×, **867 ms a 4×**; con 4 años (1 945 pagos) 1,23 s a 4×. `openSheet` (que hace el `innerHTML`) es la función con más tiempo propio después de D1/D2.
- **Dónde:** app/index.html:4208 (`shPays`), :4624 (`openSheet`).
- **Puede esperar:** en la beta nadie tendrá cientos de pagos.
- **Arreglo propuesto:** mostrar los últimos 50 y una fila «Ver más» (o por meses). Es un cambio visible: va primero al spec y lo decide Wilmer.

### D4 · Anotar un gasto vuelve a dibujar la pestaña entera y guarda todo
- **Qué pasa:** `pfHandAdd()` → `proAdd()` → `save()` (escribe el JSON completo, 611 KB) → `render(true)`. Ese render llama 6 veces a `bgState()`,
  y cada una revisa los 5 072 gastos con `proOk` (expresión regular y `new Date` por gasto).
- **Evidencia:** pesado: 206 ms a 1×, **864 ms a 4×**; con 4 años, 1,1 s. `save()` solo: 11 ms a 1×, 37–67 ms a 4×.
  Escribir en el monto **no** redibuja: 21 ms por tecla a 4× (bien). En «¿Y si pago más?» cada tecla corre el plan (~10 `simulate` + `plan()`): 165 ms por tecla a 4× con pesado.
- **Dónde:** app/index.html:4043 (`pfHandAdd`), :3908 (`proAdd`), :3297 (`save`), :3932 (`bgState`), :3931 (`bgSums`), :3869–3870 (`proOk`/`proList`); «¿Y si…?»: :5448 (`run`), :5480 (oyente `input`).
- **Puede esperar.**
- **Arreglo propuesto:** `proList()` filtrada una vez por dibujo (misma caché); en «¿Y si pago más?», esperar ~150 ms sin teclas antes de recalcular.
  `save()` completo en cada cambio está bien hasta ~1–2 MB; no hace falta cambiarlo ahora.

### D5 · El arte en base64 es la mayor parte del arranque y ~10 MB del montón (ya conocido como «Peso»)
- **Evidencia:** a 4× con carga baja, la bienvenida tarda 2 286 ms con el arte y 903 ms sin `WEBP` (−1,4 s); el hilo principal pasa de 1 607 ms en tareas largas
  a 460 ms. `WEBP` son 11 132 396 caracteres y ocupan **~10,5 MB del montón JS** todo el tiempo (13,3 → 2,8 MB), más ~27–30 MB de RSS.
  `__V8_FLOTA_ARTE` (956 420 caracteres) suma ~1 MB de montón y ~20 MB de RSS en la bienvenida.
  Los datos de «pesado» suman ~0,5 s de arranque a 4× (copia sin arte: 609 → 1 147 ms).
- **Reproducir:** `node arranque.cjs 5 4` y `node memoria.cjs 3` (las copias `app/index-sinwebp.html` y `app/index-sinarte.html` se generan como se explica en «Cómo se armó»).
- **Puede esperar / decide Wilmer:** ya está en Pendientes («Peso»). Este número agrega el costo en CPU y en memoria, no solo en descarga.
- **Arreglo propuesto:** el ya medido (480 × 360 sin cambiar dibujos), o sacar el arte a archivos `.webp` que el service worker guarda (el montón no carga 11 MB de texto). Lo decide Wilmer.

### D6 · La bienvenida carga ~49 MB de bitmaps
- **Evidencia:** 119 `<img>` cargadas: 81 PNG de `app/stk/barrio-*` (las mayores de 1 400 × 1 045) y 38 WebP de la línea flotante.
  Ancho × alto × 4 suma ~49 MB (~30 MB solo las PNG). El RSS de la bienvenida (201 MB) es mayor que el de Hoy con «pesado» (178 MB).
- **Dónde:** v8/js/15-bienvenida-flotando.js:61 (`im.src = 'data:image/webp…'`, index.html:6587); escena del barrio en app/stk/.
- **Puede esperar**, pero es lo primero a mirar en el iPhone: es la pantalla con más memoria y es la que ve una persona nueva.
- **Arreglo propuesto:** servir las capas del barrio al tamaño en que se ven (a 440 px de ancho y DPR 3 alcanza con ~1 320 px solo para la capa de fondo; las demás, más chicas). Sin cambiar dibujos.

### D7 · Si el teléfono no tiene espacio: la app avisa, pero lo anotado se pierde al cerrar
- **Qué pasa:** `save()` atrapa el error de `setItem` y saca el aviso «No se pudo guardar en este teléfono.» (spec 6bq.1). Lo anotado queda en pantalla, no en el teléfono.
- **Evidencia (`cuota.cjs`, dos formas de forzarlo: relleno que llena la cuota, y `setItem` que lanza `QuotaExceededError`):** se anotaron dos gastos;
  los dos mostraron el aviso (captura `resultados/cuota-relleno.png`); en memoria 5 074 gastos, guardado 5 072. Al recargar quedan 5 072:
  **los dos se pierden**. Lo guardado antes no se daña (la app abre bien, con sus 50 deudas). No es silencioso.
- **Otras claves fallan en silencio** (`catch(e){}`): borradores de Armá tu plan (app/index.html:3609), bienvenida (:3610), calendario (:5254), opinión (:5567), respaldo (:5601). Son borradores; perderlos molesta pero no borra datos.
- **Dónde:** app/index.html:3297 (`save`), :3294 (`saveFail`).
- **Puede esperar:** con «pesado» se usa el 11,7 % de la cuota de Chromium; llenarla toma años. Wilmer ya eligió «Se queda» (spec 6bq.1).
- **Arreglo propuesto (para después de la beta, va al spec):** que el aviso diga qué hacer («Bajá una copia en Ajustes») y abra esa hoja, porque la copia en archivo sí funciona sin espacio en localStorage. Medir la cuota real en el iPhone (ver abajo).

### D8 · El RSS sube con el uso, pero se libera con presión de memoria
- **Evidencia (`rss.cjs`):** con «pesado», 30 vueltas (4 pestañas + 5 hojas cada una): RSS 178 → 369 MB (~5,3 MB por vuelta). Montón JS 14,3 → 17,3 MB,
  nodos estables (468 → 2 547, la pestaña abierta), oyentes estables (106). 15 s quieto: 354 MB. Con un aviso de presión «critical»
  (`Memory.simulatePressureNotification`): **242 MB**. Lo que sube es sobre todo caché del navegador que se suelta; quedan ~64 MB sin bajar que no pude atribuir.
- **Puede esperar.** No encontré fuga de nodos ni de oyentes en la app.
- **Nota de método (para quien revise):** la primera medición dio una «fuga» de 6 321 nodos por vuelta (126 625 tras 20). Era mía:
  `page.$()` de Playwright deja una manija que retiene la vista vieja. Con `h.dispose()` desaparece (`node fuga3.cjs conManija` vs `node fuga3.cjs base`:
  31 942 vs 2 679 nodos tras 5 vueltas). El camino de retención lo encontró `retenedor.cjs`: «(Global handles) / DevTools console» → botón de la vista vieja.
  `resultados/memoria-todo.txt` conserva esa corrida (sus filas de RSS de los otros escenarios sí valen); `resultados/memoria.txt` es la corrida corregida.

### D9 · La capa v8 fuerza muchos cálculos de diseño en cada cambio
- **Qué pasa:** `fit()` llama a `encoger()` para cada número grande; `encoger` baja el tamaño de letra de 2 en 2 px leyendo `scrollWidth` en cada paso
  (un cálculo de diseño por paso). Además diez `MutationObserver` escuchan todo `document.body`, y `render()` corre 12 funciones v8 seguidas.
- **Evidencia:** en el perfil, `run`/`pantalla`/`fit` de 01-corredor ≈ 2,1 s (6 % de la CPU ocupada); `getPropertyValue`, `getBoundingClientRect`, `focus`, `scrollTo` (nativos que fuerzan diseño) ≈ 2,9 s.
  Las 12 funciones de `__v8runs`: 14 ms (normal) y 46 ms (pesado) en Deudas a 1×; 85 ms y 229 ms a 4×.
- **Dónde:** v8/js/01-corredor.js:12 (`encoger`), :59 (`fit`), :96–97 (`run` y su `MutationObserver`); v8/js/06-render-al-momento.js:8.
- **Puede esperar.** Con datos «normal» es la parte más grande del cambio a Deudas (85 de 184 ms a 4×), así que es lo primero si se quiere bajar de 200 ms.
- **Arreglo propuesto:** en `encoger`, medir una vez y calcular el tamaño (`max × clientWidth / scrollWidth`, redondeado a par) en vez de probar de 2 en 2; leer `getComputedStyle` una vez por corrida.

### D10 · `simulate` no es el problema
- 50 deudas: 0,5 ms por llamada a 1× (1,5 ms a 4×). Por dibujo se llama 13–64 veces; total 7–62 ms. Se puede dejar como está. No toqué el motor.

---

## Lo que no pude medir
- **iPhone / Safari / WebKit:** no hay WebKit aquí. No sé cuánta memoria usa la app en el iPhone 17 Pro Max ni cuándo iOS la cierra por memoria.
  Los números de RSS y montón son de Chromium en Linux. Para el iPhone: Safari → Desarrollo → Línea de tiempo (Memoria y JavaScript) con la bienvenida y con datos grandes.
- **Cuota de localStorage en Safari:** la mía es de Chromium (5 241 856 caracteres). No comprobé si Safari cuenta caracteres o bytes; si cuenta bytes de UTF-16, el límite real sería la mitad (~2,6 M caracteres, «pesado» = 23 %). Se mide con una página de prueba en el iPhone.
- **4× no es un iPhone:** un iPhone 17 Pro Max es mucho más rápido que 4×; un Android barato puede ser más lento. Los números 4× sirven para comparar, no para prometer.
- **Pintado y diseño en el iPhone:** solo medí hasta el siguiente cuadro en Chromium sin GPU real.
- **Los ~64 MB de RSS que no bajan tras 30 vueltas** (D8): no los atribuí.
- **Ruido:** otros dos agentes usaban la CPU; las corridas de `medir.cjs` tuvieron carga mediana 4,1 en 4 núcleos. Las de `arranque.cjs` y `escala.txt`, carga baja: comparar entre archivos con cuidado.

## Cómo se armó y cómo repetirlo
Carpeta: `/tmp/claude-0/-home-user/d2b8e905-4c19-5387-b17f-460fab7f15e4/scratchpad/datos/`
```
cp -r /home/user/Homecoming/app ./app && echo '<!doctype html><title>b</title>' > app/blank.html
python3 -m http.server 8303 --bind 127.0.0.1 -d app &
node seed.cjs                       # normal.json, pesado.json   (MESES=12,48,72 node seed.cjs para los de escala)
node sonda.cjs                      # la app acepta los datos
node medir.cjs 5 vacio,normal,pesado 1,4   # tiempos → resultados/medir.json, medir.txt
OUT=escala.json node medir.cjs 3 pesado-12m,pesado-48m,pesado-72m 4
node perfil.cjs pesado 4 3          # perfil de CPU con archivo:línea → resultados/perfil-pesado-4x.json (+ .cpuprofile para DevTools)
node motor.cjs 30                   # simulate, save, etc. sueltos
node cuota.cjs                      # cuota y QuotaExceededError → resultados/cuota.json, cuota-*.png
node memoria.cjs 3                  # memoria → resultados/memoria.json
node arranque.cjs 5 4               # costo del arte en el arranque
node rss.cjs 30                     # RSS con el uso y con presión de memoria
node fuga.cjs pesado 10 1; node fuga2.cjs 250; node fuga3.cjs base; node fuga3.cjs conManija; node retenedor.cjs   # la falsa fuga (D8)
```
`lib.cjs` tiene lo común (servidor, 440 × 956, «Hoy pintado», tareas largas, Event Timing, RSS por `SystemInfo.getProcessInfo`).
Los números de línea de la capa v8 salen de restar la línea del encabezado `/* v8 · v8/js/NN-x.js */` en index.html.
