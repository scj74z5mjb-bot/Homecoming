# Tour, video o paso a paso: cómo enseñar la app y el deslizar de «Ya pagué»

Investigador A · 17 oct 2026 · fuentes abajo, evaluadas una por una.

## Respuesta corta

1. Nada de video: pesa, necesita sonido o lectura, no deja practicar y Apple, NN/g y hasta los vendedores de tours lo desaconsejan.
2. El tour de 4 tarjetas en Hoy es el tope; mejor 3. Cada pantalla nueva, 1 o 2 consejos como hoy. Más tarjetas, menos gente las termina.
3. El deslizar no va en el tour: se enseña en contexto, una sola vez, con la primera fila de Deudas que se asoma sola 0,6 s y vuelve, y una línea de texto. Si la persona ya deslizó, nunca más.
4. El gesto es atajo, no camino único: «Ya pagué» sigue visible en Hoy, en la hoja de la deuda y en Pagos del mes (Apple lo dice con esas palabras).
5. La evidencia dura es poca y casi toda de EE. UU. y Europa, con apps web de escritorio. Lo que decide es probar con 5 ticos: «anotá que pagaste la tarjeta» y ver quién desliza.

## 1. Cómo enseñan hoy las apps con tour, y qué dice la evidencia

**Lo que hay.** Siete patrones conviven: carrusel de bienvenida («deck of cards»), globos paso a paso sobre la pantalla real (coach marks, lo que Homecoming hace), pistas en contexto la primera vez que se llega a una función (los «tips» de Apple, el «feature discovery» de Material), demos animadas que se limpian solas («hint motion» en Material), estados vacíos que enseñan, video, y «ver de nuevo» en Ajustes.

**Lo que se mide.**

- NN/g probó el carrusel con 70 personas y 4 apps de iPhone (mitad lo vio, mitad lo saltó): éxito 91 % contra 94 % (sin diferencia), tiempo sin diferencia, y los que leyeron el tutorial calificaron las tareas como **más difíciles** (4,92 contra 5,49 de 7, p = 0,047). Conclusión de ellos: «pensalo dos veces antes de hacer un tutorial para una app simple»; si hace falta, preferí ayuda en contexto e interactiva.
- Una tesis de Lisboa (2022) probó coach marks con mayores de 65 en una app de noticias: sin diferencia significativa entre con y sin. Muestra pequeña, no pude abrir el PDF.
- NN/g (2014, revisión cualitativa) sobre overlays: la gente los cierra sin leer, varios a la vez saturan la memoria, y si se ven como parte de la interfaz la gente intenta tocarlos. Funcionan cuando es **una** pista, en el momento en que se llega a la función, y que invite a probar.
- Datos de vendedores de tours (conflicto de interés; SaaS web, no móvil): Chameleon dice que tours de 3–4 pasos los terminan 72–74 %, de 7 o más 16 %; los que la persona abre sola 67 %, los que saltan solos 31 %. Produktly (2026): mediana 29 %; 1–2 pasos 73 %, 9 o más 8 %; automáticos 23 % contra 69 % si la persona lo pide. Direccionales, no ciencia.

**Las plataformas.** Apple (HIG «Onboarding»): «lo ideal es que la gente entienda la app usándola»; si hay onboarding, «rápido, divertido y opcional»; «enseñá con interacción»; «considerá tips según el contexto en vez de un solo flujo». HIG «Offering help»: un tip es 1 o 2 frases, solo a quien no ha usado la función, como mucho uno cada 24 horas. Material: la educación de gestos se dispara cuando se necesita, no apretada en los primeros minutos, y solo a quien no ha hecho el gesto.

**Qué se salta.** Todo lo que llega antes de que la persona quiera hacer algo. Nadie midió retención por tipo de tour con método público; lo que hay es completitud, y baja con cada paso.

## 2. Un gesto escondido: deslizar una fila

**La investigación.** Pook, Malacria, Casiez y Chevalier (ISS 2019, Lille) estudiaron los «swhidgets» (widgets que aparecen al deslizar) de iOS con laboratorio y encuesta: son «conocidos de forma moderada pero despareja», no tienen ninguna señal visible y hay que descubrirlos antes de poder usarlos. La tesis que siguió (Lille, 2023) prueba pistas transitorias durante las transiciones animadas para descubrirlos; no pude abrir el PDF, así que no tengo el tamaño del efecto. Un blog de Dolfy dice «30–50 % no lo encuentra y la animación sube a 80–90 %»: sin fuente, no lo usés.

**Las apps conocidas.** Mail de Apple no enseña el deslizar: confía en la convención de iOS y da el mismo resultado con mantener apretado y con el rotor de VoiceOver (de memoria, sin fuente). Gmail en Android (2021) anima el ícono mientras deslizás: confirmación, no enseñanza; en iOS una crítica de Pratt anota que «no hay ninguna pista» de las opciones del gesto. De bancos no encontré nada publicado. La guía más clara es la charla WWDC21 «Discoverable design»: «los gestos son invisibles», «usá la animación para insinuar el gesto», y «el gesto como atajo, no como reemplazo: tiene que haber una forma visible de hacer lo mismo». Material lo llama «hint motion»: vista previa animada del resultado, que desaparece al primer toque.

**¿Sirve la fila que se desliza sola una vez?** Es el «hint motion» de Material y la «animación que insinúa» de Apple. Cuesta cero KB (es la fila real con CSS) y es lo único que muestra el gesto sin tocar datos. Riesgos, manejables:

- Parece un toque fantasma o un bug si pasa mientras la persona está tocando. Solo cuando la lista está quieta y visible, y se cancela con cualquier toque.
- Se repite y cansa. Una vez por instalación, y solo hasta el primer deslizar real.
- Con «reducir movimiento», la regla global de `index.html` (línea 186) apaga toda animación: la demo no se vería. Hay que tener la versión sin movimiento: la fila ya corrida 44 px mostrando el chip «Ya pagué» y una línea de texto.
- VoiceOver: deslizar a la izquierda mueve el foco, no la fila (AppleVis). La demo no les sirve; el camino visible sí.
- Choque con «atrás» desde el borde en iPhone: el gesto del sistema vive en los primeros ~20 px; una fila que empieza a reconocer más adentro no debería chocar, pero **no comprobado en iPhone**; es la prueba de 2 minutos que ya está pendiente.

## 3. ¿Video o paso a paso corto, para este público?

Paso a paso corto, y mejor aún: en contexto. Razones concretas:

- **Peso y datos.** Sutel reporta 7,8 GB al mes por línea en 2025, la mitad de las líneas era prepago en 2024, y Costa Rica salía caro por GB en la comparación regional de 2022 (USD 2,17). Un video de 10 s a 360p son 1–2 MB, y en base64 dentro del HTML crece un 33 % y se baja aunque nadie lo vea. La app ya pesa 5,3 MB. Una animación CSS de la fila real pesa cero.
- **Sonido e idioma.** Un video con voz obliga a sonido o subtítulos y duplica el trabajo ES/EN (regla 7).
- **Aprendizaje.** Apple: «la gente retiene mejor cuando hace la tarea que cuando ve material». Chameleon, que vende tours, aconseja imágenes sobre video. No encontré ningún estudio controlado de video contra tutorial interactivo en móvil, ni nada con personas de baja educación financiera; lo que hay es de vendedores y se contradice.
- **Accesibilidad.** Un video no le dice nada al lector de pantalla; una demo CSS se apaga con `prefers-reduced-motion` (WCAG 2.3.3) y deja el texto.

No sé si este público tico prefiere ver antes de tocar. Se mira en la beta.

## 4. Recomendación para Homecoming

**Tour de Hoy: 3 tarjetas, no 4.** «Tu deuda, en horas», «Cuando pagués, tocá aquí» («Ya pagué»), «Abajo están las 4 pantallas». Sacá «Hasta que te paguen»: esa tarjeta ya es tocable y abre el recibo; se explica sola la primera vez que se toca (tip de una frase dentro de la hoja).

**Otras pestañas: como hoy, 1 o 2 consejos**, pero que salgan la primera vez que hay algo que ver (Progreso con el primer pago, no vacía).

**El deslizar, fuera del tour y en contexto:**

1. Primera vez que Deudas se muestra con al menos una deuda y el tour de esa pestaña terminó: 1 s después, la primera fila se corre 44 px a la izquierda, deja ver el chip «Ya pagué» 0,6 s y vuelve (0,3 s cada tramo). Debajo de la lista, una línea: «Deslizá una deuda a la izquierda para anotar «Ya pagué».» Una sola frase nueva, ES y EN.
2. La frase se queda hasta que la persona desliza una vez o la toca; la demo no se repite nunca. Con «reducir movimiento»: sin animación, la fila queda corrida mostrando el chip y la misma frase.
3. Cualquier toque cancela la demo; nunca se dispara con una hoja abierta ni mientras ruedan los carretes.
4. «Ya pagué» sigue en Hoy, en la hoja de la deuda y en Pagos del mes. El gesto es un atajo.
5. «Ver el recorrido otra vez» en Ajustes vuelve a armar la demo.

**Qué sacar del tour.** Cualquier tarjeta que explique un gesto o algo que ya es tocable. Un tour no puede demostrar un gesto sin cambiar datos, y un texto sobre un gesto se olvida (NN/g).

**Cómo saber si funcionó.** En las 5 pruebas con personas: «anotá que pagaste la tarjeta». Contar quién desliza, quién va por Hoy, quién no encuentra nada. Si 0 de 5 desliza, el gesto queda como atajo; no bloquea a nadie.

## Fuentes evaluadas

1. [NN/g, «Mobile Tutorials: Wasting Precious Time?» (Kendrick, 2020)](https://www.nngroup.com/articles/mobile-tutorials/) — estudio cuantitativo, 70 personas, 4 apps iOS, remoto. Consultora independiente. Muestra en inglés, casi seguro EE. UU.
2. [NN/g, «Mobile-App Onboarding» (Kendrick, 2020)](https://www.nngroup.com/articles/mobile-app-onboarding/) — revisión analítica con ejemplos; sin datos nuevos.
3. [NN/g, «Instructional Overlays and Coach Marks» (Harley, 2014)](https://www.nngroup.com/articles/mobile-instructional-overlay/) — revisión cualitativa de 5 apps; vieja pero vigente.
4. [Apple HIG, «Onboarding»](https://developer.apple.com/design/human-interface-guidelines/onboarding) y [«Offering help»](https://developer.apple.com/design/human-interface-guidelines/offering-help) — guía primaria de la plataforma; leídas enteras.
5. [Apple WWDC21, «Discoverable design»](https://developer.apple.com/videos/play/wwdc2021/10126/) — charla de diseñadores de Apple; guía, no estudio.
6. [Material Design 1.x, «Gesture education»](https://m1.material.io/growth-communications/gesture-education.html) y [«Feature discovery»](https://m1.material.io/growth-communications/feature-discovery.html) — guía de Google, versión antigua; **solo vi fragmentos** (el proxy bloqueó la página).
7. [Pook, Malacria, Casiez, Chevalier, «Awareness, Usage and Discovery of Swipe-revealed Hidden Widgets in iOS» (ISS 2019)](https://hal.archives-ouvertes.fr/hal-02293836) — laboratorio + encuesta, Francia/Canadá; **solo resumen**, no pude abrir el PDF. La [tesis de Lille 2023](https://pepite-depot.univ-lille.fr/LIBRE/EDMADIS/2023/2023ULILB045.pdf) sobre pistas animadas: tampoco se pudo abrir.
8. [Alves, «Coach marks e a sua validade para seniores» (ULisboa, 2022)](https://repositorio.ulisboa.pt/entities/publication/4be0f169-8df8-4e7d-ae3e-d4fda2b70159) — tesis de maestría, Portugal, mayores de 65, prototipo; solo resumen.
9. [Chameleon, «What 550M data points say about your product tour»](https://www.chameleon.io/blog/mastering-product-tours) — **vende tours**; SaaS web, sin método publicado.
10. [Produktly, «SaaS Onboarding Benchmarks 2026»](https://produktly.com/research/saas-onboarding-benchmarks-2026) — **vende tours**; 464 productos; solo vi el resumen de búsqueda.
11. [PhoneArena, Gmail Android swipe animations (2021)](https://www.phonearena.com/news/Updated-Gmail-for-Android-now-includes-animated-swipe-action_id131256) y [Pratt, crítica de Gmail iOS (2023)](https://ixd.prattsi.org/2023/09/design-critique-gmail-ios-app/) — prensa y ensayo de estudiantes; anecdótico.
12. [AppleVis, VoiceOver y «swipe left to expose»](https://applevis.com/comment/27882) — foro de usuarios ciegos; anecdótico pero de primera mano.
13. [W3C, Understanding SC 2.3.3](https://w3c.github.io/wcag/understanding/animation-from-interactions) — norma; nivel AAA.
14. [Sutel, Estadísticas del sector 2025](https://www.sutel.go.cr/sites/default/files/informeestadisticas2026julio2026.pdf) (7,8 GB/línea/mes), [La Nación, reparto prepago/pospago 2024](https://www.nacion.com/el-pais/liberty-mantiene-liderazgo-en-telefonia-movil/AYGOIFMUEZCXFM3CTNIE22X3TU/story/), [Revista Summa / cable.co.uk 2022](https://revistasumma.com/?p=207635) — regulador y prensa; **PDF no abierto**, cifras de fragmentos.
15. [Dolfy.ai, blog sobre swipe-to-delete](https://www.dolfy.ai/blog/swipe-to-delete-gesture-discoverability-mobile-apps) — vendedor, cifras sin fuente; citado solo para descartarlo.

Lo que no encontré: estudios con público de baja educación financiera o de Centroamérica; qué hacen los bancos ticos con gestos; retención por tipo de tour con método público.
