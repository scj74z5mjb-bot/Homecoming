# Escéptico · «Vanguardia 1 · Lo que premia Apple»

Fecha: 2026-10-06. Reviso `vanguardia/1-apple-premios.md`. No lo cambié.
Marcas: [V] fuente primaria leída · [R] solo resumen del buscador · [I] inferencia mía · [NV] no verificado.

**Cómo lo revisé.** Bajé con curl las cuatro páginas de los ADA (2023–2026), la de App Store Awards 2025, las cuatro entrevistas de Apple, el RSS de noticias de Apple Developer, 12 fichas de la App Store de EE. UU. y 5 de Google Play. Comparé año, categoría y nombre uno por uno. Miré las 6 imágenes. No vi capturas de las apps: los servidores de imágenes de Apple están bloqueados. **Nada comprobado en iPhone.**

---

## En corto

- **Las listas están bien.** ADA 2023, 2024, 2025 y 2026 y App Store Awards 2025: año, categoría y nombre calzan en todas las filas [V]. No encontré premiados que falten en esas tablas.
- **Las citas y los números están bien.** Citas de Apple y de las fichas, calificaciones y descargas calzan [V].
- **Lo flojo es el análisis de patrones** («Lo esencial» punto 2 y sección 5):
  1. Dice que los siete patrones salen «en 2023, 2024, 2025 y 2026». Para varios no es cierto.
  2. «Datos en el teléfono, sin cuenta» se apoya en dos apps que sí recogen datos. How We Feel liga nombre e ID de usuario; Gentler Streak recoge ubicación aproximada e ID del aparato. En los textos de Apple, la privacidad sale solo en 2026.
  3. La tabla de «moda» mete cosas que salen tres o cuatro años, con la misma regla del informe: IA, retro y widgets. Y pone a Denim como retro, cuando Apple lo describe con degradados modernos.
  4. Faltó un patrón que sí sale los cuatro años y le toca directo a Homecoming: **la bienvenida clara y paciente** (onboarding).
- **Dos imágenes no muestran lo que dice el pie** (Katha Room y Harvee).
- **App Store Awards 2023 y 2024 siguen [R].** Yo tampoco pude abrir una fuente primaria.

---

## Afirmación por afirmación

| # | Afirmación del informe | Veredicto | Evidencia |
|---|---|---|---|
| 1 | Tabla ADA 2026 (6 categorías, apps y juegos, ganadora y dos finalistas, países) | Confirmada | `developer.apple.com/design/awards/` (título «2026 winners and finalists»). Los 36 nombres y los países calzan [V]. |
| 2 | Tabla ADA 2025 | Confirmada | `/design/awards/2025/` [V]. |
| 3 | Tabla ADA 2024 (7 categorías, con Spatial Computing) | Confirmada | `/design/awards/2024/` [V]. Ojo: en 2024 Apple no publica texto de los finalistas. Lo que el informe dice de How We Feel, Ahead, Meditate o Tiimo en 2024 no sale de esa página. |
| 4 | Tabla ADA 2023 | Confirmada | `/design/awards/2023/` [V]. |
| 5 | Formato: 2023–2024 con ganador app + juego y 4 finalistas; 2025–2026 con apps y juegos aparte, 1 + 2 | Confirmada | Las cuatro páginas [V]. |
| 6 | App Store Awards 2025 (14 filas) | Confirmada | `/app-store/app-store-awards-2025/` [V]. Detalle: Apple dice «App of the Year (China mainland)». |
| 7 | App Store Awards 2024 y 2023 [R] | No pude verificar | `/app-store-awards-2024/` y `-2023/` redirigen a 2025 [V]. apple.com, archive.org y los medios están bloqueados. Lo único primario: el RSS de Apple Developer da fechas (finalistas 25 nov 2024, ganadores 11 dic 2024) y dice «over 40 outstanding finalists» [V]. El sexto Cultural Impact 2024 sigue sin confirmar. |
| 8 | «Una sola app de finanzas en los ADA 2023–2026: Copilot Money, finalista Innovation 2024» | Confirmada | Revisé las cuatro páginas [V]. La nota de editores sí dice «elegant graphs» y habla de cobros que se repiten [V ficha]. También dice «machine learning». |
| 9 | «`/2026/` da 404» | Confirmada a medias | Responde 403 con el título «Page Not Found» [V]. En la práctica da igual. |
| 10 | «2026 (la entrevista de grug tiene fecha 16 de mayo de 2026)» | Confirmada, pero no es la fecha del premio | Según el RSS de Apple Developer, los finalistas salieron el 18 de mayo de 2026 y los ganadores el 2 de junio de 2026 [V]. |
| 11 | «Leí cuatro entrevistas Behind the Design» | Confirmada a medias | La de grug se llama «ADA Q&A», no «Behind the Design» [V]. |
| 12 | grug: 3,3 mil calificaciones, 4,8, Editors' Choice, sale en septiembre de 2025, sin datos de accesibilidad, «Data Not Collected», «no login. no cloud. no follow.», equipo de 2 en Países Bajos, letra propia, «like ink appearing on paper», «make the useful thing feel small enough to start» | Confirmada | Ficha (primera versión 09/04/2025) y Q&A [V]. |
| 13 | Gentler Streak: cita de Lotrič, equipo de 8, otoño de 2021, Watch App of the Year 2022, finalista Visuals 2023, Yorhart, «Go Gentler», resumen mensual | Confirmada | Behind the Design del 11 jul 2024 [V]. 8.824 calificaciones, 4,7; seis funciones de accesibilidad; VoiceOver describe a Yorhart [V ficha]. |
| 14 | Gentler: «interruptor… pausa las metas sin perder la racha [R]» | Confirmada; sube a [V] | Ficha: «When life happens—be it illness, injury, or vacation—adjust your status» para no sentir culpa, y la racha sigue con días de descanso [V]. Pero «estoy enfermo» y «necesito un día» van entre comillas y no son citas. |
| 15 | Gentler: «Datos en el teléfono [V]» | Confirmada a medias | Los datos de salud sí quedan en el teléfono [V ficha]. La etiqueta declara ubicación aproximada, ID del aparato, uso y compras, «no ligados a vos», también para publicidad del propio desarrollador [V]. |
| 16 | How We Feel: finalista 2024, 30 mil calificaciones, 4,9, 500K+ en Play, gratis, donaciones, Yale, «sea of green icons», «The deeper the color…», widgets | Confirmada | Ficha, nota de editores (story id1638393948) y Play [V]. |
| 17 | How We Feel: «todo queda en el teléfono, salvo datos anónimos para investigación [V]» | Refutada en parte | Eso dice la descripción. Pero la etiqueta de la misma ficha declara «Data Linked to You»: nombre e ID de usuario, y además correo. Tiene pestaña de amigos y widgets con cómo se sienten tus amigos [V ficha y nota de editores]. No es «sin cuenta». |
| 18 | Tiimo: App of the Year 2025, finalista ADA 2024, ~21 mil calificaciones, 4,6, 100K+ en Play, «4+ Million downloads» dicho por el desarrollador, línea de tiempo, arrastrar, temporizador «calming», widgets, IA, cita de editores, rastreo | Confirmada | Ficha y Play [V]. Ojo: hoy la ficha se presenta como «Your AI planning partner». La IA ya es el centro, no un extra. |
| 19 | Duolingo: ganadora 2023, una sola ruta, Lily, Oscar y Eddy, «a reward in themselves», «unapologetic encouragement», cita de Sims, 5,5 M calificaciones, #1 en Educación, 500M+ | Confirmada | Behind the Design (5 jun 2023), ficha y Play [V]. |
| 20 | Headspace: de cuatro pestañas a Today por investigación con usuarios, Explore, «demystification…», «more than 100 million people», 974 mil calificaciones, 10M+ | Confirmada | Behind the Design (5 jun 2023), ficha y Play [V]. La cita «simplicity at the surface… depth underneath» une dos frases con «…». El sentido se mantiene. |
| 21 | Bears Gratitude: ganadora 2024, 862 calificaciones, 4,8, v1.0 en octubre de 2022, más de 100 dibujos pastel, stickers «big or small», «delightfully unexpected places» | Confirmada | Página 2024 y ficha [V]. Faltó: la ficha dice «Data Not Collected». |
| 22 | Harvee: «friendly little guy…», «Most stress apps show you a number…», cinco funciones, 153 calificaciones, datos en el teléfono | Confirmada a medias | Citas y números [V]. Apple dice que la salud queda segura con modelos en el teléfono. La etiqueta declara ID del aparato y uso, no ligados a vos [V]. |
| 23 | Structured: «simple layout», siete funciones, letra para dislexia, 167 mil calificaciones | Confirmada | Página 2026 y ficha [V]. |
| 24 | Focus Friend: «adorable cartoon Bean», «they'll be really really sad», 1M+ en Play | Confirmada | Página de App Store Awards 2025, ficha y Play [V]. Faltó: se llama «Focus Friend, by Hank Green» [V]. Parte de su alcance puede venir del público de él, no del diseño [I]. |
| 25 | Whoscall: «[V nombre · I función y país, Taiwán]» | Función confirmada; sube a [V] | La ficha dice que protege de estafas y spam [V]. El país sigue [I]. |
| 26 | Katha Room: arte gond, «bringing warmth to every screen»; la ficha da 404 | Confirmada | Página 2026 [V]. Además: el enlace que pone la propia página de Apple (id6463834306) también da 404 en EE. UU., India y Reino Unido [V]. Puede que ya no esté en la tienda [I]. |
| 27 | «Lo que Apple premia año tras año (sale en 2023, 2024, 2025 y 2026)» | Refutada | Con los ejemplos del propio informe: «Hoy o una sola ruta» no tiene 2026; «número con interpretación» no tiene 2025; «arte propio» no tiene 2023; «datos en el teléfono» sale en textos de Apple solo en 2026. Y «accesibilidad» sale cada año porque es una categoría fija: eso no prueba una tendencia. |
| 28 | Tabla «dura»: «Número con interpretación humana: Gentler Streak 2023–2024, How We Feel 2024…» | Refutada en parte | How We Feel ayuda a nombrar emociones; no interpreta números. Gentler 2023 fue finalista sin texto de Apple. Ejemplos más cercanos: Any Distance 2023 (estadísticas fáciles de leer y compartir) y Tide Guide, finalista en 2023 y ganadora en 2026 por datos densos «easily understood» [V]. |
| 29 | Tabla «dura»: «Una pantalla Hoy o una sola ruta: …Crouton 2024, Mela 2025» | Refutada | Apple describe el paso siguiente de la receta y el modo cocina [V]. Eso es «el paso de ahora», otro patrón; el mismo informe lo llama así en la sección 3. Sin Crouton y Mela quedan 2 años. Gentler 2024 («Go Gentler» sugiere qué hacer hoy) serviría mejor [V]. |
| 30 | Tabla «dura»: «Datos en el teléfono, sin cuenta: How We Feel 2024, Gentler Streak, Harvee y grug 2026» | Refutada | Ver filas 15, 17 y 22. Solo grug (2026) y Bears Gratitude (2024, que no se cita) declaran «Data Not Collected» [V]. Son dos años, y Apple solo lo dice en 2026. |
| 31 | Tabla «dura»: «Cero lectura para entrar» con dos años | No sigue la regla del informe, pero el patrón se salva | Faltó Crayola Adventures, ganadora Inclusivity 2024: «full narration for non-readers» [V]. Con eso son 2024 y 2026 [V] y 2023 [I]. |
| 32 | Moda: «IA dentro del teléfono (Foundation Models)… 2025–2026» | Refutada como moda de este año | La IA sale los cuatro años: SwingVision 2023 (ganadora Innovation, «AI and Neural Engine»), Copilot 2024 («machine learning»), Moises y Capybara (Apple Intelligence) en los ADA 2025, Detail en App Store Awards 2025 («AI editing tools»), Foundation Models en 2026 [V]. Lo nuevo es el marco de Apple dentro del teléfono. |
| 33 | Moda: «Retro, DIY: Blippo+, (Not Boring) Camera 2026; Denim 2025» | Refutada | Denim: Apple habla de «elegant text and mesh gradients»; no es retro [V]. Y lo retro sale todos los años: Afterplace 2023 («vintage pixel»), Rooms 2024 (ganadora Visuals, «nostalgic 8-bit world») y Ball x Pit 2026 («retro visuals») [V]. |
| 34 | Moda: «Widgets, Live Activities, Dynamic Island» | Mal clasificada según la regla del informe | Flighty 2023, Lumy y Opal 2025, Tide Guide 2026 [V]: tres años o más. El mismo informe dice «Duran en iOS». |
| 35 | Moda: «visionOS y lo espacial» | Discutible | Con la regla de tres años saldría «dura» (2024, 2025 y 2026). Para Homecoming no cambia nada. La regla sola no separa bien moda de lo que dura en una ventana de cuatro años [I]. |
| 36 | Moda: Liquid Glass | Confirmada como nueva | Sale en 2026 con Moonlitt y Tide Guide [V]. Pero es el lenguaje de iOS desde 2025, no una moda que se vaya pronto [I]. Safari en el iPhone lo pone alrededor de la PWA [I; no comprobado en iPhone]. |
| 37 | Imágenes `van-ada-1` a `6` | Bien en forma, mal en uso | JPG de 300×300 y 6–19 KB, y los enlaces de fuente responden 200 [V]. Pero el pie dice que sirven «para ver el estilo de ilustración». El ícono de Katha Room son letras redondas sobre morado, sin arte gond. El de Harvee es una «H» de barras, sin el personaje [V, los miré]. |
| 38 | «Son las únicas [imágenes] que entregan las páginas de premios» | Refutada en parte | Las entrevistas de Apple sí traen capturas, pero en `devimages-cdn.apple.com`, que el proxy bloquea [V]. Ese host no está en su lista de bloqueados. |
| 39 | Reglas: voseo, citas cortas, marcas | Confirmada | No hay «tú» ni «usted». Son 91 citas; la más larga tiene 22 palabras y todas llevan fuente. «No comprobado en iPhone» está dicho. No repite D-interfaz §6 ni la ficha de Copilot de D3. |

---

## Lo que faltó

1. **Una bienvenida clara y paciente, los cuatro años.** Apple lo elogia en Afterplace y stitch. (2023, juegos), Rytmos (2024, «The onboarding makes gameplay instantly clear»), Skate City (2025, «patient onboarding»), Moonlitt (2026, app ganadora de Interaction, «easy onboarding») y Pine Hearts (2026, opciones antes de empezar) [V]. Calza mejor con la regla de «dura» que varias filas de la tabla, y le toca directo a la bienvenida y a «Armá tu plan» [I].
2. **Crayola Adventures** (2024) para «cero lectura» [V].
3. **Las etiquetas de privacidad reales.** «Data Not Collected»: grug y Bears Gratitude. Con datos: How We Feel (ligados), Gentler Streak y Harvee (no ligados) y Tiimo (rastreo) [V]. Homecoming no recoge nada: eso es más raro entre las premiadas de lo que sugiere el informe [I].
4. **IA y retro en años anteriores.** Así no se venden como modas nuevas (filas 32 y 33).
5. **Un personaje en los ADA 2025:** Capybara AI Meeting Translator. Apple: «A relaxed little capybara hangs out on the screen» mientras la app trabaja [V]. El informe usó Focus Friend, que es de otro premio.
6. **Ganadoras grandes que no declaran accesibilidad:** Duolingo, Headspace, grug y Copilot dejaron la etiqueta vacía [V]. Ganar no exige decirla. El patrón «accesibilidad dicha» viene de la categoría Inclusivity, no de todas.
7. **How We Feel en español.** Su nota de versión dice que emociones, videos y análisis ya están en español [V]. No vi la calidad [NV]. Sirve para ver cómo nombra emociones en español.
8. **Las que ganan pulen años.** Tide Guide fue finalista en 2023 y ganó en 2026. Sunlitt fue finalista en 2024 y su hermana Moonlitt ganó en 2026 [V].
9. **Las fechas oficiales** de los anuncios (fila 10).
10. **`devimages-cdn.apple.com` bloqueado** (fila 38).

---

## Correcciones concretas (texto exacto del informe → texto nuevo)

1. Línea 14. Reemplazar
   `2. **Lo que Apple premia año tras año** (sale en 2023, 2024, 2025 y 2026) [I, contado de listas [V]]:`
   por
   `2. **Lo que Apple premia seguido** (cada punto sale en al menos dos de los cuatro años; ninguno está probado en los cuatro con textos de Apple, salvo accesibilidad, que es una categoría fija) [I, contado de listas [V]]:`
2. Línea 21. Reemplazar
   `   - datos que se quedan en el teléfono.`
   por
   `   - datos que se quedan en el teléfono (en textos de Apple, solo en 2026: grug y Harvee).`
3. Línea 25. Reemplazar
   `IA dentro del teléfono, visionOS y estilos retro muy cargados [V listas · I juicio]`
   por
   `y la IA de Apple dentro del teléfono (Foundation Models). La IA en general, lo retro y visionOS salen varios años: no son de este año, pero tampoco le sirven a Homecoming [V listas · I juicio]`
4. Línea 32. Reemplazar `` `/2026/` da 404) [V]. `` por `` `/2026/` responde 403 «Page Not Found») [V]. ``
5. Línea 34. Reemplazar
   `- Leí cuatro entrevistas «Behind the Design» de Apple: grug (2026), Gentler Streak (2024), Duolingo y Headspace (2023) [V].`
   por
   `- Leí cuatro entrevistas de Apple: la «ADA Q&A» de grug (2026) y los «Behind the Design» de Gentler Streak (2024), Duolingo y Headspace (2023) [V].`
6. Línea 36. Reemplazar
   `Son las únicas que entregan las páginas de premios.`
   por
   `Las entrevistas de Apple sí traen capturas, pero están en devimages-cdn.apple.com, que el proxy bloquea.`
7. Línea 42. Reemplazar
   `Sirven para ver el estilo de ilustración, no la interfaz.`
   por
   `Cuatro sirven para ver el estilo (grug, Gentler Streak, Bears Gratitude y Duolingo). Los de Katha Room y Harvee son letras: no muestran el arte gond ni el personaje. Ninguno muestra la interfaz.`
8. Línea 69. Reemplazar
   `### 2026 [V] (la entrevista de grug tiene fecha 16 de mayo de 2026)`
   por
   `### 2026 [V] (finalistas: 18 de mayo de 2026; ganadores: 2 de junio de 2026, según developer.apple.com/news)`
9. Línea 163. Reemplazar `[V nombre · I función y país, Taiwán]` por `[V nombre y función en la ficha · I país, Taiwán]`.
10. Línea 225. Reemplazar
    `  - Un interruptor para decir «estoy enfermo» o «necesito un día»: pausa las metas sin perder la racha [R].`
    por
    `  - Un estado que cambiás cuando estás enfermo, lesionado o de vacaciones, para no sentir culpa; la racha sigue con días de descanso [V ficha].`
    Y en la línea 416, sacar `su interruptor de pausa` de la lista de [R].
11. Línea 228. Reemplazar `Datos en el teléfono [V].` por `Los datos de salud quedan en el teléfono [V ficha]; igual recoge ubicación aproximada, ID del aparato y uso, sin ligarlos a vos [V etiqueta].`
12. Línea 246. Reemplazar
    `- **Privacidad**: todo queda en el teléfono, salvo que aceptés mandar datos anónimos para investigación [V].`
    por
    `- **Privacidad**: la descripción dice que todo queda en el teléfono, salvo que aceptés mandar datos anónimos [V]. Pero la etiqueta de la ficha declara datos ligados a vos (nombre, ID de usuario) y hay una pestaña de amigos para compartir cómo te sentís [V]. No es «sin cuenta».`
13. Línea 329. Después de `la App Store da 404 en EE. UU., India y Reino Unido.` agregar `El enlace que pone la propia página de Apple (id6463834306) también da 404: puede que ya no esté en la tienda [V 404 · I motivo].`
14. Línea 339. Después de `**Focus Friend** (Cultural Impact 2025):` agregar `es «by Hank Green», divulgador con mucho público [V nombre · I alcance];`
15. Línea 352. Reemplazar
    `| Número con interpretación humana | Gentler Streak 2023–2024, How We Feel 2024, Harvee y The Outsiders 2026 |`
    por
    `| Número con interpretación humana | Any Distance 2023, Gentler Streak 2024, Harvee, The Outsiders y Tide Guide 2026; 2025 sin ejemplo claro |`
16. Línea 355. Reemplazar
    `| Una pantalla «Hoy» o una sola ruta | Headspace y Duolingo 2023, Crouton 2024, Mela 2025 | Sí. Ya existe «Hoy» |`
    por dos filas:
    `| Una pantalla «Hoy» o una sola ruta | Headspace y Duolingo 2023; «Go Gentler» de Gentler Streak 2024 | Sí. Ya existe «Hoy». En los premios, solo dos años [I] |`
    `| El paso de ahora, resaltado | Crouton 2024, Mela 2025 | Sí, para «Armá tu plan» (dos años) [I] |`
17. Línea 356. Al final de la celda de años agregar `(es una categoría fija: que salga no prueba tendencia)`.
18. Línea 358. Reemplazar
    `| Datos en el teléfono, sin cuenta | How We Feel 2024, Gentler Streak, Harvee y grug 2026 | Sí. Ya es así |`
    por
    `| Datos en el teléfono, sin cuenta | grug 2026 y Bears Gratitude 2024 («Data Not Collected»); Apple lo dice solo en 2026 (grug, Harvee) | Sí, pero no es un patrón de tres años en los premios; es un valor de Homecoming [I] |`
19. Línea 359. Reemplazar `| Cero lectura para entrar | Sago Mini Jinja's Garden 2026, en dos categorías [V];` por `| Cero lectura para entrar | Crayola Adventures 2024 («full narration for non-readers») [V]; Sago Mini Jinja's Garden 2026, en dos categorías [V];`
20. Agregar una fila a «Vanguardia que dura»:
    `| Una bienvenida clara y paciente | Afterplace y stitch. 2023, Rytmos 2024, Skate City 2025, Moonlitt y Pine Hearts 2026 [V] | Sí. Bienvenida y «Armá tu plan» |`
21. Línea 366. Reemplazar `| IA dentro del teléfono (Foundation Models) |` por `| IA de Apple dentro del teléfono (Foundation Models, desde 2025; la IA en general sale desde SwingVision 2023) |`
22. Línea 367. Reemplazar
    `| Retro, «DIY», vibras fuertes | Blippo+, (Not Boring) Camera 2026; Denim 2025 | No. Es estilo, no claridad |`
    por
    `| Retro, «DIY», vibras fuertes | Blippo+, (Not Boring) Camera y Ball x Pit 2026; Rooms 2024; Afterplace 2023 | No. Es estilo, no claridad. Ojo: sale los cuatro años; no es de este año |`
23. Línea 369. Sacar la fila de widgets de «Moda» y pasarla a «Vanguardia que dura» así:
    `| Widgets, Live Activities, Dynamic Island | Flighty 2023, Lumy y Opal 2025, Tide Guide 2026 | Duran en iOS, pero una PWA en iPhone no los tiene [I] |`
24. En «Hosts bloqueados», agregar `devimages-cdn.apple.com` (capturas de las entrevistas de Apple).

---

## Fuentes evaluadas

| Fuente | Qué es · quién la publica | Sesgo o interés | ¿Primaria? | ¿La abrí? |
|---|---|---|---|---|
| developer.apple.com/design/awards/ (2026), /2025/, /2024/, /2023/ | Listas oficiales de los ADA, con textos de Apple | Apple premia a quien usa sus tecnologías | Sí | Sí (curl) |
| developer.apple.com/app-store/app-store-awards-2025/ | Lista oficial de los App Store Awards 2025 | Igual; los eligen los editores de Apple | Sí | Sí |
| developer.apple.com/news: ADA Q&A de grug (16 may 2026); Behind the Design de Gentler Streak (11 jul 2024), Duolingo y Headspace (5 jun 2023) | Entrevistas de Apple | Promoción; sin críticas | Casi (palabras del equipo, editadas por Apple) | Sí |
| developer.apple.com/news/rss/news.rss y avisos de premios | Fechas de anuncios | Ninguno relevante | Sí | Sí |
| apps.apple.com (EE. UU.): fichas de grug, Gentler Streak, Harvee, Structured, Duolingo, Headspace, Copilot, Tiimo, Focus Friend, Whoscall, Bears Gratitude y How We Feel; story id1638393948 | Texto del desarrollador, notas de editores, calificaciones y etiquetas | Marketing; las etiquetas las llena el desarrollador y Apple no las verifica | Sí | Sí |
| apps.apple.com/…/id6463834306 (Katha Room) | Enlace de la página de Apple | — | — | Sí: 404 en us, in y gb |
| play.google.com: How We Feel, Duolingo, Headspace, Tiimo, Focus Friend | Descargas en EE. UU. | Rangos, no cifras | Sí | Sí |
| Íconos `van-ada-1` a `6` y sus enlaces | Imágenes de Apple | Son íconos, no interfaz | Sí | Sí (los miré; enlaces 200) |
| Resumen del buscador sobre App Store Awards 2024 (cinco de seis Cultural Impact) | Medios que repiten a Apple | De segunda mano | No | Solo resumen [R] |

## Hosts bloqueados

- `www.apple.com` (Newsroom; WebFetch: EGRESS_BLOCKED)
- `itunes.apple.com` (búsqueda de la tienda: 403)
- `devimages-cdn.apple.com` (capturas de las entrevistas: 403)
- `is1-ssl.mzstatic.com` (imágenes de la App Store: 403)
- `archive.org` (403)
- `foxdata.com`, `pokde.net`, `www.tomsguide.com`, `www.forbes.com` (el proxy rechaza la conexión)
- `www.google.com` (rechazado por el proxy en segundo plano)
- No es bloqueo: se acabó el tope de búsquedas web de la sesión cuando buscaba una nota de editores de la App Store sobre los premios 2024.

## Lo que no sé

- Las listas completas de App Store Awards 2023 y 2024, y el sexto Cultural Impact 2024.
- Si Katha Room salió de la tienda o solo cambió de enlace.
- Cómo se ven por dentro estas apps. Yo tampoco vi capturas.
- Si «la bienvenida clara» que premia Apple (casi todo en juegos) se traslada a una app de plata.
- Si Tiimo tiene «4+ Million downloads»: Play dice 100K+ y la App Store no da descargas.
- No comprobé nada en iPhone.

## Cómo llegué aquí

- **Supuestos:** que las páginas de Apple de hoy son las mismas que leyó el otro agente. Que una etiqueta de privacidad declarada por el desarrollador vale como evidencia, aunque Apple no la verifica.
- **Lo que pesé más:** listas y citas contra la fuente, una por una. Después, si cada patrón cumple la regla que el mismo informe se puso (tres años o más). Ahí están los errores.
- **Dudas:** la regla de tres años en una ventana de cuatro es mecánica. Mide lo que les gusta a los editores de Apple, no lo que dura en las manos de la gente. Mis contraejemplos (IA, retro, bienvenida) salen mucho en juegos. Clasificar «personaje» o «tono» siempre tiene algo de criterio.
- **Sesgos:** como escéptico busqué errores; las partes que confirmé las dije igual. Las fichas de EE. UU. no son las de Costa Rica. Las etiquetas de privacidad las escribe cada desarrollador.
- No toqué el informe original, `app/`, `pruebas/`, `servidor/` ni el spec. No hice git.
