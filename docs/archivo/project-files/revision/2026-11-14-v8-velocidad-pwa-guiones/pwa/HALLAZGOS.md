# Auditoría PWA de la v8 (instalar, sin internet, actualizaciones)

Rama `claude/project-thread-lni42k`, commit `0ed1af8c`. Solo lectura: no toqué nada del repo.
Fecha: 14 nov 2026. Navegador: Chromium 1243 (Playwright de node). No hay WebKit/Safari en esta máquina.

## Cómo correr todo

Carpeta: `/tmp/claude-0/-home-user/d2b8e905-4c19-5387-b17f-460fab7f15e4/scratchpad/pwa/`

```
cd /tmp/claude-0/-home-user/d2b8e905-4c19-5387-b17f-460fab7f15e4/scratchpad/pwa
python3 hacer_versiones.py                 # copias de app/: A (hoy), B (versión nueva bien hecha), C (solo cambia index.html),
                                           # D (sw.js nuevo, APP_V viejo), E (APP_V nuevo, sw.js viejo); F (falta encuesta.html) se hizo a mano:
                                           # cp -r v/A v/F && rm v/F/encuesta.html
node servidor-netlify.mjs v/A &            # puerto 8302: ETag + 304, «public, max-age=0, must-revalidate», gzip, encabezados de netlify.toml
node t1_manifiesto.cjs                     # manifiesto, instalabilidad (CDP), metas
node t2_instalacion.cjs                    # costo de instalar el SW, contexto de incógnito (caché HTTP en memoria)
node t2b_instalacion_disco.cjs             # lo mismo con perfil en disco (como un teléfono)
node t3_sinred.cjs                         # sin internet: recarga, 4 pestañas, 12 hojas, guía, encuesta
node t3b_primera_visita.cjs                # bienvenida sin red, primera visita cortada, archivo de CORE que falta
node t4_senal_mala.cjs                     # señal mala: 6 casos × 3 corridas (tarda ~10 min)
node t5_actualizar.cjs                     # actualizaciones s1–s8 (SOLO=s1,s7 para algunos)
node t5c_foco.cjs                          # cerrar una hoja con el cursor en su campo
node t5d_pestana.cjs                       # la recarga que sale al tocar una pestaña
python3 -I t7_versiones.py                 # dónde vive la versión, APP_V contra CACHE
```
Las salidas crudas quedaron en `salida-*.txt` / `salida-*.err` (`salida-t5.err` es la primera corrida con el recorrido del ejemplo abierto; la buena es `salida-t5-2.err`). Los perfiles de Chromium (`perfiles/`, ~600 MB) se pueden borrar. El servidor se controla con `/__ctl?root=…|delay=ms|rate=bps|stall=1|down=1` y `/__log`.

Nota de método: los casos de actualización con los **datos de ejemplo** dan falso «no se actualiza», porque el ejemplo abre el recorrido de Hoy y `tourI>=0` cuenta como ocupado. `t5_actualizar.cjs` cierra el recorrido antes (`t5b_diagnostico.cjs`, `MODO=demo` contra `MODO=real`, lo muestra).

---

## Hallazgos

### P1 · Con señal mala, la primera apertura después de cada publicación queda en blanco hasta bajar los 9,3 MB
- **Qué pasa.** El SW corre la red contra la copia con un reloj de 3 s. Pero `fetch()` se resuelve cuando llegan los **encabezados**, no el cuerpo. Si la red contesta rápido y baja lento (lo normal con señal mala), gana la red y la copia guardada nunca sale. El índice pesa 13,4 MB (9,3 MB con gzip).
- **Cuándo pasa.** Siempre que el navegador no puede contestar con 304: (1) la primera apertura después de cada publicación (el HTML cambió); (2) navegadores con caché HTTP en memoria (incógnito), en **cada** apertura.
- **Reproducir.** `node t4_senal_mala.cjs` (perfil en disco; 150 KB/s solo para el HTML).
- **Evidencia (3 corridas por caso):**

  | Caso | Mediana hasta que la app dibuja |
  |---|---|
  | Red sin respuesta 10 s, misma versión | 3,33 s (sale la copia: bien) |
  | Baja lento, misma versión (304) | 0,46 s |
  | **Baja lento, versión nueva publicada** | **más de 25 s, las 3** (pedido `200 · 9 326 687 B`) |
  | **Conecta y se cuelga, versión nueva** | **más de 25 s, las 3** (no termina nunca) |
  | **Baja lento, incógnito (misma versión)** | **más de 25 s, las 3** |
  | Red normal | 0,45 s |
- **Dónde.** `app/sw.js:15-18` (`red` en la 15 se resuelve con los encabezados; `Promise.race([red,copia])` en la 18).
- **¿Bloquea la beta?** **Sí, lo recomiendo.** En la beta se publica seguido y cada publicación le toca a cada persona en su primera apertura. Con poca señal ve la pantalla en blanco hasta un minuto o más, y puede creer que la app se rompió. La promesa de R9-02 («con señal mala la copia sale a los 3 s») no se cumple en este caso. La prueba `pruebas/v751/r9-02.py` solo prueba «la red no contesta», no «contesta y baja lento». Es un juicio: no se pierden datos.
- **Arreglo propuesto (una línea de idea, Wilmer decide):** que `red` se resuelva solo con el cuerpo completo: `fetch(r).then(res=>res.ok?res.blob().then(b=>new Response(b,{status:res.status,statusText:res.statusText,headers:res.headers})):…)`. Así a los 3 s sale la copia y la nueva se guarda por detrás para la próxima vez. Otra opción: para el índice, copia primero siempre y la red solo actualiza la caché (el cambio de versión ya lo maneja `CACHE` + recarga). Agregar a r9-02 un caso «encabezados rápidos, cuerpo lento, versión nueva». Reducir el arte (pendiente «Peso») achica el problema pero no lo quita.

### P2 · La versión nueva se aplica al tocar una pestaña: la app se recarga 1,4 s después y deja a la persona en Hoy
- **Qué pasa.** Si la versión nueva llega mientras algo está abierto, queda pendiente (`swPend`). Se aplica en el próximo `navSync`, que corre en cualquier toque de navegación: abrir una pestaña, una hoja, cerrar algo. La recarga no recuerda la pestaña (`tab` arranca en `'today'`, `index.html:3531`).
- **Reproducir.** `node t5d_pestana.cjs`. Con la versión pendiente, toca «Deudas».
- **Evidencia.** 3 de 3: recarga a los 1 419 / 1 454 / 1 406 ms del toque; pestaña después: `today`. También en `t5_actualizar.cjs s1`: la pestaña libre que estaba en Deudas pasa a B en 2,3 s y queda en `today`.
- **Dónde.** `app/index.html:4638` (`swFresh`) llamado desde `navSync` en `app/index.html:4656`; `tab` en `app/index.html:3531`.
- **¿Bloquea la beta?** Puede esperar. No se pierde nada guardado. Pero se ve como un error («toqué Deudas y me tiró a Hoy»), y en la beta pasa después de cada publicación.
- **Arreglo propuesto.** Aplicar la recarga solo en momentos «quietos»: al volver a la app (`visibilitychange` a visible) o al cerrar una hoja, **no** al cambiar de pestaña. Y/o guardar la pestaña en `sessionStorage` justo antes del `location.reload()` de `swGo` y leerla una vez al arrancar.

### P3 · Cerrar una hoja sin guardar, con el cursor en su campo, deja la versión nueva colgada
- **Qué pasa.** Al cerrar la hoja, `navSync → swFresh → swBusy()` se evalúa cuando el campo todavía tiene el cursor. `swBusy()` da `true` y `swFresh` sale sin programar nada. Después el foco pasa a `BODY`, pero nadie vuelve a llamar a `swFresh`. La versión queda pendiente hasta el próximo toque (y ahí sale P2).
- **Reproducir.** `node t5c_foco.cjs` (hoja «Agregué a mi ahorro», que pone el cursor en `#fAmt`).
- **Evidencia.** `closeSheet()`: después `activo: BODY`, `busy: false`, `swPend: true`, **no recarga en 8 s**. `Escape`: igual. «Guardar»: recarga a los 3,1 s (espera el aviso). En `t5 s7` la pestaña ocupada no pasa a B en 10 s después de cerrar la hoja.
- **Dónde.** `app/index.html:4637-4638` y el `navSync` de `4656`.
- **¿Bloquea la beta?** Puede esperar. Es la causa de que P2 pase tan seguido.
- **Arreglo propuesto.** En `swFresh`, si está ocupado por foco, volver a probar en un `setTimeout(swFresh,300)` (o escuchar `focusout` mientras `swPend`). No toca lo que protege.

### P4 · Apertura en frío después de publicar: la página carga dos veces
- **Qué pasa.** La navegación es red primero: la persona ya recibe el índice nuevo. Luego el SW nuevo se instala, toma la página (`controllerchange`) y `swFresh` recarga otra vez, aunque ya corre la versión nueva.
- **Reproducir.** `SOLO=s8 node t5_actualizar.cjs`.
- **Evidencia.** `marca_primera_carga: "B"`, eventos `load` a los 696 ms y 2 472 ms. En un teléfono son dos arranques de 13 MB seguidos (un parpadeo).
- **Dónde.** `app/index.html:5913`.
- **¿Bloquea la beta?** Puede esperar.
- **Arreglo propuesto.** En `controllerchange`, no recargar si la página ya es de la versión del SW nuevo: `caches.has('homecoming-v'+APP_V)` es verdadero cuando el SW nuevo es el de esta página. Bonus: eso usa la regla APP_V = CACHE.

### P5 · Nada en la lista de pruebas de CLAUDE.md revisa que APP_V y CACHE sean iguales
- **Qué pasa.** La revisión existe (`pruebas/v7112/u4_contanos.py:796-802`, caso `APP_V_igual_a_CACHE_sin_v`), pero `u4_contanos.py` **no está** en el bloque «Pruebas» de CLAUDE.md, que es lo que corre `pruebas/correr_todas.py`. Tampoco hay revisión en la app.
- **Reproducir.** `python3 -I t7_versiones.py` y `SOLO=s6 node t5_actualizar.cjs`.
- **Evidencia.** Copia D (sw.js nuevo, APP_V viejo): se actualiza bien (1,7 s) pero «Contanos» dice `Homecoming 8.0-vista2` con la caché `homecoming-v8.0-pruebaD`. Copia E (APP_V nuevo, sw.js viejo): es el caso C (abajo). `t7_versiones.py`: `¿u4_contanos.py está en la lista de CLAUDE.md? False`.
- **Dónde.** `app/sw.js:2`, `app/index.html:2338`, CLAUDE.md «Pruebas».
- **¿Bloquea la beta?** Puede esperar, pero hay que resolverlo **antes** de pasar a `homecoming-v8.0`: es justo el cambio en que se olvida una de las dos.
- **Arreglo propuesto.** Agregar a la lista de CLAUDE.md una prueba corta (sin navegador) que lea las dos y compare. O correr `u4_contanos.py` con `SOLO=appv` si lo permite.

**Para llamarla `homecoming-v8.0` hay que cambiar (lista de `t7_versiones.py`):**
1. `app/sw.js:2` → `const CACHE='homecoming-v8.0';`
2. `app/index.html:2338` → `const APP_V='8.0';` (está fuera de los fragmentos v8; no viene de `herramientas/armar_v8.py`)
3. Pruebas que fijan `homecoming-v8.0-vista2`: `pruebas/v760b.py:1080`, `pruebas/v7100/cache.py:21-22`, `pruebas/v760test.py:1236`, `pruebas/v758test.py:866`, `pruebas/v764/q24.py:95`.
4. Ya aceptan `8.0` sin cambio: `pruebas/v7112/u4_contanos.py:386` (regex con `-vista` opcional) y `pruebas/v8/logo.cjs:62` (solo rechaza `vista1`).
5. El spec 6v8.9 (ver P6).
Ojo: después de `8.0`, la siguiente tiene que ser otro nombre (`8.0.1` o `8.1`). La regex de u4 ya acepta `\d+\.\d+(\.\d+)?`.

### P6 · El spec no dice nada de «vista2»
- **Qué pasa.** 6v8.9 (`docs/HOMECOMING-v7-SPEC.md:5457-5462`) habla de `vista1` y de que se canceló. `vista2` aparece en el código y en 6 pruebas (commit `4f2e37a4`, «pedido de Revisión») pero en ningún lado del spec (`grep -c vista2` = 0).
- **¿Bloquea la beta?** Puede esperar. Es la regla 1 de CLAUDE.md (el spec antes que el código). Se arregla en el mismo cambio que pasa a `homecoming-v8.0`.

### P7 · La instalación es todo o nada: un archivo de CORE que falte deja sin modo sin internet
- **Qué pasa.** `c.addAll(CORE)` falla si un archivo da 404, y con él toda la instalación. Queda una caché a medias sin SW.
- **Reproducir.** `node t3b_primera_visita.cjs` (caso c, copia F sin `encuesta.html`).
- **Evidencia.** `reg: false`, `caches: ["homecoming-v8.0-vista2"]` (huérfana, con el índice), recarga sin red: `ERR_EMPTY_RESPONSE`. Se borra sola con la próxima instalación buena.
- **Dónde.** `app/sw.js:9` (install).
- **¿Bloquea la beta?** Puede esperar. Hoy los 7 archivos de CORE existen; el riesgo es renombrar uno (por ejemplo, íconos `-v4`) y olvidar `CORE`.
- **Arreglo propuesto.** Una prueba estática que revise que cada ruta de `CORE` y `BARRIO` existe en `app/`. (`pruebas/v8/logo.cjs` ya revisa los 4 íconos -v3, no los demás.)

### P8 · En incógnito (caché HTTP en memoria) la primera visita baja la app dos veces
- **Qué pasa.** El `fetch('./')` del install no encuentra la copia en la caché HTTP y baja todo otra vez.
- **Reproducir.** `node t2_instalacion.cjs` contra `node t2b_instalacion_disco.cjs`.
- **Evidencia.** Incógnito: `/` navegación `200 · 9 326 687 B` y luego `/` del install `200 · 9 326 687 B` sin `If-None-Match`; 20,7 MB en total. Perfil en disco: el install recibe `304`; 11,4 MB en total.
- **¿Bloquea la beta?** Puede esperar. En un iPhone no lo pude medir: depende de si Safari guarda en su caché HTTP una respuesta de 9–13 MB. Suma a la decisión de «Peso» del pendiente.
- **Arreglo propuesto.** Ninguno en el SW por ahora; reducir el arte lo achica.

### P9 · Manifiesto: sin `id`, y el fondo del arranque no es el de la bienvenida
- **Evidencia (`node t1_manifiesto.cjs`).** `Page.getInstallabilityErrors` = `[]` (instalable). `id` ausente: Chromium usa `start_url` como identidad. `background_color` y `theme_color` = `#F6F1E7` (papel) fijos, pero la primera pantalla de la bienvenida es `#304DB5` de día y `#12151E` de noche (`v8/js/16-color-arriba.js:15`). En Android, el arranque de la app instalada se ve papel y salta a índigo u oscuro.
- **¿Bloquea la beta?** Puede esperar.
- **Arreglo propuesto.** `"id": "./"` (fija la identidad aunque un día cambie `start_url`). El color del arranque es diseño: lo decide Wilmer (el manifiesto solo acepta un color).

### P10 · El sticker grande no se ve sin internet (se queda el chico) y deja errores en la consola
- **Evidencia (`node t3_sinred.cjs`).** `stk/stk-01.webp`: `Failed to fetch`, dos `net::ERR_FAILED` en la consola. La hoja abre bien con la imagen de 288.
- **Dónde.** `app/index.html:5353`. Es el diseño de v7.25 (comentario en `5343`).
- **¿Bloquea la beta?** No. Lo anoto porque la regla de las pruebas pide «sin errores de consola» y este escenario los da.

---

## Lo que pasó (con la prueba que lo muestra)

- **Instalable en Chromium:** sin errores de instalabilidad; manifiesto sin errores de lectura (`t1_manifiesto.cjs`).
- **Metas:** `viewport-fit=cover`, `apple-mobile-web-app-capable`, `mobile-web-app-capable`, `apple-mobile-web-app-status-bar-style=default`, `apple-mobile-web-app-title`, `apple-touch-icon` (180 -v3), `<link rel=manifest>`, `theme-color` que cambia con el tema y la pantalla (`#304DB5` de día en la bienvenida, `#12151E` de noche) (`t1`).
- **Íconos:** los tamaños reales son los declarados (180, 192, 512, 512). Todos opacos (RGB, sin transparencia: bien para iPhone). El maskable usa hasta el 55 % del radio; la zona segura es 80 %: entra entero. Vistos en `iconos.png`. Los viejos (`icon-*.png` sin sufijo y `-v2`) no los usa nada en `app/` (siguen publicados; no estorban).
- **Costo de instalar con perfil en disco:** el `fetch('./')` del install recibe 304; guarda 65 entradas (índice + 7 CORE + 57 BARRIO); SW listo en ~0,7 s en local (`t2b`, mediana de 3).
- **Sin internet después de la primera visita:** recarga, las 4 pestañas y 12 hojas abren, sin imágenes rotas; guía y encuesta salen del SW; una página que no existe muestra la app. Lo único que intenta la red: `/` (y cae a la copia), `sw.js`, `stk-01.webp` y `/api/cal/` (el calendario y el respaldo nunca salen de la caché, a propósito) (`t3_sinred.cjs`, con servidor caído y con `setOffline`).
- **Bienvenida sin internet:** 119 imágenes, ninguna rota (`t3b` a).
- **Primera visita cortada antes de registrar el SW:** sin SW y sin modo sin internet (página de error del navegador), como es de esperar. Al volver la señal se instala solo en ~0,25 s (`t3b` b, 3 de 3).
- **Red que no contesta:** la copia sale a los 3,3 s (`t4`, mediana de 3).
- **Actualización con la app libre:** al volver a la app, las dos pestañas pasan a B en ~2,3 s y la caché vieja se borra (queda solo `homecoming-v8.0-pruebaB`) (`t5 s1`).
- **Lo que protege `swBusy`** (8 s después de llegar B, sigue en A y con lo escrito):
  - hoja «Deuda» con «Préstamo del carro» escrito, con el cursor y sin él (`t5 s2`); al cerrarla recarga en 1,45 s (lo no guardado se pierde por cerrar, como siempre);
  - Armá tu plan con «Tarjeta A» escrito (además el borrador está en `homecoming.v7.proto.wiz`) (`t5 s3`);
  - bienvenida con «1,500,000» escrito sin «Siguiente» (`t5 s4`);
  - el recorrido de Hoy (`t5b_diagnostico.cjs MODO=demo`).
- **Solo cambió index.html (se olvidó subir CACHE):** la pestaña abierta no cambia; la primera apertura con buena señal ya trae el índice nuevo; con señal mala, la primera trae el viejo y la segunda el nuevo. La guía nueva llega (navegación red primero). Lo que es «caché primero» (íconos, manifiesto, arte de `stk/`) **no** se actualiza nunca sin subir CACHE: por eso la regla 3 sigue siendo necesaria (`t5 s5`).
- **Dos pestañas, una ocupada:** la libre pasa a B; la ocupada sigue con el código de A bajo el SW de B y todo le funciona (pide un sticker: 200) (`t5 s7`).
- **`navigator.storage.persist()`:** se llama al abrir (`app/index.html:5904`).

## Instalar en el inicio (lo que hace el código; no lo pude probar en teléfonos)
- **Android/Chromium:** escucha `beforeinstallprompt`, lo guarda y no deja salir la barrita de Chrome (`preventDefault`, `app/index.html:4271`). La tarjeta «Instalala: abre más rápido.» con «Instalar» sale en Hoy solo con el plan terminado, sin ejemplo, y «Ahora no» la esconde 30 días (`4269`, `4276`). «Instalar» llama `prompt()` una vez (`5799`); no mira si la persona dijo que no (el evento vuelve en otra apertura). `appinstalled` la quita (`4272`).
- **iPhone (Safari):** no hay evento. La tarjeta «Ponela en tu inicio para que tus datos estén más seguros.» sale desde la apertura siguiente a terminar la bienvenida, con una deuda o más, sin instalar, y no con Instagram, Facebook, Chrome, Firefox, Edge u Opera de iPhone (`4263`). «Cómo» abre la hoja con 3 pasos (`4264`, textos `inst_s1–s3` en `2636`, que el spec marca como provisionales). iPad no se detecta (se presenta como Mac).
- **Lo que la app le dice al iPhone sobre los datos:** solo «más seguros» al instalarla, y la tarjeta de copia cada 30 días. Leí la fuente de WebKit (abajo): confirma la regla de 7 días para Safari y que la app en el inicio «no es parte de Safari» y tiene su propio contador. No dice que la instalada quede libre de todo borrado. El spec ya lo marca «no comprobado» (`docs/HOMECOMING-v7-SPEC.md:1777`).

## iPhone instalado y actualizaciones (del código, sin probar)
- Al volver a la app desde segundo plano corre `registration.update()` (`5913`). Si hay versión nueva: `skipWaiting` + `clients.claim` + recarga cuando no hay nada abierto. Valen P2, P3 y P4.
- Si iOS cerró la app, al abrirla la navegación es red primero: con buena señal ve la versión nueva enseguida y después recarga una vez más (P4); con señal mala y versión nueva publicada, P1.
- De memoria, sin comprobar: el ícono del inicio en iPhone se toma al agregarla; cambiar `apple-touch-icon` no cambia el ícono de quien ya la instaló.

## Lo que no pude medir
- Safari de iPhone y la app instalada (no hay WebKit): `display-mode: standalone`, barra de estado `default` sobre el tema oscuro, `persisted()`, regla de 7 días, si la caché HTTP de Safari guarda 9–13 MB (P8), cómo se ven P1–P4 en el iPhone 17 Pro Max.
- Instalar de verdad en Android (el diálogo de `prompt()`, el ícono maskable recortado por el lanzador, el arranque con `background_color`).
- Netlify real: compresión (puede ser Brotli, no gzip), ETag reales, si el despliegue es atómico. Usé un servidor local que lo imita.
- Red real de 4G/3G en Costa Rica: usé demoras y velocidades del servidor, no un perfil de red real.
- Las pruebas Python del repo (`pruebas/v751/r9-01.py`, `r9-02.py`, `r9-05.py`): esta máquina no tiene el paquete `playwright` de Python, solo el de node. No las corrí.
- Tiempos: la máquina tiene 4 núcleos compartidos con otros dos agentes. Los tiempos son de local y con ruido; repetí 3 veces los casos de tiempo y doy medianas.

## Fuentes consultadas
- WebKit, «Full Third-Party Cookie Blocking and More» (marzo 2020), https://webkit.org/blog/10218/full-third-party-cookie-blocking-and-more/ — leída hoy. Fuente primaria del equipo de Safari. Confirma: 7 días de uso de Safari sin interacción borran todo lo que escribe un script (incluye localStorage y datos del SW); las apps en el inicio «no son parte de Safari» y tienen su propio contador. Es de 2020: puede haber cambiado en iOS 26.
- Lo demás sale del código del repo, del spec y de lo medido. Lo que digo «de memoria» está marcado.

## Cómo llegué aquí
- **Supuse** que un teléfono se parece más a un perfil en disco que a incógnito; por eso los casos principales usan perfil en disco y dejo incógnito como caso aparte.
- **Pesé más** lo que pasa en cada publicación de la beta (P1, P2) que lo raro (P7).
- **Dudas:** si P1 pesa tanto en el iPhone depende de la caché de Safari y de la señal real; lo marqué «bloquea» por juicio, no por medición en el teléfono. P2/P3 los medí con `closeSheet()` y Escape; en el iPhone el foco al cerrar con la X o arrastrando puede comportarse distinto.
- **Sesgos:** buscar fallas hace ver más rojo; por eso listé lo que pasó. Mi primera corrida de actualizaciones dio «no se actualiza nunca» y era el recorrido del ejemplo, no un error: lo corregí antes de escribir.
