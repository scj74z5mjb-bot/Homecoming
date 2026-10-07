# Revisión de la maqueta M armada para el visor (`maq-M-pub`), 7 oct 2026

Revisor: `revisor-entrega` (otro modelo que el autor). Pruebas propias, en `scratchpad/rev-pub-pruebas/` (`rp.py`, `t1`–`t8`, `tw.py`, `ctl.py`, `e*.py`). No usé los guiones del constructor para dar nada por bueno. No cambié nada del repo ni hice commit.

**Veredicto: se puede entregar diciendo X**, a un enlace nuevo y aparte (sin `url`, nunca al de Wilmer). Nada bloquea. X = decirle a Wilmer, con estas palabras: «No comprobado en iPhone ni en el visor de claude.ai» y, si no se arregla el punto 1 de «Arreglar»: «no comprobado si el visor comparte el almacenamiento entre artefactos; si lo comparte, la maqueta ve y puede pisar los datos de tu prototipo».

## Bloquea

Nada.

## Arreglar (en este orden)

1. **Misma llave de datos que el prototipo y la app (`homecoming.v7.proto`).** Está en una sola línea del archivo publicado (`const KEY='homecoming.v7.proto'`; el resto sale de `KEY+…`). Sé que la app real (Netlify) es otro origen. **No sé** si el visor de claude.ai da un origen propio a cada artefacto. Si lo comparte, «Cargar datos de ejemplo» y «Ver la bienvenida» escriben sobre los datos del prototipo de Wilmer (y del enlace de prueba), que usan esa misma llave. Arreglo barato: en `armar_pub.py`, un reemplazo exacto (`assert count==1`) a `homecoming.v7.maqM`. Las pruebas de abajo no dependen de la llave. Si no se hace, decirlo (ver veredicto).
2. **`maq-M-pub/capturas/` (56 PNG) está dentro de la carpeta que se publica.** Con `files = *` o `capturas/*` saldrían al visor (llevan el nombre de pila «Wilmer» del ejemplo). Publicar solo `index.html` + `stk/*` + `icons/*`, o mover `capturas/` fuera.
3. **«Ver la bienvenida» pierde cosas sin avisar, y el aviso dice lo contrario** («tus datos se guardan aparte»). Probado:
   - Si ya hay una copia guardada y el usuario armó otros datos (B) en la bienvenida, volver a tocar «Ver la bienvenida» deja la copia vieja (A) y **borra B** sin decirlo. «Volver a mis datos» trae A.
   - El borrador de «Armá tu plan» (`homecoming.v7.proto.wiz`) se borra al ver la bienvenida y **no vuelve** con «Volver a mis datos» (llaves antes: `proto`, `proto.wiz`; en medio: `proto`, `proto.onb`, `maqM.copia`; después: solo `proto`).
   - Es dato de maqueta, no de la app real. Arreglo: decirlo en el aviso («lo que estés armando no se guarda») o guardar también `.wiz`.
4. **«Cargar datos de ejemplo» desde la bienvenida abre la confirmación de la app:** «Esto reemplaza todo lo que tenés ahora (…) No se puede deshacer», aunque no haya nada. El comentario del código dice «si cambiaste datos, la app pregunta»: en realidad pregunta siempre. Funciona (con «Cargar el ejemplo» carga 3 deudas y sale de la bienvenida), pero asusta. El botón propio de la bienvenida («Ver con datos de ejemplo») no pregunta. Solo mejorar el texto de la barra o aceptar.
5. **«F1…F4» con «yp-3» no cambian nada a la vista:** los cinco textos de la hoja son idénticos con yp-3 (con o sin monto escrito). No comprobé si la frase aparece al abrir «Cambiar intereses o fecha». Con yp-1, «Hoy» y «F1» dan el mismo texto (la frase viva sale solo al escribir intereses). Wilmer puede creer que el panel no funciona: una línea en la nota de «Frase» lo evita.
6. **Textos dudosos (no bloquean):**
   - «‹ Atrás» arriba en el respaldo» se lee raro (`«‹`) y «el respaldo» es también una función de la app (Respaldo). No entendí con certeza a qué pantalla se refiere.
   - «yp-1», «F1» y «Hoy» (como «tal como está hoy», junto a la pestaña «Hoy») son nombres internos.
   - «Lo que elegís queda guardado en este navegador» es falso si el visor bloquea `localStorage`. Lo simulé (ver «No pude comprobar»): todo funciona, pero solo en memoria.
7. **«Activar respaldo automático» y «Tengo un código o una clave» siguen en Ajustes y en la bienvenida** (vienen de la app). No hay ninguna llamada de red con el respaldo apagado (ver abajo). Si alguien lo enciende, `API = location.origin + '/api/sync'` (`HC_API` no está definido), o sea, el origen del visor y nunca el servidor de Wilmer. Decirle que no escriba su código real ahí.
8. **Informativo, no viene del armado:** en WebKit (Linux, no iPhone) a 320 y 360 la cabecera de la bienvenida se sale: `#langPill` («English») llega a 333 px a 320 (13 px de más) y a 387 a 360 (27 px de más), de día y de noche. Pasa igual en `maq-M/app/index.html` sin armar; la app del repo (`app/`) da 331 a 320 y 360 limpio, así que a 360 es peor en M. A 390 y 414 no se sale; en Chromium tampoco. Wilmer usa 390 (ESTADO l.225), pero conviene que M lo revise (fuentes de WebKit en Linux ≠ iPhone: puede no ser real).

## Comprobé y está bien

**1. Armado igual que `armar.sh`** (comparando `index.html` sin la línea `const WEBP=` contra `maq-M/index.sinwebp.html`, y esta contra mi propia copia de `maq-M/app/index.html`: idénticas, `cmp`):
- Las diferencias son exactamente seis bloques (`diff`): las tres etiquetas del principio, el `<link rel="manifest">`, el `<title>`, `<body class="menos-texto">` más la barra, la línea del service worker y `</body></html>`. Nada más.
- Línea `const WEBP=`: mismo hash en `maq-M/app/index.html` y en `maq-M-pub/index.html`.
- Sin manifiesto (0 apariciones de `manifest`), un solo `<title>` («Homecoming maqueta M»), sin `<!doctype>`, `<html`, `<body` ni `</body>`. Los dos `<body` que quedan están dentro de comentarios de CSS y JS; el `<head` que cuenta es `<header>`.
- Service worker: `if(false&&'serviceWorker'…` encierra todo el bloque, incluidas las líneas de `controllerchange`. En ejecución, `getRegistrations()` da 0 en las 7 pruebas de carga.
- `(?<` = 0. `stk/` (8 archivos) e `icons/` idénticos a los de `maq-M/app` (`diff -rq`). 5,54 MB de `index.html` + 676 KB de `stk/`; el prototipo de la rama es 5,47 MB.

**2. Envuelto como el visor** (doctype + `charset` + `viewport-fit=cover` + body; **sin** el `body{margin:0}` ni el `[hidden]{display:none!important}` que agrega el esqueleto del autor, y repetido con un `padding-top:47px` simulado):
- 320, 390 y 414, día y noche (77 comprobaciones): sin desborde horizontal, barra de borde a borde (53 px en WebKit), botones de la barra y del panel de 44 px o más (alto y ancho), panel dentro de pantalla, ningún texto recortado, todo botón del panel se alcanza al desplazar y nada lo tapa, sin errores ni avisos de consola. Solo salió un «404» de consola: es el favicon (los pedidos reales no dieron 404).
- Panel, velo y confirmación ocultos al inicio sin el `[hidden]!important` del esqueleto. Tocar el velo y Escape cierran.
- Cada una de las 18 opciones pone su clase y quita las de su grupo (`yp-1/2/3`, `pf-1..4`, `barras-12`/`barras-18`, `bienv-1..3`, `atras-arriba`), con el mapa escrito por mí desde el texto de los botones, no desde el JS. Lo elegido sobrevive a recargar. Las clases siguen en `body` después de tocar tema, cambiar idioma, cargar ejemplo, recorrer las 4 pestañas, Ajustes, ver la bienvenida, empezar el onboarding y volver.
- «Ya pagué»: con las 4 variantes (Hoy, yp-1, yp-2, yp-3) a 320, 390 (día y noche) y 414 la hoja abre dentro de pantalla, sin desborde, y «Anotar el pago» se alcanza, se puede tocar y mide 51,8 px. A 320 × 568 hay que desplazar la hoja (en las cuatro, también «Hoy»). Las cuatro hojas son distintas y las frases F2–F4 cambian el texto (con yp-1/yp-2). «Anotar el pago» cambia los datos en las cuatro.
- Barras: 12, 14 y 18 px medidas en Tu plata (ahorro), en el camino (hoja «way») y en el álbum.
- Las 4 bienvenidas (1, 2, 3 y Hoy) dan 4 capturas distintas a 390 y a 320, sin desborde.
- «Cargar datos de ejemplo» carga el ejemplo (3 deudas, fuera de la bienvenida, panel y velo cerrados); con datos cambiados la app pregunta, «No» no cambia nada y «Sí» recarga.
- «Ver la bienvenida» → «Sí, verla»: bienvenida, aviso «Tus datos están guardados aparte», panel cerrado; Cancelar no cambia nada. Con el aviso recargado sigue ahí. «Volver a mis datos» deja `JSON.stringify(S)` idéntico byte a byte, también después de recargar (390 claro y 320 noche; WebKit 320, 390 y 414).
- **Las pruebas pueden fallar:** `ctl.py` rompe la página a propósito y se ve que (a) botones de 30 px se detectan, (b) un panel con `left:-20px` se detecta, (c) una copia alterada hace que la comparación de «volver» dé distinto, (d) sin la regla de CSS las barras dan 14 y no 12. Además, mi prueba de desborde falló sola con un error real en WebKit (punto 8).

**3. Datos y red:**
- Sin `fetch`, `XMLHttpRequest`, `sendBeacon`, `WebSocket` ni `EventSource` en lo agregado (la barra y el panel). El único `fetch` del archivo es `syncReq`, de la app (línea ~3219).
- Recorrido con espías de red (bienvenida, ejemplo, 4 pestañas, Ajustes, hojas, ver la bienvenida): 0 llamadas `fetch/xhr/beacon/ws` y 0 pedidos a otro origen. Todo salió al servidor local de la prueba.
- Los datos de la maqueta usan solo `homecoming.v7.proto*` (llave de la app, ver «Arreglar» 1) y `maqM.variantes` / `maqM.copia`. La app real de Wilmer es otro origen (Netlify) y no recibe nada.

**4. Reglas:**
- Sin nombres de modelos de IA ni de apellidos en la barra, el panel ni el texto visible de las pantallas que recorrí. «ChatGPT» y «Astra» salen solo en comentarios del código (como en `app/`), «Wilmer» (nombre de pila) también solo en comentarios. No vi el Excel ni su nombre (`xlsx` = 0).
- Textos de la barra y del panel en español de Costa Rica con voseo («Lo que elegís queda guardado…»). Paridad ES/EN: la barra no se traduce (es de la maqueta); con la app en inglés la barra sigue en español.
- WebKit de Playwright 26.6 (Linux): 320 claro, 390 oscuro y 414 claro. Carga, barra, panel, clases, «Ya pagué» con yp-2, ejemplo, ver la bienvenida y volver: sin errores. La única falla es el desborde de la cabecera de la bienvenida a 320 (punto 8).

## No pude comprobar

- **No comprobado en iPhone ni en el visor de claude.ai.** Lo más cercano: WebKit de Playwright en Linux (no es un iPhone: fuentes, área segura real, teclado y gesto de atrás son distintos) y un esqueleto imitado. El único antecedente del armado es el prototipo (`armar.sh` v3+), cuya carga en el iPhone de Wilmer sigue pendiente de confirmar (ESTADO l.70). La v3 fallaba en el visor real («Couldn't load this Artifact») con una prueba local que decía que andaba.
- **Si el visor comparte `localStorage` entre artefactos del mismo usuario.** Haría falta publicar la maqueta, cargar datos en el prototipo y mirar si aparecen en la maqueta (con otra llave, el riesgo desaparece).
- **Si el visor deja correr 5,5 MiB** (el del prototipo de la rama es parecido, pero tampoco está confirmado en el visor).
- **`localStorage` bloqueado en el visor:** simulé un iframe `sandbox="allow-scripts"` sin `allow-same-origin` (opaco). La barra y la app arrancan, las variantes, el ejemplo y «Ver la bienvenida/Volver» funcionan en memoria y sin errores de consola; no sé si el visor real hace eso.
- **Apellidos de Wilmer:** no los conozco, así que no los busqué. Busqué «Wilmer», `xlsx` y «presupuesto familiar».
- Área segura de abajo (34 px) y áreas seguras reales: solo simulé 47 px arriba, a 390 de día.
- Si «F1–F4» con yp-3 aparecen al abrir «Cambiar intereses o fecha» (Arreglar 5).

## Cómo llegué aquí

Supuse que el visor envuelve la página con un esqueleto simple y que el body es del visor (por eso las clases van a `document.body`); no lo pude ver. Pesé más lo que podía romper datos (llave compartida, «Volver») y lo que Wilmer vería primero (botones, panel, «Ya pagué»). Dudo del punto 8 (WebKit en Linux) y del 6 («el respaldo»). Sesgo posible: comprobé más lo que el autor ya había probado (clases, panel) con mis propias medidas y menos lo que no se le ocurrió (llaves entre artefactos, `.wiz`, esqueleto sin `[hidden]!important`); encontré los hallazgos 1, 3 y 8 por ahí.
