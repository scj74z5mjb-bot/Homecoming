# F1 · Bienvenida y más arte: informe final con las correcciones del escéptico

> **Nota del informe**
> - **Fecha:** 2026-10-07.
> - **Sale de:** las notas del investigador de F1 (`docs/investigacion/2026-10-05/finerd/research_notes/Bienvenida arte compañero y hojas/bienvenida-y-arte.md`: 7 secciones y 18 capturas `f1-*.jpg`), el encargo de Wilmer (`encargo.md`) y los cruces entre frentes (`cruces.md`).
> - **Lo revisó un escéptico** (`escepticos/F1-bienvenida.md`). Revisó 19 hallazgos: 2 falsos, 10 con matices y 7 que se sostienen. Corregí los 12 que cambian el texto; los 7 restantes ganan un dato o una marca. Apliqué además sus 6 problemas del camino y los prompts (sección 5) y 9 de sus 10 puntos de «lo que falta» (el décimo confirma la encuesta tica).
> - **Falso, tachado en el texto:** la opción A «casa grande» (la casa dibujada mide 1,92:1; a 390 px de ancho da 203 px de alto, 24 % de la pantalla, no 335 px ni 40 %) y «el service worker ya resuelve las aperturas siguientes» (va primero a la red).
> - **Carga, con matices:** el primer pintado de ~0,26 s vale solo en Chromium (en WebKit de Linux la pantalla queda en blanco 3,4 s o 19 s); la casa previa tiene que medir igual que la real o el LCP no mejora; el arte es el 92 % del archivo, no «3,6 de 5,3 MB»; las medidas son de la v7.51, no de la v7.57.
> - **Identidad:** la ley 10.693 declara símbolo a la casa de adobe y bahareque; la de Homecoming es de cemento y techo de lámina. ~~Solo calza el corredor~~ [verificado 7 oct: ni el corredor calza; el articulado de la ley no describe la casa], y el «respaldo institucional» baja a «misma familia cultural».
> - **Prompts del camino:** no siguen las convenciones del repo (español, fondo de papel, sin sombra, una escena); «dos versiones idénticas» no salen idénticas; el candidato 1 no es nuevo y no reusa la casa aprobada. No se usan tal cual.
> - **Conteos:** son 8 de 10 titulares con 4–8 palabras, no 9. Las palabras de la bienvenida de hoy (47 en las notas, 53 según el escéptico) quedan sin resolver.
> - **Con la app nativa** (decisión de Wilmer): la sección 3 entera se lee como «hoy, en la PWA». En nativo el arte puede ir dentro del paquete y la carga de 5 MB se achica [I]. Lo demás (arte, prompts, paleta, hojas) sigue; animación y stack los cubre F7.
> - **El tarrito es personaje de marca, no el centro** (decisión de Wilmer): la opción C y la idea 4 pierden peso como «compañero dentro de la app». El detalle va en F6.
> - **No comprobado en iPhone,** Safari de iOS, el visor web donde se publique este informe, Netlify real ni 4G real. Las cargas son emulación en Chromium y en WebKit de Playwright para Linux (que no es Safari de iOS). Las capturas son de fichas de tienda, no de la primera pantalla real de ninguna app.
> - **Cómo leer las correcciones:** `~~así~~` es lo que el escéptico dio por falso, con «[corregido: …]» al lado. Lo que se sostiene con matices está reescrito con el matiz. Nada se borró en silencio.

*Verificado el 7 oct con fuentes que Wilmer abrió (`verificacion/VB-leyes-marcas.md`): 8 cambios (5 suben, 3 bajan o son falsas).*

*Verificado el 7 oct con fuentes que Wilmer abrió (`verificacion/VC-prensa-redes.md`): 11 cambios (3 suben, 2 bajan o son falsas, 6 precisan sin cambiar de marca).*

*Verificado el 7 oct con fuentes que Wilmer abrió (`verificacion/VE-tiendas.md`): 1 cambio (1 sube, 0 bajan o son falsas).*

*Verificado el 7 oct con fuentes que Wilmer abrió (`verificacion/VF-cultura-leyes.md`): 9 cambios (3 suben, 1 baja o es falsa, 5 precisan sin cambiar de marca).*

*Verificado el 7 oct con fuentes que Wilmer abrió (`verificacion/VG-arte-diseno.md`): 6 cambios (2 suben, 1 baja o es falsa, 3 precisan sin cambiar de marca).*

**Marcas.** [V] fuente primaria que abrí. [V*] abierta con WebFetch: resumen de un modelo con citas, no leí la página entera. [R] solo resumen del buscador, sin abrir. [I] inferencia. [NV] no verificado. «Medido» = lo medí en este entorno. Los porcentajes de área de arte son a ojo. Una marca con «escéptico» (por ejemplo [V escéptico]) es del segundo revisor. Las citas de los premios ADA bajan de [V] a [V*]: el escéptico las releyó con WebFetch, no con la fuente primaria.

**Límite grande.** Los sitios que desarman la *primera pantalla real* de las apps (screensdesign, Appcues, Lazyweb, Substack) están bloqueados; el escéptico tampoco pudo abrir Mobbin. Lo que vi son **capturas de la ficha de la tienda**: publicidad, no la bienvenida de dentro. Ninguna bienvenida real quedó verificada. Las 18 capturas están en `docs/investigacion/2026-10-07/bienvenida-arte/imagenes/` (prefijo `f1-`; tabla al final). No repito `vanguardia/7-ilustracion-identidad.md`; construyo encima.

**Versión medida.** `app/index.html` es la **v7.51** (`sw.js` dice `homecoming-v7.51`). Las maquetas de la investigación anterior son la v7.57. Las cifras de peso y de carga de este informe son de la v7.51 salvo que diga otra cosa.

---

## Qué cambia con la app nativa

Wilmer, después de lanzar los frentes: «recuerda que esto se va a volver un app nativo entonces no pensemos solo en web app». Este informe lo aplica así. F7 es la referencia para el stack, las superficies y la animación; **no leí F7** y no decido acá.

- **Se lee como «hoy, en la PWA»:** toda la sección 3 (archivo único de 5,3 MB, primera apertura, primer pintado, caché HTTP, service worker, costo de actualizar, iPhone instalada). También la frase de Apple «Don't let large downloads hinder onboarding»: en Apple trata de incluir el contenido en el paquete para no esperar descargas, que en una PWA es justo lo que no se puede [V escéptico].
- **Qué cambia en nativo [I]:** el arte puede ir dentro del paquete que baja la tienda. Entonces no hay «primera apertura por red» ni service worker que revalide. El peso pasa a ser el tamaño de la descarga y el tiempo de decodificar las imágenes. Con la CPU emulada 6× más lenta, ni con red libre se cumple el LCP bueno de 2,5 s (no es un iPhone, pero es una señal): decodificar imágenes grandes en teléfonos lentos pesa también en nativo [I]. Si el stack nativo carga una interfaz web, depende de cómo se empaquete; eso lo define F7.
- **La recomendación de «sacar el arte del script»** vale mientras exista la PWA (la beta). Si el paso a nativo es pronto, deja de valer. Es una de las preguntas para Wilmer.
- **Qué sigue igual:** el arte lo dibuja el modelo de imagen y el código solo recorta (regla 8); la paleta; la noche con `herramientas/noche_nueva.py`; la casa de 1,92:1; el hueco de 96×72 px mientras no cambie la pantalla; el consejo de probar con 5 personas. Las hojas: la guía de Apple («una a la vez») se aplica directo en nativo [I].
- **Animación** (la puerta que se abre, la escena viva: ideas 2 y 5 de la sección 7): F7 cubre Lottie y Rive (según el encargo). No evalúo nada de eso acá.
- **El tarrito** (cruces, decisión 2). Wilmer: «el tarrito mi idea es poder usarlo en redes sociales en su momento o como una pequeña animación… no que todo gire alrededor de él, pero sí que cuando piensen en el compañero financiero, pueden pensar en él como loguito, o worst case scenario en vez del tarrito podemos también pensar en los chanchitos multicolores ticos». En F1 pierde peso la opción C y la idea 4 («un compañero que recibe») como estado de ánimo dentro de la app. Ganan peso redes, animación corta, ícono y distintividad: eso lo desarrolla F6. Wilmer mandó dos fotos de alcancías de barro amarillas con rojo y verde; no están en el repo y ningún agente las vio.

---

## 1. ¿Cómo usan el arte y cuántas palabras tienen las primeras pantallas de apps bien valoradas?

### Takeaway
En las capturas de tienda de apps bien valoradas (varias premiadas o finalistas de los Apple Design Awards), el arte (personaje o escena) ocupa ~35–65 % de la pantalla y el titular tiene 4–8 palabras. La casa de Homecoming ocupa ~18–22 %: por eso Wilmer siente que «le falta arte». Los bancos ticos que vi no usan arte dibujado.

**Matices del escéptico, aplicados al Takeaway:**
- Los 35–65 % son a ojo y mezclan **fotos** (Calm, Nubank con tarjetas, Harvee en 3D con aspecto de peluche) con **dibujos** (Finch, Gentler Streak, Headspace, Katha Room). Con el rectángulo de lo dibujado, a ojo, Finch da ~31 % y Gentler Streak ~48 % [I escéptico]. La dirección se sostiene; el umbral no es una norma.
- Lo de Homecoming se sostiene [V escéptico, medido en Chromium]: la imagen de la casa mide 340×255 px a 390 px de ancho (26 % de 390×844); lo dibujado mide 331×172 (17 %; 19 % si la altura útil es 763). Calza con 18–22 %.
- «Los bancos ticos que vi no usan arte dibujado» es cierto, pero ~~se apoya en cuatro bienvenidas~~ [corregido: se apoya en cuatro pantallas que no son bienvenidas; ver abajo].

### Cited Findings
- **Finch**: captura 1 con dos pájaros abrazados sobre pasto y nubes (~65 % a ojo en la nota original; ~31 % con el rectángulo de lo dibujado [I escéptico]) y titular de 4 palabras, «Self-care is better together» [V escéptico]. — [App Store](https://apps.apple.com/us/app/finch-self-care-pet/id1528595748), `imagenes/f1-finch-tienda-1.jpg`
- **Headspace** (ADA 2023, Social Impact): punto naranja grande con cara dormida (~45 %) y «Award Winning» (**2 palabras**, no entra en el rango 4–8 [V escéptico]). Apple elogia su «recognizable, comfortable illustration style» [V*]. — [App Store](https://apps.apple.com/us/app/headspace-meditation-sleep/id493145008), [ADA 2023](https://developer.apple.com/design/awards/2023/)
- **Duolingo** (ADA 2023, Delight and Fun): lista de cursos y un botón naranja de 5 palabras; las otras capturas, 2–4 palabras. — [App Store](https://apps.apple.com/us/app/duolingo-language-lessons/id570060128)
- **grug** (ADA 2026, Delight and Fun): un sol dibujado a mano y 4 líneas (~20 palabras en la nota; el escéptico contó ~21). Apple: «scribbled design… never takes itself too seriously»; «no login, no cloud syncing» [V*]. — [App Store](https://apps.apple.com/us/app/grug/id6751649802), [ADA 2026](https://developer.apple.com/design/awards/)
- **Katha Room** (finalista ADA 2026; es la captura **3**, no la 1): «a UI drawn from the Gond art form… bringing warmth to every screen»; «commitment to cultural representation». Arte local premiado (finalista) [V*]. Titulares de 4 y 7 palabras [V escéptico]. — [ADA 2026](https://developer.apple.com/design/awards/), [App Store](https://apps.apple.com/us/app/bedtime-audio-tales-for-kids/id6463834306)
- **Harvee** (finalista ADA 2026, no ganador [V* escéptico]): «a friendly little guy… an avatar for a person's state»; titular de 6 palabras. — [ADA 2026](https://developer.apple.com/design/awards/), [App Store](https://apps.apple.com/us/app/harvee-watch-stress-monitor/id6746194884)
- **Gentler Streak** (ADA 2024; es la captura **4**, no la 1): vende la privacidad como titular («Your Data Stays Yours… No user accounts. No servers.», 4 palabras de titular) con la mascota a ~55 % (~48 % con el rectángulo de lo dibujado [I escéptico]). Apple: su resumen mensual «is less about hard comparisons and more about progress» [V*]. — [App Store](https://apps.apple.com/us/app/gentler-streak-workout-tracker/id1576857102), [ADA 2024](https://developer.apple.com/design/awards/2024/)
- **Calm** (foto de lago a pantalla completa; titular de 7 palabras y ~13 más en otros textos [V escéptico]), **Monzo** («Download your new favourite bank», 5 palabras; la captura no está guardada en `imagenes/`: el escéptico la bajó del App Store para contar [V escéptico]) y **Nubank** («Cartão de crédito sem anuidade», 5 palabras; titular con tarjetas o teléfono): sin dibujos. — [Calm](https://apps.apple.com/us/app/calm-sleep-meditation/id571800810), [Monzo](https://apps.apple.com/gb/app/monzo-bank-and-budgeting/id1052238659), [Nubank](https://apps.apple.com/br/app/nubank-conta-cart%C3%A3o-e-mais/id814456780)
- **Conteo mío**, ~~capturas 1 de las 10: 9 tienen titular de 4–8 palabras (grug, ~20, es la excepción)~~ [corregido: son **8 de 10** con titular de 4–8 palabras (Finch 4, Duolingo 5, Calm 7, Katha Room 4 y 7, Harvee 6, Gentler Streak 4, Nubank 5, Monzo 5). Quedan fuera Headspace (2) y grug (~21). Además, la etiqueta «capturas 1 de las 10» no vale: Katha Room es la captura 3 y Gentler Streak la 4]; 3 abren con un personaje (Finch, Headspace, Harvee) [I sobre datos V; el escéptico no discutió ese 3]. Son titulares de **anuncios de tienda**, no de la primera pantalla.
- **Bancos ticos y latinos** (capturas de tienda): BN Móvil, ingreso con un eslogan de 11 palabras; BCR, foto de Río Celeste detrás del ingreso; BAC, saludo con solecito y cuentas; Yape, «Crear cuenta» con tres opciones de texto. Ninguna con dibujo. — `imagenes/f1-bn-movil-ingreso.jpg`, `imagenes/f1-bcr-ingreso-rio-celeste.jpg`, `imagenes/f1-bac-inicio.jpg`, `imagenes/f1-yape-crear-cuenta.jpg`
  - [corregido por el escéptico, imágenes miradas [V]: ninguna es una bienvenida. BN Móvil y BCR son pantallas de **ingreso** (BN: «Una nueva forma de acompañar a quienes hacen grande este banco», 11 palabras; BCR: foto de Río Celeste). BAC es el **inicio con la sesión abierta**, y el «solecito» es un ícono de línea. Yape es de **Perú**, no de Costa Rica.] «Ningún banco tico usa dibujo» se apoya en cuatro pantallas que no son bienvenidas de nadie.
- **Bienvenidas reales [R]:** Duolingo abre con la mascota, ~~pregunta un objetivo y deja hacer una lección antes de pedir cuenta~~ [verificado 7 oct: a la pantalla 8 se elige el idioma, a la 12 hay una primera lección corta y la motivación se pregunta después; en total 76 pantallas contando permisos y páginas ilustradas [V, texto de Mobbin; no vi las pantallas]. Cuándo pide la cuenta: [NV]] ([screensdesign](https://screensdesign.com/articles/duolingo-onboarding-design/)); Headspace, ~~carrusel de ventajas y 17 pasos~~ [verificado 7 oct: baja y choca. 17 pasos según un teardown [R]; 21 pantallas según Mobbin, que cuenta todo (permisos y páginas ilustradas) y dice que abre con una respiración, «No questions. No sign-up form.» [V, texto de Mobbin]. Las dos fuentes no coinciden en cómo abre; puede ser otra versión de la app. La ficha del flujo de Headspace en Mobbin no lleva la etiqueta «Carousel»] ([teardown](https://tearthemdown.substack.com/p/headspace)); Finch, color de huevo, nombre y barra de avance ([screensdesign](https://screensdesign.com/articles/finch-app-onboarding-design/)) [sigue [R]; verificado 7 oct: en Mobbin Finch solo aparece en un estudio de rachas, no en uno de bienvenidas]. ~~Los tres, bloqueados.~~ [verificado 7 oct: los tres teardowns siguen bloqueados; el texto público de Mobbin cubre Duolingo y Headspace, no Finch.]
  - [Agregado por el escéptico, [R] del buscador, sin valor de evidencia: Copilot (la app de finanzas, no un asistente) abre con «Let's Do Money Better» sobre una ilustración de fondo, y YNAB usa ilustraciones propias en su onboarding. Mobbin, Lazyweb y los teardowns están bloqueados para él también.] [Verificado 7 oct: YNAB y Nubank no aparecen en las páginas públicas de Mobbin; Monarch y Monzo salen solo con nombre de pantalla y etiquetas. Siguen [R].]
  - [Lo que sí hay, según el escéptico: las fichas de tienda de Monzo y de Nubank, las dos sin dibujo y, según él, las más grandes de su región. «Sin arte dibujado» no es señal de que el dibujo sea riesgoso.]
- **Largo de las bienvenidas reales** [V, Mobbin, estudio de 1 460 flujos de 986 apps, sin fecha visible; verificado 7 oct]: promedio de 25 pantallas (rango de 3 a 187); finanzas, 40,1 (el promedio más alto de 18 categorías); Duolingo 76, Headspace 21, Calm 14, Monzo 114, Cleo 47. Cuentan todas las pantallas, también permisos y páginas ilustradas. No mide palabras ni área de arte, así que no sostiene ni tumba «más arte, menos palabras». — [Mobbin](https://mobbin.com/blog/the-long-onboarding-a-study-of-1-460-flows)
- **Homecoming hoy:** 47 palabras en la nota original, **53 en pantalla según el escéptico, que no muestra el conteo** [NV: hay que recontar con una regla fija: qué se cuenta, si el titular, los botones y la línea de privacidad]. La casa dibujada mide ~331×172 px en 390 px (la imagen entera, 340×255 [V escéptico]); los borradores `l-bienvenida` tienen 18, 23 y 25 palabras. Las preguntas que siguen (nombre, deuda total) no llevan arte y dejan más de la mitad de la pantalla vacía. — [inventario v7.57](/home/user/Homecoming/docs/investigacion/2026-10-05/finerd/imagenes/inventario-v757-3.jpg), [l-bienvenida-1](/home/user/Homecoming/docs/investigacion/2026-10-05/finerd/imagenes/l-bienvenida-1.jpg)

### Inferences
- «Tu ritmo. Tu plan.» (4 palabras) ya cumple la norma. Falta **área de arte**, no quitar palabras. En una bienvenida el arte es «un momento» (40–70 % según el barrido anterior), así que el techo de ~20 % de las pantallas de todos los días no aplica [I]. El escéptico recuerda que los 4–8 palabras son de titulares de anuncios de tienda y Homecoming es una pantalla entera: no se comparan palabra por palabra.
- Arte propio dibujado es lo que ninguna de las cuatro pantallas de bancos que vi hace: diferencia, pero también riesgo de verse poco bancario. La confianza tiene que venir de la frase de privacidad, que Gentler Streak y grug ponen al frente [I]. [Matiz del escéptico: esas cuatro pantallas no son bienvenidas, y Monzo y Nubank tampoco usan dibujo; «sin dibujo» no demuestra que el dibujo dañe la confianza.]
- **La casa en una app de deudas** [I escéptico; no estaba en la nota]: para quien debe la casa (hipoteca, embargo), una casa junto a «Entendé tu deuda» puede tener otra lectura. No hay evidencia. Probar con 5 personas, entre ellas alguien con deuda de vivienda.
- **Tres opciones con más arte** [I; aritmética sobre maquetas de 390×844; instalada, la altura útil es ~763 px según LENGUAJE.md, sin medir en teléfono]:
  - ~~**A · Casa grande**: casa a todo el ancho, ~335 px de alto (~40 %), mismo titular, dos botones y una línea de privacidad. Suma ≈ 70 + 335 + 52 + 52 + 52 + 40 ≈ 600 px: el botón no baja.~~ **[corregido: falso con el arte aprobado.** El PNG aprobado mide 1448×1086 con lo dibujado en 1410×734, proporción **1,92:1** [V escéptico; cruces, hecho 7]. A todo el ancho de 390 px, la casa mide **203 px de alto**: 24 % de 844 (26,6 % de 763). Hoy lo dibujado mide 172 px (17 %). Agrandarla sube de 17 % a 24 %, no a 40 %. La cuenta de altura sobra: con 203 px el botón tampoco baja. Para 35 % o más hace falta arte nuevo con otra proporción, o sea la opción B.] En 320×568 hay que acotar el alto de la casa con `min(ancho, % de la altura)`.
  - **B · Escena viva**: A más cielo y detalles recortados de arte nuevo (sol o luna, nubes, un yigüirro) con `transform`, la técnica de la mecedora de v7.40. [Matiz del escéptico y de cruces: es la única de las tres que puede pasar del 24 %, pero pide **arte nuevo con otra proporción** (más alta que 1,92:1). Las piezas recortadas se prueban apilando capas y restando: esa prueba sí falla con 1 px de corrimiento, pero no ve lo que queda escondido detrás de otra pieza. Hace falta además una prueba que mueva cada pieza (cruces, hecho 9).]
  - **C · Casa con compañero**: el tarrito en el corredor. Cero bytes nuevos, pero mezcla ahorro con deuda (sección 7, idea 4). [Con la decisión de Wilmer, el tarrito es personaje de marca y no el centro: esta opción pierde peso.]

### Gaps
- Sin bienvenida real vista (ni por el investigador ni por el escéptico); no sé cuántas palabras tienen por dentro Duolingo, Headspace, Finch, Nubank, BAC, BN ni BP. [Verificado 7 oct: Mobbin sin cuenta no cierra el hueco. Las imágenes de las pantallas viven en `bytescale.mobbin.com` y en un host de Supabase, los dos cerrados (403 al CONNECT); el texto público solo trae app, pantalla y etiquetas, y de las 60 pantallas «Welcome & Get Started» de la lista, 7 llevan la etiqueta «Illustration», lo que no mide área de arte. Los flujos son de plan de pago («Flows and animations: Not included» en el gratis). Palabras y área de arte siguen sin medirse. Sí hay un estudio público con el largo de las bienvenidas (ver arriba).]
- Ningún estudio compara «más arte, menos palabras» con completar la primera pregunta; los umbrales son de las apps, no de investigación.
- No abrí Mercado Pago, Ualá ni Banco Popular por dentro.
- Sin estudio sobre una casa en la bienvenida de una app de deudas y quien debe una vivienda [NV].
- El conteo de palabras de la bienvenida de hoy (47 contra 53) queda sin resolver.

---

## 2. ¿Qué evidencia hay sobre palabras, ilustración, pantalla única vs carrusel y confianza?

### Takeaway
La evidencia pide onboarding corto y opcional, mejor una pantalla que un carrusel, e ilustración que aporte significado. ~~No encontré estudio de ilustración vs. texto en onboarding financiero ni de «confianza» con dibujos.~~ [corregido: no hay estudio de ilustración contra texto en onboarding financiero. Sí hay estudios cercanos sobre apariencia y confianza, todos [R]; ninguno prueba que un dibujo de casa en la bienvenida de una app de deudas dé o quite confianza (ver Cited Findings y Gaps).] Lo de baja alfabetización viene de India y África y calza poco con el caso tico.

### Cited Findings
- Apple: onboarding «fast, fun, and optional»; «if you try to teach too much, people can feel overwhelmed»; «postpone nonessential setup flows»; «don't let large downloads hinder onboarding». — [HIG Onboarding](https://developer.apple.com/design/human-interface-guidelines/onboarding) [V; el escéptico releyó el texto completo en la API de documentación de Apple]. Ojo: la última frase trata de incluir el contenido en el paquete para no esperar descargas; en una PWA eso no se puede (ver «Qué cambia con la app nativa»).
- Apple: «Launch instantly». Una pantalla de marca (splash) va «at the beginning of your onboarding flow», «a beautiful graphic that succinctly communicates». — [HIG Launching](https://developer.apple.com/design/human-interface-guidelines/launching) [V]
- NN/g (2020): «we don't recommend deck-of-cards onboarding»; si se usa, Skip visible y un concepto por tarjeta; «Skip onboarding whenever possible». No trata ilustración. — [NN/g](https://www.nngroup.com/articles/mobile-app-onboarding/) [V*]
- NN/g (2020), 70 personas y 4 apps de iPhone: éxito de 91 % con tutorial y 94 % sin él (sin diferencia significativa, p = 0,443); quien lo vio calificó las tareas como más difíciles (4,92 vs 5,49 de 7, p = 0,047). «Tutorials can make apps seem overly complicated.» — [NN/g](https://www.nngroup.com/articles/mobile-tutorials/) [V*]. [Matiz del escéptico: trata de **tutoriales**, no de bienvenidas ni de ilustración.]
- NN/g (2023): las imágenes decorativas «take up space and bring little additional value», aunque dan personalidad; las ilustraciones deben mantener paleta y estilo. — [NN/g](https://www.nngroup.com/articles/imagery-in-visual-design/) [V*]. [Matiz del escéptico: es **opinión de la consultora, no un estudio**; el propio artículo dice que no se basa en investigación de usuarios.]
- NN/g (2018), 120 personas, ojo en escritorio: 57 % de la mirada sobre el pliegue, 74 % en las dos primeras pantallas. No es estudio de celular. — [NN/g](https://www.nngroup.com/articles/scrolling-and-attention/) [V*]
- Medhi, Gautama y Toyama (CHI 2009): 90 personas en etnografía (India, Kenia, Filipinas, Sudáfrica) y 58 en prueba (India). Con interfaz de texto, 0 de 20 personas no alfabetizadas completó la tarea; con multimedia sin texto, 20 de 20 [V escéptico: personas que no saben leer, de Bangalore]. Su repaso de literatura: lo dibujado a mano se entiende mejor que fotos o íconos (cita de otro trabajo). — [Medhi et al.](https://microsoft.com/en-us/research/wp-content/uploads/2016/02/medhi_chi2009.pdf) [V]
- CGAP (2014, más viejo): a mujeres no alfabetizadas los íconos les fallaron («a poorly drawn hand» por billetes) y les sirvieron «photographs showing each step». — [CGAP](https://www.cgap.org/blog/literacy-hidden-hurdle-to-financial-inclusion) [V*]
- Audiencia tica, estudio de capacidades financieras 2023 (OCF, SUGEF, CAF; 1.170 adultos, ±2,9 %; publicado el 22 may 2024): 24 % siempre tiene dificultad para llegar a fin de mes [V, verificado 7 oct: Delfino, El Observador del 21 may 2024 y CRHoy del 21 may 2024]; 55 % no ahorró en 12 meses [V, CRHoy 21 may 2024]; 31 % no tendría recursos un mes sin ingreso [Delfino; verificado 7 oct: CRHoy no trae el 31 %, y El Observador (21 may 2024) escribe «solo el 25 % podría cubrir al menos un mes», que no cuadra con Delfino: no usar esa versión]; ~~43 % cree saber más que el promedio pero rindió peor en problemas de interés~~ [verificado 7 oct: baja a [NV]. Los medios que resumen el mismo estudio no coinciden en cuántos creen saber más que el promedio: 43 % (Delfino, 22 may 2024; CRHoy, 21 may 2024, que además dice que «solo cuatro de cada diez» dicen tener el suficiente conocimiento) y 65 % (El Observador, 25 may 2024), hasta abrir el informe de la OCF. Sí coinciden en que el acierto cae con tasas: 92 % sabe que un préstamo cobra intereses y solo 14 % calcula el interés simple de un depósito a un año [V: El Observador]. Dato aparte [V: El Observador, 25 may 2024]: solo 36 % tenía un nivel de conocimiento financiero adecuado y 29 % mostraba «exceso de confianza»]. — [Delfino](https://delfino.cr/2024/05/1-de-cada-4-costarricenses-tiene-problemas-para-que-sus-ingresos-lleguen-a-fin-de-mes) [V*; el escéptico lo confirma tal cual]
- PISA 2022: 418 puntos en educación financiera, 43 % bajo el nivel base (jóvenes de 15 años). — [OCDE](https://www.oecd.org/en/publications/pisa-2022-results-volume-iv-factsheets_34d60137-en/costa-rica_2a81b07b-en) [R, bloqueado]
- **Estudios cercanos sobre apariencia y confianza** [agregados por el escéptico; todos [R] y ninguno prueba el caso de Homecoming]:
  - Fogg y su grupo de Stanford: la «apariencia del diseño» salió en 46,1 % de unos 2.400 comentarios sobre 100 sitios [R; `credibility.stanford.edu` bloqueado]. Es de sitios web de comienzos de los 2000 [I] y mide comentarios, no efecto.
  - Un análisis semiótico de apps fintech de Indonesia distingue confianza institucional (escudos, candados) de relacional (ilustraciones de trabajadores) [R; PDF bloqueado; no sé si tiene usuarios o solo mira pantallas].
  - Una foto de empleado en la página de un banco en línea subió la percepción de confianza [R; el resumen no dice de qué estudio sale; el buscador lo mostró junto al PDF de Riegelsberger y Sasse 2004, que no se abrió].

### Inferences
- Nada verificado pide **más** texto en la bienvenida; HIG, NN/g y dos estudios favorecen una pantalla corta y saltable. Un carrusel iría contra NN/g [I].
- Lo de baja alfabetización sirve poco: la gente de Homecoming llena formularios y lee montos [I; no busqué la tasa de alfabetización de Costa Rica]. Su problema documentado es financiero, y ahí el dibujo debe *explicar* (horas, pago mínimo), no solo adornar [I].
- «Confianza» con dibujo: ~~sin estudio~~ [corregido: hay estudios cercanos [R] (arriba), pero ninguno sobre un dibujo en la bienvenida de una app de deudas]. Lo defendible: privacidad dicha con palabras al frente y arte coherente [I].

### Gaps
- Sin estudio de ilustración vs. foto vs. texto sobre confianza en apps de plata. Los estudios cercanos de arriba son [R] y de otros contextos. Baymard: su investigación pública es de comercio electrónico; nada de bienvenidas de apps.
- Circulan cifras de vendedores («más de 5 pantallas baja la finalización a menos de 60 %», atribuida a UXCam): no las pude verificar [R].
- La encuesta tica no mide reacción a dibujos.

---

## 3. ¿Cómo llevar «más arte» a la bienvenida sin dañar la carga con 5 MB? (hoy, en la PWA)

### Takeaway
Hoy la casa **no aparece hasta que baja todo el archivo**: medí 3,9 s con 10 Mbps y casi 20 s con 1,6 Mbps en la primera apertura [V escéptico, dentro de ±5 %]. ~~El arte pesa 3,6 MB de 5,3 MB.~~ [corregido: ese cociente compara WebP binario con un archivo en base64. Medido en la v7.51, la línea del arte es el **92 % del archivo** y ~96 % de lo que se descarga con gzip (3,63 MB de arte sobre 3,77 MB, según el escéptico).] Más arte en el mismo script empeora eso; sacarlo del script o poner la casa antes lo mejora sin cambiar un dibujo.

Esta sección vale «hoy, en la PWA». Con la app nativa, ver arriba.

### Cited Findings
- **Medido** (`app/index.html`, **v7.51**): 5.333.692 B; con gzip nivel 6, 3,6 MiB. Sin el diccionario `WEBP`: 411 KB (420.403 B) y 135 KB con gzip (138.082 B) [V escéptico]. El arte son 46 entradas, 3.596 KB de WebP (84 imágenes entre día y noche [V escéptico]). Casa de la bienvenida: base de 103 KB (día) y 103 KB (noche), más mecedora, arbusto y agave de 8–12 KB cada uno. Los 7 niveles del tarrito: ~630 KB. — [app/index.html](/home/user/Homecoming/app/index.html). **En la v7.57 de las maquetas** [V escéptico]: sin arte, 561.612 B y 184.801 B con gzip (180 KiB).
- **Medido**, primera apertura (Chromium 1194, sin Service Worker ni caché, 390×844 a 3×, servidor local con gzip, ritmo limitado con DevTools): sin límite, casa a los 0,49 s (el escéptico midió 0,34 s); **10 Mbps / 40 ms**, casa a los 3,57 s y LCP de 3,94 s (elemento IMG); **1,6 Mbps / 150 ms**, casa a los 19,3 s y LCP de 19,7 s. [V escéptico: repite estas medidas dentro de ±5 %. Su casa sale a 3,38 s y 19,0 s; su LCP, 3,88–3,92 s y 19,55–19,61 s. Con la v7.57 suma +1 a 4 %. Con la CPU emulada 4× más lenta y 10 Mbps, el LCP sube a 4,35–4,76 s.] ~~El primer pintado (la barra de arriba) fue ~0,26 s en los tres.~~ [corregido: 0,18–0,26 s **solo en Chromium**. En WebKit de Linux la pantalla queda **en blanco** hasta que baja todo el script: 3,36 s con 10 Mbps y 19,4 s con 1,6 Mbps [V en esa máquina; NV en iOS Safari]. Mecanismo [I]: WebKit no cuenta la barra de arriba como contenido visible suficiente; con la imagen grande antes del script sí pinta.] Netlify seguramente comprime con brotli y daría menos [NV]; no lo medí.
- **Medido** en copia aparte (no se tocó `app/`): con la base de la casa (103 KB) como `<img>` en el HTML *antes* del script grande, la casa se ve a los 0,40 s (10 Mbps) y 1,05 s (1,6 Mbps). Los botones siguen sin responder hasta que baja todo el script (3,4 y 19 s en la medida base). Mejora lo que se ve, no lo que se toca.
  - [V escéptico, con un matiz que cambia la receta: su copia da 0,255–0,263 s y 0,736–0,748 s (mismo orden; no sé qué diferencia de montaje hay, el informe original no da el detalle). Los botones salen a 3,4 s y 19,5 s, como dice el informe. **La casa previa tiene que medir exactamente igual que la real (340×255 px a 390 px de ancho).** Con una previa más chica (74.340 px² contra 86.700 px²) gana el candidato posterior, más grande, y el LCP final vuelve a 3,91–3,97 s y 20,0 s. Con una previa del mismo tamaño cae a 0,29–0,31 s. web.dev confirma que un candidato nuevo solo cuenta si es más grande [V]. En WebKit de Linux la casa previa baja el primer pintado a 0,30 s y 0,75 s.]
- LCP «bueno» ≤ 2,5 s al percentil 75; las `<img>` cuentan. — [web.dev](https://web.dev/articles/lcp) [V]
- Animar solo `opacity` y `transform`. La casa ya usa `rotate` y `skewX` y respeta `prefers-reduced-motion`. — [web.dev](https://web.dev/articles/animations-guide) [V], [MDN](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/prefers-reduced-motion) [V*]
- Google: ~~«use CSS effects (gradients, shadows) instead of image files»~~ [corregido: no es cita textual. La página dice que los efectos CSS «can be used to produce resolution-independent assets… often at a fraction of the bytes required by an image file» [V*]]; WebP y AVIF «generally provide better compression» (sin porcentajes). — [web.dev](https://web.dev/articles/choose-the-right-image-format) [V*]
- Apple, modo oscuro: «modify the asset or create separate light and dark assets». — [HIG](https://developer.apple.com/design/human-interface-guidelines/dark-mode) [V]. Tide Guide ganó (ADA 2026, Visuals and Graphics) con una paleta «designed to match the color of the sky throughout the day». — [ADA 2026](https://developer.apple.com/design/awards/) [V*; baja de [V]]
- Apple, movimiento: «Make motion optional»; «Don't add motion for the sake of adding motion»; «Let people cancel motion». — [HIG](https://developer.apple.com/design/human-interface-guidelines/motion) [V]

### Mediciones del escéptico (v7.51 y v7.57; Chromium 1194 y WebKit de Playwright para Linux)
Montaje [V escéptico]: copias propias (nada tocado en `app/`), servidor Node con gzip nivel 6 (v7.51: 3.751.976 B; v7.57: 3.795.194 B), Chromium 1194 móvil 390×844 a 3×, sin Service Worker, caché apagada, limitación con CDP: **10 Mbps / 40 ms** y **1,6 Mbps / 150 ms**. «Casa» = la imagen `.house-r img` completa en el DOM. LCP y primer pintado con `PerformanceObserver`. Los scripts quedaron en `scratchpad/esc-f1/`, carpeta temporal del escéptico.

| Variante | Red | n | Casa en el DOM | LCP final | Primer pintado | Botones |
|---|---|---|---|---|---|---|
| v7.51 | libre | 2 | 0,34 s | 0,87 s | 0,18–0,20 s | 0,33 s |
| v7.51 | 10 Mbps / 40 ms | 3 | 3,380–3,384 s | 3,88–3,92 s (IMG) | 0,18–0,21 s | 3,376–3,380 s |
| v7.51 | 1,6 Mbps / 150 ms | 2 | 19,02–19,05 s | 19,55–19,61 s | 0,24–0,26 s | 19,01–19,05 s |
| v7.57 | 10 Mbps / 40 ms | 3 | 3,43–3,50 s | 3,95–4,06 s | 0,18–0,22 s | 3,42–3,50 s |
| v7.57 | 1,6 Mbps / 150 ms | 2 | 19,24–19,25 s | 19,76–19,78 s | 0,26–0,27 s | 19,24 s |
| *Informe original (v7.51)* | 10 / 1,6 Mbps | — | *3,57 s / 19,3 s* | *3,94 s / 19,7 s* | *~0,26 s* | *3,4 s / 19 s* |
| v7.51 + casa previa (74.340 px²) | 10 Mbps | 3 | previa a 0,255–0,263 s; real a 3,42–3,47 s | candidato 0,288–0,304 s; **final 3,91–3,97 s** | 0,19–0,20 s | 3,42–3,47 s |
| v7.51 + casa previa (74.340 px²) | 1,6 Mbps | 2 | previa a 0,736–0,748 s; real a 19,5 s | candidato 0,776–0,792 s; **final 20,03–20,04 s** | 0,23–0,24 s | 19,5 s |
| v7.51 + casa previa **del mismo tamaño** (340×255) | 10 Mbps | 2 | previa a 0,254–0,271 s | **final 0,292–0,308 s** | 0,18–0,22 s | 3,43 s |
| *Informe original: casa previa* | 10 / 1,6 Mbps | — | *0,40 s / 1,05 s* | — | — | — |
| v7.51 sin arte (diccionario `WEBP` vacío) | 10 Mbps | 2 | (sin casa) | 0,68–0,73 s (texto) | 0,08–0,12 s | **0,185–0,221 s** |
| v7.51 sin arte (diccionario `WEBP` vacío) | 1,6 Mbps | 2 | (sin casa) | 1,35–1,37 s (texto) | 0,22–0,23 s | **0,873–0,875 s** |

**Lectura del escéptico.**
- Los números del informe se sostienen: su casa sale 5 % antes a 10 Mbps (3,38 contra 3,57 s) y 1,5 % antes a 1,6 Mbps; el LCP, 1 %. La v7.57 pesa +1 a 4 %.
- Con la casa previa del investigador (0,40 y 1,05 s) y la del escéptico (0,26 y 0,74 s), el orden de magnitud coincide. No sé qué diferencia de montaje explica el resto.
- **Hallazgo nuevo:** el LCP final solo mejora si la casa previa mide igual que la real.
- **Sin arte en el script**, la app responde en ~0,2 s (10 Mbps) y ~0,9 s (1,6 Mbps). Eso sostiene la recomendación 1 con una medición, no con aritmética. Con CPU 4× más lenta y 10 Mbps, los botones salen a 0,26–0,30 s; en WebKit, a 0,18 s y 0,87 s.

**Con CPU lenta** (`Emulation.setCPUThrottlingRate`) [V escéptico]:

| Variante | Red | CPU | Casa en el DOM | LCP final |
|---|---|---|---|---|
| v7.51 | libre | 4× | 1,29–1,33 s | 1,89–1,98 s |
| v7.51 | libre | 6× | 1,70–2,10 s | 2,38–2,82 s |
| v7.51 | 10 Mbps | 4× | 3,73–4,17 s | 4,35–4,76 s |
| v7.51 sin arte | 10 Mbps | 4× | (sin casa) | 0,80–0,82 s; botones 0,26–0,30 s |

Con la CPU 6× más lenta, ni con red libre se cumple el LCP bueno de 2,5 s. No es un iPhone; es solo una señal de que decodificar un script de 5 MB y la imagen pesa en teléfonos lentos.

**WebKit de Playwright para Linux** (no es Safari de iOS) [V en esa máquina, NV en iPhone; limitación puesta en el servidor Node porque CDP no sirve para WebKit]:

| Variante | Red | Primer pintado | Casa o LCP | Botones |
|---|---|---|---|---|
| v7.51 | 10 Mbps / 40 ms | **3,36 s** | casa 3,39 s | 3,12 s |
| v7.51 | 1,6 Mbps / 150 ms | **19,38 s** | casa 19,40 s | 19,17 s |
| v7.51 + casa previa 340×255 | 10 Mbps | **0,30 s** | LCP 0,43 s (la previa) | 3,35 s |
| v7.51 + casa previa 340×255 | 1,6 Mbps | **0,75 s** | LCP 0,88 s | 19,77 s |
| v7.51 sin arte | 10 Mbps | 0,25 s | — | 0,18 s |
| v7.51 sin arte | 1,6 Mbps | 0,97 s | — | 0,87 s |

**Segunda apertura con Service Worker** (v7.51, Chromium; limitación puesta en el servidor porque CDP no limita al Service Worker) [V escéptico]:

| Servidor | Red | Resultado |
|---|---|---|
| ETag + `Cache-Control: public, max-age=0, must-revalidate` (como Netlify por defecto) | 10 Mbps | 304; casa a **0,32 s** |
| igual | 1,6 Mbps | 304; casa a **0,44 s** |
| sin ETag (`no-store`) | 10 Mbps | 200 de 3.751.976 B; casa a **3,13 s** |
| sin ETag (`no-store`) | 1,6 Mbps | 200 de 3.751.976 B; casa a **19,19 s** |

Un intento anterior con limitación de CDP dio 0,3 s en todas porque CDP no limita lo que pide el Service Worker; el escéptico lo descartó.

**Compresión** [V escéptico]: brotli nivel 5, 3.135.097 B (2,99 MiB); nivel 11, 3.102.892 B; gzip 6, 3.772.748 B (3,60 MiB). Brotli baja ~17 %. Que Netlify comprima con brotli es [NV]. Con eso la casa saldría a ~3,1 s y no a 3,4 s: no cambia el argumento.

**No medido:** iPhone, Safari de iOS, Netlify, 4G real, uso de memoria, tiempo de decodificar la imagen en un teléfono viejo, ni qué pasa con el arte que baja después mientras la persona ya usa la app.

### Inferences
- **Costo** [I, aritmética]: cada 100 KB de WebP más en el mismo archivo suma ~0,08 s a 10 Mbps y ~0,5 s a 1,6 Mbps en la primera apertura. Piezas recortadas (8–12 KB) casi no pesan; una escena nueva de 100 KB día + 100 KB noche sí.
- **Orden de ganancia:** (1) sacar el diccionario de arte del script y bajarlo tras el primer pintado: el programa pasa de 3,6 MiB a 135 KB [**ahora [V escéptico]**, antes [I]: botones a 0,19–0,22 s con 10 Mbps y 0,87 s con 1,6 Mbps, contra 3,4 s y 19 s; en Chromium y en WebKit de Linux; falta medir qué pasa cuando el arte baja después mientras la persona ya usa la app]; (2) la casa en el HTML antes del script [**con la condición de que mida igual que la real**]; (3) no cargar el arte de noche si el tema es de día [I]. Toca arquitectura («`index.html` autocontenido»): decide Wilmer. Con la app nativa esto cambia (ver arriba).
- Cielo, luna y nubes como piezas que dibuja el modelo y el código recorta cumplen la regla 8. Un cielo en degradado CSS costaría cero, pero lo dibujaría el código: hay que preguntar si un fondo plano cuenta [I].
- ~~El Service Worker ya resuelve las aperturas siguientes; el problema es solo la **primera**, justo la bienvenida [I].~~ [corregido: **falso como está escrito.** `app/sw.js` va primero a la red: la navegación hace `fetch(r)` y compite con un temporizador de 3 s que solo gana si no llegan encabezados [V, código]. La segunda apertura depende de que el caché HTTP revalide: con ETag y `max-age=0, must-revalidate` (como Netlify por defecto) da 304 y la casa sale a 0,32 s y 0,44 s; sin ETag, o si el navegador no guarda un archivo de 3,7 MB, vuelve a bajar todo: 3,13 s y 19,19 s [V en Chromium]. Si Safari de iOS guarda esa entrada en su caché HTTP: [NV]. En la primera visita del escéptico, además, `index.html` bajó dos veces (la página y el `fetch('./')` de la instalación del SW; pudo ser por abrir `/index.html` en vez de `/`) [V local, NV en producción]. Opción [I]: que el SW sirva la copia guardada primero y actualice por detrás.]
- **Costo de actualizar** [I escéptico; no estaba en la nota]: cada versión sube el nombre del caché y el Service Worker vuelve a bajar los 3,7 MB (y, por lo de arriba, a veces en cada apertura). En una beta con datos móviles de gente que paga por megas, eso es plata. El informe original solo miraba la primera apertura.
- **Instalada en el iPhone** puede variar todo lo de caché (Safari borra almacenamiento de sitios sin uso; las PWA instaladas se tratan distinto) [NV escéptico; no busqué la política actual de iOS 26].

### Gaps
- ~~Sin medir ... la segunda apertura~~ [corregido: la segunda apertura el escéptico la midió en Chromium (arriba); falta iPhone]. Sin medir en iPhone ni con brotli de Netlify; todo es emulación.
- Sin porcentajes oficiales de WebP o AVIF (`developers.google.com` bloqueado), ni costo de decodificar un WebP grande en un teléfono viejo.
- Sin medir qué pasa con el arte que baja después, mientras la persona ya usa la app.

---

## 4. Identidad visual costarricense: motivos auténticos y clichés

### Takeaway
Auténtico y vigente, con respaldo institucional: ~~la casa de barrio con corredor (símbolo nacional por ley en 2025)~~ [corregido: la ley de 2025 declara símbolo a la **casa de adobe y bahareque**; la casa aprobada de Homecoming es de barrio, de cemento, con rejas y techo de lámina acanalada. ~~Solo el corredor calza.~~ [verificado 7 oct: ni el corredor calza. La ley no describe la casa (ni paredes, ni techo, ni corredor) [V]; nuestra casa es de cemento y lámina y no hay nada en la ley que la respalde ni que la contradiga.] El «respaldo institucional» de nuestra casa baja a «misma familia cultural». Cruces, hecho 18, lo confirma], la carreta pintada de Sarchí (UNESCO) y la pulpería con libreta de fiado (exposición nacional, setiembre de 2026). Rana, tucán y perezoso son identidad local, pero también el set de souvenir [I; ver matiz de «Fauna Tica»]: el riesgo es la repetición, no la autenticidad.

### Cited Findings
- **Casas de adobes y bahareque**: símbolo nacional por la Ley 10.693 (Alcance 69 a La Gaceta 98, 30 de mayo de 2025; fecha según la nota de la biblioteca que aloja la copia del facsímil, que no trae el encabezado de la Gaceta). El artículo 1 dice: «Se declara la casa de adobes y bahareque costarricense como símbolo nacional.» [V, verificado 7 oct]. ~~con «gruesas paredes, techos de teja y corredores»~~ [verificado 7 oct: falsa como atribución a la ley. El articulado no describe paredes, techo ni corredor (0 resultados de «pared», «teja», «corredor», «grues», «lámina» y «cemento» en la ley); «gruesas paredes, techos de teja y corredores» es la descripción de Teletica, no del articulado]. — [Teletica, 14 set. 2026](https://www.teletica.com/masqn/casas-de-adobe-el-simbolo-nacional-que-mantiene-viva-la-costa-rica-de-antano_417243) [V* para la descripción de Teletica]
  - [V* escéptico, delfino.cr: expediente 23481, «Declaratoria de la Casa de Adobes y Bahareques como Símbolo Nacional», presentado el 24 nov 2022 y aprobado en segundo debate el 8 abr 2025 [V, verificado 7 oct: la ley dice «aprobado a los ocho días del mes de abril del año dos mil veinticinco» y fue sancionada el 6 may 2025; que fuera en segundo debate no consta en el texto de la ley, pero lo dicen El Observador (18 abr 2025) y Delfino. Lo presentó el diputado Luis Fernando Mendoza (PLN)]. ~~La fecha del primer debate (28 mar) y los votos (40 a 2 y 37 a 2) están solo en el resumen del buscador [R].~~ [verificado 7 oct: falsa en el número del primer debate. CRHoy publicó el 28 mar 2025 a las 11:33 que el plenario aprobó el proyecto en primer debate con «el apoyo de 39 congresistas» [V]; el día exacto no consta (fue el 28 o antes). El «40 a 2» del buscador no coincide con esas 39 a favor. El «37 a 2» (segundo debate) no se verificó [R]; El Observador (18 abr 2025) dice solo «la mayoría de los legisladores presentes».] ~~La ley manda al MEP, al MCJ y al ICT a hacer promoción.~~ [verificado 7 oct: falsa como está escrita. La ley insta al MEP a incluirla en los programas de estudio, dice que el MCJ «incentivará» programas para conservar las estructuras (sin afectar la propiedad privada, art. 45 de la Constitución) y que el ICT «podrá» promover campañas turísticas (art. 2) [V]. CRHoy describe el *proyecto* de 2023 con «promoverá» para el MCJ y el ICT [V]; el texto final es más débil: no citar CRHoy para el articulado.]]
  - ~~[**Límite:** nadie leyó el texto de la ley (el PDF está bloqueado). «Gruesas paredes, techos de teja y corredores» es la descripción de Teletica, no del articulado [NV].]~~ [verificado 7 oct: el texto se leyó el 7 oct 2026 en una copia que reproduce el facsímil de La Gaceta (bufetedecostarica.com); no está cotejado con la Imprenta Nacional ni con sinalevi (cerrado). «Gruesas paredes, techos de teja y corredores» es la descripción de Teletica, no del articulado [V]. CRHoy (3 nov 2023) presenta la casa de adobes y bahareque como herencia «del paisaje colonial del Siglo XIX» que sobrevive en Guanacaste y Heredia [V]: otra razón para no usarla como respaldo de la casa de barrio. El Observador (18 abr 2025) tampoco repite la descripción: sigue siendo solo de Teletica [NV].]
- **Carreta**: la UNESCO proclamó el boyeo y la carreta Obra Maestra del Patrimonio Oral e Inmaterial el 25 de noviembre de 2005; Sarchí es hoy Ciudad Creativa de la UNESCO en artes populares y celebró los 20 años con un desfile de boyeros. — [Delfino, nov. 2025](https://delfino.cr/2025/11/sarchi-celebrara-este-fin-de-semana-20-anos-del-boyeo-y-la-carreta-como-patrimonio-de-la-humanidad) [V*; el escéptico lo confirma]. Una tercera fuente repite el día: CRHoy, 25 nov 2023, «día en que la Unesco declaró la tradición tica del boyeo y la carreta como obras maestras» (no da el año) [V, verificado 7 oct]. La decoración tiene predominio del rojo y ruedas con símbolos aztecas y motivos hispanos (según el resumen). — [La Nación, 2005](https://www.nacion.com/archivo/desfile-de-boyeros-y-carretas-brillo-tras-declaratoria-de-unesco/I2ENUPO47JGVTFD5TXEQ73QSDM/story/) [V*, más viejo]. [Matiz del escéptico: 2005 fue la proclamación (programa de Obras Maestras); la inscripción en la Lista Representativa es de 2008 [R, buscador sobre `ich.unesco.org`, bloqueado]. Verificado 7 oct: `ich.unesco.org` responde 200 pero le pone al programa una prueba de «soy humano»; no se resolvió, y el año de 2008 sigue [R]. Una persona puede abrir la ficha en un navegador y copiar el año de «Inscribed in».]
- «Colocho sarchiseño», colores intensos, inscripción en 2008 y viajes de café de 10 a 15 días a Puntarenas: [resumen del buscador](https://elmundo.cr/cultura/costa-rica-celebra-el-dia-nacional-del-boyero/) [R, origen exacto no verificado]. Carreta símbolo desde 1988; guaria morada 1939, guanacaste 1959: [Embajada](https://www.embassycrsg.com/national-symbols.html) [R]. ~~yigüirro 1977 [R]~~ [verificado 7 oct: el yigüirro es ave nacional desde el 3 de enero de 1977, Ley 6031 [V, El Observador, 26 feb 2024]]. Que la carreta, la guaria morada y el árbol de Guanacaste tienen declaratoria de símbolo nacional [V, El Observador, 28 feb 2024; la carreta también figura en la lista de 19 símbolos de CRHoy del 27 feb 2024]; los años 1988, 1939 y 1959 siguen [R].
- **Pulpería**: exposición itinerante «Entre Fiado, Risas y Paredes de Colores», 51 obras del colectivo Pintal, nacida de una conversación con el ministro de Cultura; pasó por San José, Heredia, Puntarenas y Limón, con «libretas de fiado, tertulias» y «nostalgia y sentido de pertenencia». — [Delfino, 9 set. 2026](https://delfino.cr/2026/09/exposicion-sobre-pulperias-costarricenses-avanza-en-su-gira-nacional) [V*]. El Tramo Magallanes (Mercado Central) tiene más de 100 años. — [Teletica, 2024](https://www.teletica.com/masqn/conozca-la-pulpe-mas-antigua-del-mercado-central-de-san-jose_369018) [V*]
  - [V* escéptico: Pintal es Pintores al Aire Libre; la idea nació de una conversación entre el artista Ricardo Jiménez Salazar y el ministro de Cultura; seguirá por Alajuela, Guanacaste y Cartago. La fuente lo presenta como **tributo nostálgico**.]
- **Ilustración hecha en Costa Rica**: Manuela Cornick, «Fauna Tica», 14 ilustraciones (perezoso, jaguar, colibrí, rana, tucán, morfo, quetzal…) para «una identidad "artística" moderna» con la que «cualquier tico pudiera sentirse identificado», en tazas, bolsos y camisetas. — [Delfino, 2021](https://delfino.cr/2021/10/arte-digital-sobre-la-fauna-costarricense-engrandece-el-significado-del-pura-vida) [V*]. Edo Brenes (1985; «Memorias de Limón», 2021; Museo de Arte Costarricense, oct. 2025) narra memoria e identidad con un «lenguaje visual único». — [Delfino, 2025](https://delfino.cr/2025/10/edo-brenes-llega-al-museo-de-arte-costarricense-con-turistas-en-la-habana-una-mirada-ilustrada-a-la-vida-cotidiana) [V*]. «La Tina 02: 100 ilustradores costarricenses» (Pupila) existe, solo por buscador [R].
  - [Matiz del escéptico, **la fuente dice casi lo contrario del uso que se le daba**: Delfino, 21 oct 2021 [V*]: 14 ilustraciones (el texto nombra 12 animales: perezoso, jaguar, colibrí, cocodrilo, lagartija, tortuga, rana, tucán, morfo, quetzal, bobo, libélula, traducidos del resumen), cada una con «Pura Vida»; salió en tazas, bolsas, camisetas, dijes y botellas en Costa Rica, Guatemala y El Salvador. La fuente la presenta como **identidad local**, no como cliché. Que sea «el set por defecto de la marca país» es [I], apoyado solo en dos resúmenes del buscador. No citarla como evidencia del cliché.]
- **Crítica a la imagen turística**: la publicidad «Esencial Costa Rica» produce un «excepcionalismo verde» que oculta relaciones sociales; el «pura vida» reduce la identidad a ciudadanos «felices, educados y blancos». — [CONARE](https://kimuk.conare.ac.cr/Record/PUCR_cf1394067a4bf763e0fa07c6f4a94cf5), [Miami University](https://dspace.lib.miamioh.edu/handle/2374.MDLC/12075) [R, comillas del resumen]. [Verificado 7 oct: el término «excepcionalismo verde costarricense» existe (Ramírez Cover, Anuario CIEP n.º 11, 2020, `revistas.ucr.ac.cr/index.php/ciep/article/view/955`) [V]. Que «Esencial Costa Rica» lo produzca y oculte relaciones sociales no está en ese número; viene de un artículo de Pensamiento Actual que no se pudo abrir [R]. ~~El «pura vida» reduce la identidad a ciudadanos «felices, educados y blancos»~~: esa fórmula no está en los dos artículos de la UCR que abren; en Navarro Cerdas (2020, `.../article/view/958`) «educadas» describe al turista que busca el ICT, no al tico, y «pura vida» sale una vez, en las conclusiones, junto a «feliz» y «tranquila». Sigue [R].]
- BCR usa una foto de Río Celeste de fondo del ingreso: el ícono turístico como adorno. — `imagenes/f1-bcr-ingreso-rio-celeste.jpg` [V, imagen; es una pantalla de ingreso]

### Inferences
- **Evitar como protagonista** [I]: rana de ojos rojos, tucán, perezoso, quetzal, volcán, palmeras y playa, «Pura Vida» como letrero, Río Celeste. ~~No son falsos: son el set por defecto de la marca país y del souvenir.~~ [matiz del escéptico: «no son falsos» se sostiene; «son el set por defecto de la marca país y del souvenir» es [I] con apoyo débil (dos resúmenes del buscador), y «Fauna Tica» no lo prueba. La razón para evitarlos como protagonistas es la repetición, no una evidencia de cliché.] [Verificado 7 oct: apoyo académico a la regla, sigue en [I]: Navarro Cerdas (Anuario CIEP n.º 11, 2020) critica que la propaganda del ICT repite «playas con palmeras, arena blanca, personas pobladoras tranquilos, árboles frutales, bosques frondosos, animales exóticos» y muestra al costarricense como «humano zoomorfizado en oso perezoso» [V]. Mira al turista extranjero: no mide cómo lo reciben los ticos.]
- **Con cuidado**: la carreta (auténtica, pero lo más vendido en Sarchí) [I]. Mejor trabajando, con carga y en camino, que como rueda-mandala de recuerdo. Su rojo no está en la paleta: se traduce a albaricoque e índigo.
- **Auténtico y poco gastado**: la casa de barrio con corredor, rejas y mecedora (la que ya tiene Homecoming); la pulpería, cuya libreta de fiado es **crédito informal de verdad**, el tema de la app; el yigüirro como pajarito discreto. [Matiz del escéptico: «crédito informal de verdad, el tema de la app» es [I] del informe; la fuente lo presenta como tributo nostálgico. **Riesgo contrario:** dibujar el fiado puede leerse como romantizar la deuda. Probar con personas.]
- ~~La casa aprobada parece de barrio, de cemento y con rejas, no de adobe: la ley de 2025 respalda el corredor y el techo, no esas paredes [I, mirando la imagen].~~ [corregido: [V escéptico, recorte ampliado]: la casa tiene paredes de cemento, rejas y **techo de lámina acanalada**. La ley respalda, según Teletica, paredes gruesas, techo de teja y corredores: de todo eso solo calza el **corredor**, y ni siquiera eso se leyó en el articulado.]
- Que «tico» no sea solo el Valle Central: la exposición de pulperías pasó por Limón y Puntarenas y la crítica señala lo que queda fuera del centro [I].

### Gaps
- Sin guía oficial de «identidad visual costarricense» (`mep.go.cr` y `dircultura.go.cr` bloqueados) ni ficha de la UNESCO.
- ~~Sin el texto de la Ley 10.693 (`bufetedecostarica.com` y `crhoy.com` bloqueados para el escéptico).~~ [verificado 7 oct: cerrado. Texto leído el 7 oct 2026 en una copia de tercero (bufetedecostarica.com); falta cotejarlo con el diario oficial o sinalevi (cerrado).]
- Sin datos de qué le suena «tico» a un joven urbano vs. a una persona mayor.
- Autobuses, sodas, tamales y mascaradas: sin fuentes; no los recomiendo.

---

## 5. Metáforas de progreso y 3 candidatos ticos para el «camino»

### Takeaway
En apps de deuda hay amanecer (QuitaAí) y loma con bandera (Desdeuda); en hábitos, mascota y cuarto (Finch) o jardín (UbiFit). [Matiz del escéptico: QuitaAí y Desdeuda son **dos apps independientes pequeñas, sin datos de efecto**; no se generalizan a «las apps de deuda».] La investigación pide un empujón inicial y mostrar las deudas cerradas una por una [matiz en Kettle, abajo]. De los tres candidatos ticos, el más barato y coherente con la marca es el camino de baldosas hasta la puerta [**con reparos del escéptico**: es el que más repite lo que ya existe y su prompt no sirve tal cual; ver «Revisión del candidato 1 y de los prompts»].

### Cited Findings
- **QuitaAí** (BR): «AMANHECER», «O sol está nascendo. Quase um terço do caminho ficou para trás.», «Jornada de quitação 35,9%». — `imagenes/f1-quitaai-camino-amanecer.jpg`. [V escéptico, imagen: es un tablero oscuro con un cielo de amanecer arriba, no un camino. La cuenta cuadra: 56.000 − 20.100 = 35.900. App en App Store, desarrollador Alexandre Rocha, «insufficient ratings» [V*].]
- **Desdeuda**: «Mi plan» con una loma de pinos, una bola de nieve en espiral, un sol y una bandera en la cima, y «Tu fecha de libertad: marzo de 2027». — `imagenes/f1-desdeuda-mi-plan-loma.jpg`. [V escéptico, imagen: la cuenta cuadra, 11.881 / 42.900 = 27,7 %. App en Google Play, desarrollador «Nilimar» [V*]. Verificado 7 oct: sin ficha en la App Store de Costa Rica ni de México (la búsqueda «Desdeuda» y «La Desdeuda» da 0 resultados) [V]; que sea una app tica sigue [NV].] No encontré uso ni efecto de ninguna de las dos.
- **Finch**: la mascota crece y sale de aventura; racha de 30 días con el pájaro frente a un sol. — `imagenes/f1-finch-tienda-7-racha.jpg`. **Harvee** y **Gentler Streak**: un personaje que muestra tu estado (citas en sección 1).
- **UbiFit Garden** (CHI 2008): jardín que gana flores al hacer actividad y mariposas al cumplir metas; en 3 meses, quienes tenían la pantalla mantuvieron su actividad y los demás bajaron. — [PDF](https://makeabilitylab.cs.washington.edu/media/publications/Consolvo_ActivitySensingInTheWildAFieldTrialOfUbifitGarden_CHI2008.pdf) [R, bloqueado; estudio chico y viejo]
- **Progreso regalado** (Nunes y Drèze, 2006): convertir una tarea de 8 pasos en una de 10 con 2 hechos sube la probabilidad de terminar y baja el tiempo. — [JCR](https://ideas.repec.org/a/oup/jconrs/v32y2006i4p504-512.html) [V*; el escéptico lo confirma con el resumen oficial]. En el lavado de autos: 34 % vs 19 % en 300 tarjetas [R, coincide con varias fuentes secundarias]. [Matiz del escéptico: es **un** experimento de campo de tarjetas de lealtad; no encontró réplicas ni metaanálisis [NV].]
- **Kettle y otros** (2016): concentrar pagos en una cuenta, sobre todo la más chica, sube la motivación porque la gente «infer overall progress in debt repayment from the greatest proportional balance reduction… within any one account». — [JCR](https://ideas.repec.org/a/oup/jconrs/v43y2016i3p460-477..html) [V*]. [Matiz del escéptico: un estudio de campo y tres experimentos con tarjetas de crédito. **Apoya el orden de bola de nieve** (la más chica primero); con avalancha el primer cierre puede tardar [I]. El mecanismo es el **porcentaje de una sola cuenta**, no el conteo de cuentas cerradas. «Marcar cada deuda cerrada» es una extensión del informe [I].]
- **Arte actual del camino**: una lámpara sobre un buzo en un puf; objeto sin persona ni recorrido, 46 KB de WebP (día). Referencias del estilo: línea tinta #252B3A, colores planos, fondo vacío, 4:3. — [lamp-day.png](/home/user/Homecoming/arte/aprobadas/1-nuevas-11-dia/lamp-day.png), [sunrise-day.png](/home/user/Homecoming/arte/aprobadas/1-nuevas-11-dia/sunrise-day.png). [V escéptico, código: `lamp` solo se usa en la hoja «Cuánto del camino llevás», dentro de `.card-art` de **96×72 px**. En ese hueco, la casa mide 27 px y el marcador 13×19 (cruces, hecho 8, [V escépticos F1 y F5]): un camino con hitos no se lee. Un hueco más grande es cambio de pantalla y va primero al spec.]

### Inferences
- «Camino» pide **origen, recorrido y destino** visibles; la lámpara no tiene ninguno: por eso «no promete tanto» [I].
- Con Nunes/Drèze, el camino debería empezar con algo ya recorrido (plan armado, horas ya traídas) [I]. [Ojo del escéptico: el prompt 1 pide «todas celestes», o sea cero baldosas encendidas al empezar; contradice esa lógica.] Con Kettle, ~~marcar **cada deuda cerrada**, no solo el porcentaje~~ [corregido: el mecanismo que Kettle apoya es el porcentaje de una cuenta; marcar cada deuda cerrada es una extensión [I]].
- Para que sea dinámico sin que el código dibuje: pedir al modelo **dos versiones del mismo dibujo** (apagado y encendido) y que el código muestre una parte según el avance, como los 7 niveles del tarrito; ~4 archivos de 50–60 KB con día y noche [I]. [Matices del escéptico: (a) son ~400–480 KB más, o sea +0,35 s con 10 Mbps y +2,2 s con 1,6 Mbps en la primera apertura, justo lo que la sección 3 quiere bajar: solo tiene sentido después de sacar el arte del script. (b) 4 archivos son 4 estados, no 8 baldosas. (c) «Dos versiones idénticas» no salen idénticas de un modelo de imagen: para los niveles del tarrito (v7.41) hay precedente con intermedios del modelo alineados con `herramientas/tarrito_niveles.py`, pero cuesta una herramienta de alineación. Alternativa [I]: pedir **una** imagen base y las baldosas como piezas sueltas con transparencia. Cruces, hecho 9: el modelo solo controla proporciones, no tamaños exactos.]

**Tres candidatos ticos** [I, sobre la sección 4]:

| Candidato | A favor | En contra |
|---|---|---|
| **1. De la acera a la puerta**: baldosas celestes hasta la puerta índigo y el corredor con la mecedora; cada deuda pagada enciende una baldosa | Coherente con «horas a casa» y «Llegaste a casa»; ~~reusa la casa aprobada~~ [corregido: con ese prompt el modelo dibuja otra casa, parecida pero no la aprobada]; ~~corredor respaldado por la ley de 2025~~ [corregido: la ley es de la casa de adobe y bahareque; el corredor calza, la casa no]; sin personaje | La bienvenida ya usa esa casa (repite); recorrido corto; sin persona. [Agregado por el escéptico: **no es nuevo**, la casa aprobada ya trae la acera de baldosas celestes al frente (`house-day.png` y la bienvenida); 8 baldosas fijas contra 3 a 5 deudas de los ejemplos; no se lee a 96×72] |
| **2. La carreta en el camino**: carreta cargada que sube hacia una casa en la loma con cafetal; la carga baja con cada deuda | UNESCO y símbolo; el boyero es «a tu ritmo»; «trabajo» = horas de vida | Aire de souvenir; rojo fuera de paleta; rueda difícil en estilo plano; se lee rural y antiguo; bueyes cargando = peso de deuda |
| **3. Piedras en la quebrada**: cruzar de piedra en piedra hasta la casita; cada piedra = una deuda | Calza con Kettle; tico sin cliché; número de piedras ajustable | Choca con la decisión pendiente del arte de bola de nieve (dominó, bolinchas o piedras); el agua da ansiedad; avance a saltos; sin fuente propia |

Recomendación original (criterio, no dato): 1 como arte del camino; 2 como sticker o momento; 3 se decide junto con la bola de nieve. Probar con 5 personas. [Matiz: el escéptico no rechaza el candidato 1, pero muestra que es el que más repite lo que ya existe y que su prompt no sirve como está. Wilmer pidió «otro prompt de camino tal vez o algo tico». F5 tiene escenas de camino propias; esta recomendación no las compara. La comparación va a la síntesis.]

### Revisión del candidato 1 y de los prompts (escéptico, §2b)
**Lo bueno** [V escéptico]: es coherente con la marca (horas a casa, «Llegaste a casa», el logo de la «h» con puerta), no necesita personaje, no cae en postal turística, y tiene origen, recorrido y destino. Es la opción más barata en idea. Dos cosas buenas para conservar: el camino de baldosas con la puerta entreabierta ya existe como idea sin arte nuevo (`door-day.png` está aprobada, con tapete y matera), y la sugerencia de que el código solo recorte y muestre piezas, como el tarrito.

**Lo que no se sostiene o no se vio:**
1. **No es nuevo.** La casa aprobada ya trae la acera de baldosas celestes al frente (`arte/aprobadas/1-nuevas-11-dia/house-day.png` y la bienvenida). El candidato 1 es el que más repite lo que ya existe. El informe original lo anotó como «contra» y lo recomendó igual.
2. **«Reusa la casa aprobada» es falso con el prompt tal como está.** El prompt le pide al modelo dibujar de nuevo una casa («paredes durazno, techo índigo, rejas…»): saldrá una casa parecida, no la aprobada. Para reusar la aprobada hay que pedir solo el camino o las baldosas como piezas recortadas (como `house_chair`, `house_bush`, `house_agave` de v7.40) y que el código las coloque. Eso sí cumple la regla 8.
3. **Ocho baldosas fijas contra deudas variables.** Con «cada deuda pagada enciende una baldosa» (Kettle), con 3 deudas sobran cinco. Si las baldosas siguen el porcentaje, ya no es «cada deuda cerrada». El informe original no lo resuelve.
4. **No se lee donde vive el camino hoy** (96×72 px, ver arriba). Ocho baldosas separadas a ese tamaño son ilegibles, y los prompts del repo piden «detalles menores a 3 % del ancho, fuera». Hace falta decir dónde irá (¿Progreso, grande?).
5. **Peso:** ver el punto (a) de arriba (+400–480 KB).
6. **«Dos versiones idénticas» no salen idénticas** (punto (c) de arriba).

**Los tres prompts frente a las convenciones del repo** (`arte/prompts/arte-v729.md` y `plan-v753.md`, bloque común) [V escéptico]:

| Convención del repo | Los prompts del informe original |
|---|---|
| Van en **inglés** (como los prompts de stickers) | Están en español |
| PNG **transparente** con alfa real; sin rectángulo de papel | Piden «fondo papel #F6F1E7 liso» |
| 4:3, 1448×1086, **grupo centrado**, ~80 % del ancho, parte baja, 18 % de arriba vacío | «Casa en el tercio superior derecho», acera desde la esquina |
| Vista 3/4 desde arriba, **naturaleza muerta** pequeña; legible a 96×72 | Escena con camino que serpentea y casita lejana |
| **Una** sombra plana albaricoque en el piso | «Sin degradados ni sombras» (contradice el arte aprobado) |
| Lista AVOID: texto, símbolos ₡ $, etiquetas con forma de sticker (regla 9), objetos de otras piezas | Solo «sin texto, sin personas, sin ranas ni tucanes» |
| Paleta: #252B3A, #304DB5, #DBE5F1, #F2A97E, #F8DCC8, #F6F1E7 | Los hex coinciden con las instrucciones del repo |

La paleta y la idea de que lo dibuje el modelo cumplen la regla 8; la forma, no. Cruces, hecho 9: los prompts aprobados de `arte/prompts/` están en inglés y piden PNG transparente y naturaleza muerta; los nuevos están en español y hay un solo precedente en español, sin prueba; varios piden «versiones idénticas» o «mismo lienzo». Para el prompt 2, «el rojo real se traduce a albaricoque» está bien pensado, y cruces, hecho 6, lo respalda: `herramientas/noche_nueva.py` proyecta cada píxel entre **dos** colores de la paleta del arte y no se rompe con colores ajenos, pero los lava (el verde sale menta pálido, los grises casi papel, el rojo salmón) [V escépticos F5 y F6]. Por eso las piezas nuevas se piden solo con la paleta del arte. El prompt 3 depende de la decisión pendiente del dominó, bolinchas o piedras (el informe lo dice).

**Tres direcciones de prompt** (texto original, sin cambios; **no usar tal cual**): adjuntar `lamp-day.png`, `house-day.png` y `sunrise-day.png`; la noche se genera aparte con el script.

1. **Acera a la puerta.** «Ilustración plana de línea como las referencias: contorno tinta #252B3A; colores planos índigo #304DB5, celeste #DBE5F1, albaricoque #F2A97E, durazno #F8DCC8, fondo papel #F6F1E7 liso, sin degradados ni sombras. Casa tica de barrio (paredes durazno, techo índigo, rejas, corredor con mecedora) en el tercio superior derecho. De la esquina inferior izquierda sale una acera de 8 baldosas bien separadas que serpentea hasta la puerta índigo entreabierta, con luz cálida adentro. Dos versiones idénticas: baldosas todas celestes y todas albaricoque. 4:3, 40 % de abajo tranquilo. Sin texto, sin personas, sin ranas ni tucanes.»
2. **Carreta en el camino.** «Mismo estilo y paleta. Carreta típica de dos ruedas de disco, caja durazno con barandas, cargada con 5 sacos, tirada por dos bueyes sin detalle de ojos, por un camino de lastre en curva hacia una casita en una loma con hileras de cafetal en índigo; cuatro mojones. Rueda con un solo diseño simple (círculos concéntricos y un colocho), sin mandala; el rojo real se traduce a albaricoque. Dos versiones: con 5 sacos y con 2. Sin texto, sin personas, sin aire de souvenir.»
3. **Quebrada con piedras.** «Mismo estilo y paleta. Quebrada baja y tranquila, agua celeste con rayas de tinta; seis piedras redondas en diagonal de la orilla izquierda a la derecha, con espacio entre ellas. En la orilla derecha, una casita tica con la ventana encendida y un yigüirro pardo sencillo en la baranda. Vegetación índigo plana. Dos versiones: piedras todas celestes y todas albaricoque. 4:3. Sin texto, sin personas, sin animales de postal.»

**Qué hacer con ellos** [recomendación del escéptico, §4]: reescribirlos con el bloque común del repo y mandar primero una prueba de **una** imagen.

### Gaps
- No vi las metáforas de Forest, Habitica ni Monarch (otro investigador cubrió las imágenes `f2-`); sin datos de uso de ninguna.
- Sin evidencia de que un camino estático mejore la motivación en deuda; Nunes/Drèze y Kettle vienen de lealtad de clientes y tarjetas de crédito en EE. UU. y Canadá.
- «Pasar la quebrada» como frase tica: sin fuente.
- Nunes/Drèze: un experimento, sin réplica verificada [NV].
- Falta decidir el **tamaño y el lugar** del camino antes de pedir arte (un dibujo con 8 baldosas a 96×72 no se lee).

---

## 6. ¿Dibujos chicos en las hojas?

### Takeaway
Ni Apple ni Material hablan de ilustración en hojas; sí piden que sean cortas y enfocadas, y Apple pide una a la vez. ~~Apps reales usan arte en hojas de **celebración o explicación** (Finch) y lo omiten en las de elegir o llenar (Headspace).~~ [corregido: son **dos ejemplos (n = 2)**, de imágenes de tienda que cada app eligió; no hay «patrón». Finch muestra la hoja bonita y Headspace la funcional.] ~~Lo que Homecoming ya hace (dibujo chico arriba a la derecha en 9 de 17 hojas) calza con ese patrón.~~ [corregido: sin patrón no hay con qué calzar. Además, son **9 de las 17 hojas que capturó el inventario**; el código v7.57 tiene unas 25 funciones `sh*` que abren hojas (`shTotal`, `shStk`, `shYearly`, `shSync*`, `shSetField`…), así que 17 no es «las hojas de la app» [V código escéptico].] No hay evidencia a favor ni en contra del dibujo chico en hojas de apps de plata; hay que decidir dónde se ve [I].

### Cited Findings
- Apple: la hoja sirve para «requesting specific information… or presenting a simple task»; una hoja a la vez; agarrador y cierre deslizando. Nada de imágenes. — [HIG Sheets](https://developer.apple.com/design/human-interface-guidelines/sheets) [V; el escéptico releyó el texto completo: «Display only one sheet at a time»; última actualización 24 mar 2026]
- Material: las hojas modales dan «additional room for content, iconography, and actions»; los diálogos son «purposefully interruptive, so they should be used sparingly». Sin ilustraciones. — [BottomSheet.md](https://github.com/material-components/material-components-android/blob/master/docs/components/BottomSheet.md), [Dialog.md](https://github.com/material-components/material-components-android/blob/master/docs/components/Dialog.md) [V*]
- NN/g (2023): las hojas son para «quick interactions», con botón de cerrar visible, **sin apilarlas** («Do not stack bottom sheets») ni reemplazar flujos. (2017) Los modales «interrupt the user's workflow». — [Bottom Sheets](https://www.nngroup.com/articles/bottom-sheet/), [Modal](https://www.nngroup.com/articles/modal-nonmodal-dialog/) [V*]
- **Homecoming apila hojas** [V código escéptico; hallazgo nuevo]: `openSheet` empuja la hoja anterior y `closeSheet` la restaura (v7.52; viene del cambio «una hoja abierta desde otra vuelve a ella» de v7.29, spec 6e8). Eso va **en contra** de «una hoja a la vez» (HIG) y de «no apilar» (NN/g). Es una excepción consciente o hay que revisarla; no se puede decir que «ya calza». Es una de las preguntas para Wilmer.
- **Finch**, hoja «You & Sam are now Goal Buddies!»: los pájaros asoman ~~unos 100 px~~ [corregido: ~145 px [V escéptico, imagen]] sobre el borde de arriba, y llevan pompones; luego título, una línea, dos casillas y un botón. Son la mascota grande, no un dibujito en la esquina. — `imagenes/f1-finch-tienda-5-hoja.jpg` [V, imagen]
- **Headspace**, hoja «Choose a length»: título y dos opciones, sin dibujo. — `imagenes/f1-headspace-tienda-4-hoja.jpg` [V, imagen]
- **Homecoming v7.57** (conteo mío, 17 hojas del inventario): con dibujo chico (~~de 55 a 90 px a ojo~~ [corregido: el `.card-art` mide **96×72 px** en CSS [V escéptico]], arriba a la derecha) pagos del mes, historial, plata extra, lo básico, entradas y salidas, camino, ¿Y si…?, gasto del año y «¿Cuál me conviene?» (9); sin él «Ya pagué», deuda, «Cuánto pago al mes», agregar al ahorro, álbum, Más, historial de pagos y respaldo (8). [El escéptico contó lo mismo en las 4 imágenes de inventario [V].] — [inventario 1–3](/home/user/Homecoming/docs/investigacion/2026-10-05/finerd/imagenes/inventario-v757-1.jpg)
- Ya decidido por Wilmer: en las hojas el arte va chico, nunca en franja. — [LENGUAJE.md](/home/user/Homecoming/docs/investigacion/2026-10-05/finerd/maquetas/LENGUAJE.md)

### Inferences
- **Ayuda** cuando la hoja es un momento (celebrar, explicar, vacío) o abre con una frase de explicación. **Es ruido** cuando abre directo con un campo (con teclado el espacio escasea), cuando el dibujo se repite o cuando empuja el botón fuera de pantalla a 320 px [I; sin prueba de usuarios].
- **Riesgo contra el dibujo en hojas que explican** [agregado por el escéptico, contra la inferencia anterior]: el efecto de «detalles seductores» en la literatura de aprendizaje multimedia. Ilustraciones decorativas junto a contenido que se quiere entender bajan un poco la retención y más la transferencia (Rey 2012, metaanálisis; Sundararajan y Adesope 2020) [R para las cifras; el concepto sí lo confirmó en Wikipedia [V*]]. Aplica a «¿Cuál me conviene?», «¿Y si…?» y «Lo básico», que son hojas de explicación con dibujo. Es **un riesgo a probar**, no una prueba.
- Si hay que recortar en las hojas de puro formulario (Ya pagué, Deuda, Cuánto pago al mes, Ahorro), el arte no se pierde. Opciones [I]: (a) mostrarlo solo en el **primer** uso; (b) pasarlo a estados vacíos y celebraciones (lo que hace Finch; un solo ejemplo); (c) una galería «Los dibujos de Homecoming» en Ajustes; (d) un dibujo que *asoma* sobre el borde solo en hojas de celebración. [Ojo del escéptico: la opción (d) es lo que hace Finch (un dibujo **grande**); no es lo que hace Homecoming.]
- Mantener lugar y tamaño iguales evita que cada dibujo se lea como contenido nuevo [I].
- Con la app nativa, las hojas del sistema siguen la guía de Apple («una a la vez») [I]. Revisar la pila entonces.

### Gaps
- `m3.material.io` bloqueado: sin la guía actual de Material 3. Tampoco Atlassian, ServiceNow ni Carbon.
- Sin estudio de que un dibujo chico en una hoja suba o baje el éxito de la tarea.
- Solo vi 2 hojas de apps reales (Finch, Headspace), de la tienda.
- Falta probar el riesgo de «detalles seductores» en las hojas que explican.

---

## 7. Caminos nuevos (direcciones que Wilmer no pidió)

### Takeaway
Seis ideas con evidencia y contra. Las de mejor relación evidencia/costo: sacar el arte del script para que la casa se vea antes (ahora **medido** por el escéptico; vale en la PWA), y una casa que se ilumina con el avance usando piezas pequeñas.

### Cited Findings
1. **Una bienvenida sin pantalla de bienvenida**: abrir en la primera pregunta, la casa como franja arriba y «Ver con datos de ejemplo» y «Ya uso Homecoming en otro teléfono» como enlaces chicos.
   - *Evidencia*: onboarding «optional» y «postpone nonessential setup» ([HIG](https://developer.apple.com/design/human-interface-guidelines/onboarding) [V]); «Skip onboarding whenever possible» y tutoriales sin beneficio medido ([NN/g](https://www.nngroup.com/articles/mobile-tutorials/) [V*]; trata de tutoriales, no de bienvenidas); Duolingo deja hacer una lección antes de pedir cuenta ([resumen](https://screensdesign.com/articles/duolingo-onboarding-design/) [R]; verificado 7 oct: Mobbin confirma una primera lección corta hacia la pantalla 12, no cuándo pide la cuenta [NV]).
   - *Contra*: la primera pregunta pide dinero; Gentler Streak y grug venden la privacidad al frente; 31 % de ticos no aguantaría un mes sin ingreso ([Delfino](https://delfino.cr/2024/05/1-de-cada-4-costarricenses-tiene-problemas-para-que-sus-ingresos-lleguen-a-fin-de-mes) [V*]; El Observador da otra cifra, 25 %, que no cuadra: ver sección 2); la bienvenida es el único lugar con espacio para arte grande, lo que Wilmer pide; las dos entradas secundarias («Ver con datos de ejemplo» y «Ya uso Homecoming en otro teléfono», v7.37) necesitan lugar.
2. **Una escena que cambia con la hora** (amanecer, mediodía, atardecer, noche), con piezas de cielo.
   - *Evidencia*: Tide Guide ganó por una paleta que sigue el cielo ([ADA 2026](https://developer.apple.com/design/awards/) [V*]); Apple pide recursos propios por modo ([HIG](https://developer.apple.com/design/human-interface-guidelines/dark-mode) [V]); las animaciones con `transform` ya funcionan ([web.dev](https://web.dev/articles/animations-guide) [V]).
   - *Contra*: día y noche hoy siguen el tema que elige la persona; la hora sería una tercera variable que choca con eso. Cada pieza cuesta arte y KB. Sin evidencia de que cambie lo que la gente hace [NV]. Pide arte nuevo con otra proporción (cruces, hecho 7) y la noche de cada pieza sale de `noche_nueva.py`, que lava los colores ajenos a la paleta (cruces, hecho 6).
3. **La casa que se arma o se ilumina con el avance** (en Progreso u Hoy, no en la bienvenida): ventanas encendidas, puerta abierta, jardín.
   - *Evidencia*: Finch y Harvee ([ADA 2026](https://developer.apple.com/design/awards/) [V*]; Harvee es finalista); UbiFit [R]; Nunes/Drèze y Kettle (sección 5); el tarrito de 7 niveles prueba que se puede (~630 KB, [medido](/home/user/Homecoming/app/index.html)).
   - *Contra*: Progreso ya tiene el tarrito que se llena (dos metáforas compiten) [I]; un plan de 3 años deja una casa a medias años; la regla de no mostrar tristeza por culpa de la persona; 7 niveles cuestan ~0,6 MB. Versión barata: piezas de 8–12 KB que se prenden (probarlas con la prueba que mueve cada pieza, cruces, hecho 9).
4. **Un compañero que recibe** (el tarrito con gafas en el corredor, solo o junto a la casa).
   - *Evidencia*: 3 de 10 capturas abren con personaje; Apple premió a Gentler Streak ([ADA 2024](https://developer.apple.com/design/awards/2024/) [V*]) y nombró finalista a Harvee ([ADA 2026](https://developer.apple.com/design/awards/) [V*]) por personajes con estado [corregido por mí: el original decía «premió a Harvee y Gentler Streak»; el escéptico confirma que Harvee es finalista, y la sección 1 del original ya lo decía; él no marcó esa diferencia]; `jarF` ya está en el archivo, sin KB nuevos.
   - *Contra*: el tarrito es ahorro y en la bienvenida nadie tiene ahorro; las gafas oscuras suenan a «cool» y la app dice «sin juicios»; un personaje que habla cae mal con deuda grave (barrido anterior sobre Cleo y Dave). [Cruces, hecho 4: «no hay app de deudas con mascota» es falso; Charlie (2021) tiene un pingüino, hace planes de deuda y la compró Chime [R: solo resúmenes de buscador de 5 medios bloqueados]. Dave tiene un oso con anteojos, pero es de adelantos de salario. Hay precedente de mascota en una app de deuda; F2 lo desarrolla.]
   - **Con la decisión de Wilmer** (el tarrito es personaje de marca, no el centro de la app): esta idea pierde peso como «estado de ánimo dentro de la app». F6 trata el tarrito o el chanchito como personaje de marca.
5. **La puerta que se abre al tocar «Empezar»** (el logo es una «h» con puerta).
   - *Evidencia*: movimiento «purposeful», breve y cancelable ([HIG](https://developer.apple.com/design/human-interface-guidelines/motion) [V]); `door` ya está en el archivo (66 KB día); grug ganó por detalles dibujados ([ADA 2026](https://developer.apple.com/design/awards/) [V*]).
   - *Contra*: «let people cancel motion»; suma 0,3–0,6 s la primera vez; pide una puerta abierta nueva (~10 KB) y reemplazo con reducir movimiento. En nativo, F7 cubre la animación (Lottie o Rive).
6. **Fechas y estaciones ticas** (verano o invierno, 15 de setiembre, Navidad con el aguinaldo).
   - *Evidencia*: solo la lógica de aguinaldo que la app ya tiene ([CLAUDE.md](/home/user/Homecoming/CLAUDE.md)) y Tide Guide.
   - *Contra*: sin estudio; una variante por fecha; un dibujo festivo junto al gasto de diciembre puede empujar a gastar [I]. La de menor prioridad.
   - [Cruces, hecho 19: «Navidad sin portal ni figuras religiosas» lo decidió el investigador de F5, no Wilmer; no aparece en ESTADO, BITACORA ni el spec. Va como pregunta en F5, no en este frente.]

### Inferences
- Arreglar *cuándo* se ve el arte (sección 3) rinde más que sumar arte: sin eso, cada idea suma segundos a la primera apertura [I; ahora con medición del escéptico, en la PWA]. En nativo, la premisa cambia.
- Las ideas 2, 3 y 4 se prueban con piezas de 5–15 KB; la 1 y la 5 no piden arte grande nuevo [I].
- Ninguna tiene prueba con personas ticas; probar 5 antes de pasarlas al spec (regla 1). Para la casa en una app de deudas, que una de las 5 personas tenga deuda de vivienda [I escéptico].

### Gaps
- Sin evidencia de que una escena viva o una casa que se arma haga pagar más rápido o volver a la app.
- Sin datos de uso por hora del día en Costa Rica.

---

## Lo que queda por hacer (del escéptico, en orden de utilidad)

1. Repetir la medición en un iPhone real con la v7.57: primer pintado, casa, botones y segunda apertura. [I, mío: con la app nativa, medir el paquete en vez de la carga web.]
2. Medir cuánto del arte que baja después se nota si la persona sigue a la pantalla Hoy en menos de 20 s.
3. Probar el camino con 5 personas ticas. Antes hay que decidir el tamaño y el lugar: un dibujo con 8 baldosas a 96×72 no se lee.
4. Reescribir los prompts con el bloque común del repo y mandar primero una prueba de **una** imagen.
5. Preguntar a Wilmer si la pila de hojas se queda (choca con Apple y NN/g).

---

## Fuentes evaluadas

| Fuente | Quién y sesgo | Método o límite |
|---|---|---|
| Apple HIG y Design Awards 2023–2026 | Apple; normas y premios de su ecosistema | HIG: texto completo, releído por el escéptico en la API de documentación [V]. Premios ADA: [V*] (WebFetch). Harvee y Katha Room son finalistas |
| Fichas de App Store (9) y la de Monzo | Cada empresa; publicidad, no la pantalla real | Capturas bajadas el 7 oct. [V]; el escéptico miró las 10 imágenes; la de Monzo la bajó él y no está guardada |
| NN/g (6 artículos) | Consultora que vende cursos; investigación propia | WebFetch [V*]. El de imágenes decorativas (2023) es opinión de la consultora, no un estudio; el de tutoriales (2020) trata de tutoriales, no de bienvenidas ni de ilustración |
| Material Components, web.dev, MDN | Google y Mozilla; documentación | [V*] y [V]. Una frase de web.dev que el informe citaba entre comillas era paráfrasis |
| Medhi et al. 2009; CGAP 2014 | Microsoft Research India (arbitrado); ONG con donantes | No alfabetizados (Bangalore, India y África); viejos; el informe mismo dice que calzan poco |
| Delfino.cr, Teletica, La Nación | Prensa tica; Delfino cita al BCCR | Notas informativas [V*]; presentan la exposición de pulperías y «Fauna Tica» como identidad local y tributo nostálgico, no como cliché ni como crédito |
| Nunes/Drèze; Kettle et al. | Revistas arbitradas (JCR) | Solo resumen vía IDEAS/RePEc [V*]. Nunes/Drèze: un experimento de campo de lealtad, sin réplica verificada. Kettle: un estudio de campo y tres experimentos con tarjetas |
| Fogg (Stanford), semiótica fintech de Indonesia, foto de empleado (Riegelsberger y Sasse 2004), Rey 2012 y Sundararajan y Adesope 2020 | Académicos | Solo resúmenes del buscador [R]; PDFs bloqueados; ninguno trata de un dibujo en la bienvenida de una app de deudas |
| QuitAI y Desdeuda | Apps de un solo desarrollador cada una | Fichas de tienda [V*]; sin datos de uso ni de efecto |
| Medidas de carga del escéptico | Chromium 1194 y WebKit de Playwright para Linux | Emulación; no es iPhone ni Safari de iOS; sin Netlify real |
| Resúmenes del buscador | Sin control de fuente | [R], marcados |

---

## Tabla de imágenes guardadas

Carpeta `docs/investigacion/2026-10-07/bienvenida-arte/imagenes/`; JPG de 24 a 311 KB. Marcas de terceros: solo referencia interna. † = la bajó la investigación anterior el 6 oct. y la vi el 7 oct. La captura de Monzo que el escéptico usó para contar palabras **no está guardada**.

| Archivo | Qué muestra | URL de origen | Fecha |
|---|---|---|---|
| `imagenes/f1-finch-tienda-1.jpg` | Finch: pájaros abrazados, titular de 4 palabras | https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/6f/a9/fe/6fa9feb6-41c9-7c26-0f5c-296558c9f0f1/iPhone_social_large_01.jpg/600x1303bb.jpg | 2026-10-07 |
| `imagenes/f1-finch-tienda-5-hoja.jpg` | Finch: hoja de celebración con los pájaros asomando | https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/79/1d/c2/791dc207-24ec-5d17-ae7f-2faafaf7bdbc/iPhone_social_large_05.jpg/600x1303bb.jpg | 2026-10-07 |
| `imagenes/f1-finch-tienda-7-racha.jpg` | Finch: racha de 30 días frente a un sol | https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/41/4e/5b/414e5b53-e6b8-588d-3894-a311fe1c89e3/iPhone_social_large_07.jpg/600x1303bb.jpg | 2026-10-07 |
| `imagenes/f1-headspace-tienda-1.jpg` | Headspace: punto naranja con cara, «Award Winning» (2 palabras) | https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/a6/6a/34/a66a34be-23c7-04d3-14b9-f37278ac89e3/1.png/600x1298bb.jpg | 2026-10-07 |
| `imagenes/f1-headspace-tienda-4-hoja.jpg` | Headspace: hoja «Choose a length» sin dibujo | https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/8d/9c/a9/8d9ca98c-46ee-587f-1cef-de6298093e0e/4.png/600x1298bb.jpg | 2026-10-07 |
| `imagenes/f1-duolingo-tienda-1.jpg` | Duolingo: lista de cursos y botón de 5 palabras | https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/6e/ef/30/6eef3023-de04-3b29-21f8-a993245b9abd/iPhone6.5_-_Default_-_first_screen_adapt_Var_2_01.jpg/600x1299bb.jpg | 2026-10-07 |
| `imagenes/f1-calm-tienda-1.jpg` | Calm: foto de lago, titular de 7 palabras y ~13 más | https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/59/bc/81/59bc81b2-1c07-6976-1f68-957878db2bcc/App_Store_iOS_Day_-_1__U005b6.9in_U005d.jpg/600x1304bb.jpg | 2026-10-07 |
| `imagenes/f1-grug-tienda-1.jpg` | grug (ADA 2026): sol a mano y 4 líneas (~21 palabras) | https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/90/1a/6b/901a6b1c-73ed-01d5-9487-9e10f7403329/5E10394A-3ED5-45C4-9875-4C220EE5B109-grug_appstore_01.png/600x1298bb.jpg | 2026-10-07 |
| `imagenes/f1-katha-room-tienda-3.jpg` | Katha Room (finalista ADA 2026), captura 3: tarjetas con arte Gond | https://is1-ssl.mzstatic.com/image/thumb/PurpleSource221/v4/2a/cc/46/2acc468d-187b-76cc-e65f-b03210311d02/3.jpg/600x1300bb.jpg | 2026-10-07 |
| `imagenes/f1-harvee-tienda-1.jpg` | Harvee (finalista ADA 2026): avatar flotando, 6 palabras y sellos | https://is1-ssl.mzstatic.com/image/thumb/PurpleSource221/v4/4c/87/37/4c8737da-2ea1-447f-a2ca-7bc0bf738605/v3.4-ios-english-01.jpg/600x1298bb.jpg | 2026-10-07 |
| `imagenes/f1-gentler-streak-tienda-4.jpg` | Gentler Streak (ADA 2024), captura 4: privacidad como titular y mascota | https://is1-ssl.mzstatic.com/image/thumb/PurpleSource221/v4/4d/d0/7c/4dd07c7b-9b01-e5ac-a29e-ece618aebf74/Valera_English_iPhone10.png/600x1300bb.jpg | 2026-10-07 |
| `imagenes/f1-nubank-tienda-1.jpg` | Nubank BR: tarjetas, 5 palabras, sin dibujos | https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/65/48/22/65482253-2686-eff7-2b39-805ab9faebe2/PT-01.png/600x1298bb.jpg | 2026-10-07 |
| `imagenes/f1-bn-movil-ingreso.jpg` † | BN Móvil: pantalla de ingreso con eslogan (App Store, captura 1); no es una bienvenida | https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/36/9c/b6/369cb68a-8cb9-0433-46d9-e7d2e1a91ee4/Asset_login-NA.png/600x1300bb.jpg | 2026-10-06 |
| `imagenes/f1-bac-inicio.jpg` † | BAC: «Buenos días, Ana» y cuentas, sin arte; inicio con la sesión abierta (Play, captura 2) | https://play-lh.googleusercontent.com/zFsuzP1JuSrQofC73wp8_WXXd0plgc0VMeld_CqsopIRls0EGWp0wVudTdix0mSHb_0O2RoqHIgWCWP-UStudw=h1600 | 2026-10-06 |
| `imagenes/f1-bcr-ingreso-rio-celeste.jpg` † | BCR: ingreso sobre foto de Río Celeste | https://www.bancobcr.com/wps/portal/bcr/bancobcr/soporte/ayuda/afiliacion_desde_bcrmovil/ | 2026-10-06 |
| `imagenes/f1-yape-crear-cuenta.jpg` † | Yape (Perú): «Crear cuenta», tres opciones de texto | https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/20/a9/52/20a9528c-5c1e-3d6c-0549-17f1805aa20b/3.jpg/600x1299bb.jpg | 2026-10-06 |
| `imagenes/f1-quitaai-camino-amanecer.jpg` † | QuitaAí: «Amanhecer», sol naciendo, «Jornada de quitação» | https://play-lh.googleusercontent.com/RKmhRTnGsBU-6CJiv6C27xObRK1-FZ5-D__v1m5p2B-OkNrap9l4FabAxRJy8eh-1jlufzSubfjkJCym8Tbs=w1440-h3200 | 2026-10-06 |
| `imagenes/f1-desdeuda-mi-plan-loma.jpg` † | Desdeuda: loma, bola de nieve, bandera y «fecha de libertad» | https://play-lh.googleusercontent.com/z3k-Gepegjcov45GK4RU73kfyTBukPQCL1mK7Am1bN0l8oGAm-1RCdpnSAw1RWTxYFlHL1TWRucpADTGqbh-jA=h1600 | 2026-10-06 |

**No pude bajar:** la primera pantalla real (first-run) de cualquier app; imágenes de «Behind the Design» de Apple (`devimages-cdn.apple.com`); fotos de la UNESCO (`ich.unesco.org`); las de los teardowns (hosts bloqueados).

---

## Hosts bloqueados

`EGRESS_BLOCKED`; ni el investigador ni el escéptico rodearon ningún bloqueo. Cada fila: el dominio, qué se iba a verificar y quién lo encontró. Para habilitarlos y verificar después (Network access → Allowed domains). **Total de este frente: 30 dominios** (24 del investigador y 6 nuevos del escéptico). Los dominios que los dos encontraron cuentan una vez.

| Host | Qué se iba a verificar | Quién lo encontró |
|---|---|---|
| `ich.unesco.org` | UNESCO, «Oxherding and oxcart traditions in Costa Rica»: año de inscripción (2008), descripción de la pintura y estilos regionales. [7 oct: responde 200 pero pone una prueba de «soy humano»; sigue sin leerse] | investigador y escéptico |
| `revistas.ucr.ac.cr` | Revistas de la UCR: carreta pintada, crítica de la imagen turística, pulperías. [7 oct: abre `revistas.ucr.ac.cr/index.php/ciep/` (números 955 y 958); `archivo.revistas.ucr.ac.cr` sigue cerrado] | investigador |
| `kimuk.conare.ac.cr` | Repositorio de CONARE: «Costa Rican green exceptionality», estampillas «Earthly Paradise», pulperías | investigador |
| `revista.drclas.harvard.edu` | «Behold the Tropical Arcadia»: cómo se construyó la imagen turística | investigador |
| `repositoriotec.tec.ac.cr` | Tesis del TEC sobre carretas y arquitectura en tierra y madera | investigador |
| `www.mep.go.cr` | MEP, «Diseños con identidad cultural» (jul. 2026), inspirado en la carreta | investigador |
| `www.dircultura.go.cr` | Dirección de Cultura (MCJ): documento sobre boyeo y carreta | investigador |
| `elmundo.cr` | Prensa: Día Nacional del Boyero; «colocho sarchiseño», inscripción 2008, viajes de café (fila compartida con `observador.cr` en la nota original) | investigador |
| `observador.cr` | Prensa: lista y fechas de símbolos nacionales (colibrí, el 19.º) (fila compartida con `elmundo.cr` en la nota original). [7 oct: abrió, y las dos verificaciones chocan, así que no se elige a ciegas. CRHoy (27 feb 2024): «el emblema nacional número 19» [V, VF-9]. El Observador (28 feb 2024): «el número 19», pero el mismo diario (26 feb 2024) dice «el vigésimo» y (18 abr 2025) «más de 20» [VC-19]. Dos medios dicen 19 y uno se contradice solo: no citar el ordinal; segundo debate el 27 feb 2024 con 40 votos] | investigador |
| `screensdesign.com` | Teardowns de la primera pantalla de Duolingo y Finch (palabras y arte reales de adentro) | investigador (el escéptico no lo volvió a probar) |
| `goodux.appcues.com` | Teardowns de la primera pantalla de apps (palabras y arte reales) | investigador (el escéptico no lo volvió a probar) |
| `tearthemdown.substack.com` | Teardown de la primera pantalla de Headspace (carrusel de ventajas y 17 pasos) | investigador (el escéptico no lo volvió a probar) |
| `lazyweb.com` | Teardowns de la primera pantalla de apps (palabras y arte reales) | investigador (el escéptico no lo volvió a probar) |
| `craftinnovations.global` | Teardowns de la primera pantalla de apps, entre ellos Nubank (palabras y arte reales) | investigador |
| `www.apple.com` | Nota de prensa de los ADA 2025 (se usó `developer.apple.com`) | investigador (el escéptico no lo volvió a probar) |
| `m3.material.io` | Material 3: hojas inferiores y diálogos | investigador (el escéptico no lo volvió a probar) |
| `atlassian.design` | Reglas de sistemas de diseño para ilustración en modales | investigador |
| `horizon.servicenow.com` | Reglas de sistemas de diseño para ilustración en modales | investigador |
| `carbondesignsystem.com` | Reglas de sistemas de diseño para ilustración en modales | investigador |
| `pmc.ncbi.nlm.nih.gov` | Investigador: estudio EEG PMC11142986, imágenes decorativas y carga cognitiva. Escéptico: PMC4863498, artículo que el buscador asoció a credibilidad y diseño (abstract y cifras). [7 oct: la raíz abre; cada artículo responde 200 con una pantalla de reCAPTCHA y no se resolvió; los dos siguen [R]] | investigador y escéptico |
| `msbfile03.usc.edu` | PDF de Nunes y Drèze (progreso regalado) | investigador |
| `makeabilitylab.cs.washington.edu` | PDF de UbiFit Garden (CHI 2008) | investigador |
| `www.oecd.org` | Ficha PISA 2022 de Costa Rica: educación financiera | investigador |
| `developers.google.com` | Página de WebP: ahorro frente a PNG y JPEG | investigador |
| `crhoy.com` | Nota «Costa Rica tiene un nuevo símbolo nacional: las casas de adobe y bahareque»: fecha de sanción, artículos y si describe la casa como la describe Teletica. [7 oct: abrió con `curl`; la nota es del primer debate y no describe la casa] | escéptico |
| `bufetedecostarica.com` | Facsímil del texto íntegro de la Ley 10.693 (Alcance 69, 2025): artículo 1 y si menciona paredes, techo de teja o corredores. [7 oct: abrió con `curl`; no menciona paredes, techo ni corredores] | escéptico |
| `ejournal-social.upi.edu` | Estudio de confianza visual en apps fintech de Indonesia: método (¿usuarios o análisis de pantallas?) y qué dice de las ilustraciones | escéptico |
| `www.arxiv.org` | `arxiv.org/abs/2204.10858`: no se sabe de qué trata; lo traía el buscador junto a confianza e interfaces | escéptico |
| `credibility.stanford.edu` | Proyecto de credibilidad web de Stanford (Fogg): 46,1 % de comentarios sobre el «look» del sitio, muestra y año | escéptico |
| `mobbin.com` | Pantallas de bienvenida reales de apps de finanzas (palabras y área de arte de adentro). [7 oct: abre sin cuenta; pide cuenta para los flujos; las imágenes viven en hosts cerrados] | escéptico |

Sin volver a probar, siguen bloqueados los de la investigación anterior (`monzo.com`, `nubank.com.br`, `design.duolingo.com`, `www.uala.com.ar`, entre otros; ver `hosts-bloqueados.md`); no cuentan en el total. Dos URL dieron 404 (no es bloqueo): `es.wikipedia.org/wiki/Símbolos_de_Costa_Rica` y `en.wikipedia.org/wiki/Endowed_progress_effect`.

**Abrieron** (investigador y escéptico): `apps.apple.com`, `is1-ssl.mzstatic.com`, `developer.apple.com` (incluida la API de documentación `/tutorials/data/design/human-interface-guidelines/*.json`, de donde el escéptico leyó los textos completos de HIG), `www.nngroup.com`, `web.dev`, `developer.mozilla.org`, `github.com`, `microsoft.com`, `www.cgap.org`, `ideas.repec.org`, `delfino.cr`, `www.teletica.com`, `www.nacion.com`, `en.wikipedia.org`, `play.google.com` (solo la búsqueda de Desdeuda, con poco contenido).

---

## Cómo llegué aquí

**El investigador (notas originales).**
- **Supuse** que las capturas de tienda dicen algo de la primera impresión, aunque son lo que marketing quiso mostrar, y que Homecoming se parece más a una app de hábitos con personaje (Finch, Gentler) que a un banco.
- **Pesé más** lo abierto en fuente primaria (Apple, NN/g, ADA, prensa tica) y mi medición de carga; **menos** los resúmenes del buscador.
- **Dudas**: las cifras de carga son de emulación en Chromium, no de iPhone ni de Netlify. Los tres candidatos y las tres opciones de bienvenida son inferencias mías, sin prueba con personas.
- **Sesgos**: busqué apoyo para «más arte» porque Wilmer lo pidió, y casi todas las apps con arte son premiadas, no una muestra neutra. Me inclino por motivos con sello (ley, UNESCO, ministerio), que puede dejar fuera lo vivo sin sello. Falta voz de ilustradores ticos reales.

**El escéptico.**
- **Supuso** que lo que el informe afirma de una fuente se puede comprobar abriéndola, y que sus medidas en Chromium y en WebKit de Linux dicen algo del iPhone solo en orden de magnitud.
- **Pesó más** lo que pudo abrir completo (el texto de HIG, el PDF de Medhi, el código del repo, las imágenes, sus mediciones) y menos los resúmenes de WebFetch [V*] y del buscador [R].
- **Dudas:** que el Service Worker sea red primero lo leyó en el código y lo probó en Chromium; en Safari de iOS el caché HTTP puede portarse distinto. El mecanismo de la pantalla en blanco de WebKit es una inferencia. Para el texto de la ley dependió de Teletica y de la ficha legislativa.
- **Sesgos:** vino a refutar, así que buscó donde podía encontrar errores y pudo dar menos espacio a lo que el informe acierta (casi todo lo verificable). Midió con las dos velocidades que el mismo informe eligió. Usó como vara las convenciones del repo, que no son leyes: Wilmer puede preferir otra forma para las piezas de escena. Hizo una nota de honestidad: un `grep` suyo mostró una vez los primeros 260 caracteres de la línea del diccionario de arte (solo el arranque del base64 de la primera imagen). No imprimió nada más de ella.

**El redactor de esta versión.**
- **Supuse** que las correcciones del escéptico son correctas donde mostró evidencia (imágenes, código, mediciones). No repetí ninguna medición ni abrí ninguna fuente de nuevo.
- **Dudas:** (1) 47 contra 53 palabras en la bienvenida: dejé las dos cifras sin resolver. (2) Las medidas del investigador y del escéptico difieren en la casa previa (0,40 y 1,05 s contra 0,26 y 0,74 s) y en la apertura sin límite (0,49 contra 0,34 s): reporté las dos. (3) Lo que digo de la app nativa es inferencia mía a partir de cruces.md y del encargo; no leí F7 ni F8. (4) Cambié «premió a Harvee» por «finalista» en la idea 4 por mi cuenta, con el escéptico como base indirecta, y lo dejé anotado.
- **Sesgos:** tendí a conservar todo lo que el escéptico no tocó, aunque su premisa («patrón», «premiadas») quedó más débil. Anoté los casos que vi; puede haber otros.
- **Skills:** no cargué ninguno. El entregable es un `.md` en una ruta fija del repo, pedida por nombre; `deep-research`, `docs` y `artifact-design` no aplican. Este informe todavía no pasó por el agente `revisor-entrega` (regla 12): lo hace el flujo después.

---

## Preguntas para Wilmer

1. **¿Qué hacemos con la bienvenida para que tenga más arte?** Opciones: A, la casa aprobada a todo el ancho; B, una escena nueva más alta; o abrir directo en la primera pregunta (idea 1).
   - **Recomendación:** B, con arte nuevo de otra proporción, y probarla con 5 personas, entre ellas una con deuda de vivienda.
   - **Por qué:** A solo sube la casa de 17 % a 24 % de la pantalla (203 px, no 335 px); para pasar de 35 % hace falta otra composición. No abrir directo en la pregunta: pediste más arte y la bienvenida es el único lugar donde cabe. Decidilo junto con F5: su bienvenida vertical 4:5 empuja «Empezar» unos 170 px y se sale de la primera pantalla en 375×667 y 360×740 (cruces, hecho 7).
2. **¿Reescribo los tres prompts del camino con el bloque común del repo y pido primero una sola imagen de prueba?**
   - **Recomendación:** sí, y pedir el camino o las baldosas como piezas sueltas con transparencia, no una casa redibujada.
   - **Por qué:** los prompts actuales están en español, piden fondo de papel y «sin sombras», y «dos versiones idénticas» no salen idénticas. Con una sola imagen base, el código coloca las piezas (regla 8).
3. **¿Qué camino probamos primero?** Acera a la puerta, carreta o quebrada.
   - **Recomendación:** una imagen de prueba del 1 y otra del 2, y elegís vos mirándolas. La carreta también sirve de sticker. La quebrada espera la decisión de dominó, bolinchas o piedras.
   - **Por qué:** el 1 es el más barato y el más coherente con «horas a casa», pero es el que más repite lo que ya tenés (la casa aprobada ya trae la acera de baldosas). Pediste «algo tico» y otro camino.
4. **¿Dónde vive el camino?**
   - **Recomendación:** en un espacio grande (Progreso u Hoy), no en el hueco de 96×72 px de la hoja «Cuánto del camino llevás».
   - **Por qué:** a ese tamaño un camino con hitos no se lee (la casa mide 27 px). Agrandar el hueco es cambio de pantalla y va primero al spec (regla 1).
5. **¿Mantenemos el dibujo chico en las hojas?**
   - **Recomendación:** sí, por ahora, como dijiste de «pagos de este mes». Probar con 5 personas si estorba en las hojas que explican («¿Cuál me conviene?», «¿Y si…?», «Lo básico»). Si hay que recortar en las de puro formulario, el arte pasa al primer uso, a estados vacíos y celebraciones, o a una galería en Ajustes.
   - **Por qué:** no hay evidencia a favor ni en contra; sí hay un riesgo conocido de los «detalles seductores» en hojas de explicación [R].
6. **¿Dejamos la pila de hojas (abrir una desde otra y volver a ella)?**
   - **Recomendación:** dejarla hoy y revisarla al pasar a nativo.
   - **Por qué:** choca con Apple («una a la vez») y con NN/g («no apilar»), pero fue decisión consciente de v7.29 y nadie probó que cause problemas.
7. **¿Seguimos con la casa de barrio aprobada o dibujamos una de adobe y bahareque como pieza nueva?**
   - **Recomendación:** seguir con la de barrio y no citar la ley de 2025 como respaldo.
   - **Por qué:** la ley declara símbolo a la casa de adobe y bahareque. La nuestra es de cemento y techo de lámina; ~~solo el corredor calza, y nadie leyó el articulado~~ [verificado 7 oct: el articulado se leyó y no describe la casa (ni paredes, ni techo, ni corredor); ni el corredor calza. La recomendación se refuerza].
8. **¿Dibujamos la pulpería y el fiado?**
   - **Recomendación:** no como tema central y no antes de probar con personas. Si se usa, la pulpería sola, sin la libreta de fiado.
   - **Por qué:** la fuente lo presenta como tributo nostálgico, y dibujar el fiado puede leerse como romantizar la deuda [I].
9. **¿Hacemos la mejora de carga (sacar el arte del script y poner la casa antes) en la PWA, o esperamos el paquete nativo?**
   - **Recomendación:** hacerla si la beta en PWA va a durar más que unas semanas; si el paso a nativo es pronto, esperar y empaquetar el arte.
   - **Por qué:** en emulación, los botones bajan de 3,4 s a 0,2 s (10 Mbps) y de 19 s a 0,9 s (1,6 Mbps). En nativo el arte va dentro del paquete y el problema se achica [I]. Toca la regla de «`index.html` autocontenido» y decidís vos.
10. **¿Dejamos el tarrito fuera de la bienvenida (opción C: el tarrito en el corredor)?**
    - **Recomendación:** sí; resolverlo en F6 como personaje de marca.
    - **Por qué:** en la bienvenida nadie tiene ahorro, las gafas oscuras suenan a «cool» y la app dice «sin juicios». Y dijiste que el tarrito no es el centro de la app.
