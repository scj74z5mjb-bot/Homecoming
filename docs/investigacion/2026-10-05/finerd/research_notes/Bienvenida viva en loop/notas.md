# Bienvenida viva en loop — notas de investigación (8 oct 2026)

Marcas: [V] fuente primaria leída · [V*] leída con herramienta que resume · [R] solo resumen del buscador · [I] inferencia · [NV] no verificado. «Medido» = en este entorno.
Cambio de alcance (Wilmer, 8 oct, por la coordinación): la pregunta 4 (WCAG 2.2.2, pausa, mareo) queda fuera; se mantiene solo «reducir movimiento». Lo que ya se había recogido de WCAG queda al final como «recogido antes del cambio, no usado».
Pasos usados: 38 de ~100 (contando cada llamada a herramienta, incluidas lecturas del repo y escritura). Un solo agente, sin subagentes.

## 0. Lo que ya existe en el repo (leído, [V repo])
- Casa v7.40: fondo `house-fondo-day/night.png` 1448×1086; piezas chair/bush/agave recortadas por diferencia contra `house-sin-piezas-day.png` (ChatGPT). CSS: `hcRock` 3,2 s ±3°, `hcSway` 4,6 s skewX ±1°, `hcSway2` 3,8 s ±2° con −1,1 s de desfase; `infinite`; `@media (prefers-reduced-motion:reduce){.house-r .hp img{animation:none}}` y regla global `*{animation:none!important}` (línea 186 de la copia sin WEBP). No hay pausa por `visibilitychange` para la casa (los listeners existen para sync, dayCheck y SW); el navegador la pausa solo (ver §5).
- `.onb-art{max-width:340px}`; arte 4:3 → 340×255 px a 390; lo dibujado de la casa es 1,92:1 → ~203 px de alto a 390 (F5 §2). En el lienzo 1448×1086, lo dibujado mide 1411×734 (68 % del alto): mirando la imagen, el techo arranca cerca del 25 % de la altura y la acera termina cerca del 92 %: hay **~25 % de cielo vacío arriba y ~7 % abajo** [V imagen, a ojo].
- Piezas descartadas: `mecedora-descartada.png` (1448×1086) y `plantas-descartada.png` (1491×1055: ni el mismo lienzo). Lección v7.40 (spec 6e9 H, l. 577): ChatGPT entregó las piezas sueltas más grandes, corridas y la mecedora cortada; sirvió generar la casa **sin piezas** y recortar por diferencia.
- F1 §7: idea 2 (escena por hora: choca con que día/noche hoy sigue el tema que elige la persona) e idea 5 (puerta que se abre al tocar «Empezar», ~10 KB, 0,3–0,6 s, cancelable con reducir movimiento). F1 §3: cada 100 KB de WebP más en el archivo suman ~0,08 s a 10 Mbps y ~0,5 s a 1,6 Mbps (PWA); en nativo el arte va en el paquete.
- F5 §2: escena 1 «la casa y su calle» (bus, pulpería, poste); vertical 4:5 **no cabe**: «Empezar» sale de la primera pantalla en 375×667 y 360×740 [V escéptico]. Escena 3 «el barrio que crece»: mejor en Progreso. F5 §7: piezas registradas; prueba apilar-y-restar con umbral (>0,3 % de píxeles con diferencia >24/255 = falla) más prueba de mover cada pieza; `noche_nueva.py` lava colores ajenos a la paleta; Rive admite WebP, Lottie con raster → dotLottie; runtime Rive ~1,67 MB iOS. F7 §3: piezas PNG/WebP + código es lo más barato; SwiftUI `repeatForever`, `KeyframeAnimator`, `PhaseAnimator`; Compose `InfiniteTransition`.
- F5 §10 sesgo regional: cerros sin nombre; Caribe sin estación seca; Puntarenas+Limón+Guanacaste 27 %; falta bici, casa sobre pilotes, cancha. F1 §4: evitar como protagonista rana, tucán, perezoso, volcán, playa, «Pura Vida»; auténtico y poco gastado: casa de barrio con corredor, pulpería, yigüirro discreto (ave nacional desde 1977 [V, F1]).
- Prompts del repo (`arte/prompts/arte-v729.md`, `plan-v753.md`): en inglés, bloque STYLE/FORMAT/AVOID, seis colores, un contorno #252B3A, vista 3/4 desde un poco arriba, sombra albaricoque plana, 4:3 1448×1086 PNG con alfa, solo de día, sin texto ni logos, lista de objetos de otras ilustraciones a evitar, y la línea de la regla 9 (etiqueta ovalada azul y amarilla).

## 1. Las cinco ideas A–E contra los criterios

### Takeaway
Ninguna idea sola cumple lo que pidió Wilmer (loop que siempre corre + renovar + carrito). La combinación que calza es **una sola escena 4:3 en el hueco de hoy: la casa aprobada más una franja de calle abajo y el cielo que hoy está vacío arriba, con un loop de cosas chicas, el carrito que llega la primera vez, y la puerta del logo al tocar «Empezar»**. C completa (barrio) rompe el tamaño de la casa o el alto; E es la única que da «significado» de punta a punta pero cuesta tres escenas.

### Cited Findings
- La bienvenida se ve **una vez** por instalación (más al cargar ejemplos o borrar todo): CLAUDE.md, «recorrido de 3 pasos que sale solo una vez» y el flujo `onbStep===0` [V repo]. Implicación [I]: un loop largo y variado rinde poco si solo se ve 10–20 s; rinde si la escena se reusa (Hoy, Progreso, ficha de tienda, redes).
- Apple HIG, Motion [V, JSON de la HIG]: «Add motion purposefully… Don't add motion for the sake of adding motion. Gratuitous or excessive animation can distract people and may make them feel disconnected or physically uncomfortable»; «Make motion optional»; «In apps, generally avoid adding motion to UI interactions that occur frequently». — https://developer.apple.com/design/human-interface-guidelines/motion
- Apple HIG, Accessibility [V, JSON]: con Reduce Motion activo, «ensure your app or game responds by reducing automatic and repetitive animations, including zooming, scaling, and peripheral motion»; «Replacing transitions in x-, y-, and z-axes with fades to avoid motion». — https://developer.apple.com/design/human-interface-guidelines/accessibility
- web.dev [V, citado en F1]: animar solo `transform` y `opacity`; «animations in background tabs get paused» (web.dev vía buscador [R]). — https://web.dev/articles/animations-guide
- MDN, Page Visibility [V, curl]: «Most browsers stop sending requestAnimationFrame() callbacks to background tabs or hidden iframes in order to improve performance and battery life. Timers such as setTimeout() are throttled in background/inactive tabs». — https://developer.mozilla.org/en-US/docs/Web/API/Page_Visibility_API
- Tide Guide ganó ADA 2026 con paleta que sigue el cielo [V*, F1]. — https://developer.apple.com/design/awards/
- «Many Costa Ricans do not have cars… so people simply prefer to walk a short distance» a la pulpería [R, Tico Times 2023, medio en inglés para extranjeros]. — https://ticotimes.net/2023/06/19/costa-rica-expat-living-the-pulperia

### Inferences
- **A (carrito llega y se parquea):** significado directo con «Homecoming»; simple (una cosa pasa); tico si el carro es el carro viejo de barrio; peso bajo (carro 3–4 piezas ≈ 40–60 KB base64 día+noche [I por analogía con piezas de 11–17 KB]); regla 8: sí, el carro lo dibuja ChatGPT y el código solo lo traslada; nativo: trivial (`withAnimation`/`Animatable`). Riesgo: lectura «préstamo del carro» (ver §3) y señal de clase (casa con carro). Sola no es «loop»: dura 4 s y se acaba.
- **B dinámica (casa viva):** cumple «loop que siempre corre» con piezas chicas (pájaro, nube, ventana, cortina, mecedora). No cambia el lienzo ni el tamaño de la casa: cabe en 320/360/390 sin tocar «Empezar». Es lo que la v7.40 ya hace, con más piezas. Sola no «renueva»: Wilmer ya dijo que no le mata.
- **C (barrio o ciudad):** más vida, pero en 4:3 a 340 px obliga a encoger la casa o a formato vertical (F5: no cabe). Una «ciudad» pide 10–20 capas y recortes que ChatGPT no entrega registrados (F5 §7, T0). Peso: escena nueva ≈ 150–200 KB base64 por variante (F5 §2). Es la que más se parece a «renovar», y la más cara. **Versión viable: C-lite** = cielo con poste y cables arriba y una franja de calle abajo, sin pulpería ni bus al fondo.
- **D (puerta del logo):** no es loop, es cierre. Barata (~10 KB, F1 §7). Se dispara al tocar «Empezar» (movimiento con propósito, HIG). Con reducir movimiento: fundido.
- **E (carrito como hilo):** mejor significado de todas (llega → va por el camino → se parquea pagado) y única que justifica un loop infinito, porque reusa la escena fuera de la bienvenida. Costo: tres escenas, y el camino aún no tiene lugar decidido (SINTESIS R6). Recomendación: diseñar el carro **ya pensando en E** (una sola pieza de perfil 3/4 sirve en la calle de la bienvenida y en el camino), pero construir solo la bienvenida ahora.
- **Combinación recomendada:** A + B dinámica + C-lite, cerrar con D; carro diseñado para E.

### Gaps
- No hay prueba con personas de ninguna de las cinco; no hay estudio de que una escena viva mejore que se complete la primera pregunta (F1 §7, sigue).
- No medí CPU ni batería en iPhone viejo ni Android barato [NV].

## 2. El loop

### Takeaway
Un loop que no cansa se arma como lo hacen los juegos: una base continua y suave (viento, mecedora, nube), más «eventos» cortos elegidos al azar con intervalos mínimos y máximos, sin repetir el último, y con descansos. El ciclo no tiene duración fija: por eso no se nota repetido.

### Cited Findings
- Práctica de juegos [R, resumen de varios foros de desarrollo (Hutong Games docs, Godot forum, Adventure Game Studio forum, Construct forum, polycount); los hosts primarios dev.to y docs.hutonggames.com están cerrados]: loop principal interrumpido por comportamientos intermitentes; disparos con retardo aleatorio entre un mínimo y un máximo, recalculado tras cada disparo; ejemplos de rangos «parpadeos cada 2–8 s, gestos cada 5–15 s»; «intervalos más largos para animaciones más notorias»; elegir al azar **cada ciclo** (si se elige una sola vez, se repite siempre la misma); un loop largo cuesta más que varios cortos encadenados al azar. — https://docs.hutonggames.com/actions/animation-actions/animator-actions/animator-set-trigger-repeated/ (bloqueado), https://forum.godotengine.org/t/idle-animations-in-no-particular-order/130450
- Rive, Transitions [V, curl]: «Randomize Exit lets a state choose from its outgoing transition paths at random… assign a weight to each path… if Timeline 1 has a weight of 3 and Timeline 2 has a weight of 1, the State Machine has a 75% chance…». — https://rive.app/docs/editor/state-machine/transitions
- Rive, Best Practices [V, curl]: «At runtime in a state machine, if no looping animations or active blend states are playing, the runtime will preemptively "pause" itself until a transition to another state… resource consumption (i.e., CPU usage) may decrease to the point of making Rive impact on resources negligible». — https://rive.app/docs/getting-started/best-practices
- Historia de las «idle animations» [R, Wikipedia y Destructoid]: Android Nim (1978) con androides que parpadean y miran alrededor; Ocarina of Time: Link mira alrededor, bosteza, golpea el pie; Mario 64: se duerme. — https://en.wikipedia.org/wiki/Idle_animation
- Animal Crossing: New Horizons: el reloj del juego va con la hora real; cambian hora del día y estaciones [R, reseñas; nintendo.com cerrado]. — https://outnow.ch/en/Games/2020/AnimalCrossing-NewHorizons/Review/
- SwiftUI `TimelineView` [V, JSON de Apple]: «redraws the content it contains at scheduled points in time»; cadencia que el sistema puede bajar («a view on watchOS might remain visible when the user lowers their wrist, but update less frequently»); schedules `periodic`, `everyMinute`, `explicit`, `animation`. — https://developer.apple.com/documentation/swiftui/timelineview
- Compose: `InfiniteTransition` «to animate properties continuously» [V, curl de la página de animación]. — https://developer.android.com/develop/ui/compose/animation/introduction

### Elementos de Costa Rica (fuentes ticas)
- Revista Herencia (UCR, 2017), recuerdos del barrio desde la pulpería [R, el PDF de `archivo.revistas.ucr.ac.cr` está cerrado]: el panadero pasaba cada día con pan; otro señor vendía repostería (gatos, cuñas, queque negro) desde una bicicleta. — https://archivo.revistas.ucr.ac.cr//index.php/herencia/article/download/31711/31386/92821
- Pulpería en «most every small town and working-class urban barrio» [R, Tico Times, medio para extranjeros: mirada de afuera]. Exposición nacional de pulperías pasó por Limón y Puntarenas [V, F1 §4].
- Mejenga (partido informal en la calle) [R, Tico Times]. Zaguate (perro de barrio) [I, de uso común; sin fuente abierta].
- Yigüirro: ave nacional (Ley 6031, 1977) [V, F1]; canta en la entrada de las lluvias [NV, de memoria].
- Aguacero de la tarde: patrón del Valle Central; Caribe sin estación seca definida [V, F5 §10].
- Casa de barrio con rejas, zinc, corredor y mecedora: ya aprobada [V repo].
- Bus de ruta y poste con cables: propuestos en F5 §2; universales en el país [I].
- **Lo que no encontré en fuentes ticas:** el camión del gas con música (solo fuentes de México [R]); el pregón del panadero con bocina [NV]. No citarlos como «tico» sin preguntarle a Wilmer.
- **Estereotipo o cliché:** tucán, perezoso, rana, volcán, playa con palmeras, carreta como mandala, «Pura Vida» en letrero (F1 §4 [V]). **Regional o de clase:** cerros del Valle Central (F5); el aguacero de tarde (Valle Central); un carro propio parqueado frente a la casa dice «familia con carro», y «many Costa Ricans do not have cars» [R]; la bici y el bus son de todo el país y de todas las clases [I].

### Inferences
- Ciclo propuesto (sin duración fija): base continua (mecedora 3,2 s, arbusto 4,6 s, agave 3,8 s, nube 80–120 s de lado a lado); eventos chicos cada 8–16 s (pájaro llega/salta/se va 3–4 s; cortina o luz de ventana 1 s de fundido); eventos grandes cada 30–60 s (bici del panadero cruza 4 s de día; zaguate cruza 5 s; el carro llega solo la primera vez). Regla: nunca dos eventos grandes seguidos, nunca el mismo evento dos veces seguidas, pausa mínima de 6 s sin eventos. Máximo 2 piezas en evento + 3 de base = 5 capas en movimiento a la vez.

### Gaps
- Ninguna app de finanzas con escena viva verificada por dentro (mismo hueco que F1: Mobbin, teardowns cerrados).
- Ningún estudio de cuánto tiempo mira la gente una bienvenida antes de tocar.

## 3. El carrito

### Takeaway
No hallé ninguna fuente tica que diga que el Tercel fue común o querido en Costa Rica; solo clasificados con unidades de 1991–1999 todavía en venta [R]. Lo que sí hay: la flota tica es vieja (16 años en promedio en 2019 [V]) y el crédito de vehículo creció mucho (18 % → 47 % de las personas, 2023→2025, OCF [V* titular, R cuerpo]). Un carro de los 90 lee «viejo pero pagado»; un carro nuevo lee «préstamo».

### Cited Findings
- Toyota Tercel, 4.ª generación (L40): producción septiembre 1990–1994; carrocerías 3 puertas hatchback y sedán 2/4 puertas; 3,93 m (hatchback) a 4,11 m (sedán); 914 kg; motor transversal delantero, tracción delantera [V, Wikipedia; fuente secundaria]. — https://en.wikipedia.org/wiki/Toyota_Tercel
- En Costa Rica, clasificados de Tercel 1991 piden ¢1,0–1,9 millones; el sitio lo describe «hatchback fabricado 16 años, 1984–2000» [R, puraautos.com, sitio de clasificados; no mide popularidad]. — https://puraautos.com/model-year/1991.Toyota.Tercel
- «La antigüedad promedio de la flota vehicular que pasó por la revisión técnica durante el 2019 ronda los 16 años» (Riteve) [V, El Observador, 18 jun 2020]. — https://observador.cr/vehiculos-revisados-en-costa-rica-tienen-antiguedad-de-16-anos-en-promedio/ Otro dato de ~19 años para automóviles, sin fecha visible [R].
- OCF, III Encuesta Nacional de Endeudamiento 2025 (1.200 personas de 18 a 70, teléfono, 3–29 jul 2025, ±2,8 %): «El porcentaje de personas que dijo tener crédito para vehículo aumentó del 18% en el 2023 al 47%»; 87 % tiene alguna deuda; 34 % del ingreso va a créditos; tarjetas y crédito de vehículo son lo más frecuente entre quienes destinan más del 33 % [V* titular de El Observador; cuerpo y metodología por resúmenes del buscador (Delfino, CRHoy) [R]]. Ojo: la OCF es una entidad privada creada por la Asociación Bancaria [R]; la base 2023 no cuadra entre fuentes (13,7 % en la cobertura de la II encuesta contra 18 % en la III) [R]. — https://observador.cr/aumenta-del-18-al-47-la-poblacion-que-tiene-creditos-para-vehiculo-dice-encuesta-de-endeudamiento/ ; https://delfino.cr/2025/10/aunque-los-costarricenses-comprometen-en-promedio-menos-dinero-para-el-pago-de-deudas-el-nivel-de-endeudamiento-es-alto-para-buena-parte-de-la-poblacion
- INEC, Enfiho (El Financiero, 24 mar [año no visible en el recorte], Brandon Flores): 49,6 % de los hogares (864.000) tiene al menos una deuda; 11,4 % hipoteca; «Las deudas por compra de bienes inmuebles, vehículos, préstamos personales y tarjetas de crédito son las más frecuentes en los hogares de mayores ingresos» (Annia Chaves, INEC) [V, curl]. — https://www.elfinancierocr.com/economia-y-politica/la-mitad-de-los-hogares-de-costa-rica-tiene-deudas/RYNK2RUVZ5CTTP2V626WGTU5J4/story/
- Toyota lidera las importaciones en Costa Rica (2023: 52.269 unidades importadas; Toyota, Suzuki, Nissan, Hyundai, Geely a la cabeza) [V, La Nación]. — https://www.nacion.com/economia/indicadores/cuales-son-las-marcas-de-vehiculos-mas-vendidas-en/YW6UPJXWRVH5DPUGTH7WCCBPQM/story/

### Inferences
- Rasgos que dicen «carrito de los 90» sin copiar un modelo [I, de la ficha de la L40 y de la memoria visual de compactos japoneses de esa década]: carrocería de tres volúmenes o hatchback de tres puertas, chata y cuadrada; capó plano y corto; faros rectangulares pequeños; parrilla fina sin emblema; parachoques de plástico gris o negro; moldura lateral de hule; ruedas chicas (13") con tapacubos lisos; vidrios grandes y pilares delgados; antena de varilla; espejos pequeños. Toques de barrio tico [I]: una abolladura leve o un parachoques de otro color (carro viejo cuidado), cortina de sol en el vidrio trasero, un portaequipaje. Nada de placa con letras, marchamo, emblema, nombre.
- Lectura doble en una app de deudas [I]: el 47 % con crédito de vehículo (OCF) sugiere que un carro **nuevo** evoca cuota; uno de los 90 evoca «ya pagado» o «heredado», que es el mensaje de «volver a casa sin deber». Riesgo contrario: «esta app es para gente con carro» (Tico Times [R]); probar con 5 personas, una sin carro.
- Búsquedas para Wilmer (no hechas por mí; grupos y foros cerrados o con captcha): en Facebook «Clásicos japoneses Costa Rica», «Toyota Tercel Costa Rica club»; en nacion.com archivo «Tercel 1990 precio»; en crhoy «carro más vendido 1990 Costa Rica».

### Gaps
- Popularidad real del Tercel en CR: sin fuente [NV]. Sin cifras de importación de los 90.

## 4. Accesibilidad: solo «reducir movimiento» (WCAG fuera por decisión de Wilmer)

### Cited Findings
- Web: `prefers-reduced-motion` ya se respeta en la casa v7.40 y con una regla global [V repo]; WebKit lo implementó en 2017 para «serve alternate animations that avoid motion sickness triggers» y describe el ajuste de iOS «Reduce Motion», añadido en iOS 7, con API pública desde 2014 [V, curl]. — https://webkit.org/blog/7551/responsive-design-for-motion/
- iOS/SwiftUI: `accessibilityReduceMotion`: «If this property's value is true, UI should avoid large animations, especially those that simulate the third dimension» [V, JSON de Apple]. — https://developer.apple.com/documentation/swiftui/environmentvalues/accessibilityreducemotion
- Android: ajuste «Remove animations» en Ajustes → Accesibilidad → Color y movimiento (ayuda oficial) [V, curl]. — https://support.google.com/accessibility/android/answer/11183305 El sistema lo expone como `Settings.Global.ANIMATOR_DURATION_SCALE`: «Setting to 0.0f will cause animations to end immediately» [V, referencia de Android]. — https://developer.android.com/reference/android/provider/Settings.Global Que Compose lo respete solo desde 1.2 es de un blog [R]. — https://buttondown.com/inclusive-android-apps/archive/inclusive-android-apps-8-the-problem-of-animations/
- Apple HIG (arriba): con Reduce Motion, reducir «automatic and repetitive animations» y cambiar traslaciones por fundidos.

### Inferences
- Con reducir movimiento: un solo cuadro quieto (el carro ya parqueado), sin eventos; la puerta de «Empezar» se vuelve un fundido. En nativo, leer el ajuste del sistema al arrancar y al cambiar (iOS notifica; Android, leer la escala).
- Recogido antes del cambio de alcance, no usado: texto de WCAG 2.2.2 (nivel A) leído en el repositorio de la W3C en GitHub (w3.org cerrado): exige un mecanismo para pausar, detener u ocultar lo que se mueve si arranca solo, dura más de 5 s y va junto a otro contenido, salvo que sea esencial [V]. — https://raw.githubusercontent.com/w3c/wcag/main/guidelines/sc/20/pause-stop-hide.html

## 5. Cómo se construye (regla 8)

### Cited Findings
- F5 §7 y spec 6e9 H [V repo]: lo que funcionó fue imagen completa + variante «sin piezas» + diferencia por código; las piezas sueltas de ChatGPT salen más grandes y corridas; `noche_nueva.py` convierte a noche con la paleta; piezas 11–17 KB base64; `tarrito_niveles.py` alinea por escala y corrimiento.
- web.dev [V, F1]: solo `transform` y `opacity`. MDN [V]: el navegador pausa rAF y acelera menos los timers en segundo plano; CSS animations se pausan en pestañas de fondo [R, MDN/web.dev por buscador].
- Rive: Randomize Exit [V], pausa sola sin loops [V], admite WebP [V, F5], runtime ~1,67 MB iOS [V, F5]; Lottie: línea de tiempo fija, imágenes en dotLottie [V, F5].
- SwiftUI: `TimelineView` [V], `PhaseAnimator`/`KeyframeAnimator` iOS 17 [V*, F7]; Compose `InfiniteTransition` [V].

### Inferences
- **Qué dibuja ChatGPT (recomendación):** (1) escena base 4:3 1448×1086: la casa aprobada al 92–95 % de su tamaño, con una franja de calle (asfalto celeste, cordón) delante de la acera y un poste con cables en el cielo; se pide **con** y **sin** piezas móviles (mecedora, arbusto, agave, cortina, pájaro posado) para recortar por diferencia; (2) carrito: objeto aislado sobre fondo transparente, dos renders: con ruedas y sin ruedas (las ruedas salen por diferencia); luces de freno y faros como tercer render solo para noche (se usan por `opacity`); (3) yigüirro: dos renders (alas abajo y alas arriba), aislado; (4) nube: un render aislado; (5) bici del panadero con canasta: dos renders (con y sin ruedas); (6) zaguate: un render de perfil; (7) puerta abierta: edición de la casa con la puerta abierta (precedente F1 §7). Noche: todo por `noche_nueva.py`; faros y luz de ventana son la excepción (pieza de noche propia).
- **Qué mueve el código:** `translate` (carro, bici, perro, nube, pájaro), `rotate` (ruedas desde su centro; mecedora como hoy), `skewX` (plantas), `opacity` (luces, cortina, pájaro al aparecer). Nada de escala ni zoom (HIG: evitar con Reduce Motion; y marea). Pausar: en web el navegador pausa en segundo plano; en nativo, `scenePhase`/lifecycle. Máximo 5 capas en movimiento.
- **Capas y memoria [I, aritmética]:** cada pieza en movimiento es una capa compuesta; a 340×255 pt y 3×, una capa a pantalla completa de la escena pesa ~3 MB de GPU (1020×765×4 B); las piezas son más chicas (carro ≈ 1/6 del ancho). No medido en teléfono [NV].
- **Nativo:** SwiftUI: `TimelineView(.periodic)` para el reloj de eventos y `withAnimation` para cada pieza; estados en un `enum` con un programador que elige al azar sin repetir; Compose: `InfiniteTransition` para la base y `LaunchedEffect` con `delay` aleatorio para eventos. Rive solo si alguien va a armar la escena en su editor (Randomize Exit hace lo del programador); Lottie no sirve para azar sin código aparte.

## 6. Guion cuadro por cuadro → en el informe.

## Hosts bloqueados en este research (CONNECT 403, no se rodeó ninguno)
- `www.w3.org` (WCAG 2.2 y Understanding; se leyó en `raw.githubusercontent.com/w3c/wcag`)
- `alistapart.com` (artículo de Val Head sobre animación y mareo)
- `dev.to` (artículo «Programming natural idle character animations»)
- `docs.hutonggames.com` (acción «Animator Set Trigger Repeated», rangos de intervalos)
- `archivo.revistas.ucr.ac.cr` (Revista Herencia 2017, recuerdos del barrio y la pulpería)
- `www.nintendo.com` (ficha oficial de Animal Crossing: New Horizons)
- `altosodyssey.com` (ciclo día/noche del juego)
Abrieron: `developer.apple.com` (API JSON), `developer.mozilla.org`, `webkit.org`, `raw.githubusercontent.com`, `en.wikipedia.org`, `observador.cr`, `elfinancierocr.com`, `nacion.com`, `support.google.com`, `developer.android.com`, `rive.app`.
Sin captcha resuelto: ninguno. Términos para Wilmer: ver §3.

## Imágenes guardadas
Ninguna de terceros: no hacían falta para decidir. Las de referencia son las del repo (`arte/aprobadas/casa-v740/`).
