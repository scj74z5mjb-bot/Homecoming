# Escéptico · F1 «Bienvenida, arte del camino y dibujos en las hojas»

Fecha: 2026-10-07. Reviso `docs/investigacion/2026-10-05/finerd/research_notes/Bienvenida arte compañero y hojas/bienvenida-y-arte.md` y sus imágenes `f1-*.jpg` sin cambiarlos.

**Marcas.** [V] la verifiqué yo en la fuente primaria (archivo del repo, JSON de Apple, PDF, imagen mirada, medición propia). [V*] abierta con WebFetch: resumen de un modelo con citas, no leí la página entera. [R] solo resumen del buscador. [I] inferencia mía. [NV] no verificado.

**No comprobado en:** iPhone, Safari de iOS, el visor de claude.ai, Netlify real, red 4G real. Todo lo de carga es emulación (Chromium 1194 y, como extra, WebKit de Playwright para Linux, que **no** es Safari de iOS).

**Una nota de honestidad sobre la regla de no imprimir `const WEBP=`.** Un `grep` mío mostró una vez los primeros 260 caracteres de esa línea (solo el arranque del base64 de la primera imagen). No imprimí nada más de ella; el resto lo leí con scripts que solo muestran claves y tamaños.

---

## 1. Veredicto general

El informe es honesto con sus límites y casi todos los hechos que revisé existen en la fuente. **Lo que más pesa aguanta:** las mediciones de carga se repiten dentro de ±5 % en mi máquina, y la dirección que recomienda (sacar el arte del script y poner la casa antes) funciona todavía mejor de lo que dice. Hay seis cosas que hay que corregir antes de que Wilmer decida:

1. **«Casa grande» (opción A) es falsa con el arte aprobado.** La casa dibujada tiene proporción 1,92:1. A todo el ancho de 390 px mide **~203 px de alto (24 %)**, no 335 px (40 %). Para llegar a 35–65 % hace falta arte nuevo, no agrandar la casa.
2. **«El Service Worker ya resuelve las aperturas siguientes» no es cierto como está escrito.** El `sw.js` va primero a la red en cada apertura. Solo es rápido si el caché HTTP revalida con ETag (en Chromium sí: 0,32 s y 0,44 s; si no revalida: 3,1 s y 19,2 s). En Safari: no comprobado.
3. **«Primer pintado ~0,26 s» es solo de Chromium.** En WebKit (Linux) la pantalla queda en blanco hasta que baja todo el script: 3,36 s y 19,4 s. La casa antes del script arregla eso también (0,30 s y 0,75 s).
4. **La ley de 2025 declara símbolo a «la casa de adobes y bahareques», no a la casa de barrio con corredor.** El arte aprobado tiene paredes de cemento y techo de lámina de zinc (lo vi ampliado). Solo el corredor calza. El «respaldo institucional» de la casa de Homecoming es mucho más flojo de lo que sugiere el Takeaway de la sección 4.
5. **Los tres prompts no siguen las convenciones del repo** (`arte/prompts/arte-v729.md`, `plan-v753.md`): están en español, piden fondo papel #F6F1E7 (el repo exige PNG transparente), «sin sombras» (el repo exige una sombra albaricoque plana), una escena con acera que serpentea (el repo pide naturaleza muerta en 3/4, centrada, legible a 96×72) y «dos versiones idénticas» (no salen idénticas de un modelo de imagen). Hay que reescribirlos con el bloque común.
6. **Conteos y etiquetas con errores chicos:** 8 de 10 titulares tienen 4–8 palabras (no 9: Headspace tiene 2), Katha Room y Gentler Streak son las capturas 3 y 4 (no «capturas 1»), y las mediciones de peso son de la v7.51, no de la v7.57.

Lo demás se sostiene, algunos con matices que anoto en la tabla. Ningún hallazgo clave resultó falso en su hecho; sí hay interpretaciones que van más lejos que la fuente (Fauna Tica, pulpería, «cliché»).

---

## 2. Tabla de hallazgos

Leyenda del veredicto: **Se sostiene** / **Con matices** / **Falso o no se sostiene**.

| # | Hallazgo del informe | Veredicto | Evidencia | Corrección propuesta |
|---|---|---|---|---|
| 1 | En capturas de tienda de apps premiadas el titular tiene 4–8 palabras; «9 de 10» | **Con matices** (son 8 de 10) | Miré las 10 imágenes [V]. Finch 4 («Self-care is better together»). Duolingo 5. Calm 7 (más ~13 palabras en otros textos). Katha Room 4 y 7. Harvee 6. Gentler Streak 4. Nubank 5 («Cartão de crédito sem anuidade»). Monzo 5 («Download your new favourite bank»; no estaba guardada, la bajé del App Store [V]). **Headspace: «Award Winning» = 2**. grug ~21. Katha Room es la captura **3** y Gentler Streak la **4**, no «capturas 1». Son anuncios, no la primera pantalla real (el informe lo dice). | Escribir «8 de 10 (Headspace 2, grug ~21)». Quitar «capturas 1 de las 10». Decir que es el titular de un anuncio y que Homecoming (53 palabras en pantalla, ver abajo) no es comparable palabra por palabra. |
| 2 | El arte ocupa ~35–65 % en esas capturas y ~18–22 % en Homecoming | **Con matices** | Medí Homecoming en Chromium [V]: la imagen de la casa mide **340×255 px** a 390 px (26 % de 390×844); lo dibujado mide **331×172** (17 %; 19 % si la altura útil es 763). Calza con 18–22 %. Los 35–65 % son «a ojo» y mezclan **fotos** (Calm, Nubank con tarjetas, Harvee en 3D con aspecto de peluche) con **dibujos** (Finch, Gentler Streak, Headspace, Katha Room). Con el rectángulo de lo dibujado, a ojo, Finch da ~31 % y Gentler Streak ~48 % [I]. | Decir la base del cálculo (rectángulo de lo dibujado contra pantalla), separar foto de dibujo y escribir «la dirección sí, el umbral no es una norma». |
| 3 | «Arte de 3,6 MB de 5,3 MB; 135 KB con gzip sin el arte» | **Con matices** | `app/index.html` = 5.333.692 B [V]; línea WEBP = 4.913.288 caracteres (**92 % del archivo**); WebP decodificado = 3.596 KiB en **46 entradas** (84 imágenes día y noche) [V]. Sin esa línea: 420.403 B y **138.082 gzip (135 KiB)** [V]. Todo coincide. **Pero** es la v7.51 (`sw.js` dice `homecoming-v7.51`); en la v7.57 de las maquetas, sin arte son 561.612 B y **184.801 gzip (180 KiB)**. Además «3,6 de 5,3» compara WebP binario con archivo en base64; lo que viaja (gzip) es 3,63 MB de arte sobre 3,77 MB: **~96 %** es arte. | Etiquetar «v7.51» y dar también la v7.57. Escribir «el arte es el 92 % del archivo y ~96 % de lo que se descarga». |
| 4 | Casa a los 3,57 s y 19,3 s; LCP 3,94 s y 19,7 s (10 Mbps/40 ms y 1,6 Mbps/150 ms) | **Se sostiene** (±5 %) | Mis medidas (sección 3) [V]: casa 3,38 s y 19,0 s; LCP 3,88–3,92 s y 19,55–19,61 s. Con la v7.57: casa 3,43–3,50 s y 19,24 s; LCP 3,95–4,06 s y 19,76–19,78 s. Con CPU 4× más lenta y 10 Mbps el LCP sube a 4,35–4,76 s. | Dejar los números y agregar «v7.57 ≈ +1 a 4 %» y «con CPU lenta, peor». |
| 5 | «Primer pintado ~0,26 s en los tres» | **Con matices** (solo Chromium) | Chromium: 0,18–0,26 s [V]. **WebKit (Playwright GTK): 3,36 s y 19,4 s**, o sea blanco hasta que baja todo el script [V en esta máquina; NV en iOS Safari]. | Escribir «0,26 s en Chromium; en WebKit de Linux la pantalla queda en blanco hasta 3,4 s / 19 s; iPhone sin comprobar». |
| 6 | Copia con la casa antes del script: se ve a 0,40 s y 1,05 s; botones siguen sin responder | **Se sostiene**, con un matiz del LCP | Mi copia: casa previa visible a 0,255–0,263 s y 0,736–0,748 s [V]; botones, a 3,4 s y 19,5 s como dice el informe. **Matiz:** el LCP final no mejora si la casa real es más grande que la previa (74.340 px² frente a 86.700 px²): sale 3,91–3,97 s y 20,0 s. Con una previa **del mismo tamaño** (340×255) el LCP final queda en **0,29–0,31 s** [V]; web.dev confirma que un candidato nuevo solo cuenta si es más grande [V]. En WebKit la casa previa baja el primer pintado a 0,30 s y 0,75 s. | Agregar «la casa previa tiene que medir exactamente igual que la real (340×255 a 390) o el LCP no mejora». |
| 7 | «Sacar el arte del script: el programa pasa de 3,6 MiB a 135 KB» (era [I]) | **Se sostiene** (ahora medido) | v7.51 con `const WEBP={};`: botones a **0,19–0,22 s** (10 Mbps) y **0,87 s** (1,6 Mbps), frente a 3,4 s y 19 s [V]. A 10 Mbps y CPU 4×: 0,26–0,30 s. En WebKit: 0,18 s y 0,87 s. | Subirlo de [I] a [V] (Chromium y WebKit de Linux). Falta ver qué pasa cuando el arte baja después mientras la persona ya usa la app (no medí). |
| 8 | «El Service Worker ya resuelve las aperturas siguientes; el problema es solo la primera» | **Falso como está escrito** | `app/sw.js`: la navegación hace `fetch(r)` y compite con un temporizador de 3 s que solo gana si **no llegan encabezados** [V, código]. O sea, es red primero. Con servidor tipo Netlify (ETag + `max-age=0, must-revalidate`) la 2.ª apertura da 304 y la casa sale a **0,32 s / 0,44 s**; sin ETag (o si el navegador no guarda un archivo de 3,7 MB) vuelve a bajar todo: **3,13 s / 19,19 s** [V en Chromium]. Si Safari de iOS guarda esa entrada en su caché HTTP: [NV]. En mi primera visita, además, `index.html` bajó dos veces (la página y el `fetch('./')` de la instalación del SW; pudo ser por abrir `/index.html` en vez de `/`) [V local, NV en producción]. | Cambiar la frase a «la segunda apertura depende de que el caché HTTP revalide; el SW es red primero». Probar en iPhone. Opción [I]: que el SW sirva la copia guardada primero y actualice por detrás. |
| 9 | Ley 10.693 (30 may 2025): casas de adobe y bahareque, símbolo nacional; «respaldo» para el corredor y el techo | **Con matices** | Hecho confirmado: expediente 23481 «Declaratoria de la Casa de Adobes y Bahareques como Símbolo Nacional», presentado 24 nov 2022, aprobado en 2.º debate el 8 abr 2025 [V* delfino.cr]; publicada 30 may 2025 [V* Teletica]. Fecha del 1.er debate (28 mar) y votos (40 a 2 y 37 a 2) solo en el resumen del buscador [R]. La ley manda al MEP, al MCJ y al ICT a hacer promoción. **El texto de la ley no lo leí** (PDF bloqueado), así que «gruesas paredes, techos de teja y corredores» es la descripción de Teletica, no del articulado [NV]. El arte de la casa tiene paredes de cemento, rejas y **techo de lámina acanalada** (recorte ampliado [V]): solo calza el corredor. | Escribir «el símbolo es la casa de adobe y bahareque; nuestra casa es de barrio con corredor». Quitar «respaldo institucional» para la casa o bajarlo a «misma familia cultural». |
| 10 | UNESCO proclamó el boyeo y la carreta el 25 de nov de 2005 | **Se sostiene** | «Proclama del Boyeo y la Carreta Costarricense como Obra Maestra del Patrimonio Oral e Intangible de la Humanidad, otorgada por la UNESCO el 25 de noviembre de 2005» [V* delfino.cr, nov 2025]. Sarchí «Ciudad Creativa» en artes populares y desfile de boyeros del 23 de nov [V*]. Inscrita en la Lista Representativa en 2008 [R, buscador sobre ich.unesco.org, bloqueado]. | Agregar «2005 fue la proclamación (programa de Obras Maestras); la inscripción en la lista es de 2008 [R]». |
| 11 | Pulpería: exposición nacional de set 2026 y «la libreta de fiado es crédito informal de verdad, el tema de la app» | **Con matices** (el hecho sí; la lectura es [I]) | «Entre Fiado, Risas y Paredes de Colores», 51 obras, colectivo Pintores al Aire Libre (Pintal), idea de una conversación entre el artista Ricardo Jiménez Salazar y el ministro de Cultura; pasó por San José, Heredia, Puntarenas y Limón; seguirá por Alajuela, Guanacaste y Cartago; 9 set 2026 [V* delfino.cr]. La fuente lo presenta como **tributo nostálgico** («nostalgia y sentido de pertenencia»). Que el fiado sea «el tema de la app» es inferencia del informe. | Marcar «crédito informal» como [I] y anotar el riesgo contrario: dibujar el fiado puede leerse como romantizar la deuda. Probar con personas. |
| 12 | «Fauna Tica» de Manuela Cornick como prueba de que rana, tucán y perezoso son el set de souvenir | **Con matices** (la fuente dice casi lo contrario) | Delfino, 21 oct 2021 [V*]: 14 ilustraciones (el texto nombra 12 animales, traducidos del resumen: perezoso, jaguar, colibrí, cocodrilo, lagartija, tortuga, rana, tucán, morfo, quetzal, bobo, libélula), cada una con «Pura Vida»; ella quiso «una identidad "artística" moderna, algo con lo que cualquier tico pudiera sentirse identificado y reconocido»; salió en tazas, bolsas, camisetas, dijes y botellas en Costa Rica, Guatemala y El Salvador. La fuente la presenta como **identidad local**, no como cliché. Que sea «el set por defecto de la marca país» es [I] (apoyado solo en dos resúmenes del buscador). | Separar «existe y la gente la usa» (V*) de «es cliché» ([I]). No citarla como evidencia del cliché. |
| 13 | QuitaAí (amanecer) y Desdeuda (loma con bandera) como metáforas de apps de deuda | **Con matices** | Imágenes vistas [V]. QuitaAí: «AMANHECER», «O sol está nascendo. Quase um terço do caminho ficou para trás.», 35,9 % (56.000 − 20.100 = 35.900 cuadra); es un tablero oscuro con un cielo de amanecer arriba, no un camino. Desdeuda: loma de pinos, bola de nieve en espiral, sol, bandera, «marzo de 2027», 27 % pagado (11.881 / 42.900 = 27,7 % cuadra). Las dos son apps chicas: QuitAI, App Store, desarrollador Alexandre Rocha, «insufficient ratings» [V*]; Desdeuda, Google Play, desarrollador «Nilimar» [V*]. No encontré uso ni efecto de ninguna. | Decir «dos apps independientes pequeñas, sin datos de efecto». No generalizar a «las apps de deuda». |
| 14 | Nunes y Drèze (2006): 8 pasos convertidos en 10 con 2 hechos suben la probabilidad de terminar | **Se sostiene** | Resumen oficial [V*]: «converting a task requiring eight steps into a task requiring 10 steps but with two steps already complete… increases the likelihood of task completion and decreases completion time». 34 % frente a 19 % en 300 tarjetas de un lavado de carros: [R], coincide con varias fuentes secundarias. Es **un** experimento de campo de lealtad; no encontré réplicas ni metaanálisis [NV]. | Agregar «un experimento, sin réplica verificada, de tarjetas de lealtad». Ojo: su propia lógica pide que el camino **empiece con algo recorrido**, pero el prompt 1 pide «todas celestes» (cero encendidas). |
| 15 | Kettle y otros (2016): concentrar pagos, sobre todo en la cuenta más chica, motiva más | **Con matices** | Resumen oficial [V*]: «concentrated (vs. dispersed) repayment strategies tend to boost consumers' motivation… most pronounced when the repayments are concentrated into consumers' smallest accounts because consumers tend to infer overall progress… from the greatest proportional balance reduction… within any one account». Un estudio de campo y tres experimentos con tarjetas de crédito. Apoya la bola de nieve (la más chica primero); con avalancha el primer cierre puede tardar. «Marcar cada deuda cerrada» es extensión del informe [I]. | Decir que apoya el orden de bola de nieve y que el mecanismo es el **porcentaje de una sola cuenta**, no el conteo de cuentas cerradas. |
| 16 | Apple HIG y Material sobre hojas: cortas y enfocadas; sin ilustraciones | **Se sostiene**; hay una contradicción con Homecoming que el informe no vio | HIG Sheets, texto completo del JSON de Apple [V]: «requesting specific information from people or presenting a simple task», «Display only one sheet at a time», agarrador, deslizar para cerrar; sin mención de imágenes; última actualización 24 mar 2026. Material Dialog.md: «Dialogs are purposefully interruptive, so they should be used sparingly» [V*]; BottomSheet.md: «additional room for content, iconography, and actions» [V*]. NN/g bottom sheets: «Do not stack bottom sheets», cerrar visible [V*]. **Homecoming apila hojas** (`openSheet` empuja la hoja anterior y `closeSheet` la restaura, v7.52) [V, código]: eso va en contra de «una hoja a la vez / cierre la primera antes de abrir la segunda» (HIG) y de «no apilar» (NN/g). | Escribir que la regla de Apple es «una a la vez» y que la pila de hojas de Homecoming es una excepción consciente (cambio de v7.29, spec 6e8) o revisarla. No decir que «ya calza». |
| 17 | Finch: hoja con pájaros que asoman; Headspace: hoja sin dibujo → patrón «arte en celebrar o explicar, no en elegir o llenar» | **Con matices** | Imágenes [V]: Finch, hoja «You & Sam are now Goal Buddies!», los pájaros miden ~145 px sobre el borde de arriba y llevan pompones: son la mascota grande, no un dibujito en la esquina. Headspace, «Choose a length», sin dibujo. **n = 2**, y son imágenes de marketing elegidas por la propia app (Finch muestra la hoja bonita, Headspace la funcional). | Quitar «patrón»; dejar «dos ejemplos». El dibujo grande que asoma (opción d del informe) es lo que hace Finch; no el de Homecoming. |
| 18 | «9 de 17 hojas tienen dibujo» | **Se sostiene** (como muestra) | Conté en las 4 imágenes de inventario [V]: con dibujo, pagos del mes, historial, plata extra, lo básico, entradas y salidas, camino, ¿Y si…?, gasto del año y ¿Cuál me conviene? = 9; sin dibujo: Ya pagué, deuda, Cuánto pago al mes, agregar al ahorro, álbum, Más, historial de pagos, respaldo = 8. **Pero** el código v7.57 tiene unas 25 funciones `sh*` que abren hojas (`shTotal`, `shStk`, `shYearly`, `shSync*`, `shSetField`…) [V]: 17 es lo que capturó el script, no «las hojas de la app». El `.card-art` mide 96×72 px en CSS [V] (el informe dice ~55–90 a ojo). | Decir «9 de las 17 que capturó el inventario» y dar el tamaño real. |
| 19 | Opción A «casa grande»: a todo el ancho, ~335 px (~40 %), el botón no baja | **Falso con el arte aprobado** | El PNG aprobado mide 1448×1086 con lo dibujado en **1410×734** (proporción 1,92:1) [V]. A 390 px de ancho: **203 px de alto (24 % de 844; 26,6 % de 763)**. Hoy lo dibujado es de 172 px (17 %). Agrandar la casa sube de 17 % a 24 %, no a 40 %. Para 35–65 % hace falta una composición más alta (cielo, camino, jardín): arte nuevo. | Reescribir A como «casa a todo el ancho: 17 % → 24 %». Si Wilmer quiere 35 %+, es la opción B con arte nuevo. La cuenta de altura (70 + 335 + …) sobra: con 203 px cabe más fácil. |

### 2b. El camino «de la acera a la puerta» y los tres prompts

**Lo bueno.** Es coherente con la marca (horas a casa, «Llegaste a casa», el logo de la «h» con puerta), no necesita un personaje y no cae en postal turística. Como camino tiene origen, recorrido y destino. Es la opción más barata en idea.

**Lo que no se sostiene o no se vio:**

1. **No es nuevo.** La casa aprobada ya trae la acera de baldosas celestes al frente (se ve en `arte/aprobadas/1-nuevas-11-dia/house-day.png` y en la bienvenida). Wilmer pidió «otro prompt de camino, algo tico». El candidato 1 es el que más repite lo que ya existe. El informe lo anota como «contra», pero lo recomienda igual.
2. **«Reusa la casa aprobada» es falso con el prompt tal como está.** El prompt le pide al modelo **dibujar de nuevo** una casa («paredes durazno, techo índigo, rejas…»): saldrá una casa parecida, no la aprobada. Para reusar la aprobada hay que pedir solo el camino o las baldosas como piezas recortadas (como `house_chair`, `house_bush`, `house_agave` de v7.40) y que el código las coloque. Eso sí cumple la regla 8.
3. **Ocho baldosas fijas contra deudas variables.** Si el sentido es «cada deuda pagada enciende una baldosa» (Kettle), con 3 deudas (los ejemplos de la app traen 3 a 5) sobran cinco. Si las baldosas siguen el porcentaje, ya no es «cada deuda cerrada». El informe no resuelve esto.
4. **No se lee donde vive el camino hoy.** `lamp` solo se usa en la hoja «Cuánto del camino llevás», dentro de `.card-art` de 96×72 px [V, código]. Ocho baldosas separadas en un dibujo que se ve a 96×72 son ilegibles, y los prompts del repo piden «detalles menores a 3 % del ancho, fuera». Hace falta decir dónde irá (¿Progreso, grande?).
5. **Peso.** «~4 archivos de 50–60 KB con día y noche» son ~400–480 KB más. Con la aritmética del informe (0,08 s por 100 KB a 10 Mbps, 0,5 s a 1,6 Mbps) son +0,35 s y +2,2 s en la primera apertura, justo lo que el mismo informe quiere bajar. Solo tiene sentido después de sacar el arte del script. Además, 4 archivos son 4 estados, no 8 baldosas.
6. **«Dos versiones idénticas» no salen idénticas.** Para los niveles del tarrito se usaron intermedios de ChatGPT alineados con `herramientas/tarrito_niveles.py` (v7.41): hay precedente, pero cuesta una herramienta de alineación. Alternativa: pedir **una** imagen base y las baldosas como piezas sueltas con alfa.

**Los tres prompts frente a las convenciones del repo** (`arte/prompts/arte-v729.md` y `plan-v753.md`, bloque común) [V]:

| Convención del repo | Los prompts del informe |
|---|---|
| Van en **inglés** (como `stickers-astra.md`) | Están en español |
| PNG **transparente** con alfa real; sin rectángulo de papel | Piden «fondo papel #F6F1E7 liso» |
| 4:3, 1448×1086, **grupo centrado**, ~80 % del ancho, parte baja, 18 % de arriba vacío | «Casa en el tercio superior derecho», acera desde la esquina |
| Vista 3/4 desde arriba, **naturaleza muerta** pequeña; legible a 96×72 | Escena con camino que serpentea y casita lejana |
| **Una** sombra plana albaricoque en el piso | «Sin degradados ni sombras» (contradice el arte aprobado) |
| Lista AVOID: texto, símbolos ₡ $, etiquetas con forma de sticker (regla 9), objetos de otras piezas | Solo «sin texto, sin personas, sin ranas ni tucanes» |
| Paleta: #252B3A, #304DB5, #DBE5F1, #F2A97E, #F8DCC8, #F6F1E7 | Los hex coinciden con CLAUDE.md [V] |

La paleta y la idea de que lo dibuje el modelo cumplen la regla 8; la forma, no. Para el prompt 2, «rojo real se traduce a albaricoque» está bien pensado. El prompt 3 depende de la decisión pendiente del dominó, bolinchas o piedras (el informe lo dice).

**Dos cosas buenas que conviene conservar:** el camino de baldosas con la puerta entreabierta ya existe como idea sin arte nuevo (`door-day.png` está aprobada, con tapete y matera), y la sugerencia de que el código solo recorte y muestre piezas, como el tarrito.

---

## 3. Mi medición de carga

**Montaje [V].** Copias propias en `scratchpad/esc-f1/` (nada tocado en `app/`): `v751` (copia de `app/` del repo, `sw.js` = v7.51, 5.333.692 B), `v757` (copia de `scratchpad/maq-v757/app/`, 5.467.509 B), `v751-pre` y `v751-pre2` (v7.51 con la base de la casa de día como `<img>` en `<main id="view">`, antes del script; 330 px y 340×255 px), `v751-nowebp` (v7.51 con la línea reemplazada por `const WEBP={};`). Servidor Node con gzip nivel 6 (v7.51: 3.751.976 B; v7.57: 3.795.194 B). Chromium 1194 móvil 390×844 a 3×, sin Service Worker, caché apagada, limitación de CDP `Network.emulateNetworkConditions`: **10 Mbps / 40 ms** (1.250.000 B/s) y **1,6 Mbps / 150 ms** (200.000 B/s). «Casa» = `.house-r img` completa en el DOM (observador + sondeo cada 20 ms). LCP y primer pintado con `PerformanceObserver`. Scripts: `medir.py`, `cpu.py`, `segunda2.py`, `wk2.py` y `serve*.mjs` en esa carpeta.

| Variante | Red | n | Casa en el DOM | LCP final | Primer pintado | Botones |
|---|---|---|---|---|---|---|
| **v7.51** | libre | 2 | 0,34 s | 0,87 s | 0,18–0,20 s | 0,33 s |
| **v7.51** | 10 Mbps/40 ms | 3 | **3,380–3,384 s** | **3,88–3,92 s** (IMG) | 0,18–0,21 s | 3,376–3,380 s |
| **v7.51** | 1,6 Mbps/150 ms | 2 | **19,02–19,05 s** | **19,55–19,61 s** | 0,24–0,26 s | 19,01–19,05 s |
| v7.57 | 10 Mbps/40 ms | 3 | 3,43–3,50 s | 3,95–4,06 s | 0,18–0,22 s | 3,42–3,50 s |
| v7.57 | 1,6 Mbps/150 ms | 2 | 19,24–19,25 s | 19,76–19,78 s | 0,26–0,27 s | 19,24 s |
| *Informe (v7.51)* | 10 / 1,6 Mbps | — | *3,57 s / 19,3 s* | *3,94 s / 19,7 s* | *~0,26 s* | *3,4 s / 19 s* |
| v7.51 + casa previa (74.340 px²) | 10 Mbps | 3 | previa visible a **0,255–0,263 s**; real a 3,42–3,47 s | candidato 0,288–0,304 s; **final 3,91–3,97 s** | 0,19–0,20 s | 3,42–3,47 s |
| v7.51 + casa previa (74.340 px²) | 1,6 Mbps | 2 | previa **0,736–0,748 s**; real 19,5 s | candidato 0,776–0,792 s; **final 20,03–20,04 s** | 0,23–0,24 s | 19,5 s |
| v7.51 + casa previa **del mismo tamaño** (340×255) | 10 Mbps | 2 | previa 0,254–0,271 s | **final 0,292–0,308 s** | 0,18–0,22 s | 3,43 s |
| *Informe: casa previa* | 10 / 1,6 Mbps | — | *0,40 s / 1,05 s* | — | — | — |
| v7.51 sin arte (`WEBP={}`) | 10 Mbps | 2 | (sin casa) | 0,68–0,73 s (texto) | 0,08–0,12 s | **0,185–0,221 s** |
| v7.51 sin arte (`WEBP={}`) | 1,6 Mbps | 2 | (sin casa) | 1,35–1,37 s (texto) | 0,22–0,23 s | **0,873–0,875 s** |

**Lectura.**

- **Los números del informe se sostienen:** mi casa sale 5 % antes a 10 Mbps (3,38 contra 3,57 s) y 1,5 % antes a 1,6 Mbps; el LCP, 1 %. La v7.57 pesa un poco más (+1 a 4 %).
- **La copia con casa previa** me da 0,26 s y 0,74 s (el informe, 0,40 s y 1,05 s): mismo orden, la mía es más rápida; no sé qué diferencia de montaje hay (el informe no da el detalle).
- **Hallazgo nuevo:** el LCP **final** solo mejora si la casa previa mide igual que la real; con una previa más chica, el candidato posterior (más grande) gana y el LCP vuelve a ~3,9 s. Con tamaño igual cae a ~0,3 s.
- **Sin arte en el script**, la app responde en ~0,2 s (10 Mbps) y ~0,9 s (1,6 Mbps). Eso sostiene la recomendación 1 del informe con una medición, no con aritmética.

**Con CPU lenta (CDP, `Emulation.setCPUThrottlingRate`) [V]:**

| Variante | Red | CPU | Casa en el DOM | LCP final |
|---|---|---|---|---|
| v7.51 | libre | 4× | 1,29–1,33 s | 1,89–1,98 s |
| v7.51 | libre | 6× | 1,70–2,10 s | 2,38–2,82 s |
| v7.51 | 10 Mbps | 4× | 3,73–4,17 s | 4,35–4,76 s |
| v7.51 sin arte | 10 Mbps | 4× | (sin casa) | 0,80–0,82 s; botones 0,26–0,30 s |

Con la CPU 6× más lenta, ni con red libre se cumple el LCP bueno de 2,5 s. Esto no es un iPhone; es solo una señal de que decodificar un script de 5 MB y la imagen pesa en teléfonos lentos.

**Compresión [V].** Brotli nivel 5: 3.135.097 B (2,99 MiB); nivel 11: 3.102.892 B; gzip 6: 3.772.748 B (3,60 MiB). Brotli baja ~17 %. Que Netlify comprima con brotli: [NV]. Con eso la casa saldría a ~3,1 s y no a 3,4 s: no cambia nada del argumento.

**WebKit de Playwright (Linux; no es Safari de iOS) [V en esta máquina, NV en iPhone].** Limitación puesta en el servidor Node (CDP no sirve para WebKit):

| Variante | Red | Primer pintado | Casa o LCP | Botones |
|---|---|---|---|---|
| v7.51 | 10 Mbps/40 ms | **3,36 s** | casa 3,39 s | 3,12 s |
| v7.51 | 1,6 Mbps/150 ms | **19,38 s** | casa 19,40 s | 19,17 s |
| v7.51 + casa previa 340×255 | 10 Mbps | **0,30 s** | LCP 0,43 s (la previa) | 3,35 s |
| v7.51 + casa previa 340×255 | 1,6 Mbps | **0,75 s** | LCP 0,88 s | 19,77 s |
| v7.51 sin arte | 10 Mbps | 0,25 s | — | 0,18 s |
| v7.51 sin arte | 1,6 Mbps | 0,97 s | — | 0,87 s |

En WebKit la pantalla queda **en blanco** mientras baja el script; en Chromium no. Mecanismo: [I] (WebKit no pinta la barra de arriba porque no cuenta como contenido visible suficiente; con la imagen grande antes del script sí pinta).

**Segunda apertura con Service Worker (v7.51, Chromium, limitación puesta en el servidor porque CDP no limita al Service Worker) [V]:**

| Servidor | Red | Resultado |
|---|---|---|
| ETag + `Cache-Control: public, max-age=0, must-revalidate` (como Netlify por defecto) | 10 Mbps | 304; casa a **0,32 s** |
| igual | 1,6 Mbps | 304; casa a **0,44 s** |
| sin ETag (`no-store`) | 10 Mbps | 200 de 3.751.976 B; casa a **3,13 s** |
| sin ETag (`no-store`) | 1,6 Mbps | 200 de 3.751.976 B; casa a **19,19 s** |

(Un intento anterior con limitación de CDP dio 0,3 s en todas porque CDP no limita lo que pide el Service Worker; lo descarté.)

**No medí:** iPhone, Safari de iOS, Netlify, 4G real, uso de memoria, tiempo de decodificar la imagen en un teléfono viejo, ni qué pasa con el arte que baja después mientras la persona ya usa la app.

---

## 4. Lo que falta

**Que el informe no vio o no pesó:**

1. **Bienvenidas reales de apps de finanzas: tampoco pude.** Mobbin, Lazyweb y los teardowns están bloqueados. Lo que alcancé son resúmenes del buscador [R]: Copilot abre con «Let's Do Money Better» sobre una ilustración de fondo, y YNAB usa ilustraciones propias en su onboarding. No valen como evidencia. Lo que sí hay: las fichas de la tienda de Monzo y de Nubank, las dos sin dibujo y las más grandes de su región. «Sin arte dibujado» no es señal de que el dibujo sea riesgoso.
2. **Los bancos ticos que el informe vio no son bienvenidas.** BN Móvil y BCR son pantallas de **ingreso** (BN: «Una nueva forma de acompañar a quienes hacen grande este banco» = 11 palabras; BCR: foto de Río Celeste), BAC es el **inicio con la sesión abierta** (el «solecito» es un ícono de línea) y Yape es de **Perú**. «Ningún banco tico usa dibujo» se apoya en cuatro pantallas que no son bienvenidas de nadie [V imágenes].
3. **Estudios sobre ilustración y confianza que sí existen (el informe dice que no encontró ninguno):**
   - Fogg y su grupo de Stanford: la «apariencia del diseño» salió en 46,1 % de unos 2.400 comentarios sobre 100 sitios [R; `credibility.stanford.edu` bloqueado]. Es de sitios web de comienzos de los 2000 [I] y mide comentarios, no efecto.
   - Un análisis semiótico de apps fintech de Indonesia que distingue confianza institucional (escudos, candados) de relacional (ilustraciones de trabajadores) [R; PDF bloqueado, no sé si tiene usuarios o solo mira pantallas].
   - Una foto de empleado en la página de un banco en línea subió la percepción de confianza [R; el resumen no dice de qué estudio sale, el buscador lo mostró junto al PDF de Riegelsberger y Sasse 2004, que no abrí].
   - Ninguno prueba que un dibujo de casa en la bienvenida de una app de deudas dé o quite confianza.
4. **Detalles que juegan en contra del dibujo decorativo en hojas que explican** (contra la inferencia 1 de la sección 6): el efecto de «detalles seductores» en la literatura de aprendizaje multimedia. Ilustraciones decorativas junto a contenido que se quiere entender bajan un poco la retención y más la transferencia (Rey 2012, metaanálisis; Sundararajan y Adesope 2020) [R para las cifras; el concepto sí lo confirmé en Wikipedia [V*]]. Aplica a «¿Cuál me conviene?», «¿Y si…?» y «Lo básico», que son hojas de explicación con dibujo. Es **un riesgo a probar**, no una prueba.
5. **La metáfora de la casa en una app de deudas.** Para quien debe la casa (hipoteca, embargo), una casa en la bienvenida junto a «Entendé tu deuda» puede tener otra lectura. No hay evidencia; el informe no lo discute. Probar con 5 personas, incluyendo alguien con deuda de vivienda [I].
6. **Costo de actualizar.** Cada versión sube el nombre del caché y el Service Worker vuelve a bajar los 3,7 MB (y, por lo de arriba, a veces en cada apertura). En una beta con datos móviles de gente que paga por megas, eso es plata. El informe solo mira la primera apertura.
7. **Instalada en el iPhone** puede variar todo lo de caché (Safari borra almacenamiento de sitios sin uso; las PWA instaladas se tratan distinto) [NV; no busqué la política actual de iOS 26].
8. **Fuentes que tienen peso menor al que el informe les da:** NN/g 2023 «imágenes decorativas» es **opinión de la consultora, no un estudio** (el propio artículo dice que no se basa en investigación de usuarios [V*]); NN/g 2020 de tutoriales (70 personas, 4 apps; 91 % contra 94 %, p = 0,443; 4,92 contra 5,49, p = 0,047 [V*]) trata de **tutoriales**, no de bienvenidas ni de ilustración; Medhi 2009 [V: 0 de 20 con texto, 20 de 20 con multimedia sin texto, en personas que no saben leer de Bangalore] el informe mismo dice que calza poco.
9. **Frase de web.dev entre comillas que no es textual.** El informe cita «use CSS effects (gradients, shadows) instead of image files»; la página dice que los efectos CSS «can be used to produce resolution-independent assets… often at a fraction of the bytes required by an image file» [V*]. Es paráfrasis. Sigue sin dar porcentajes de WebP o AVIF [V*], como dice el informe.
10. **La encuesta de capacidades financieras** (24 %, 55 %, 31 %, 43 %, 1.170 personas, ±2,9 %, OCF, Sugef, CAF, publicada el 22 may 2024) se confirma tal cual [V*].

**Citas de Apple que sí verifiqué en el texto completo [V]:** onboarding «fast, fun, and optional», «if you try to teach too much, people can feel overwhelmed», «Postpone nonessential setup flows», «Don't let large downloads hinder onboarding» (en Apple trata de incluir el contenido en el paquete para no esperar descargas, que en una PWA es justo lo que no se puede); Launching «Launch instantly» y la pantalla de marca «at the beginning of your onboarding flow… a beautiful graphic»; Motion «Make motion optional», «Don't add motion for the sake of adding motion», «Let people cancel motion»; Dark Mode «modify the asset or create separate light and dark assets». ADA: Headspace 2023 «a recognizable, comfortable illustration style» [V*], grug «scribbled design… never takes itself too seriously… no login, no cloud syncing» [V*], Tide Guide «palette is even designed to match the color of the sky throughout the day» [V*], Gentler Streak 2024 «less about hard comparisons and more about progress» [V*]. Harvee y Katha Room son **finalistas**, como dice el informe [V*].

**Otros hechos que revisé y salen bien [V*]:** la cita de Cornick; el Delfino de nov 2025 sobre el desfile de boyeros; el artículo de Teletica (14 set 2026); el rango 1988/1939/1959/1977 de símbolos [R, buscador].

**Lo que quedaría por hacer, en orden de utilidad:**

1. Repetir la medición en un iPhone real con la v7.57 (primer pintado, casa, botones, segunda apertura).
2. Medir cuánto del arte que baja después se nota si la persona sigue a la pantalla Hoy en menos de 20 s.
3. Probar el camino con 5 personas ticas; un dibujo con 8 baldosas a 96×72 no se lee, hay que decidir el tamaño primero.
4. Reescribir los prompts con el bloque común del repo y mandar primero una prueba de **una** imagen.
5. Preguntar a Wilmer si la pila de hojas se queda (choca con Apple y NN/g).

---

## 5. Hosts bloqueados

`EGRESS_BLOCKED`; no rodeé ninguno. Qué iba a verificar en cada uno:

| Host | Qué iba a verificar |
|---|---|
| `crhoy.com` | Nota «Costa Rica tiene un nuevo símbolo nacional: las casas de adobe y bahareque»: fecha de sanción, artículos y si describe la casa como la describe Teletica |
| `bufetedecostarica.com` | Facsímil del texto íntegro de la Ley 10.693 (Alcance 69, 2025): artículo 1 y si menciona paredes, techo de teja o corredores |
| `ich.unesco.org` | Ficha «Oxherding and oxcart traditions in Costa Rica»: año de inscripción (2008) y descripción de la pintura |
| `ejournal-social.upi.edu` | Estudio de confianza visual en apps fintech de Indonesia: método (¿usuarios o análisis de pantallas?) y qué dice de las ilustraciones |
| `www.arxiv.org` | `arxiv.org/abs/2204.10858`: no sé de qué trata; lo traía el buscador junto a confianza e interfaces |
| `credibility.stanford.edu` | Proyecto de credibilidad web de Stanford (Fogg): 46,1 % de comentarios sobre el «look» del sitio, muestra y año |
| `pmc.ncbi.nlm.nih.gov` | PMC4863498: artículo que el buscador asoció a credibilidad y diseño; abstract y cifras |
| `mobbin.com` | Pantallas de bienvenida reales de apps de finanzas (palabras y área de arte de adentro) |
| `www.apple.com`, `m3.material.io`, `screensdesign.com`, `lazyweb.com`, `goodux.appcues.com`, `tearthemdown.substack.com` | No los volví a probar: el informe ya los marca bloqueados |

Abrieron: `developer.apple.com` (incluida la API de documentación `/tutorials/data/design/human-interface-guidelines/*.json`, de donde leí los textos completos de HIG), `apps.apple.com`, `is1-ssl.mzstatic.com`, `delfino.cr`, `www.teletica.com`, `ideas.repec.org`, `www.nngroup.com`, `web.dev`, `github.com`, `microsoft.com`, `en.wikipedia.org`, `play.google.com` (solo la búsqueda de Desdeuda, con poco contenido).

---

## Cómo llegué aquí

- **Supuse** que lo que el informe afirma de una fuente se puede comprobar abriéndola, y que mis medidas en Chromium (y en WebKit de Linux) dicen algo del iPhone solo en orden de magnitud. No lo prueban.
- **Pesé más** lo que pude abrir completo (el texto de HIG, el PDF de Medhi, el código del repo, las imágenes, mis mediciones) y **menos** los resúmenes de WebFetch, que marqué [V*], y los del buscador, [R].
- **Dudas:** que el Service Worker sea red primero lo leí en el código y lo probé en Chromium; en Safari de iOS el caché HTTP puede portarse distinto. El mecanismo de la pantalla en blanco de WebKit es una inferencia. Para el texto de la ley dependí de Teletica y de la ficha legislativa; el articulado quedó sin leer.
- **Sesgos posibles:** vine a refutar, así que busqué donde podía encontrar errores y puedo haber dado menos espacio a lo que el informe acierta (casi todo lo verificable). Medí con dos velocidades que el mismo informe eligió. Mi lectura de los prompts usa como vara las convenciones del repo, que no son leyes: Wilmer puede preferir otra forma para las piezas de escena.
- **Skills:** revisé la lista. No cargué ninguno. `deep-research` pide coordinar subagentes y yo soy un agente final sin esa herramienta (parte dejada fuera: la coordinación; hice la investigación directamente). `docs` y `artifact-design` no aplican: el entregable es un `.md` en una ruta fija del repo, pedida por nombre, no una página ni un documento compartido. Este informe **no** pasó por el agente `revisor-entrega` (regla 12): lo hace el flujo después.
