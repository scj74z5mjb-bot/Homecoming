# Escéptico · «Vanguardia 2 · Lo que premia Google»

Fecha: 2026-10-06. Reviso `vanguardia/2-google-premios.md`. No lo cambié.
Marcas: [V] fuente primaria leída · [R] solo resumen del buscador · [I] inferencia mía · [NV] no verificado.

**Cómo lo revisé.** Bajé yo mismo con curl las páginas «Lo mejor de» Google Play 2023, 2024 y 2025 en EE. UU., Costa Rica, México, Colombia, Argentina y Brasil (Brasil en español y en portugués). También bajé las 13 páginas de categoría de 2023, en EE. UU. y en CR. Además abrí la página de 2025 (EE. UU. y CR) y la de 2024 (EE. UU.) con Chromium, bajando hasta el fondo, para ver si algo se carga después. Leí 8 fichas de Google Play y 5 de la App Store de EE. UU., las notas de versión de Compose Material 3 y de Wear Compose, el código de AndroidX, la documentación de Material Components y de Material Web, la HIG de Apple, los datos de MDN (8.1.4) y el código de Homecoming (solo lectura). Para el rendering tuve que agregar el certificado del proxy al almacén del navegador (ver «Cómo llegué aquí»). El buscador ya no tenía cupo: lo que el informe marca [R] lo dejé como «no pude verificar». **Nada comprobado en iPhone.**

---

## En corto

- **Las listas que el informe marca [V] están bien.** Año, categoría y nombre calzan en 2023, 2024 y 2025, en EE. UU., la lista hispana y Brasil [V].
- **Faltan categorías de 2023 que sí se podían leer.** Relojes (WhatsApp), tabletas (Concepts), Chromebook (FlipaClip), Google TV (Max) y carros (Prime Video) [V]. Y la lista hispana sí tiene multidispositivo: Spotify [V]; el informe puso [NV].
- **Una explicación de método es falsa.** Dice que las demás categorías «se cargan después con JavaScript». Con Chromium real no se carga nada más: esas categorías no están en esa página [V].
- **La tabla de «moda de este año» falla con la regla del propio informe** (3 años o más = dura). La IA sale los tres años. Las categorías por aparato, también. El castigo de Focus Friend es el de Forest (2014). La racha de Disciplined ganó en 2024 y es vieja.
- **Expressive no «sigue en alfa» para todos.** En relojes es estable desde el 27 de agosto de 2025. En teléfonos, la librería sigue en alfa, pero Google ya sacó de «experimental» botones, menús y FAB [V].
- **La idea 4 choca con el spec.** «Aquí no hay números rojos» sería falso: el spec usa rojo cuando el pago no cubre los mínimos o los intereses [V].
- **Partiful sí pide cuenta.** Liga a tu identidad el teléfono, el nombre y un ID [V]. «Entrar con un enlace» vale; «sin cuenta», no.
- **«Google premia lo simple y cálido»** vale para EE. UU. Las mejores apps de la lista que ve Costa Rica fueron TREBEL, HBO Max y Adobe Firefly [V].
- Citas, calificaciones y descargas: calzan [V]. Reglas del informe (voseo, citas cortas, sin imágenes de terceros): se cumplen.

---

## Afirmación por afirmación

| # | Afirmación del informe | Veredicto | Evidencia |
|---|---|---|---|
| 1 | 2025, EE. UU.: Focus Friend (mejor app y crecimiento personal), Luminar, Edits, Wiser | Confirmada | `editorial?id=mc_apps_cmp_bestof2025_fcp`, `hl=en_US&gl=US` [V]. Son las 5 categorías de la página. |
| 2 | 2025, lista hispana (CR, MX, CO, AR): Firefly, Luminar, Edits, Fit Path, Runna, Pingo AI | Confirmada | Las mismas 6 en los cuatro países [V]. |
| 3 | 2025, Brasil: Firefly, Luminar, Edits, Fit Path, Runna, OnSkin | Confirmada | En español y en portugués [V]. |
| 4 | 2025, EE. UU.: Hidden Gem Pingo AI, Familias ABCmouse 2, Relojes SleepisolBio, Pantallas grandes Goodnotes, XR Calm, Carros SoundCloud [R] | No pude verificar | No están en la página, tampoco con Chromium. Buscador sin cupo. Siguen [R]. |
| 5 | «El resto (familias, relojes…) se carga después con JavaScript» | **Refutada** | Abrí la página con Chromium (perfil de escritorio y de Android) y bajé hasta el fondo. EE. UU. 2025: 5 categorías. EE. UU. 2024 y CR 2025: 6. No hubo llamadas extra de datos [V]. Esas categorías no están en la página web; vienen de otra parte (blog de Google, bloqueado). |
| 6 | 2024, EE. UU.: Partiful, HBO Max, Mila, UpStudy, MacroFactor, Timeleft | Confirmada | [V]. |
| 7 | 2024, lista hispana y Brasil: HBO Max (mejor app y multidispositivo), Adobe Express, Disciplined, Flo, UpStudy, Baby Daybook; Brasil con +SBT | Confirmada | [V]. Detalle: la app premiada se llama «Adobe Express: IA Foto, Video». |
| 8 | 2023, EE. UU.: Imprint, ChatGPT (Users' Choice), Voidpet (mención Imprint), Character AI, Artifact (mención ReciMe), Aware (mención Stippl), PAW Patrol Academy, AWorld, Spotify | Confirmada | Página general y páginas de categoría [V]. |
| 9 | 2023, EE. UU.: «Bumble For Friends [V, texto]» | Confirmada a medias | La página dice «Bumble as a dating app, but this standalone creation…». El nombre «Bumble For Friends» no sale [V texto · I nombre]. |
| 10 | 2023, lista hispana: TREBEL (tarjeta solo en MX; en CR solo el texto), Reelsy, Mind Notes, TREBEL en día a día, Almaya, AWorld; «Más elegida por usuarios» solo en MX | Confirmada | [V]. |
| 11 | 2023, lista hispana: «Multidispositivo [NV]» | **Refutada** (se podía verificar) | La página de CR muestra Spotify (multidispositivo), WhatsApp (relojes), Concepts (tabletas) y FlipaClip (Chromebook) [V]. |
| 12 | Tabla 2023 sin relojes, tabletas, Chromebook, TV ni carros | **Omisión** | EE. UU.: WhatsApp, Concepts, FlipaClip, Max (hoy «HBO Max») y Prime Video, con menciones [V]. Las páginas `mc_bo23_apps_watches_fcp`, `_tablets_`, `_chromebooks_`, `_GoogleTV_`, `_cars_` responden. |
| 13 | 2023, Brasil: ChatGPT, Reelsy, Desrotulando, Remodel AI, texto de TREBEL; «en portugués podría ser otra [NV]» | Confirmada; la duda se resuelve | En portugués sale igual: texto de TREBEL, ChatGPT «Vencedor do Voto Popular», Reelsy, Desrotulando, Remodel AI [V]. |
| 14 | «Google premia lo simple y cálido, no lo vistoso» (Lo esencial) | **Refutada en parte** | Vale para EE. UU. y para el lema de 2024, que la página de CR también trae: «celebramos la simplicidad» [V]. Pero las mejores apps de la lista que ve CR fueron TREBEL (2023), HBO Max (2024) y Adobe Firefly (2025); a Firefly la presentan como «un potente paquete de herramientas de IA» [V]. |
| 15 | «Simpleza como premio explícito. Google lo escribe en 2024 y 2025» | Confirmada a medias | 2024: es el tema del año [V]. 2025: «simple» sale solo en la nota de Focus Friend, en EE. UU. La introducción de 2025 habla de «gold standard», no de simpleza [V]. |
| 16 | «Ninguna app de finanzas ganó» en lo visible | Confirmada | Tampoco en las categorías de aparatos de 2023 [V]. Faltó un dato: la categoría «Best Apps for Good» de 2023 nombraba «improving financial literacy» como uno de sus fines; en CR, «desarrollar conocimientos de finanzas» [V]. Ganó AWorld. |
| 17 | «Google dice que las elige "an editorial council"» | Confirmada | Introducción 2025 [V]. |
| 18 | Citas de Google sobre Focus Friend, Voidpet, Partiful e Imprint | Confirmada | Textuales [V]. Detalle: la nota de Partiful destaca también su «Party Genie» para hacer invitaciones [V]; si es IA, no lo verifiqué [NV]. |
| 19 | Números de fichas. Play: Focus Friend 4,9 / 11,3 mil / 1M+; MacroFactor 4,8 / 17,1 mil / 1M+; Runna 4,6 / 34 mil / 1M+; Flo 4,7 / 5,13 M / 100M+; Voidpet 4,5 / 15,6 mil / 500K+; Disciplined 4,3 / 11,6 mil / 500K+. App Store: Focus Friend 4,8 / 8,3 mil, Editors' Choice; Partiful 5,0 / 263 mil, Editors' Choice, #5 Estilo de vida; MacroFactor 4,8 / 23 mil; Runna 4,8 / 35 mil, Editors' Choice; Imprint 4,8 / 57 mil, Editors' Choice | Confirmada | [V], 6 oct 2026. Única diferencia: Imprint hoy está #6 en Educación, no #4. El puesto cambia cada día. |
| 20 | Las 5 fichas de la App Store sin etiqueta de accesibilidad | Confirmada | «The developer has not yet indicated…» en las 5 [V]. |
| 21 | Citas de fichas: MacroFactor (sin rojos, «regardless of how close…», «cuts through the noise…», USD 11,99), Runna («will continuously update»), Flo («privacy-first design», «Anonymous Mode», más de 70 síntomas), Disciplined (tres frases sobre la racha), Partiful («guests don't need the app!»), Focus Friend («really really sad», Live Activity, reseña del 15/09/2025 con «So what now?», respuesta del equipo con la sala nueva), Imprint (dos frases) | Confirmada | Textuales [V]. Detalle: la frase de Runna está en Play, no en la App Store. Y lo de Disciplined es la ficha de hoy, no necesariamente la que vio Google en 2024 [I]. |
| 22 | MacroFactor: «anotás comida en una línea de tiempo [V]» | Confirmada a medias | La ficha dice que no te encierra en un número fijo de comidas. Lo de anotar «por hora del día» sale de una reseña [V]. La palabra «timeline» no aparece. |
| 23 | «Entrar con un enlace, sin cuenta. Partiful» (3.2 y sección 5) | **Refutada en parte** | Sin instalar, sí [V]. Sin cuenta, no: la etiqueta de privacidad de la App Store dice «Data Linked to You» con número de teléfono, nombre e ID de usuario [V]. Wikipedia: para confirmar asistencia hay que verificar el teléfono [secundaria]. |
| 24 | Flo: círculo central con la cifra; «la cuenta regresiva en el centro lleva años» | No pude verificar | Todo [R]. Nadie vio una captura; las imágenes de las tiendas están bloqueadas. Aun así, la tabla resumen y la sección 5 lo ponen como patrón firme, «desde 2015». 2015 es el año de la app, no del círculo. |
| 25 | Flo: la FTC la acusó «en 2020»; arreglo de USD 56 millones | Confirmada contra Wikipedia, no contra primaria | Wikipedia dice 2020 y 56 millones entre Flo y Google [secundaria]. ftc.gov bloqueado. De memoria, el acuerdo con la FTC se anunció en enero de 2021 [NV]. |
| 26 | Flo desde 2015; Anonymous Mode en 2022 | Confirmada (secundaria) | Wikipedia: cofundada en 2015; Anonymous Mode en septiembre de 2022. |
| 27 | Partiful: finalista Cultural Impact 2024, fundada en 2019, apps en 2024. Focus Friend: julio 2025 | Confirmada (secundaria) | Wikipedia [secundaria]. La página de Apple de 2024 no se puede abrir (lo mismo vio el escéptico de Apple). |
| 28 | Voidpet: «el diario de salud mental con IA es tendencia [I]» | Sin base | La ficha de Voidpet no menciona IA [V]. La frase habla de otra cosa. |
| 29 | Disciplined: «el spec prohíbe rachas que se rompen, con evidencia de daño (H9)» | Exagerada | Lo de prohibir es cierto: el spec dice «No entra: … rachas que se rompen» [V]. Pero en `3-enganche.md`, H9 está marcada «Plausible», con todas las copias bloqueadas y solo resúmenes [V]. Es evidencia plausible, no probada. |
| 30 | Compose Material 3: estable 1.4.0 del 24 sep 2025; la beta01 (30 jul 2025) quitó «All public APIs tagged with ExperimentalMaterial3ExpressiveApi»; alfa29 el 23 sep 2026; en mayo 2026 revirtieron formas e indicador de carga | Confirmada | Notas de versión [V]. |
| 31 | «Para quien no es Google, Expressive sigue en alfa 16 meses después» | **Refutada en parte** | En esa misma versión de mayo 2026 (alfa19), Google promovió a estable los botones, los menús, el FAB y los toggle buttons de Expressive [V]. En relojes, Wear Compose Material 3 1.5.0 es estable desde el 27 ago 2025 y «supports the new Material 3 Expressive design system» [V]. La página de Compose remite a esa librería para Expressive en relojes [V]. Lo cierto: en teléfonos no hay versión estable de la librería con Expressive. |
| 32 | Material Web «in maintenance mode»; hoja de ruta revisada el 31 jul 2026; «There is no current work planned for new features» | Confirmada | README y `docs/roadmap.md` [V]. |
| 33 | Seis resortes; estándar «for utilitarian UI elements and recurring interactions», expresivo «for prominent UI elements and hero interactions»; amortiguación 0,9 contra 0,6; «a background's alpha shouldn't bounce» | Confirmada | `MotionScheme.kt` y tokens de AndroidX [V]. Detalle: la frase del alfa viene de `Motion.md` de Material Components, no del código de AndroidX. |
| 34 | «Google mismo limita el rebote a los momentos grandes y deja quieto lo de todos los días»; «Lo dicen igual Google y Apple» | Confirmada a medias | Lo estándar de Google no queda quieto: se mueve con resorte, con amortiguación 0,9. Se pasa un 0,15 %, que no se ve; el expresivo rápido (0,6) se pasa un 9,5 % [V código · I cálculo]. Apple es más estricta: «generally avoid adding motion to UI interactions that occur frequently» [V HIG]. Van en la misma dirección, pero no dicen lo mismo. |
| 35 | 35 formas que se transforman | Confirmada | `MaterialShapes.kt`: 35 [V]. |
| 36 | «Los pasos 20, 32 y 48 llevan nombre de "aumentado"» | **Refutada en parte** | 20 es `LargeIncreased` y 32 es `ExtraLargeIncreased`; 48 se llama `ExtraExtraLarge` [V `Shape.md`]. |
| 37 | Escala «Emphasized» y su cita | Confirmada | `Typography.md` [V]. |
| 38 | developer.android.com: «an expansion of Material Design 3, including research-backed updates…», actualizado el 1 oct 2026 | Confirmada | [V]. |
| 39 | MDN: `linear()` desde iOS 17.2; `startViewTransition` desde iOS 18; `prefers-reduced-motion` desde iOS 10.3; `corner-shape` no existe en Safari de iPhone | Confirmada | browser-compat-data 8.1.4, del 1 oct 2026 [V]. |
| 40 | Código de Homecoming: tarrito con `cubic-bezier(.2,.9,.3,1.4)`, 17 valores de `border-radius` (los 12 en px que lista), `startViewTransition` con respaldo, Georgia | Confirmada | `app/index.html` [V]. |
| 41 | «11 reglas `prefers-reduced-motion`»; «lo demás es suave» | Confirmada a medias | Son 11 lugares: 5 bloques `@media` en CSS y 6 chequeos `matchMedia` en JS [V]. Y no solo rebota el tarrito: el sticker que cae usa `cubic-bezier(.2,.9,.3,1.2)` [V]. Igual es un momento grande. |
| 42 | «Google dejó de hacer los Material Design Awards después de 2019 [R]» | No pude verificar | design.google bloqueado; buscador sin cupo. |
| 43 | «Users' Choice y Best for Good desaparecieron después de 2023» | Confirmada solo en lo visible | En 2024 y 2025 no salen en la página [V]. Si existieron en otra parte, no lo sé. |
| 44 | Moda de este año: «IA generativa como la estrella» | **Refutada como moda de este año** | 2023: categoría «Best with AI», ChatGPT como Users' Choice y una introducción que empieza «AI helped us create plans…» [V]. 2024: «Adobe Express: IA Foto, Video» en la lista hispana [V]. 2025: Firefly, Luminar, Pingo AI [V]. Son tres años; el propio informe lo llama «IA en ascenso» en la sección 2. |
| 45 | Moda de este año: «Categorías por aparato (XR, carros, relojes)» | **Refutada** | 2023 ya tenía multidispositivo, relojes, tabletas, Chromebook, TV y carros [V]; 2024, multidispositivo y relojes [V]. Es política de Google de hace tres años o más, no moda. |
| 46 | Moda de este año: «Personaje que se pone triste si fallás (Focus Friend)»; «El frijolito triste es de este año» | **Refutada** | Es el mismo castigo de Forest: «your cute little tree will wither» [V ficha de Forest en Play]. El informe mismo fecha Forest en 2014 [R]. El personaje es nuevo; el castigo tiene diez años. |
| 47 | Moda de este año: «Racha que duele "a propósito" (Disciplined)» | **Refutada** | Disciplined ganó en 2024, no en 2025–2026 [V]. Y la racha que castiga es vieja: el informe mismo cita a Duolingo. |
| 48 | Material: lo que sobrevivió a las cuatro caras incluye la «barra de abajo con pocas pestañas» | No pude verificar | De memoria, la barra de abajo entró a las guías de Material en 2016, no en 2014 [NV]. |
| 49 | Idea 4: «"Aquí no hay números rojos ni regaños", como principio escrito en el spec y quizá en la bienvenida» (y 3.3: «escribirlo como principio visible») | **Choca con el spec** | El spec dice: «Rojo solo para lo que bloquea o hace crecer la deuda: pago menor que los mínimos y pago que no cubre los intereses». Y también: «Deudas muestra la frase de faltante en rojo» [V `HOMECOMING-v7-SPEC.md`]. Prometer «no hay números rojos» sería falso. |
| 50 | «Es lo mismo que Homecoming ya decidió (faltante sin rojo, rachas que no se rompen)» | Confirmada a medias | El faltante del mes va en tinta y no hay racha que se rompa [V spec]. Pero el pago bajo los mínimos sí va en rojo [V spec]. MacroFactor no usa rojo nunca; Homecoming sí, cuando la deuda crece. |
| 51 | Imágenes: «No guardé ninguna»; «Las formas de Expressive solo las vi como nombres en el código» | Cumple la regla, pero había fuente visual | developer.android.com (guía de diseño de Wear) tiene dos videos de Google: `material3-expressive-showreel.mp4` (1 MB) y `principle-shape-morphing.mp4` (53 KB) [V]. Miré el segundo: un teclado de PIN en un reloj redondo. Al tocar el «1», el botón redondo se vuelve más cuadrado y más claro un instante, y después vuelve. Las capturas de las tiendas sí están bloqueadas [V]. |
| 52 | Reglas del informe: voseo, citas cortas, sin textos largos | Confirmada | Voseo en todo. La cita más larga tiene 19 palabras. No hay imágenes de terceros. |

---

## Lo que faltó

1. **Las categorías de aparatos de 2023**, en EE. UU. y en CR (filas 11 y 12). Y una que le toca a Wilmer: **WhatsApp ganó «Lo mejor para relojes» 2023**. Google destacó la «complication, which shows your number of unread messages right from your watch face» [V]. Wilmer pone WhatsApp como su modelo de «intuitivo». Lo que Google premió ahí es **un número a la vista sin abrir nada** [I]. Calza con la idea de Flo, y esta sí está verificada.
2. **La puerta de finanzas de Google en 2023.** «Best Apps for Good» buscaba apps para «improving financial literacy» [V]. Era la única categoría donde una app como Homecoming cabía por escrito. En 2024 y 2025 no aparece en la página [V].
3. **Editors' Choice de Google Play.** Es la señal editorial de Google de todo el año, aparte de los premios. Voidpet y Forest la llevan en su ficha [V]. El informe dice que no hay otro premio vigente, pero no la menciona.
4. **Expressive estable en relojes** desde agosto de 2025, y las promociones a estable dentro de la alfa de teléfonos (fila 31).
5. **Forest como castigo viejo** (fila 46). El informe usa Forest para decir que el mecanismo dura, pero no ve que el castigo también es de Forest.
6. **El dato de cuenta de Partiful** (fila 23). Cambia la lección: Partiful prueba que un enlace sin instalar funciona. No prueba que funcione sin cuenta.
7. **El rojo del spec** (filas 49 y 50). La comparación con MacroFactor tenía que marcar la diferencia.

---

## Correcciones concretas

Texto exacto del informe → texto propuesto.

1. **Lo esencial, punto 1.**
   «- **Google premia lo simple y cálido, no lo vistoso.** 2024: «celebrating the beauty of simplicity» [V]. 2025: Focus Friend, «the cute, simple, and essential app we all needed this year» [V]. 2023: Voidpet, por «game-like elements, vibrant colors, and simple language» [V].»
   → «- **En EE. UU., Google premió lo simple y cálido.** 2024: «celebrating the beauty of simplicity» [V]; la página de CR dice lo mismo: «celebramos la simplicidad» [V]. 2025: Focus Friend, «the cute, simple, and essential app we all needed this year» [V, solo EE. UU.]. 2023: Voidpet [V]. **Pero la mejor app de la lista que ve Costa Rica fue TREBEL (2023), HBO Max (2024) y Adobe Firefly (2025)** [V]: nada de eso es simple y cálido.»

2. **Lo esencial, punto 5.**
   «Es lo mismo que Homecoming ya decidió (faltante sin rojo, rachas que no se rompen), dicho como principio en la ficha.»
   → «Se parece a lo que Homecoming ya decidió (faltante del mes en tinta, sin racha que se rompa). Una diferencia: Homecoming sí usa rojo cuando el pago no cubre los mínimos o los intereses (spec) [V].»

3. **Lo esencial, punto 7.**
   «Y en Android, la versión estable de Compose (1.4.0) **quitó** las APIs Expressive; siguen en alfa 16 meses después [V].»
   → «En teléfonos Android, la versión estable de Compose (1.4.0) **quitó** las APIs Expressive. La 1.5 sigue en alfa, aunque en mayo de 2026 Google ya sacó de «experimental» los botones, los menús y el FAB [V]. En relojes sí hay versión estable con Expressive desde el 27 ago 2025 [V].»

4. **Lo esencial, punto 8.**
   «Lo dicen igual Google y Apple [V los dos].»
   → «Google y Apple van en la misma dirección; Apple es más estricta: evitar movimiento en lo frecuente [V los dos].»

5. **Sección 1, límite.**
   «- **Límite importante:** esas páginas traen escritas solo las primeras 5 o 6 categorías. El resto (familias, relojes, tabletas, TV, carros, XR) se carga después con JavaScript. Para esas usé el buscador [R].»
   → «- **Límite importante:** las páginas de 2024 y 2025 muestran solo 5 o 6 categorías, y no se carga nada más: un escéptico lo comprobó con Chromium bajando toda la página [V]. Las otras (familias, relojes, tabletas, TV, carros, XR) no están en esa página; salen del buscador [R]. En 2023 sí hay páginas propias para relojes, tabletas, Chromebook, TV y carros [V].»

6. **Tabla 2023, fila de diversión.**
   «| Divertirse / Fun | Bumble For Friends [V, texto] | Reelsy [V] | Reelsy [V] |»
   → «| Divertirse / Fun | Bumble, su app aparte para hacer amistades [V texto; el nombre exacto no sale: I] (mención: Reelsy) | Reelsy [V] | Reelsy [V] |»

7. **Tabla 2023, multidispositivo y filas que faltan.**
   «| Multidispositivo | Spotify [V] | [NV] | [NV] |»
   → «| Multidispositivo | Spotify [V] | Spotify [V] | [NV] |
   | Relojes | WhatsApp [V] | WhatsApp [V] | [NV] |
   | Tabletas | Concepts [V] | Concepts [V] | [NV] |
   | Chromebook | FlipaClip [V] | FlipaClip [V] | [NV] |
   | Google TV | Max (hoy «HBO Max») [V] | no aparece | [NV] |
   | Carros | Prime Video [V] | no aparece | [NV] |»

8. **Sección 2, punto 1.**
   «1. **Simpleza como premio explícito.** Google lo escribe en 2024 y 2025 [V].»
   → «1. **Simpleza como premio explícito en 2024** [V], en EE. UU. y en CR. En 2025, «simple» sale solo en la nota de Focus Friend (EE. UU.); la introducción de 2025 habla de «gold standard» [V].»

9. **Sección 2, punto 3.** Agregar al final:
   «En 2023, «Best Apps for Good» buscaba apps para «improving financial literacy» (en CR, «desarrollar conocimientos de finanzas») [V]. Ganó AWorld. Esa categoría no aparece en 2024 ni en 2025 [V lo visible].»

10. **Sección 2, punto 4.**
    «cerca de la mitad de las categorías de 2025 [I, contando lo V y lo R].»
    → «cerca de la mitad de las categorías de 2025 [I, contando lo V y lo R], y 6 de 15 en 2023 [V].»

11. **3.1, ¿Dura o moda?**
    «El frijolito triste es de este año.»
    → «El frijolito es de este año; el castigo no: en Forest, «your cute little tree will wither» [V ficha · R año 2014].»

12. **3.2, ¿Dura o moda?**
    ««Entrar con un enlace, sin cuenta» dura (es la web) [I].»
    → ««Entrar con un enlace, sin instalar» dura (es la web) [I]. Ojo: Partiful sí pide cuenta; liga a tu identidad el teléfono, el nombre y un ID [V etiqueta de privacidad, App Store].»

13. **3.3, ¿Le sirve a Homecoming?**
    «Lo nuevo: **escribirlo como principio visible** («aquí no hay números rojos ni regaños»)»
    → «Lo nuevo: **escribirlo como principio visible** («el rojo solo aparece cuando la deuda crece; nunca para regañar»), que calza con lo que ya dice el spec»

14. **3.5, ¿Dura o moda?**
    «Dura: la cuenta regresiva en el centro lleva años [R].»
    → «Probablemente dura, pero no lo vi: no hay captura, y no sé desde cuándo Flo muestra el círculo [R].»

15. **3.6, premio y uso.**
    «#4 en Educación [V]»
    → «#6 en Educación el 6 oct 2026; el puesto cambia cada día [V]»

16. **3.7, ¿Dura o moda?**
    «el diario de salud mental con IA es tendencia [I].»
    → «el diario de emociones con premio visible dura [I]; Voidpet no usa IA según su ficha [V].»

17. **3.8, ¿Le sirve a Homecoming?**
    «El spec prohíbe rachas que se rompen, con evidencia de daño (`2026-09-28/3-enganche.md`, H9).»
    → «El spec prohíbe rachas que se rompen. La evidencia de daño es plausible, leída solo en resúmenes (H9, marcada «Plausible» en `2026-09-28/3-enganche.md`).»

18. **Tabla «Resumen de las ocho», fila de Flo.**
    «| Una cifra que contesta la pregunta | Flo | 2015 | Dura | Sí |»
    → «| Una cifra que contesta la pregunta | Flo [R, sin captura]; WhatsApp en relojes 2023 [V] | app de 2015; el círculo, sin fecha | Dura [R] | Sí |»

19. **4.2, formas.**
    «Los pasos 20, 32 y 48 llevan nombre de «aumentado» [V]»
    → «Los pasos 20 y 32 llevan nombre de «aumentado» (`LargeIncreased`, `ExtraLargeIncreased`); el de 48 se llama «extra extra grande» [V]»

20. **4.4, Android.**
    «**Para quien no es Google, Expressive sigue en alfa 16 meses después** [I con base en V].»
    → «**En teléfonos, la librería con Expressive sigue en alfa; en relojes es estable desde el 27 ago 2025** [V]. Dentro de la alfa, botones, menús y FAB ya salieron de «experimental» (mayo 2026) [V].»

21. **4.5, dinámico.**
    «Pero Google mismo limita el rebote a los momentos grandes y deja quieto lo de todos los días [V].»
    → «Google limita el rebote visible a los momentos grandes. Lo de todos los días igual se mueve con resorte, pero casi sin rebote: se pasa un 0,15 % [V código · I cálculo].»

22. **4.6, tabla.**
    «**Sí**: el tarrito lleno rebota (`cubic-bezier(.2,.9,.3,1.4)`); lo demás es suave [V código]»
    → «**Sí**: rebotan el tarrito lleno (`cubic-bezier(.2,.9,.3,1.4)`) y el sticker que cae (`…1.2`); lo demás es suave [V código]»
    y
    «**Sí**: 11 reglas `prefers-reduced-motion`»
    → «**Sí**: `prefers-reduced-motion` en 11 lugares (5 bloques CSS y 6 chequeos en JS)»

23. **Sección 5, dura, punto 4.**
    «4. **Una cifra que contesta la pregunta de entrada.** Flo, desde 2015 [R].»
    → «4. **Una cifra que contesta la pregunta de entrada.** WhatsApp en el reloj, con los mensajes sin leer en la carátula (premio 2023) [V]; Flo [R, sin captura].»

24. **Sección 5, dura, punto 8.**
    «8. **Entrar con un enlace, sin cuenta.** Partiful [V], y la web misma.»
    → «8. **Entrar con un enlace, sin instalar.** Partiful [V], y la web misma. (Partiful sí pide cuenta con teléfono [V].)»

25. **Sección 5, moda.** Cambiar la lista completa:
    «1. **IA generativa como la estrella** … 5. **Categorías por aparato** (XR, carros, relojes) [V]: es Google empujando su hardware.»
    → «**Moda de este año (2025–2026):** formas que se transforman, barras onduladas y botones que se estiran (Material 3 Expressive) [V código]; estables en relojes, en alfa en teléfonos, sin versión web [V].
    **Duran, pero no sirven a Homecoming:** IA como estrella (2023–2025) [V]; categorías por aparato (2023–2025) [V]; personaje o árbol que sufre si fallás (Forest 2014 [R] → Focus Friend 2025 [V]); racha que duele a propósito (Duolingo [R], Disciplined 2024 [V]).»

26. **Sección 6, idea 4.**
    «4. **«Aquí no hay números rojos ni regaños», como principio escrito en el spec y quizá en la bienvenida** [I]. MacroFactor lo pone en su ficha.»
    → «4. **«El rojo solo aparece cuando la deuda crece; nunca para regañar»**, como principio visible, quizá en la bienvenida [I]. El spec ya lo dice («Rojo solo para lo que bloquea o hace crecer la deuda»); MacroFactor pone su versión en la ficha.»

27. **Imágenes.**
    «Las formas de Expressive solo las vi como nombres en el código.»
    → «Las formas de Expressive las vi como nombres en el código. Google tiene un video corto en developer.android.com (guía de diseño de Wear, `principle-shape-morphing.mp4`): al tocar el «1» de un teclado de reloj, el botón redondo se vuelve más cuadrado y más claro un instante [V].»

28. **Lo que no sé, Brasil.**
    «- La lista de Brasil la leí con interfaz en español. En 2023 mostró el texto de TREBEL, el mismo de la lista hispana; en portugués podría ser otra [NV].»
    → «- La lista de Brasil en portugués sale igual que en español (texto de TREBEL, ChatGPT, Reelsy, Desrotulando, Remodel AI) [V, escéptico].»

29. **4.1, premios de Google.**
    «No hay un premio de diseño de Google vigente fuera de «Lo mejor de Google Play».»
    → «No hay un premio de diseño de Google vigente fuera de «Lo mejor de Google Play». Lo más cercano durante el año es la insignia Editors' Choice de Play (la llevan Voidpet y Forest) [V].»

30. **3.5, privacidad de Flo.**
    «Pero la FTC la acusó en 2020»
    → «Pero la FTC la acusó (Wikipedia dice 2020; el acuerdo se anunció, según recuerdo, en enero de 2021 [NV])»

---

## Imágenes del informe

El informe no guardó imágenes. Cumple la regla. Las capturas de Play (`play-lh.googleusercontent.com`) y de la App Store (`is1-ssl.mzstatic.com`) están bloqueadas: lo comprobé [V]. Yo tampoco guardé ninguna: el cuadro del video de Wear lo describí con palabras.

---

## Fuentes evaluadas

| Fuente | Qué es · quién la publica | Sesgo o interés | ¿Primaria? | ¿La abrí? |
|---|---|---|---|---|
| play.google.com, «Lo mejor de» 2023, 2024 y 2025 (`mc_bestof2023_apps_fcp`, `mc_bestof2024_apps_fcp`, `mc_apps_cmp_bestof2025_fcp`), seis países | Listas oficiales de Google Play | Google elige y empuja sus aparatos | Sí | Sí, con curl y con Chromium |
| play.google.com, 13 páginas de categoría 2023 (`mc_bo23_apps_*`, `mc_bestof2023_apps_multidevice_fcp`), EE. UU. y CR | Ganador, menciones y notas de los editores | Igual | Sí | Sí |
| Fichas de Google Play de 8 apps (Focus Friend, MacroFactor, Runna, Flo, Voidpet, Disciplined, Imprint, Partiful) y de Forest | Texto del desarrollador, nota, descargas, insignias | Marketing; la nota cambia por país y por día | Sí | Sí |
| Fichas de la App Store de EE. UU. de 5 apps | Nota, Editors' Choice, puesto, accesibilidad, privacidad, reseñas | Marketing; etiquetas que el desarrollador declara solo | Sí | Sí |
| developer.android.com: notas de versión de Compose Material 3 y de Wear Compose | Registro técnico de Google | Bajo | Sí | Sí |
| developer.android.com: «Material Design 3 in Compose» y guía de diseño de Wear (con dos videos) | Guías oficiales | Promueven Material | Sí | Sí; vi cuadros del video corto |
| AndroidX en raw.githubusercontent.com (`MotionScheme.kt`, tokens de movimiento, `MaterialShapes.kt`) | Código fuente de Google | Ninguno: es lo que corre | Sí | Sí |
| Material Components Android (`Motion.md`, `Typography.md`, `Shape.md`) y Material Web (README, roadmap) | Documentación oficial | Promueven Material; la de Web admite que está parada | Sí | Sí |
| Apple HIG, Motion y Materials (JSON de developer.apple.com) | Guía oficial de Apple | Empuja lo suyo | Sí | Sí |
| MDN browser-compat-data 8.1.4 (npm) | Datos de compatibilidad, Mozilla y comunidad | Bajo; a veces atrasado | Casi primaria | Sí |
| Wikipedia: Flo, Partiful, Hank Green | Enciclopedia | Secundaria; puede tener errores | No | Sí (API); Material Design y Runna dieron 429 |
| `HOMECOMING-v7-SPEC.md`, `3-enganche.md`, `capturas-wilmer/D-interfaz.md`, `app/index.html` | Documentos y código del proyecto | Ninguno | Sí | Sí, solo lectura |

---

## Hosts bloqueados

- `itunes.apple.com` (API de búsqueda; usé la búsqueda web de apps.apple.com, que sí responde)
- `dl.google.com` (y `maven.google.com`, que redirige ahí): no pude ver qué versión de Material Components para Android es estable
- `www.ftc.gov`
- `play-lh.googleusercontent.com`, `is1-ssl.mzstatic.com` (imágenes de las tiendas)
- `m3.material.io`, `blog.google`, `design.google`
- `www.red-dot.org`, `ifdesign.com`, `www.webbyawards.com`
- `www.google.com`, `android.clients.google.com` (los pidió Chromium al abrir Play; 403 del proxy)
- API de GitHub para `material-components/material-components-android`: «GitHub access to this repository is not enabled for this session». No es un bloqueo de host, pero no entré.
- No es bloqueo: el buscador llegó a su tope de la sesión (200 de 200) y no pude buscar nada.

---

## Lo que no sé

- Las categorías de 2025 y 2024 que no están en la página (familias, XR, carros, pantallas grandes, relojes en EE. UU.). Siguen [R].
- Si Material Components para Android (vistas) ya tiene Expressive en versión estable. Su documentación dice que los resortes están «in version `1.13.0` or later» [V], pero no pude ver si la 1.13 es estable (dl.google.com bloqueado).
- La fecha exacta de la acusación de la FTC contra Flo (2020 o enero de 2021).
- Cómo se ven de verdad Flo, MacroFactor, Runna o Focus Friend. Yo tampoco vi capturas.
- Si Artifact (2023) sigue existiendo. De memoria, cerró en 2024 [NV].
- **No comprobado en iPhone:** nada de esto se probó en un teléfono.

---

## Cómo llegué aquí

- **Supuestos.** Que las páginas de Play que bajé hoy muestran lo mismo que cuando se publicaron. Los nombres de las apps sí pueden cambiar con el tiempo; por ejemplo, «Max» hoy se llama «HBO Max». Que «moda» y «dura» se juzgan con la regla que puso el propio informe: 3 años o más.
- **Lo que pesé más.** Lo que se puede leer directo: las páginas de Play, las notas de versión, el código y el spec. El rendering con Chromium pesó mucho: es lo único que prueba que la página no esconde más categorías.
- **Cambio en el entorno.** Para que Chromium abriera las páginas, instalé `libnss3-tools` y agregué el certificado del proxy (`/root/.ccr/agent-proxy-ca.crt`) al almacén del navegador (`/root/.pki/nssdb`). El README del proxy dice que ese almacén ya venía listo, pero estaba vacío. No desactivé ninguna verificación. No toqué `app/`, `pruebas/`, `servidor/` ni el spec, y no hice git.
- **Dudas.** La fecha de la FTC la digo de memoria. Lo de «Bumble For Friends» seguro es correcto en la realidad, pero la página no lo dice.
- **Sesgos.** Como escéptico, busqué errores, y eso puede hacer que pese más lo que falla que lo que acierta. Por eso lo digo claro: las listas y las citas del informe están bien. Lo débil es la clasificación entre «dura» y «moda», y dos ideas que chocan con el spec o con la realidad: «sin rojos» y Partiful «sin cuenta». También me pudo influir el escéptico de Apple, que encontró el mismo tipo de error en la tabla de modas. Lo revisé fila por fila con datos de Google, no por analogía.
