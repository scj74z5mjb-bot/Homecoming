# v8 · velocidad, instalación y memoria (14 nov 2026)

Rama `claude/project-thread-lni42k`, commit `0ed1af8c`. Solo lectura: no hubo commits ni push.
Medido en Chromium (Playwright) a 440×956. **No hay Safari/WebKit en el contenedor: nada de esto se comprobó en el iPhone.**
Lo midieron tres agentes en paralelo (carga, PWA, datos). Una revisión independiente lo revisó antes de entregarlo (ver al final).

## Resumen

| | Bloquea la beta | Puede esperar |
|---|---|---|
| Carga | **C1** pantalla vacía ~49 s en 4G lento | C2 a C7 |
| PWA | **P1** después de cada publicación, en blanco hasta bajar todo | P2 a P4, P7 a P10, I1 a I3 |
| Antes de llamarla `homecoming-v8.0` | **P5, P6** (requisitos del nombre, no de velocidad) | |
| Datos | — | D1 a D9 |

- **Peso total de la primera visita:** 10,76 MB (8,68 MB el índice comprimido, más el arte de la calle y la instalación del service worker). La v7.115: 10,13 MB.

- **C1 no es nuevo de la v8.** La v7.115 que está hoy en `beta-prueba` tarda 47,4 s; la v8 tarda 50,2 s (+2,8 s).
- La matemática no se tocó. Con 50 deudas, `simulate` tarda 0,5 ms (D10).

### Cómo se midió
- Servidor local que imita a Netlify: brotli/gzip, ETag + 304, `Cache-Control: public, max-age=0, must-revalidate`.
- Red emulada (CDP): **4G rápido** 9 Mbps / 165 ms; **4G lento** 1,44 Mbps / 562 ms; **3G lento** 400 kbps / 2000 ms.
- CPU: **4×** (sustituto de Lighthouse para un Android de gama media) y **1×** (más cerca del iPhone 17 Pro Max, pero no es ese teléfono).
- Cada tiempo: mediana (mín–máx). Carga y cambios de pestaña: 5 corridas o más. P1 a P4, memoria y los datos de 4 años: 3 corridas. La máquina tenía 4 núcleos compartidos por los tres agentes (carga de hasta 8): los tiempos de CPU tienen ruido; los de red casi no.
- Supuesto sin dato: buena parte del público usa Android de gama media o baja, no un iPhone de gama alta.

---

## Bloquean la beta

### C1 · Primera visita: pantalla oscura vacía hasta que baja todo el HTML
- **Evidencia (usable = botón «Empezar» visible y que responde).**

  | Red | CPU | Primer pintado | Usable |
  |---|---|---|---|
  | 4G rápido | 4× | 0,4 s | 9,9 s (9,3–10,3) |
  | **4G lento** | **4×** | 1,3 s (solo fondo oscuro) | **50,2 s (50,1–50,4)** |
  | 4G lento | 1× | 1,3 s | 49,3 s (49,2–49,4) |
  | 3G lento | 4× | 4,4 s | 177,5 s (176,9–177,9) |
  | v7.115 (hoy en beta-prueba), 4G lento | 4× | 0,9 s | 47,4 s (47,1–47,9) |

  Los cuadros de la traza muestran fondo liso a 1,3 s y la bienvenida completa recién a ~50 s.
  Cuenta de control: 8 675 290 bytes × 8 ÷ 1,44 Mbps = 48,2 s, que calza con lo medido.
- **La bienvenida no usa ninguna de las 93 imágenes de WEBP.** Hoy con datos de ejemplo usa 6 (~625 kB en base64). Deudas suma `deudas` (991 kB).
- **Dónde.** `app/index.html:2341` (fuera de los fragmentos v8). Usos: `:2346–2348`, `:3631`, `:4226–4227`, `:4239`, `:5304`, `:5310`, `:5349`. Todos terminan en un `<img src>`.
- **Por qué bloquea.** Casi un minuto de pantalla oscura antes de la primera palabra, en 4G lento. En 3G lento, tres minutos.
- **Arreglos medidos en copias (4G lento, 4×):**

  | Copia | Usable | Nota |
  |---|---|---|
  | Hoy | 50,2 s | |
  | Arte a 480×360 (la «opción medida» del pendiente «Peso») | 20,7 s | HTML de 3,44 MB comprimido. Probablemente borroso en el iPhone (densidad 3); no lo miramos a ojo. |
  | Sin WEBP en el HTML | 6,2 s | **Es un piso:** no incluye bajar después el arte que sí se usa. |
  | Sin WEBP ni los objetos flotantes | 2,9 s | Ver C3. |

- **Arreglo propuesto (spec primero; decidís vos).** Guardar cada imagen como archivo (`app/arte/<clave>-dia.webp`…) y dejar `WEBP` como un mapa de rutas (~5 kB). El código que arma `<img src>` no cambia. El service worker guarda esos archivos al instalar, después de que la bienvenida ya se ve, para que todo siga funcionando sin internet. Subir el caché. Riesgo: una imagen que falte en la caché sin internet se vería rota; se prueba con «Borrar todo» sin red.
- **Reproducir.** `carga/servidor.js`, `carga/medir.js`, `carga/serie_a.sh` a `serie_d.sh` (ver «Guiones»).

### P1 · Después de cada publicación, la app queda en blanco hasta bajar los ~9 MB
- **Qué pasa.** El service worker corre la red contra la copia guardada con un reloj de 3 s (spec R9-02). Pero `fetch()` se resuelve cuando llegan los **encabezados**, no el cuerpo. Si la red contesta en menos de 3 s, gana la red aunque el cuerpo baje lento, y la copia guardada nunca sale.
- **Cuándo pasa.** Cuando no hay 304: la primera apertura después de cada publicación (el HTML cambió), y en navegadores que guardan la caché HTTP solo en memoria (incógnito), en cada apertura. No hace falta «señal mala»: alcanza con una red que conteste rápido y baje lento, como 4G lento. Ahí, por cuenta (no medido), cada persona vuelve a vivir C1: unos 50 s en blanco.
- **Evidencia (3 corridas por caso; 150 KB/s solo para el HTML):**

  | Caso | Hasta que la app dibuja (mediana) |
  |---|---|
  | La red no contesta, misma versión | 3,3 s (sale la copia: bien) |
  | Baja lento, misma versión (304) | 0,46 s |
  | **Baja lento, versión nueva publicada** | **más de 25 s, 3 de 3** |
  | **Conecta y se cuelga, versión nueva** | **más de 25 s, 3 de 3 (no termina)** |
  | Baja lento, incógnito | más de 25 s, 3 de 3 |

  La prueba actual `pruebas/v751/r9-02.py` nunca cubrió lo que promete: su comentario dice «conecta pero no baja», pero en la línea 23 atrasa los **encabezados** (`time.sleep` antes de `send_response`). Prueba «la red no contesta», no «contesta y baja lento».
- **Dónde.** `app/sw.js:15` (`red` se resuelve con los encabezados) y `app/sw.js:18` (`Promise.race`).
- **Por qué bloquea.** En la beta se publica seguido. Cada publicación le toca a cada persona en su primera apertura. Lo medido es «más de 25 s» (la prueba corta ahí); a 150 KB/s el índice entero tarda ~1 minuto por cuenta. La persona puede creer que la app se rompió. No se pierden datos: que bloquee es juicio, no medición en el iPhone.
- **Arreglo propuesto (cambia lo que promete R9-02: spec primero).** Que `red` gane solo con el cuerpo completo (`res.blob()` y una `Response` nueva), o que el índice salga siempre de la copia y la red solo actualice la caché. Agregar a r9-02 el caso «encabezados rápidos, cuerpo lento, versión nueva». Es un cambio chico en `sw.js`. C1 achica el problema pero no lo quita: una conexión que se cuelga sigue en blanco.
- **Reproducir.** `node pwa/t4_senal_mala.cjs` (~10 min).

---

## Antes de llamarla `homecoming-v8.0` (requisitos, no velocidad)
- **P5 · Ninguna prueba de la lista de CLAUDE.md revisa que APP_V y CACHE sean iguales.** La revisión existe (`pruebas/v7112/u4_contanos.py:796–802`), pero esa prueba no está en la lista. Con `sw.js` nuevo y `APP_V` viejo, «Contanos» muestra una versión que no es. Es justo el cambio en que se olvida una de las dos. Arreglo: agregar a la lista una prueba corta sin navegador que lea las dos y compare. *Reproducir:* `python3 -I pwa/t7_versiones.py`; `SOLO=s6 node pwa/t5_actualizar.cjs`.
- **P6 · El spec no menciona «vista2».** 6v8.9 (`docs/HOMECOMING-v7-SPEC.md:5457–5462`) habla de `vista1` y de que se canceló; `vista2` está en el código y en 6 pruebas desde el commit `4f2e37a4`. Ya rompe la regla 1 de CLAUDE.md. Se arregla en el mismo cambio que pasa a `homecoming-v8.0`. *Reproducir:* `grep -c vista2 docs/HOMECOMING-v7-SPEC.md` da 0.

Lista completa para el cambio de nombre: ver «Para llamarla `homecoming-v8.0`» más abajo.

---

## Pueden esperar (de más a menos importante)
Cada *Reproducir* apunta a un guion de la carpeta de guiones; el `HALLAZGOS.md` de cada carpeta dice cómo levantar el servidor.

### Carga
- **C2 · Cada versión nueva obliga a bajar otra vez 8,7 MB**, aunque el arte sea idéntico. Medido: actualizar de v7.115 a v8 = 8,72 MB. Con el arreglo de C1, una versión nueva costaría ~0,9 MB. Mismo arreglo que C1. *Reproducir:* `node carga/actualizacion.js`.
- **C3 · Los 34 objetos flotantes viajan dentro del HTML** (957 kB; 540 kB comprimido). `v8/js/14-flotando-arte.js:3`, usados en `v8/js/15-bienvenida-flotando.js:59`. Sacarlos a archivos baja la bienvenida de 6,2 a 2,9 s (después de C1). El más grande mide 673×701 px y se muestra a 175×150 px CSS. *Reproducir:* `python3 carga/hacer_copias.py` (copia `sinarte`) y `carga/serie_c.sh`.
- **C4 · La calle de la bienvenida está escondida pero se baja igual (~2 MB).** `v8/css/34-bienvenida-flotando.css:22` la esconde con `display:none`, pero `bzEscena()` (`app/index.html:3560`) sigue poniendo 57 `<img>` de `stk/barrio-*`, y el service worker guarda la lista `BARRIO` (`app/sw.js:5`). Cuesta datos en planes prepago. Sacarla toca la v7.98 (spec 6av, «Borrar todo» sin internet): decidís vos. *Reproducir:* `carga/bytes.sh` y `python3 carga/bytes_resumen.py`.
- **C5 · Cada apertura vuelve a leer los 13 MB**, aunque vengan de la caché: usable a 2,1 s con 4× y 0,8 s con 1×. En esa apertura la tarea más larga dura 0,58 s: un toque en ese momento espera eso. Mismo arreglo que C1. *Reproducir:* `carga/serie_a.sh` (visita repetida) y `carga/serie_cpu.sh` con `python3 carga/trazas_resumen.py` (solo CPU).
- **C6 · 480×360 solo, no alcanza** (20,7 s). Primero C1; después reducir por tamaño de uso, mirando en el iPhone. *Reproducir:* `python3 carga/reducir_webp.py` y `carga/serie_c.sh`.
- **C7 · Lo que sumó la v8 frente a la v7.115:** +1,25 MB crudos (+0,63 MB comprimidos): objetos flotantes +957 kB, CSS +135 kB, fuentes +66 kB, JS +87 kB. +2,8 s en 4G lento. *Reproducir:* `node carga/desglose.js`.

### PWA
- **P2 · La versión nueva se aplica al tocar una pestaña:** la app se recarga ~1,4 s después y deja a la persona en Hoy (3 de 3). `swFresh` en `app/index.html:4638`, llamado desde `navSync` (`:4656`); `tab` arranca en `'today'` (`:3531`). Arreglo: recargar solo al volver a la app o al cerrar una hoja, y/o guardar la pestaña en `sessionStorage` antes del `reload`. *Reproducir:* `node pwa/t5d_pestana.cjs`.
- **P3 · Cerrar una hoja sin guardar con el cursor en un campo deja la versión nueva colgada.** `swBusy()` (`:4637`) se evalúa antes de que el campo suelte el cursor, y nadie vuelve a probar. Es la causa de que P2 pase tan seguido. Arreglo: si está ocupado por el foco, volver a probar a los 300 ms. *Reproducir:* `node pwa/t5c_foco.cjs`.
- **P4 · La primera apertura después de publicar carga la página dos veces** (eventos `load` a 0,7 s y 2,5 s). `app/index.html:5913`. Arreglo: no recargar en `controllerchange` si la página ya es de la versión del service worker nuevo. *Reproducir:* `SOLO=s8 node pwa/t5_actualizar.cjs`.
- **P7 · La instalación es todo o nada.** Si falta un archivo de `CORE` (`app/sw.js:9`), el service worker no se instala y no hay modo sin internet. Hoy los 7 existen. Arreglo: una prueba que revise que cada ruta de `CORE` y `BARRIO` existe. *Reproducir:* `node pwa/t3b_primera_visita.cjs` (caso c).
- **P8 · En incógnito la primera visita baja la app dos veces** (20,7 MB contra 11,4 MB con perfil en disco). No sé si Safari guarda 9–13 MB en su caché HTTP; si no, el iPhone también la bajaría dos veces. *Reproducir:* `node pwa/t2_instalacion.cjs` contra `node pwa/t2b_instalacion_disco.cjs`.
- **P9 · Manifiesto sin `id`, y el arranque es papel** (`#F6F1E7`, `app/manifest.webmanifest`) mientras la bienvenida es índigo (`#304DB5`) u oscura (`#12151E`, `v8/js/16-color-arriba.js:15`). Agregar `"id": "./"`. El color del arranque es diseño: decidís vos. *Reproducir:* `node pwa/t1_manifiesto.cjs`.
- **P10 · Sin internet, el sticker grande no carga** (queda el de 288 px) y deja 2 errores en la consola (`app/index.html:5353`). La regla de las pruebas pide cero errores de consola. *Reproducir:* `node pwa/t3_sinred.cjs`.

### Agregar al inicio (lo que hace el código; no se probó en teléfonos)
- **Android:** la app guarda `beforeinstallprompt` y no deja salir la barrita de Chrome (`app/index.html:4271`). La tarjeta «Instalala: abre más rápido.» sale en Hoy con el plan terminado y sin el ejemplo; «Ahora no» la esconde 30 días (`:4269`, `:4276`). «Instalar» llama `prompt()` (`:5799`). `appinstalled` quita la tarjeta (`:4272`).
- **iPhone:** no hay evento. La tarjeta «Ponela en tu inicio para que tus datos estén más seguros.» sale desde la apertura siguiente a terminar la bienvenida, con al menos una deuda, sin instalar, y no en los navegadores de Instagram, Facebook, Chrome, Firefox, Edge u Opera de iPhone (`:4263`). «Cómo» abre 3 pasos (`:4264`; textos `inst_s1–s3` en `:2636`, que el spec marca como provisionales).
- **I1 · El iPad no se detecta** (se presenta como Mac), así que no ve la tarjeta. Puede esperar.
- **I2 · `prompt()` no mira si la persona ya dijo que no:** el evento vuelve en otra apertura y la tarjeta sigue. Puede esperar.
- **I3 · Lo que la app le dice al iPhone sobre los datos:** solo «más seguros» al instalarla, y la tarjeta de copia cada 30 días. La fuente de WebKit (ver «Fuentes») confirma que Safari borra lo guardado tras 7 días sin usar el sitio, y que la app en el inicio tiene su propio contador. No dice que la instalada quede libre de todo borrado. El spec ya lo marca «no comprobado» (`docs/HOMECOMING-v7-SPEC.md:1777`). Puede esperar; conviene mirarlo con los textos del aviso.

### Datos (50 deudas, 1 163 pagos, 5 072 gastos = 2 años; 611 K caracteres)
Generador de datos: `node datos/seed.cjs` (sin nombres de bancos reales).
- **D1 · La racha «al día» se recalcula 5 o más veces en cada dibujo**, y su costo crece con meses × deudas × pagos. Es el 32 % de la CPU ocupada. `achievements()` (`app/index.html:5330`) evalúa `done()` aunque el logro ya esté ganado; `onTimeStreak` (`:5297`); `checkAchievements` (`:5355`). *Reproducir:* `node datos/perfil.cjs pesado 4 3`.
- **D2 · `monthPayments` se llama hasta 23 veces por dibujo** (20 % de la CPU). `app/index.html:3470`, `:3434`. *Reproducir:* `node datos/motor.cjs 30` y `node datos/medir.cjs 5 vacio,normal,pesado 1,4`.
  - Con esos datos, a 4×: cambiar de pestaña 0,6–1,0 s; anotar un gasto 0,86 s. Con 5 deudas y 3 meses: 85–230 ms. Con 4 años: 1,1–1,3 s.
  - Arreglo para D1 y D2: guardar los resultados durante un dibujo y no reevaluar logros ganados. Ninguna cifra cambia; se comprueba con `mathcheck.py`, `invariantes.py` y `achtest.py`.
- **D3 · «Historial de pagos» dibuja las 1 163 filas de una vez** (0,87 s a 4×). `app/index.html:4208`. Paginar cambia lo que se ve: spec primero, decidís vos. *Reproducir:* `node datos/medir.cjs` (fila «Historial de pagos»).
- **D4 · Anotar un gasto redibuja todo y guarda el JSON entero** (0,86 s a 4×). Escribir en el monto no redibuja (21 ms por tecla: bien). En «¿Y si pago más?» cada tecla recalcula el plan (165 ms por tecla a 4×). `pfHandAdd` (`app/index.html:4043`), `proAdd` (`:3908`), `bgState` (`:3932`); «¿Y si…?» en `:5448` y `:5480`. Arreglo: filtrar la lista de gastos una vez por dibujo; en «¿Y si…?», esperar ~150 ms sin teclas antes de recalcular. *Reproducir:* `node datos/medir.cjs`.
- **D5 · El arte en base64 ocupa ~10,5 MB de memoria de JavaScript todo el tiempo** y ~27–30 MB del proceso; cuesta ~1,4 s del arranque a 4×. Mismo arreglo que C1. *Reproducir:* `node datos/arranque.cjs 5 4` y `node datos/memoria.cjs 3`.
- **D6 · La bienvenida es la pantalla con más memoria** (201 MB del proceso; hasta ~49 MB de imágenes decodificadas, estimado como techo): 81 PNG de `app/stk/barrio-*` y 38 objetos flotantes (`v8/js/15-bienvenida-flotando.js:61`). Es lo primero a mirar en el iPhone. Arreglo: servir las capas de la calle al tamaño en que se ven, sin cambiar dibujos. *Reproducir:* `node datos/memoria.cjs 3`.
- **D7 · Teléfono sin espacio:** la app **avisa** («No se pudo guardar en este teléfono.») y lo guardado antes queda intacto, pero lo anotado después se pierde al recargar. Los borradores (Armá tu plan, bienvenida, calendario) fallan sin avisar. `save` en `app/index.html:3297`. Con 2 años de datos se usa el 11,7 % de la cuota de Chromium (5 241 856 caracteres). Propuesta: que el aviso lleve a «Bajá una copia». *Reproducir:* `node datos/cuota.cjs`.
- **D8 · La memoria sube ~5 MB por vuelta de pestañas y hojas**, pero baja de 354 a 242 MB con un aviso de presión de memoria. Nodos y oyentes estables: no hay fuga en la app. Quedan ~64 MB sin atribuir. *Reproducir:* `node datos/rss.cjs 30`.
- **D9 · La capa v8 fuerza muchos cálculos de diseño:** `encoger` baja la letra de 2 en 2 px midiendo cada vez (`v8/js/01-corredor.js:12`, `fit` en `:59`). Con 5 deudas es lo más caro al cambiar a Deudas (85 de 184 ms a 4×). Arreglo: medir una vez y calcular el tamaño. *Reproducir:* `node datos/perfil.cjs normal 4 3`.

---

## Lo que pasó bien
- Chromium no da errores de instalabilidad. Los íconos tienen los tamaños declarados; el maskable entra en la zona segura.
- Están las metas de iPhone: `apple-touch-icon` 180, `apple-mobile-web-app-capable`, título, `viewport-fit=cover`, `theme-color` que cambia con el tema.
- Sin internet abren las 4 pestañas, 12 hojas, la guía y la encuesta.
- Si la red no contesta nada, la copia sale a los 3,3 s.
- `swBusy` protege lo escrito en las hojas, Armá tu plan, la bienvenida y el recorrido: la versión nueva espera.
- La caché vieja se borra al actualizar.
- El service worker no vuelve a bajar el índice al instalarse (304) cuando el navegador guarda en disco.
- La app pide almacenamiento persistente (`navigator.storage.persist()`, `app/index.html:5904`).
- `simulate` no es un cuello: 0,5 ms con 50 deudas.

## Para llamarla `homecoming-v8.0`
1. `app/sw.js:2` → `const CACHE='homecoming-v8.0';`
2. `app/index.html:2338` → `const APP_V='8.0';` (fuera de los fragmentos v8).
3. Las pruebas que fijan `vista2`: `pruebas/v760b.py:1080`, `pruebas/v7100/cache.py:21–22`, `pruebas/v760test.py:1236`, `pruebas/v758test.py:866`, `pruebas/v764/q24.py:95`.
4. Ya aceptan `8.0`: `pruebas/v7112/u4_contanos.py:386` y `pruebas/v8/logo.cjs:62`.
5. Spec 6v8.9 (P6) y la prueba de P5.
6. La versión siguiente necesita otro nombre (`8.0.1` u `8.1`).

## Lo que no se pudo medir
- **Safari, el iPhone y la app instalada.** No hay WebKit en el contenedor. No sabemos cómo lee Safari un script de 13 MB, si guarda 13 MB en su caché HTTP (P8), cuánta memoria usa ni cuándo iOS cierra la app, ni su cuota real de localStorage (si cuenta bytes, sería la mitad).
- **Un Android real.** El 4× es un sustituto. Tampoco se instaló en un Android de verdad.
- **Red celular real y los servidores de Netlify.** La emulación no modela bien el tiempo hasta el primer byte (dio 7–39 ms, irreal), ni la pérdida de paquetes, ni HTTP/2. Tampoco frena los pedidos del service worker: no hay un tiempo real de instalación.
- **La calidad de la imagen a 480×360.** No se miró en pantalla.
- **El costo de bajar el arte después de C1** en Hoy (~470 kB binarios): el piso de 6,2 s no lo incluye.
- **Las pruebas Python del repo `r9-*`**: falta el paquete `playwright` de Python en el contenedor.

## Guiones (para repetir)

## Fuentes
- WebKit, «Full Third-Party Cookie Blocking and More» (marzo 2020), https://webkit.org/blog/10218/full-third-party-cookie-blocking-and-more/ — fuente primaria del equipo de Safari. Confirma que Safari borra lo que guarda un script (incluido localStorage) tras 7 días de uso sin interacción con el sitio, y que la app en el inicio tiene su propio contador. Es de 2020: puede haber cambiado en iOS 26.
- Perfiles de red: los preajustes de Chrome DevTools («Fast 4G», «Slow 4G», «Slow 3G»). Son convenciones de prueba, no mediciones de redes en Costa Rica.
- Lo demás sale del código de la rama y de las mediciones de este informe.

## Revisión independiente
- Revisor: agente nuevo del grande, esfuerzo high, con el texto entero de `revisor-entrega.md`. Terminó el 14 nov a las 11:22 UTC.
- **Lo que comprobó:** volvió a medir C1 con su propio servidor (v8, 4G lento, 4×, 1 corrida): usable 50,21 s, primer pintado 1,29 s. Confirmó por los bytes que hay un solo `<script>` (byte 398 358 a 13 426 560). Confirmó P1 leyendo `sw.js:15–18` y la salida de la prueba (empezó la página nueva, `200 9326687B`). Cotejó 25 cifras contra los archivos crudos y 35 referencias de archivo y línea: todas calzan. La copia de la v7.115 es idéntica a `beta-prueba`.
- **Lo que no volvió a correr:** P1 (el guion no deja correr un solo caso). Nada en WebKit ni en un teléfono.
- **Veredicto:** «no se entrega todavía» por siete arreglos de texto. Los siete están hechos en esta versión: la sección de agregar al inicio (I1–I3), *Reproducir* en cada hallazgo, n = 3 donde corresponde, P5 y P6 como requisitos del nombre, «spec primero» en P1, P1 sin depender de «señal mala», el hallazgo nuevo de `r9-02.py:23`, el peso total y cifras menores (C5 0,58 s, D2 1,1–1,3 s). El nombre de un banco real que había en un guion de prueba se cambió en la copia compartida.

## Cómo llegué aquí
- Supuse que un teléfono se parece más a un navegador con caché en disco que a incógnito.
- Pesé más lo que le pasa a una persona nueva (C1) y lo que pasa en cada publicación (P1) que lo raro (P7) o lo que tarda años en notarse (D1, D7).
- Que C1 y P1 bloqueen es juicio. Los números son de Chromium con red emulada, no del iPhone ni de una red real.
- Dudas: el 4× puede ser optimista o pesimista para un Android barato real. Los 6,2 s son un piso, no una promesa.
- Sesgo: buscar fallas hace ver más rojo; por eso va la lista de lo que pasó bien.
