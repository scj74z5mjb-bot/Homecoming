# Síntesis · Investigación finerd.ai para Homecoming (5–6 oct 2026)

Para Wilmer. Lo esencial de los cinco frentes, con recomendaciones y lo que no se sabe. Cada afirmación tiene su informe de origen; acá no hay fuentes nuevas. Marcas: [V] fuente primaria leída o medido · [R] solo resumen del buscador · [I] inferencia · [NV] no verificado.

**Cómo se hizo.** Un encargo tuyo (`../encargo-finerd.md`), cinco frentes, 20 agentes en la primera tanda (un informe por tema y un escéptico por informe que intentó refutarlo; sus correcciones ya están aplicadas), 5 para las capturas, 3 para las maquetas, 7 barridos de «vanguardia» con un escéptico cada uno (los siete aplicados) y su síntesis, un escéptico más para D y para E, y cuatro pasadas del revisor de entrega. Nada se instaló, ninguna cuenta, ningún pago; `app/`, `pruebas/`, `servidor/` y el spec no se tocaron; las maquetas viven en copias. Skills: revisé la lista en cada entregable; ninguno aplica (documentos Markdown, sin página, gráfico ni artefacto). Sobre las marcas: [V] incluye páginas que solo se pudieron leer por un resumen automático cuando el texto entero no bajaba; donde el informe lo sabe, lo dice.

**Dos límites que pesan en todo.** (1) **Hasta que abriste los hosts (6 oct, ~03:00 UTC) no vi ni una captura de las tiendas** (los servidores de imágenes estaban bloqueados y no rodeé el bloqueo): lo visual de 26 apps salió de texto, salvo finerd (tus 4 capturas) y tres bancos ticos (sus guías). Después, capturas de venta de todas: D2, D3 y D4 traen una sección «Con capturas» con las 26 apps (más Tabs, Desdeuda y QuitaAí), con un escéptico por región; lo que cambió va marcado [V cap] en `D-veredicto.md`. Son afiches con datos de ejemplo: no muestran la app por dentro, ni la bienvenida ni el movimiento. (2) **Nada está comprobado en iPhone ni en Android** (no hay teléfonos acá): las automatizaciones, las maquetas y las capturas de Homecoming son de Chromium y del WebKit de Playwright.

---

## Lo esencial (diez líneas)

1. **finerd no lee el banco.** En iPhone usa Atajos: un atajo listo y una automatización con el disparador «Transacción» de Wallet (Apple Pay; existe desde iOS 17 y puede correr sin preguntar: hay que activarlo en el atajo, y quizá también cada acción [V guía de Atajos, 6 oct]) y, desde iOS 27, «Notificación» (el aviso del banco; existe [V guía], pero la guía no lo pone entre las automatizaciones que corren sin preguntar: puede pedir un toque por aviso [I]). Lo que captura va a su servidor y a OpenAI; es Pro, USD 14,99 al mes [V notas de versión, tus capturas, WWDC26].
2. **Lo que llega por Wallet es poco** (banco, comercio, monto) y, con el disparador de Wallet, **solo Apple Pay**: no SINPE Móvil, no tarjeta física [I fuerte]; con el aviso del banco (iOS 27) podría ver más: no probado [NV]. Qué campos entrega Wallet sale de un dibujo de marketing de finerd [I]. Que un banco tico le mande comercio y monto a Wallet: [NV].
3. **En iPhone, cero toques es imposible para una PWA sin servidor.** «Abrir direcciones URL» de Atajos abre los enlaces en Safari y acepta esquemas de apps instaladas; de web apps la guía no dice nada [V guía, 6 oct; NV para web apps]. El único camino sin servidor tiene 3 toques contando el de confirmar (botón «Pegar», globito, confirmar; el atajo ya copió el texto y abrió la app: copiar + «Abrir app») y depende de **una prueba de un minuto en tu iPhone**: la guía de Atajos (95 páginas, iOS 27) no dice si «Abrir app» lista una web app instalada [NV; la única fuente que lo afirmaba no se pudo releer]. A favor: «Copiar al portapapeles» tiene «Solo local» y «Caduca», así el dato no viaja a otros aparatos ni se queda [V guía]. Y el disparador «Mensaje» (SMS) puede correr sin preguntar (hay que activarlo en el atajo, y quizá también cada acción) y filtra por remitente y contenido [V guía]: sirve para los SMS de SINPE Móvil si el banco los manda.
4. **En Android sí se puede, sin app nativa: copiar el SMS y pegarlo** (4–5 toques). Compartirlo a Homecoming (Web Share Target) depende de que la app de mensajes lo ofrezca: la ayuda de Google Mensajes solo habla de «Reenviar» a contactos y de «Copiar» [V, 6 oct; NV que exista otra vía]; y solo con Chrome o Samsung Internet, con el `sw.js` arreglado antes. Automático de verdad: MacroDroid/Tasker (no es para el barbero) o app nativa (US$25, 12 probadores, un Android físico, quizá cuenta de empresa) [V].
5. **Lo que sirve ya, en los dos sistemas:** «Pegar lo del banco» + lista «Por confirmar» (nada se guarda sin un toque). La ley fija el orden del aviso y el monto va después de «Monto» en 38 de 38 correos de BAC, según el conteo del escéptico de A4 sobre correos de un repositorio ajeno, una sola plantilla y sin script; faltan SMS reales.
6. **De finerd y parecidas, ocho cosas chicas**, sin servidor ni cuenta (B §3): «Por confirmar», cuadrar con el estado de cuenta, ocultar montos, «cómo se paga» con Copiar, recordar nombres, pegar la lista de deudas, atajos del ícono en Android. Lo demás (banco, IA, Siri, widgets) no se puede o no conviene.
7. **Idiomas:** finerd pasó a 29 el 3 de octubre, sin rastro público de cómo [NV]. Homecoming puede ir a N en un solo archivo (+16 KB gzip por idioma), pero antes hay que limpiar ~20 lugares que asumen solo `es`/`en` y los plurales con regex; tercer idioma ≈ 1–2 semanas, los siguientes 3–5 días cada uno [V código · I horas].
8. **¿Está al nivel?** Sí en lo que importa a este público. Lo único que no vimos en ninguna de las 26 apps es el arte tico; las horas (HourSpend), el plan de salida (Tabs, Desdeuda, QuitaAí), el voseo y el «sin cuenta» existen por separado, y las cinco cosas juntas no las vimos en ninguna [I]. A la par en jerarquía, contraste, tono, modo oscuro y primer uso; por encima con prueba en la acción a la vista, el estado con palabra y el arte. Por debajo en lo medido: más palabras por pantalla que las imágenes de finerd (de 2 a 6 veces, según qué se cuente) y que la mayoría de las 26 en sus capturas de venta (entre las más cargadas, cerca de Monzo, Monarch y Yape; lejos de N26, Fintonic y Copilot) [V cap], pulido (encabezados, 17 esquinas, horas a 17 px en Hoy, «Más abajo» tapa texto) y, probablemente, el texto grande del sistema (letra fija en 16 px) [I/NV]. El avance por deuda lo muestran Tabs y Desdeuda (apps de deudas, fuera de las 26) en sus capturas (vistas el 6 oct: barra por deuda y fecha de fin); ninguna de las 26: patrón para traer. Movimiento: [NV].
9. **La competencia cercana no es finerd.** Por país, **Tabs**, app tica de agosto de 2026 (voseo en Play, colones, sin cuenta, local, Pro ₡3 100 de compra única, pide iOS 26; habla de «patrimonio neto» y «ROI»), #61 de Finanzas en la lista de tu App Store esa noche [V fichas y capturas de venta; no por dentro]. Por funciones, **Desdeuda** (Play, en español, bola de nieve y avalancha, sin cuenta, datos en el teléfono; salió el 2 de octubre, 0+ descargas) [V ficha].
10. **Tres direcciones de interfaz maquetadas en copias** (E): «Un número» (el cambio más chico, se queda el arte; pero en la primera pantalla muestra más palabras que hoy y la tarifa por hora se va), «Lista» tipo WhatsApp (Hoy en una pantalla, el scroll a la mitad; pierde el arte y rompe más pruebas), «Arte adelante» (la primera pantalla con menos palabras y la más distinta; esconde deudas, «Ya pagué» bajo las pestañas en SE 2016, pide arte). Horas: 9–13, 22–32, 13–18 más arte, estimadas por cada agente. Recomiendo E1 como base, con condiciones, y E3 solo cuando todo el mes está pagado; es criterio, no dato. Nada se construye sin spec y sin tu visto bueno.

---

## A · Pagos que se anotan solos (`A-pagos-solos.md`; A1–A4; `capturas-wilmer/A-mecanismo.md`)

| Camino | Toques por pago | Qué ve quién | Robusto si el banco cambia el texto | Choca con 6j («nosotros no la podemos abrir») | Marca |
|---|---|---|---|---|---|
| **iPhone · Atajo que copia y abre Homecoming, vos tocás «Pegar»** | 3 contando el de confirmar (botón «Pegar», globito, confirmar); 4 si hay que elegir la deuda | Nadie afuera; el texto queda en tu portapapeles un momento («Solo local» y «Caduca» lo acotan [V guía]) | Sí: la app lee monto y nombre; si no entiende, pide el monto | No | [NV] que «Abrir app» liste la PWA: la guía de Atajos no lo dice (6 oct); lo cierra la prueba 2 |
| iPhone · Atajo que abre un enlace con el dato | — | — | — | — | **Descartado**: «Open URLs takes any links passed as input and opens them in Safari. Open URLs also supports URL schemes provided by other apps you've installed» [V guía de Atajos, 6 oct]. De web apps la guía no dice nada, y `webapp://` queda en [NV] en A: que «Open URLs» acepte esquemas de apps instaladas no prueba que abra la web app |
| iPhone · App nativa con App Intents | 0 | Apple y vos | Sí | No, pero es otro producto: US$99/año, Mac, revisión, quizá cuenta de empresa | [V guías] |
| iPhone o Android · Buzón en un servidor | 0 | **El servidor ve montos y comercios sin cifrar** | Sí | **Sí**: rompe 6j | [V spec] |
| **Android · Copiar el SMS o el correo y pegarlo en Homecoming** (o compartirlo, si la app de mensajes lo permite: Web Share Target) | 4 contando el de confirmar (copiar, abrir Homecoming, pegar, confirmar); 5 si hay que elegir la deuda | Nadie afuera | Sí | No | Copiar y pegar [V ayuda de Google, 6 oct]; «Compartir» desde Mensajes de Google **no confirmado** (la ayuda solo habla de Reenviar y Copiar) [NV]; Share Target [V Chrome/web.dev], solo Chrome con GMS o Samsung; `sw.js` por arreglar |
| Android · MacroDroid/Tasker que lee la notificación y comparte | 0 después de 14–18 toques de configuración | La app de automatización lee **todas** tus notificaciones | Depende de la regla | No | [V/R] no es para el barbero |
| Android · App nativa (TWA + lector de notificaciones) | 0 | Google y vos | Sí | No | [V ayuda de Google, 6 oct] Play US$25 (cuota única), 12 personas × 14 días para cuentas personales nuevas, verificación con un Android físico (Wilmer usa iPhone), y quizá cuenta de organización por «productos financieros» (si aplica a un plan de deudas: [NV]); leer notificaciones de otras apps cuenta como software espía para Play |
| Correo | — | Sin servidor nadie puede leer tu correo desde una PWA; con servidor, rompe 6j | — | — | [V] |

*«0» toques = se anota sin que nadie confirme: rompe «nada se guarda sin un toque» (6j); por eso esos caminos se descartan aunque sean los únicos con cero. Los demás cuentan siempre el toque de confirmar.*

**Ojo con los toques** (siempre contando el de confirmar): hoy «Ya pagué» ya son 2 toques (la hoja viene llena; «Anotar el pago»). Ninguno de estos caminos ahorra toques; lo que traen es el monto real, la fecha y los pagos que no son la cuota.

**Dónde cae en Homecoming** (6l R, 6k): un pago de deuda es un «Ya pagué» (la hoja ya viene llena; lo pegado pone monto y fecha reales). Un gasto con Apple Pay **no tiene dónde caer** hoy: Homecoming no anota gastos hasta la fase 2–3 de 6e9 B o el presupuesto PRO. Duplicados: guardar la referencia del banco o monto+fecha+comercio y avisar «Ya anotaste un pago igual hoy». El texto pegado no se guarda; solo el pago.

**Lo que decide todo: tres pruebas de 3 minutos en tu iPhone, y tres que piden algo más** (A §6; las 1, 2 y 4 se pueden hacer ya; la 3 pide pagar con Apple Pay, la 5 una página de prueba aparte que todavía no existe y la 6 mirar finerd con calma): versión de iOS; Atajos → «Abrir app» → ¿aparece Homecoming y abre la app instalada o Safari?; Wallet tras pagar con tu tarjeta tica → ¿comercio y monto?; Automatización → ¿«Transacción», «Notificación», «Mensaje»?; un atajo «Texto → Copiar → Abrir app Homecoming» → ¿sale el globito «Pegar»?; y las capturas de tu automatización de finerd. Si «Abrir app» falla, en iPhone no hay camino sin servidor y la decisión es buzón (rompe 6j), app nativa, o «Pegar».

**Lo honesto para decirle a la gente:** «La app prepara lo aburrido; vos lo confirmás con un toque.»

---

## B · Qué más traer (`B-funciones.md`)

Ocho, numeradas como en `B-funciones.md` §3; todas sin servidor, sin cuenta, sin datos afuera; todas pasan por el spec (regla 1):

1. **«Por confirmar»**: lo pegado o compartido queda listo; un toque guarda, otro descarta (la mitad que falta de A). Medio.
2. (Ya está en v7.55) Hoy con «Ya pagué» lleno; si querés, «¿Ya pagaste? Sí / Otro monto» el día que vence.
3. **Cuadrar con el estado de cuenta** una vez al mes: «¿Cuánto dice el banco que debés?»; la app corrige sin culpa. Medio; toca el motor (spec y `mathcheck.py` antes).
4. **Ocultar montos** con un toque (enseñar la app, capturas para la beta, usarla en el bus). Bajo.
5. **«Cómo se paga» en cada deuda**: IBAN con «Copiar» (nunca el número de tarjeta); si viaja en respaldo y CSV lo decidís vos. Bajo.
6. **Recordar nombres** («Automercado → comida») local, sin IA. Bajo, después del 1.
7. **Pegar tu lista de deudas** desde Excel, Notas o WhatsApp para arrancar. Medio; probar con 5 personas.
8. **Atajos del ícono en Android** (mantener apretado → «Ya pagué» / «Pegar aviso»). Bajo; en iPhone no existe.

**No traer:** conectar bancos, IA para categorías o recibos, Siri/widgets (imposible en PWA), detectar suscripciones, patrimonio e inversiones, adelantos y «construir crédito», negociar cobros, varias monedas (propuesta aparte), cuenta obligatoria. Lección de las reseñas: la automatización que adivina mal da más trabajo.

---

## C · Idiomas (`C1-idiomas-apps.md`, `C2-idiomas-homecoming.md`)

- finerd: 29 idiomas desde la 1.25.0 (3 oct 2026); cómo, sin rastro público [NV]; pista débil: Xcode 27 traduce catálogos con agentes [V Apple · I que lo usen]. Sin árabe ni hebreo (nada de derecha a izquierda). Cashew (46 idiomas, un desarrollador) usa una hoja de Google y se le nota (`{ऐप}` en hindi). Nubank: 3 idiomas pero localiza a fondo («cuotas» vs «pagos fijos»). Revolut: 24, con Lokalise y lingüistas.
- Homecoming hoy: 862/862 claves, ~54 KB por idioma (16 con gzip). Lo que cierra la puerta no es el diccionario: `toLocaleString('en-US')` fijo, `plural()` con regex, ~20 lugares que asumen solo `es`/`en` (14 son comparaciones con `S.lang`), y `okFile()` que **rechaza entero un respaldo con otro idioma** [V].
- Recomendación [I]: un solo archivo con N idiomas hasta ~10; plurales con `Intl.PluralRules`; las nueve convenciones de C2 §3 para el código nuevo desde ya (plural en la clave, nada concatenado, nada de `S.lang==='es'?`, no guardar texto traducido en los datos, seudoidioma en la prueba). No traducir con IA sin una persona nativa: el voseo y el tono no se traducen solos.

---

## D · ¿Está al nivel? (`D-veredicto.md`; D1–D4; `capturas-wilmer/D-interfaz.md`; `vanguardia/`)

- **Lo único que no vimos en nadie:** el arte propio tico. Horas (HourSpend), plan de salida (Tabs, Desdeuda, QuitaAí, Ditch), voseo (BN, Promerica, Tabs) y sin cuenta (Tabs, Parker, Spent, tambo., grug) existen por separado; las cinco juntas, en ninguna de las 26 [V fichas · I].
- **Por encima, con prueba:** una acción a la vista («Ya pagué»; en las capturas de finerd no hay botón de acción), estado con palabra y ✓, y el arte; frente a los bancos ticos, el primer uso sin tokens ni otra app de clave [V].
- **A la par:** jerarquía (cifra a 33,6 px, como el número grande con rótulo chico que ya es común; en el set que vio Wilmer finerd no lo usa; en el set de la App Store de EE. UU. (D3) sí: «$4,620» es la cifra más grande), contraste (medido: el texto gris de Homecoming pasa AA 4,5:1, con 6,6:1 de día y 9,0:1 de noche; no pasan el `--red` como letra sobre tarjetas de color de noche, 4,28–4,49:1, ni el botón rojo de confirmar de noche, 2,42:1; finerd 5,1–5,5:1 en el set que vio Wilmer, y 1,8:1 el gris en el set de la App Store de EE. UU. (D3)), tono (con las que hablan local; en Costa Rica, por encima: ningún banco vosea dentro de la app en sus capturas [V cap]; sin probar con personas), modo oscuro (casi todas las internacionales; en CR solo BCR lo anuncia; de 9 apps latinas ninguna lo muestra en capturas [V cap]) [V].
- **Por debajo:** más palabras que las imágenes de finerd (47–61 con cifras contra 25 en la captura casi entera: unas 2 veces; solo palabras, 4–6; única comparación medida); densidad (dato, no meta); tres estilos de encabezado y 17 esquinas; horas a 17 px en Hoy; «Más abajo» tapa texto; probablemente el texto grande del sistema (letra fija en 16 px) [V · I/NV lo último]. Lo muestran Tabs y Desdeuda (apps de deudas, fuera de las 26) en sus capturas (barra por deuda, pagado y restante, fecha de fin; `imagenes/van-tabs-*`); ninguna de las 26: patrón para traer, con dos condiciones (después de cuadrar con el estado de cuenta; la barra vacía mide 1,48:1).
- **No sé:** movimiento (nadie se ve en imágenes fijas), VoiceOver y el tono con personas [NV].
- **Lo que premian Apple y Google** (vanguardia 1–2; «seguido», no «cada año»: ningún patrón está probado en los cuatro años de Apple con sus textos; Google premió lo simple y cálido en EE. UU., pero la lista que ve Costa Rica fue TREBEL, HBO Max y Adobe Firefly) y lo que suben en las tiendas (3): números con lectura humana, personaje que resume cómo vas, tono sin culpa, una pantalla Hoy, una bienvenida clara y paciente, accesibilidad dicha, arte local, datos en el teléfono (más raro de lo que parece entre las premiadas), «sin Excel» en la ficha (6 de 26), anotar en segundos, apps que se compran de entrada (aunque las más vistas venden suscripción adentro). Ojo: el top de las tiendas mide descargas, no diseño (0 «Editors' Choice» en el top 25 de 14 países). Lo que es moda: Liquid Glass, IA en el teléfono, estética oscura «premium», gamificar el gasto, letra propia y verdes eléctricos (5), 3D de plastilina e identidad con IA (7). Los premios externos cobran: **no pagar premios** (4). Sistemas de diseño (5 y su escéptico): Homecoming está igual o mejor en tokens, contraste, letra de lectura (17 px, el cuerpo de Apple) y cifra principal (~34 px, el título grande de Apple; los 40–56 px de Wise y Revolut son de kits web); por debajo en «reducir movimiento» (apaga todo; Apple y Wise cambian el deslizamiento por un fundido), en una guía de tono junta y, probablemente, en seguir el tamaño de letra del iPhone (no comprobado). Coinbase publica el sistema de fintech más al día: un número que rueda con texto aparte para el lector de pantalla. Lo masivo (6 y su escéptico): ya habla el idioma de WhatsApp (5 de 5; son convenciones, no vanguardia: no tenerlas deja atrás); le faltan Deshacer donde pasó (con el de Progreso como camino permanente), un botón para salir en 23 de las 27 hojas y preguntar antes de cerrar con algo escrito (hoy arrastrar desde cualquier punto cierra y puede perder el monto; no comprobado en iPhone), palabra junto al sol y al engranaje, y ocultar montos. Ilustración (7 y su escéptico): lo que dura es un ancla que no cambia, noche aparte y dibujo que explica o festeja (ya cumple); el dibujo va en momentos, no encima del saldo; umbral para probar: un dibujo por pantalla diaria, ≤ ~20 % (E3 lo toca). Los premios de Apple 2025–2026 van hacia dibujo a mano y arte local (grug, Katha Room): le dan la razón a Homecoming. Las apps de plata se reparten mitad y mitad entre capturas claras y oscuras (no «se venden de noche»). **Síntesis de vanguardia** (`vanguardia/SINTESIS-vanguardia.md`): 10 patrones que duran; Homecoming ya hace 4, a medias 5 y no hace 1 (el avance por deuda, que Tabs y Desdeuda muestran por deuda); «lo que falta es oficio, no rumbo»: Deshacer donde pasó, salir de las hojas sin perder lo escrito, texto grande del iPhone, fundido con «reducir movimiento», las horas chiquitas en Hoy. Sus 8 «qué traer» coinciden con los de D y agregan uno: un compañero con tres caras que resume el mes (el tarrito o la casa, nunca triste por tu culpa; probar con 5 personas). Y una advertencia para E: ninguna de las tres maquetas pone las horas como la cifra de Hoy (6l D2-A).
- **Tabs** (RIP Wallet, ago 2026) y **Desdeuda** (2 oct 2026): la competencia cercana. De Tabs ya se vieron 3 capturas de venta (6 oct): oscura con amarillo, tutea, una fila por deuda con barra y fecha de fin, hoja de la deuda con pagado/restante y «si continúas así». Ya no hace falta que mandés las de la ficha.

---

## E · Tres direcciones (`E-direcciones.md`; `maquetas/`; `imagenes/e-comparar-*`)

| | E1 · Un número | E2 · Lista | E3 · Arte adelante |
|---|---|---|---|
| Qué | número a 55 px a 390 (hasta 56 según la cifra; se achica con el ancho), un botón, lo demás en filas y tarjetas chicas, sin bordes | todo filas tipo WhatsApp; Hoy cabe en una pantalla | arte a todo el ancho en Hoy y Tu plata; deudas en carrusel |
| Lo mejor | cambio chico; se queda el arte | familiar; Hoy en una pantalla; scroll a la mitad | identidad; menos palabras en la primera pantalla (30 contra 44) |
| Lo peor | más palabras que hoy en la primera pantalla (48); la tarifa por hora se va; tarjetas casi invisibles de día; su CSS toca toda la app | pierde el arte (0/0/1 dibujos); rompe más pruebas (al menos 9); gesto escondido | esconde deudas; «Ya pagué» bajo las pestañas en SE 2016; pide arte |
| Horas, estimadas por cada agente [I] | 9–13 | 22–32 | 13–18 + arte |
| Verificado [V, y repetido por el escéptico] | tokens, arte, paridad, sw.js intactos; 18/18 sin desborde ni errores; pruebas del repo: fallan 4 de 11 comparables (6 en total) | igual; fallan 7 de 11 (al menos 9 en total) | igual; 12/18 (las 6 son las tarjetas 2 y 3 del carrusel, a propósito); fallan 4 de 11 (7 en total) |

![Comparar: Deudas, 390, día](imagenes/e-comparar-deudas-390-dia.jpg)
*Comparación de las tres direcciones, pantalla Deudas a 390 px de día · maqueta propia*

![Comparar: Hoy, 390, día](imagenes/e-comparar-hoy-390-dia.jpg)
*Comparación de las tres direcciones, pantalla Hoy a 390 px de día · maqueta propia*

![Comparar: Hoy, 390, noche](imagenes/e-comparar-hoy-390-noche.jpg)
*Comparación de las tres direcciones, pantalla Hoy a 390 px de noche · maqueta propia*

![Comparar: Tu plata, 390, día](imagenes/e-comparar-plata-390-dia.jpg)
*Comparación de las tres direcciones, pantalla Tu plata a 390 px de día · maqueta propia*

Recomendación (criterio, no dato) [I]: E1 base, con condiciones (devolverle a Hoy la tarifa por hora, el aviso de tasa y la línea de cuotas; limitar su CSS a las tres pestañas; «Tu plan» a 32 px; y las horas como la cifra grande de Hoy, que ninguna de las tres maqueta y 6l D2-A ya decidió: antes de elegir, probar con 5 personas qué pregunta trae la gente al abrir); E3 solo cuando todo el mes está pagado (vanguardia 7: el arte ocupa el espacio que lo urgente no usa); E2 como referencia de filas. Las tres pierden una línea de cuotas y muestran un «% pagado» nuevo que nadie reimplementó aparte (regla 10). Decisiones que piden: barra de avance por deuda en la pestaña o, como propone B, primero en la hoja y después de cuadrar con el estado de cuenta; tarjetas sin borde (1,06:1 de día); rótulos en minúscula o mayúscula; qué se va de la vista en Hoy; iconos dibujados en código (regla 8); «Ya pagué» albaricoque o azul; «¿Cómo funciona?» arriba o al final; regla de redondeo del porcentaje.

---

## Recomendaciones, en orden

1. **Hacé las pruebas 1, 2 y 4 de tu iPhone** (A §6; 3 minutos, con captura), y mandá las capturas de tu automatización de finerd. Las otras tres piden algo más (pagar con Apple Pay; una página de prueba que hay que construir; mirar finerd). Sin la 2, el frente A no se cierra.
2. **Decidí el principio:** «la app prepara, vos confirmás con un toque». Si lo aceptás, el spec recibe «Pegar lo del banco» + «Por confirmar» (ítem 1 de `B-funciones.md`) y, en Android, compartir a Homecoming; el buzón en servidor y la app nativa quedan descartados hasta nuevo aviso.
3. **Tres cosas chicas para el spec ya** (ítems 4 y 5 de `B-funciones.md` y las convenciones de C2 §3): ocultar montos, «cómo se paga» con Copiar, y que el código nuevo no cierre la puerta a más idiomas. Y una decisión de comportamiento: que un respaldo con otro idioma no se rechace entero.
4. **Interfaz:** mirá las cuatro imágenes `e-comparar-*` y respondé las 6 preguntas de E. Si E1 te convence, va a spec (6l, nota nueva), después a un enlace de prueba aparte, nunca a tu enlace.
5. **Tabs ya se vio en capturas** (6 oct). Los hosts que abriste alcanzaron para repetir D2–D4 con imágenes, A2 con la guía de Atajos, A3 con la ayuda de Google y C1/A1 con el blog de finerd (en curso); para vanguardia siguen cerrados los de `hosts-bloqueados.md` §2 (premios, Monzo, Nubank, Material): abrirlos solo si querés esos [R] en [V].
6. **No pagar premios de diseño.** Si hay plata para eso, que vaya a probar con 5 personas (D y E lo piden en cuatro lugares).
7. **Idiomas: nada que construir.** Solo las convenciones, y un tercer idioma cuando haya una persona nativa que lo revise.

---

## Lo que no se sabe

- Si «Abrir app» de Atajos lista una web app instalada y la abre como app [R, una fuente]. Es la prueba 2.
- Si un banco tico manda comercio y monto a Wallet [NV]. Prueba 3.
- Texto real de los SMS de los bancos ticos (ninguno público) [NV].
- Cómo se ven por dentro las 26 apps, Tabs, Desdeuda y QuitaAí: desde el 6 oct hay capturas de venta de todas (D2–D4, «Con capturas»); la bienvenida, los errores, las hojas y el movimiento siguen sin verse [NV].
- Si Homecoming sigue el texto grande del iPhone (el CSS fija 16 px; se mide en un minuto en un iPhone) y cómo va con VoiceOver [NV].
- Si finerd tiene modo claro, y cómo hizo los 29 idiomas [NV].
- Cómo se mueve y se siente cualquier maqueta en un iPhone real; texto al 200 % en Homecoming [NV].
- Si el número grande de Homecoming (deuda o pago, no saldo) confunde a quien viene del banco: solo con 5 personas.
- Las horas de E son estimaciones de agentes [I].

---

## Errores de esta investigación (para el registro de `docs/ESTADO.md`)

1. Versiones de finerd corridas una línea en la primera lectura (el `.txt` aplanado de la App Store pone la nota antes del número): A1 y los escépticos lo corrigieron. Regla: leer el HTML (`<li>`: nota → versión → fecha), nunca el texto aplanado.
2. Tres agentes imprimieron el inicio de la línea `const WEBP=` en su terminal (40, 30 y 20 caracteres; solo el nombre, sin datos de imagen; en ningún informe, salvo una cita de 20 caracteres en el escéptico de D), aunque el prompt decía cómo ubicarla sin mostrarla. Regla: además de la instrucción, dar el comando exacto (`grep -v '^const WEBP='` o rangos de líneas) y pedir que lo digan si pasa; los tres lo dijeron.
3. Una imagen de 573 KB (> 400 KB) salió de D1; se reemplazó por JPG de 391 KB antes de subirla. Regla: `ls -l` con umbral antes de cada commit de imágenes.
4. Afirmaciones [V] que eran inferencias (ícono de Atajos, «solo correo» del Popular, categoría puesta por finerd): rebajadas a [I]/[NV] por los escépticos. Regla: [V] solo con la fuente abierta y citada en la misma línea.
5. El escéptico de D4 agotó su cupo de búsquedas y no verificó los [R]. Regla: pedir primero los [R] y después el resto.
6. La primera versión del veredicto D decía que Homecoming hace lo que «ninguna otra» app hace, y sus propias fuentes traían apps con horas, con plan, con voseo y sin cuenta; además contaba 27 apps (eran 26) y marcaba [V] seis cosas que en su fuente eran [I] o [R]. Lo encontró el escéptico de D. Regla: antes de escribir «ninguna» o «nadie», buscar la palabra en los informes de origen; [V] solo con la fuente citada en la misma línea.
7. El respaldo automático antes de compactar subió copias de READMEs de terceros (Cashew, APCA, Material) a `docs/respaldo-auto/8abb48eb/`: son material de referencia bajado por agentes, no entregables. La segunda corrida (commit `d0517c0`, 6 oct 04:37 UTC) agregó más de lo mismo: CHANGELOG y LICENSE de paquetes npm de Wise y de Material, guías de Material Design y copias «antes» de informes. Nada privado, pero son textos de terceros dentro del repo. Decidís vos si se quedan; borrarlos es un commit en esta rama.
8. Los informes del cierre decían «7 oct» cuando el reloj marcaba 6 oct UTC (noche del 5 en Costa Rica): el autor supuso que había pasado un día. Lo notó un agente verificador de D4 y se corrigió en 21 archivos. Regla: antes de escribir una fecha, correr `date -u` y `TZ=America/Costa_Rica date`, y decir en LEEME qué reloj se usa.
9. El cambio global de fecha («7 oct» → «6 oct») dejó frases contradictorias y notas de cotejo sin sentido, y pisó tres informes de escépticos (restaurados a su texto). Lo encontró la tercera pasada del revisor. Regla: un reemplazo global se revisa línea por línea en los archivos que son de otro, y los informes independientes no se editan: se les pone una nota aparte.
10. La investigación no leyó la del 29 set sobre correos y comprobantes (`docs/investigacion/2026-09-29/comprobantes-*.md`), que ya había estudiado el reenvío de correos del banco a una dirección propia, Cloudflare, el problema de DMARC y una frase para sellar el correo «con la llave de tu teléfono». A5 la redescubrió sin citarla. Lo encontró el autor al preparar el frente del servidor (6 oct). Regla: antes de investigar, `grep -ril` del tema en `docs/investigacion/` y citar lo que ya existe.
11. El autor tomó como regla dura que el servidor no ve nada (6j) y empujó «Pegar» como recomendación; Wilmer ya contaba con que la app tendrá servidor. Regla: cuando una promesa del producto decide la recomendación, preguntarle a Wilmer si sigue en pie antes de cerrar el veredicto.
12. A5 y la síntesis del servidor midieron cada camino contra «pagos de deudas». Wilmer quería capturar las compras del día con Apple Pay y Google Pay, como finerd (el encargo pedía también el encaje con el presupuesto 6l R: gasto, pago de deuda, ahorro). Por eso Apple Pay quedó «bajo para deudas» y «no se construye», cuando para gastos es lo más parecido a finerd. Los datos estaban (A2, S2, A3-google-verificado); el error fue la vara. Lo señaló Wilmer el 6 oct. Regla: escribir el objetivo en una línea con sus palabras antes de evaluar, y medir contra cada objetivo que nombre el encargo.

---

## Dónde está cada cosa

`LEEME.md` lista la carpeta. Informes por frente: `A-pagos-solos.md` (con A1–A4), `B-funciones.md`, `C1-idiomas-apps.md` y `C2-idiomas-homecoming.md`, `D-veredicto.md` (con D1–D4), `E-direcciones.md` (con `maquetas/`). Escépticos en `escepticos/` y `vanguardia/escepticos/`. Lo de tus capturas en `capturas-wilmer/`. Imágenes en `imagenes/` (todas ≤ 400 KB). Lo corto, con una imagen por cosa y su pregunta: `para-wilmer.md`.

---

## Cómo llegué aquí

- **Supuse** que lo que más te importa es A (el encargo lo dice) y que «al nivel» se mide contra las mejores apps que usa la gente tica, no contra un banco. Supuse que preferís una recomendación con sus dudas a un catálogo de opciones.
- **Pesé más** lo medido y lo leído en fuente primaria que lo que dice el buscador; y entre lo que dicen los agentes y lo que dicen sus escépticos, a los escépticos, porque su trabajo era refutar.
- **Dudo** sobre todo del camino iPhone de 3 toques (4 si hay que elegir la deuda) (una sola fuente, sin prueba) y de las horas de E. Y de todo veredicto visual sobre apps que no vi.
- **Sesgos:** fuentes casi todas en inglés y de EE. UU./Europa; estética de «menos es más» que empuja a E1; presión a quedar bien con el producto, que compensé poniendo el «por debajo» con cifras y el «no sé» en su propia sección. Lo tico entró por fichas, reseñas y tus capturas, no por prensa de diseño, porque eso casi no existe para la región.
