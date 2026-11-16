# Revisión externa de la v7.113 · clasificada

- **Qué es:** la clasificación de lo que entregó el otro LLM de Wil (mensaje de Wil, 11 nov 02:44:51Z, chat del project). Fila P124.
- **Contra qué se comprobó:** `beta-prueba` @ `eb7fd82d` (v7.113), `app/index.html`. Nada se cambió en git.
- **Cuándo:** 11 nov 2026, 02:47–03:15Z (10 nov, 8:47–9:15 p. m. CR).
- **Cómo:** lectura del código y 15 guiones de Playwright (Chromium, 390×844 y 320×568, datos de ejemplo «base»): 11 míos y 4 del revisor (`r_*.js`). Guiones y 4 capturas: `2026-11-11-revision-externa-v7113-guiones/`. Corren con `node <guion>.js`; `lib.js` apunta a `/home/user/Homecoming/app/index.html`.
- **Revisión independiente (regla 12):** un revisor en contexto nuevo (el grande, esfuerzo high; llamada `toolu_01PtS1xSkAfuxz2g9VDzRxSN`, 03:00–03:07Z) leyó el texto original, corrió los 11 guiones y escribió 4 propios para refutar. Confirmó S1, S2 y S3 y halló 8 errores en este documento. Los 8 están corregidos aquí; volví a correr sus guiones `r_foco2.js` y `r_hoy.js` y dan lo que él dice.
- **No comprobado:** iPhone real, WebKit, lector de pantalla. Todo se midió en Chromium.

## Resultado en una línea
4 fallas reales para la beta (3 y una menor), 3 puntos que no son falla o ya están, 11 cambios a cosas que Wil ya aprobó (los decide él) y un plan nativo (7 bloques) que va después.

Los datos del otro LLM son buenos: sus medidas calzan con las mías (altos 1.539 / 1.904 / 1.686 px exactos; Deudas 2.050 contra sus 2.025; 1.180 claves ES y EN; números de línea correctos). Exagera en el carrusel. En el foco acierta en que hay un escape, pero no en la hoja que nombra.

## SÍ, para la beta (4)

| # | Hallazgo | Comprobado | Evidencia |
|---|---|---|---|
| S1 | **La app dice «Pago anotado» aunque el teléfono no guardó.** | Real. Con el teléfono sin poder escribir, «Ya pagué» muestra «Pago anotado. 15 horas a casa.», el saldo baja en pantalla (620.000 → 498.600) y al recargar el pago no está (5 pagos, saldo 620.000). El control sin la falla guarda bien (6 pagos). | `save()` devuelve si pudo (`app/index.html:1888`). `payCommit` lo llama y no mira el resultado (`:3261`). De 53 llamadas a `save(`, 1 lo mira (restaurar, `:2849`, spec 6ah D6); 52 no. Vale para todo lo que se anota, no solo pagos. Guion `a_guardar.js`. |
| S2 | **El aviso de abajo (toast) tapa botones y confirmaciones.** | Real, en dos caminos normales. (a) Pagar y abrir enseguida el siguiente «Ya pagué»: «Pago anotado…» tapa el 55 % del botón «Anotar el pago». (b) Deshacer dos pagos seguidos: «Último pago deshecho.» tapa el 40 % del texto de la confirmación a 390 y el 78 % de «Cancelar» a 320. El aviso «Logro nuevo» también tapa el texto de una confirmación. Dura 2,6 s (los de logro, 4 s) y no bloquea el toque. | Toast fijo a 100 px del borde de abajo, `z-index:30` (`:246`); hoja `z-index:21`, confirmación `z-index:26` a 14 px del borde. Duración en `:3196`. Guiones `b_toast.js`, `b3.js`; capturas `toast-sobre-*.png` y `foco-confirmacion-abre-hoja-debajo.png`. |
| S3 | **Hoy sin deudas dice cosas que chocan.** | Real, caso raro. Al quitar todas las deudas, Hoy dice «Tu próximo pago · Todo lo de este mes está pagado · ₡0 en total. Nada más que hacer…», «Cuánto del camino llevás 100%» y «56 h menos desde que empezaste», y abajo «Armá tu plan · Anotá tus deudas una por una». Se llega quitando todas las deudas o restaurando un respaldo sin deudas. La bienvenida no acepta ₡0 («Poné un monto mayor que cero.»). Con todas las deudas pagadas (saldo 0) el texto sí es cierto y no choca. | Rama sin `next` en `:2213`. Guiones `r_hoy.js` (camino real), `c_hoy.js`, `o.js`. |
| S4 | **Menor, solo con teclado: con una confirmación abierta, el foco pasa a la hoja de atrás.** | Real. Con «¿Deshacer el último pago?» abierta sobre el Historial, Tab va a «Cancelar», «Deshacer», el navegador y después a los botones de la hoja de atrás. Enter en una fila abre otra hoja debajo de la confirmación, y «Deshacer» sigue funcionando. En «Ya pagué» y «Cambiar mi pago» (sin confirmación) el foco no sale de la hoja. | `#sheet` no queda inerte cuando abre `#confirm`. Guiones `r_foco2.js`, `r_foco.js`, `d_foco.js`. |

**Lo que falta para arreglar S1 y S3:** texto nuevo o cambio de pantalla. Necesita el sí de Wil (preguntas H y L). S2 y S4 no llevan texto ni cambian nada aprobado: los decide App.

**Notas de S1:**
- Opinión, no medido: que el teléfono no pueda escribir es raro. Pasa con el almacenamiento del sitio bloqueado o lleno. Va primero por la garantía: la app afirma algo que no hizo.
- Probé arrancar la app con el almacenamiento bloqueado: abre normal y no avisa nada (`a2.js`).
- La app ya pide almacenamiento persistente (`navigator.storage.persist()`, `:4374`). Eso baja el riesgo de que el teléfono borre los datos, pero no detecta una escritura que falla.
- Cuando restaurar no puede guardar, la app dice «Ese archivo no es un respaldo de Homecoming». Así lo fijó el spec (6ah D6, «sin texto nuevo»). Si Wil aprueba el texto de H, ese caso puede usarlo.

## NO: no es falla o ya está (3)

| # | Lo que dice | Comprobado | Evidencia |
|---|---|---|---|
| N1 | «Sin carretes ni movimiento si el sistema pide reducirlo.» | Ya está. | 33 lugares del código miran `prefers-reduced-motion`. No medí cada animación. |
| N2 | «Mantener "Ya pagué" en el primer viewport a 320 y 390.» | Ya está. | El botón termina en 477 px a 320×568 (las pestañas empiezan en 488) y en 492 px a 390×844. `e_altos.js`. |
| N3 | «El carrusel esconde deudas.» | A medias. Deudas tiene «Ver todas en lista» debajo del carrusel. Lo que sí es cierto: la tasa no sale en la tarjeta de cada deuda. El cambio de diseño va en W2. | `e_altos.js` (texto de la pantalla). |

También ya están: cuatro destinos abajo, ninguna acción en la barra y serif en los títulos (`h1` y `h3` usan `var(--serif)`).

Sobre «el foco se escapa de "Ya pagué"» (la hoja que nombra el otro LLM): ahí no se escapa. El orden es monto, «Cambiar intereses o fecha», «Anotar el pago», `BODY` y otra vez monto. `BODY` es el paso por el navegador. La app y las pestañas quedan inertes; Escape cierra y devuelve el foco. El escape real es el de S4.

## WIL DECIDE: cambian cosas ya aprobadas (11)

Recomendación para W1 a W10: **no tocar para la beta**. Son rediseño, no fallas. Varias coinciden con lo que Wil ya dijo en P051 («que Hoy no sea tan lleno», Tu plata «bastante lleno»).

| # | Propuesta del otro LLM | Qué hay hoy | Recomendación |
|---|---|---|---|
| W1 | Presupuesto por grupo fuera del PRO. | Fila «PRO · Presupuesto por grupo» en Tu plata; la hoja dice «US$4,99 al mes o US$29,99 al año. En la beta es gratis.» (`pfDoors`, `shPro`, `pfToggle`, `:2584–2593`). | No. Es el modelo de negocio (spec 6q). Se vuelve a ver con datos de la beta. |
| W2 | Quitar el carrusel; lista vertical con saldo, tasa y próximo pago. | Carrusel con «% pagado» y «Ver todas en lista» (spec 6m, v7.64). | Después de la beta. |
| W3 | Menos cajitas y menos cifras repetidas. | Altos a 390 px: Hoy 1.539, Deudas 2.050, Tu plata 1.904, Progreso 1.686 (la pantalla mide 844). | Después. El dato es cierto: cada pestaña mide unas 2 pantallas. |
| W4 | Quitar el botón de tema del encabezado. | Sol y engranaje arriba a la derecha. | Después. |
| W5 | El consejo del día en una línea, no en tarjeta. | Tarjeta «Un consejo» al final de Hoy. | Después. |
| W6 | Recorridos opcionales, que no impidan cambiar de pestaña. | El recorrido sale solo una vez, al entrar por primera vez (spec, línea 133). Tiene «Saltar». Mientras está abierto, tocar una pestaña no hace nada (`r_hoy.js`). | No para la beta. El dato del otro LLM es cierto; el diseño es el aprobado. |
| W7 | Horas de vida con menos presencia en Hoy. | Cajita «Tu deuda, en horas de trabajo» en Hoy. | No. Es la idea central del producto. |
| W8 | Verde para progreso. Una sola acción «Anotar» (pago, gasto, ahorro). | Ya hay un verde en la interfaz (`--green`): barras, ✓ y marcas del ahorro (4 usos). Cada cosa se anota en su pestaña. | El verde ya está donde toca. «Anotar» es función nueva: después. |
| W9 | Nada de hojas sobre hojas ni confirmaciones encima. | Las confirmaciones abren sobre la hoja (navegación aprobada, P045). | Después. Lo que falla de eso hoy es S2 y S4. |
| W10 | Ilustración solo en bienvenida, vacíos y celebraciones; no en cada bloque. | Cada tarjeta grande lleva su dibujo aprobado. | Después. |
| W11 | Peso: `index.html` ocupa 12 MB. | Cierto: 12,13 MB; 8,66 MB comprimido (gzip). La fila P040 dice «después de beta», pero con 7,8 MB. | Wil ya decidió «después». El número subió 4,3 MB desde entonces (pregunta X). |

## NATIVO, DESPUÉS (7 bloques)

No es trabajo de la beta. Sirve como insumo para la app nativa.

1. React Native + TypeScript, sin WebView.
2. Estructura `native/` y `shared/`; motor en TypeScript puro.
3. SQLite, repositorios con transacciones, migraciones, IDs, fechas y totales derivados (no guardados dos veces).
4. Importador de respaldos de la PWA.
5. Componentes comunes (13) con sus estados.
6. Texto de 17 pt con Dynamic Type, espaciado de 8, radios 12–16, hojas nativas.
7. Fases 0 a 5 y su lista de verificación.

Notas:
- El otro LLM dice que **no pudo ver** las cuatro referencias de Figma. Su dirección visual sale de patrones generales, no de esas referencias.
- Su fase 1 pide una prueba con cinco personas del público. No depende de lo nativo: se puede hacer con la beta. Lo decide Wil.
- Su fase 3 pide probar «doble toque» y «fallo de almacenamiento» en el pago. El segundo es S1. El primero lo probé en la PWA: dos toques separados por unos 20 a 30 ms o más anotan un solo pago (`n_doble.js`, `n2.js`, `r_doble.js`). Solo dos toques sin ninguna pausa, imposible con un dedo, anotan dos. En un pago a medias, el segundo toque puede caer en «No, me falta pagar» y contestar «¿Pagaste todo?» sin que la persona la lea; el resultado es el mismo que cerrar la hoja. No lo cuento como falla.
- Nombra dos estados más como «ambiguos» («mes sin pagos» y «datos incompletos») sin dar un caso que falle. No los probé.

## Lo que el otro LLM dijo que funciona bien (8 puntos)
Comprobé 1 de 8 (1.180 claves en español y 1.180 en inglés). Los otros 7 coinciden con lo que ya miran las pruebas de la rama; no los repetí.

## Preguntas para Wil (4)

Son cuatro preguntas separadas, cada una de sí o no.

- **H · ¿Arreglamos S1 en la beta, con un aviso nuevo cuando el teléfono no pudo guardar?** Recomendado: sí. Texto propuesto: «No se pudo guardar en este teléfono.» / «Couldn't save on this phone.» En ese caso no sale «Pago anotado». Ejemplo: anotás ₡140.000 con el almacenamiento bloqueado; hoy dice «Pago anotado» y mañana el pago no está.
- **L · ¿En Hoy sin ninguna deuda, quitamos la tarjeta «Tu próximo pago»?** Recomendado: sí. Queda «Armá tu plan» y no hace falta texto nuevo.
- **M · ¿Todo el rediseño (W1 a W10) queda para después de la beta?** Recomendado: sí.
- **X · ¿El peso sigue «después de la beta» ahora que son 12,1 MB y no 7,8?** Recomendado: sí, sigue después, con tu prueba en 4G antes de `main`.

## Respuestas de Wil (11 nov 03:12:56Z, cmsg_0133ZathTTJuAGqCPyYETvPGF2Ef57orCwXk4PdevUYomw)

Sus palabras: «Si a H y L. M dame maquetas no tomo decisiones graficas sin ver X. solo si no se pierde calidad de imagenes.»

- **H: sí.** Se arregla S1 con el aviso «No se pudo guardar en este teléfono.» El texto en inglés («Couldn't save on this phone.») estaba solo en este archivo, no en el chat: va por paridad y Wil no lo leyó.
- **L: sí.** En Hoy sin ninguna deuda no sale la tarjeta «Tu próximo pago».
- **M: sin decidir.** Wil pide maquetas antes de decidir lo gráfico. La directora se las pidió a App (11 nov 03:15Z), porque no hay hilo de Diseño abierto. Lo gráfico de la lista es W2, W3, W4, W5 y W10. W1, W6, W7, W8 y W9 son de negocio o de comportamiento, no de dibujo.
- **X: con condición.** El peso baja solo si no se pierde calidad de imagen.

### Dato para X (medido el 11 nov, 03:15Z, sobre `eb7fd82d`)
- El arte son 160 imágenes dentro de `index.html`: 8,35 MB de imagen, que escritas como texto ocupan 11,1 MB de los 12,13.
- 104 de las 160 miden 1.200 px de ancho (1200×900, 1200×896, 1200×438 y 1200×439) y pesan 6,8 MB.
- Medido a 440×956 (`x_peso.js`, bienvenida y las 4 pestañas; no medí las hojas): el dibujo grande de cada pestaña (1200×439 y 1200×896) se ve a 398 puntos de ancho. Un iPhone de 3 píxeles por punto usa 1.194 px ahí: la imagen trae 1,01 veces eso, lo justo. Bajar esas a 480×360 (la opción de P040) se vería menos nítido. No cumple la condición de Wil.
- Sí sobran píxeles en las que se ven chicas: una de 1200×900 se ve a 96×72 puntos (trae 4,2 veces lo que usa un 3x) y una de 460×649 a 26×37 (5,9 veces). Hay 45 imágenes de 1200×900 (2,9 MB). Cuánto se pueden achicar sin que se note depende del tamaño más grande al que sale cada una en cualquier pantalla u hoja. Eso no lo medí: es una lista de 160 que tiene que sacar App.
- Imágenes repetidas byte a byte: 5 grupos, 0,3 MB en total. Quitar las copias ahorra unos 0,15 MB.
- **Corrección (03:15Z):** antes escribí que sacar las imágenes de `index.html` a archivos aparte quitaba 2,8 MB. Es falso para la descarga. El servidor comprime el texto, y la línea del arte comprimida mide 8,34 MB, igual que las imágenes solas (8,35 MB). Sacarlas a archivos no baja lo que se descarga. Lo que sí permitiría es abrir la primera pantalla sin esperar todo el arte. No lo probé y cambia cómo se guarda la app sin internet.
- Conclusión: con la condición de Wil no hay un recorte seguro hoy. El candidato es achicar solo las imágenes que nunca se ven grandes, con una comparación lado a lado en el teléfono antes de aceptar.

## Cómo llegué aquí
- Tomé como falla solo lo que pude reproducir y ver fallar, con un control al lado.
- Pesé más la garantía («probamos la matemática y van a poder confiar») que la frecuencia. Por eso S1 va primero aunque sea raro.
- Me equivoqué en el primer borrador: dije que el foco no se escapaba a ningún control y conté 54 llamadas. El revisor lo refutó con una prueba y lo corregí.
- Dudas: no probé en iPhone ni en WebKit. No sé cada cuánto un iPhone real rechaza la escritura. S4 lo pesé como menor porque casi nadie usa teclado en el teléfono; puedo estar subestimándolo.
- Sesgo posible: el otro LLM propone rehacer la app; yo reviso una app que hicieron otros Claude. Puedo estar inclinado a defender lo que hay. Por eso separé lo medido de la opinión.
- Conflicto de interés: soy un modelo de Anthropic y evalúo el trabajo de un modelo de otra empresa.
