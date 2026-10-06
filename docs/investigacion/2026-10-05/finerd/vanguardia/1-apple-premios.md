# Vanguardia 1 · Lo que premia Apple (2023 a 2026)

Fecha: 2026-10-06. Barrido 1 de «vanguardia de UI/UX».
Marcas: [V] fuente primaria leída · [R] solo resumen del buscador · [I] inferencia mía · [NV] no verificado.

*Corregido el 6 oct con el veredicto del escéptico (`escepticos/apple-premios.md`): «año tras año» pasa a «seguido» (ningún patrón está probado en los cuatro años salvo accesibilidad, que es categoría fija); How We Feel y Gentler Streak sí recogen datos; IA, retro y widgets salen varios años; entra la bienvenida clara y paciente (cuatro años) y Crayola Adventures; dos íconos no muestran lo que decía el pie; fechas oficiales de 2026.*

Premios revisados: Apple Design Awards (ADA) 2023, 2024, 2025 y 2026, y App Store Awards 2023, 2024 y 2025.
No instalé ninguna app. Todo lo de la interfaz sale de textos (Apple, fichas de la tienda, entrevistas). **No vi capturas**: el proxy bloquea las imágenes de la App Store (D3 ya lo había visto). **Nada de esto está comprobado en iPhone.**

---

## Lo esencial (1 minuto)

1. **En cuatro años de ADA hay una sola app de finanzas: Copilot Money**, finalista de Innovación en 2024 [V]. En los App Store Awards 2023–2025 no hay ninguna [V 2025 · R 2023–2024]. La vanguardia que le sirve a Homecoming no está en las apps de plata. Está en las de salud mental, hábitos y bienestar.
2. **Lo que Apple premia seguido** (cada punto sale en al menos dos de los cuatro años; ninguno está probado en los cuatro con textos de Apple, salvo accesibilidad, que es una categoría fija, y la bienvenida clara y paciente, que sale los cuatro años por la lista de nombres) [I, contado de listas [V]]:
   - números con interpretación humana, no números solos;
   - un personaje cuyo ánimo resume cómo vas;
   - tono amable, sin culpa;
   - una pantalla «Hoy» o una sola ruta;
   - accesibilidad dicha y probada;
   - arte propio, a veces local;
   - datos que se quedan en el teléfono (en textos de Apple, solo en 2026: grug y Harvee).
3. **La frase que mejor resume esto** es de la directora de Gentler Streak (ganadora 2024): «Statistics are just numbers. Without knowing how to interpret them, they are meaningless.» [V]. Las horas de vida de Homecoming hacen justo eso con la deuda.
4. **La ganadora de 2026 en «Delight and Fun» es grug** [V]. Es una app chiquita: una frase por día, todo dibujado a mano, «no login. no cloud. no follow» [V]. Se parece mucho a la filosofía de Homecoming.
5. **Arte local premiado**: Katha Room (India, finalista 2026) arma toda la interfaz con el arte gond [V]. Es justo el hueco que D3 marcó: «nadie cuenta una historia con dibujos de su país».
6. **Moda de 2025–2026**: Liquid Glass (el vidrio nuevo de Apple, desde 2025 [I]), y la IA de Apple dentro del teléfono (Foundation Models). La IA en general, lo retro y visionOS salen varios años: no son de este año, pero tampoco le sirven a Homecoming [V listas · I juicio]. Para Homecoming hoy, nada de eso es prioridad.
7. **Ojo con el sesgo**: Apple premia a quien usa sus tecnologías (SwiftUI, widgets, Live Activities, Liquid Glass, Foundation Models) [V textos]. Homecoming es PWA: no puede concursar y no tiene widgets ni Live Activities en iPhone [I]. Copiamos ideas, no tecnología.

---

## Cómo lo hice

- Bajé con curl las páginas oficiales `developer.apple.com/design/awards/2023/`, `/2024/`, `/2025/` y `/design/awards/` (la de 2026; `/2026/` responde 403 «Page Not Found») [V].
- Bajé `developer.apple.com/app-store/app-store-awards-2025/` [V]. Las de 2023 y 2024 redirigen a la de 2025. La sala de prensa de Apple (`apple.com/newsroom`) está bloqueada: 2023 y 2024 quedan [R].
- Leí cuatro entrevistas de Apple: la «ADA Q&A» de grug (2026) y los «Behind the Design» de Gentler Streak (2024), Duolingo y Headspace (2023) [V].
- Leí las fichas de la App Store de EE. UU. de 11 apps: calificaciones, descripción, nota de los editores, etiqueta de accesibilidad y privacidad [V]. Y las descargas en Google Play de 6 [V].
- Las imágenes que bajé son íconos de las apps (300 px), no capturas. Las entrevistas de Apple sí traen capturas, pero están en devimages-cdn.apple.com, que el proxy bloquea.

---

## Imágenes

Íconos recortados de las páginas de premios de Apple. Cuatro sirven para ver el estilo (grug, Gentler Streak, Bears Gratitude y Duolingo). Los de Katha Room y Harvee son letras: no muestran el arte gond ni el personaje. Ninguno muestra la interfaz.

| Archivo | App | Fuente |
|---|---|---|
| `imagenes/van-ada-1.jpg` | grug (ADA 2026) | https://developer.apple.com/design/awards/2026/images/grug_2x.png |
| `imagenes/van-ada-2.jpg` | Gentler Streak, su mascota Yorhart (ADA 2024) | https://developer.apple.com/design/awards/2024/images/gentler-streaks_2x.png |
| `imagenes/van-ada-3.jpg` | Bears Gratitude (ADA 2024) | https://developer.apple.com/design/awards/2024/images/bear-gratitude_2x.png |
| `imagenes/van-ada-4.jpg` | Katha Room (ADA 2026) | https://developer.apple.com/design/awards/2026/images/katha-room_2x.png |
| `imagenes/van-ada-5.jpg` | Duolingo (ADA 2023) | https://developer.apple.com/design/awards/2023/images/duolingo_2x.jpg |
| `imagenes/van-ada-6.jpg` | Harvee (ADA 2026) | https://developer.apple.com/design/awards/2026/images/harvee_2x.png |

![ADA grug (ADA 2026)](../imagenes/van-ada-1.jpg)
*grug (ADA 2026) · ícono de la página de premios de Apple Design Awards*

![ADA Gentler Streak, Yorhart (ADA 2024)](../imagenes/van-ada-2.jpg)
*Gentler Streak, Yorhart (ADA 2024) · ícono de la página de premios de Apple Design Awards*

![ADA Bears Gratitude (ADA 2024)](../imagenes/van-ada-3.jpg)
*Bears Gratitude (ADA 2024) · ícono de la página de premios de Apple Design Awards*

![ADA Katha Room (ADA 2026)](../imagenes/van-ada-4.jpg)
*Katha Room (ADA 2026) · ícono de la página de premios de Apple Design Awards*

![ADA Duolingo (ADA 2023)](../imagenes/van-ada-5.jpg)
*Duolingo (ADA 2023) · ícono de la página de premios de Apple Design Awards*

![ADA Harvee (ADA 2026)](../imagenes/van-ada-6.jpg)
*Harvee (ADA 2026) · ícono de la página de premios de Apple Design Awards*

Son marcas de terceros. Quedan solo como referencia interna; no van a la app.

---

## 1. Apple Design Awards, año por año

Formato de Apple [V]: en 2023 y 2024, cada categoría tiene una app ganadora, un juego ganador y cuatro finalistas mezclados. En 2025 y 2026, «Apps» y «Games» van aparte, cada uno con una ganadora y dos finalistas. «Spatial Computing» solo existe en 2024.

Lo que Apple dice que premia en cada categoría (2026) [V]:
- **Delight and Fun**: experiencias «memorable, engaging, and satisfying».
- **Inclusivity**: buena experiencia para todos, «reflecting a variety of backgrounds, abilities, and languages».
- **Innovation**: uso nuevo de la tecnología de Apple.
- **Interaction**: «intuitive interfaces and effortless controls».
- **Social Impact**: «improve lives in a meaningful way».
- **Visuals and Graphics**: imágenes, interfaces bien dibujadas y animaciones «with a distinctive and cohesive theme».

### 2026 [V] (finalistas: 18 de mayo de 2026; ganadores: 2 de junio de 2026, según developer.apple.com/news)

| Categoría | Apps: ganadora · finalistas | Juegos: ganador · finalistas |
|---|---|---|
| Delight and Fun | **grug** (Países Bajos) · Blippo+ · Metaballs | **Is This Seat Taken?** (España) · Ball x Pit · PowerWash Simulator |
| Inclusivity | **Guitar Wiz** (India) · Hearing Buddy · Structured | **Pine Hearts** · Sago Mini Jinja's Garden · Civilization VII |
| Innovation | **NBA: Live Games & Scores** (visionOS) · D-Day: The Camera Soldier · Detail: AI Video Editor | **Blue Prince** · Pickle Pro · TR-49 |
| Interaction | **Moonlitt: Moon Phase Tracker** (Italia) · The Outsiders: Athlete Tracker · Tide Guide | **Sago Mini Jinja's Garden** · Grand Mountain Adventure 2 · TR-49 |
| Social Impact | **Primary: News in Depth** (visionOS) · Katha Room · Harvee | **Consume Me** · Despelote (Ecuador) · Spilled! |
| Visuals and Graphics | **Tide Guide: Charts & Tables** · Caradise · (Not Boring) Camera | **Cyberpunk 2077 Ultimate Edition** · Arknights: Endfield · SILT |

**Lo que toca a Homecoming en 2026** [V textos · I relación]:
- **grug**: una frase por día, todo dibujado a mano, sin cuenta ni nube. Detalle abajo.
- **Structured** (planificador): Apple dice que la comunidad neurodivergente lo elogia por su «simple layout» [V]. Declara las 7 funciones de accesibilidad, incluida «no depender solo del color» [V ficha].
- **Harvee** (estrés y descanso): «a friendly little guy who sits at the center of the experience and serves as an avatar for a person's state» [V]. Su ficha dice: «Most stress apps show you a number. Harvee shows you the story behind it.» [V]. Datos en el teléfono [V].
- **Katha Room**: cuentos del folclor indio con una interfaz basada en el arte gond [V]. Detalle abajo.
- **The Outsiders** (del equipo de Gentler Streak): un puntaje de «Training Readiness» mostrado como «a beautiful data visualization» [V].
- **Tide Guide**: gráficos de datos densos «easily understood by even the most landlocked»; la paleta cambia con el color del cielo durante el día [V].
- **Guitar Wiz**: VoiceOver, texto dinámico, más contraste y no depender del color [V].
- **Pine Hearts** (juego): enseña sus opciones de accesibilidad «even before play begins» [V].
- **Sago Mini Jinja's Garden** (juego, 3–6 años): «interactions that require no reading» [V].
- **Despelote** (Ecuador): dibujos de línea sobre fotos de calle en dos tonos; un niño en Ecuador en 2001 [V]. Latinoamérica premiada por contar su propia historia.

### 2025 [V]

| Categoría | Apps: ganadora · finalistas | Juegos: ganador · finalistas |
|---|---|---|
| Delight and Fun | **CapWords** (China) · Lumy · Denim | **Balatro** · Thank Goodness You're Here! · Prince of Persia: The Lost Crown |
| Inclusivity | **Speechify** · Evolve: Daily Self-Care Coach · Train Fitness | **Art of Fauna** · puffies. · Land of Livia |
| Innovation | **Play** · Moises (Brasil) · Capybara AI Meeting Translator | **PBJ – The Musical** · Pawz · Gears & Goo |
| Interaction | **Taobao** (visionOS) · iA Writer · Mela | **DREDGE** · Gears & Goo · Skate City: New York |
| Social Impact | **Watch Duty: Wildfire Maps** · Ground News · Opal | **Neva** · Ahoy! From Picardy · Art of Fauna |
| Visuals and Graphics | **Feather: Draw in 3D** · Vocabulary · CellWalk | **Infinity Nikki** · Control Ultimate Edition · Neva |

**Lo que toca a Homecoming en 2025** [V textos · I relación]:
- **Speechify**: «The design team clearly worked to reduce cognitive load» [V].
- **Evolve** (autocuidado): «friendly and straightforward tone, inclusive language» [V].
- **Mela** (recetas): en modo cocina, el paso actual se resalta y el resto se atenúa a su tiempo [V]. Sirve para pensar «Armá tu plan» [I].
- **Opal** (menos pantalla): «gemas» que se desbloquean con vibración [V].
- **Vocabulary**: «charming, consistent illustrations that create a clean visual style and rhythm» [V].
- **Lumy**: «simple design, carefully curated color palette» [V].
- **Ground News**: marcas de color y un gráfico para juzgar de un vistazo [V].
- **CapWords**: la foto de un objeto se vuelve un sticker con la palabra [V]. Stickers otra vez.

### 2024 [V]

| Categoría | Ganadores (app · juego) | Finalistas |
|---|---|---|
| Delight and Fun | **Bears Gratitude** · **NYT Games** | Rooms · Dudel Draw · WHAT THE CAR? · Hello Kitty Island Adventure |
| Inclusivity | **oko** · **Crayola Adventures** | Complete Anatomy 2024 · Tiimo · Unpacking · quadline |
| Innovation | **Procreate Dreams** · **Lost in Play** | **Copilot Money** · SmartGym (Brasil) · Wavelength · Call of Duty: Warzone Mobile |
| Interaction | **Crouton** · **Rytmos** | Procreate Dreams · Arc Search · Little Nightmares · finity. |
| Social Impact | **Gentler Streak** · **The Wreck** | How We Feel · Ahead: Emotions Coach · Cityscapes: Sim Builder · The Bear |
| Visuals and Graphics | **Rooms** · **Lies of P** | Sunlitt · Meditate · DEATH STRANDING DIRECTOR'S CUT · Honkai: Star Rail |
| Spatial Computing | **djay** · **Blackbox** | Sky Guide · NBA · Synth Riders · Loóna |

**Lo que toca a Homecoming en 2024**: Copilot Money (la única de finanzas), Bears Gratitude, Gentler Streak, How We Feel, Ahead, Meditate y Tiimo. También Crouton: «from the next recipe step to the name of that missing spice, is easy to find and right where you need it» [V]. Y oko: VoiceOver y texto dinámico «flawless» [V].

### 2023 [V]

| Categoría | Ganadores (app · juego) | Finalistas |
|---|---|---|
| Inclusivity | **Universe — Website Builder** · **stitch.** | Anne · Passenger Assistance · Ancient Board Game Collection · Finding Hannah |
| Delight and Fun | **Duolingo** · **Afterplace** | CREME · Chantlings · Pocket Card Jockey: Ride On! · Knotwords |
| Interaction | **Flighty** · **Railbound** | Shuffles by Pinterest · Tide Guide · Automatoys · Kimono Cats |
| Social Impact | **Headspace** · **Endling** | Duolingo · Sago Mini First Words · Hindsight · Beecarbonize |
| Visuals and Graphics | **Any Distance** · **Resident Evil Village** | Gentler Streak · Riveo · Diablo Immortal · Endling |
| Innovation | **SwingVision** · **MARVEL SNAP** | Camo Studio · Rise: Energy & Sleep Tracker · Resident Evil Village · stitch. |

**Lo que toca a Homecoming en 2023**: Duolingo, Headspace, Gentler Streak (finalista), Rise (sueño y energía), Any Distance (estadísticas que se comparten) y Universe (hacer sitios web «accessible to everyone») [V].

---

## 2. App Store Awards (lo que eligen los editores de la tienda)

### 2025 [V] (página oficial en developer.apple.com)

| Premio | Ganador | Finalistas |
|---|---|---|
| iPhone App of the Year | **Tiimo** | BandLab · LADDER |
| iPad App of the Year | **Detail** | Graintouch · Structured |
| Mac App of the Year | **Essayist** | Acorn · Under My Roof |
| Apple Vision Pro App | **Explore POV** | Camo Studio · D-Day: The Camera Soldier |
| Apple Watch App | **Strava** | GO Club · Pro Camera by Moment |
| Apple TV App | **HBO Max** | PBS KIDS Video · Super Farming Boy |
| App of the Year (China) | **CapWords** | CamScanner · TIDE |
| iPhone Game | **Pokémon TCG Pocket** | Capybara Go! · Thronefall |
| iPad Game | **DREDGE** | Infinity Nikki · Prince of Persia Lost Crown |
| Mac Game | **Cyberpunk 2077: Ultimate Edition** | Assassin's Creed Shadows · Neva |
| Apple Vision Pro Game | **Porta Nubi** | Fishing Haven · Gears & Goo |
| Game of the Year (China) | 无畏契约：源能行动 | 冒险者日记 · 无限暖暖 |
| Apple Arcade Game | **What the Clash?** | Katamari Damacy Rolling LIVE · PGA Tour Pro Golf |
| Cultural Impact (6 ganadores) | **Art of Fauna · Be My Eyes · Chants of Sennaar · despelote · Focus Friend · StoryGraph** | A Space for the Unbound · Is This Seat Taken? · Retro · Venba · Whoscall · Yuka |

Lo que toca a Homecoming: **Tiimo** (la app del año en iPhone; detalle abajo), **Focus Friend** («adorable cartoon Bean»), **Structured** y **Be My Eyes** (accesibilidad) [V]. **Whoscall** protege de llamadas y mensajes de estafa [V nombre y función en la ficha · I país, Taiwán]. Es un tema que toca a la plata.

### 2024 [R] (Apple Newsroom bloqueado; resumen del buscador)

- iPhone: **Kino** · iPad: **Moises** · Mac: **Adobe Lightroom** · Vision Pro: **What If…? An Immersive Story** · Watch: **Lumy** · TV: **F1 TV**.
- Juegos: iPhone **AFK Journey** · iPad **Squad Busters** · Mac **Thank Goodness You're Here!** · Vision Pro **THRASHER: Arcade Odyssey** · Arcade **Balatro**.
- Cultural Impact: **oko, EF Hello, DailyArt, NYT Games, The Wreck** y **Do You Really Want to Know 2** [R; el último no lo pude confirmar].
- No vi finalistas.

### 2023 [R]

- iPhone: **AllTrails** · iPad: **Prêt-à-Makeup** · Mac: **Photomator** · TV: **MUBI** · Watch: **SmartGym**.
- Juegos: iPhone **Honkai: Star Rail** · iPad **Lost in Play** · Mac **Lies of P** · Arcade **Hello Kitty Island Adventure**.
- Cultural Impact: **Pok Pok, Proloquo, Too Good To Go, Unpacking, Finding Hannah**.
- Dos medios dicen que Apple nombró a la IA generativa «tendencia del año» [R].

Ninguna app de finanzas en los tres años [V 2025 · R 2023–2024, solo ganadores].

---

## 3. Filtro: lo que aplica a Homecoming

| App | Premio de Apple | Tema que toca |
|---|---|---|
| Copilot Money | ADA 2024 finalista Innovation | **Finanzas** (la única) |
| Gentler Streak | ADA 2024 ganadora Social Impact; 2023 finalista Visuals; Watch App of the Year 2022 | Números con explicación, personaje, tono amable, accesibilidad |
| The Outsiders | ADA 2026 finalista Interaction | Visualizar datos |
| Harvee | ADA 2026 finalista Social Impact | Personaje que resume datos, privacidad |
| How We Feel | ADA 2024 finalista Social Impact | Salud mental, color con palabra |
| Headspace | ADA 2023 ganadora Social Impact | Salud mental, una pantalla «Hoy», ilustración |
| Ahead, Meditate, Rise | ADA 2024 y 2023 finalistas | Salud mental, hábitos |
| Duolingo | ADA 2023 ganadora Delight; finalista Social Impact | Educación, progreso, personaje |
| Tiimo | iPhone App of the Year 2025; ADA 2024 finalista Inclusivity | Hábitos, neurodivergencia, calma |
| Structured | ADA 2026 finalista Inclusivity; iPad finalista 2025 | Accesibilidad, línea del día |
| Focus Friend | Cultural Impact 2025 | Hábito con personaje |
| Bears Gratitude | ADA 2024 ganadora Delight | Ilustración propia, stickers |
| grug | ADA 2026 ganadora Delight | Hábito diario, ilustración, sin cuenta |
| Katha Room | ADA 2026 finalista Social Impact | Ilustración local |
| Vocabulary | ADA 2025 finalista Visuals | Ilustración coherente |
| Evolve, Opal | ADA 2025 finalistas | Tono, hábitos |
| Mela, Crouton | ADA 2025 finalista y 2024 ganadora Interaction | El paso de ahora, a la vista |
| Speechify, oko, Guitar Wiz, Pine Hearts, Sago Mini | Inclusivity 2024–2026 | Accesibilidad, cero lectura |

Todo [V] en las páginas de Apple.

---

## 4. Ocho apps a fondo

**Criterio para elegir** (en este orden):
1. Premio confirmado en una página de Apple que abrí.
2. Ataca un problema real de Homecoming: un número que asusta, volver todos los días, gente sin formación, arte propio, todo en el teléfono.
3. Mezcla de apps grandes (patrón probado en millones) y chicas (idea fresca).
4. No repetir lo que ya está en D3. Por eso **Copilot** queda fuera: D3 ya la describe. Acá solo sumo que es finalista ADA 2024 [V] y que los editores de Apple elogian sus «elegant graphs» y que encuentra cobros que se repiten [V].

### 4.1 Gentler Streak · el número con explicación

- **Premios y uso**: ADA 2024 ganadora Social Impact, ADA 2023 finalista Visuals, Apple Watch App of the Year 2022 [V]. 8,8 mil calificaciones, 4,7 en EE. UU. [V]. Salió en el otoño de 2021 [V]. Solo para Apple. Equipo de 8 en Eslovenia [V].
- **Qué se ve**:
  - Una mascota abstracta, **Yorhart** (se lee *your heart*). Su cara cambia según cómo vas: es «what your heart would be telling you» [V entrevista].
  - La meta diaria no es un número fijo. Es una **franja** que sube o baja según lo que hiciste los días anteriores, y la app te dice si estás dentro, arriba o abajo [R].
  - La página «Go Gentler» sugiere qué hacer hoy [V].
  - Un estado que cambiás cuando estás enfermo, lesionado o de vacaciones, para no sentir culpa; la racha sigue con días de descanso [V ficha].
  - Un resumen del mes que te compara con vos mismo, no con otros [V].
  - Con VoiceOver, al tocar a Yorhart te describe su estado en voz alta [V nota de versión].
- **Accesibilidad declarada**: VoiceOver, texto grande, oscuro, no depender solo del color, contraste suficiente, reducir movimiento [V]. Los datos de salud quedan en el teléfono [V ficha]; igual recoge ubicación aproximada, ID del aparato y uso, sin ligarlos a vos [V etiqueta].
- **Por qué es vanguardia**: tres premios de Apple en cuatro años. En 2026 el mismo equipo vuelve como finalista con The Outsiders [V].
- **¿Le sirve a Homecoming?** Sí, mucho [I]. Es el mismo problema: un número que solo no dice nada. La directora lo dijo así: «Statistics are just numbers. Without knowing how to interpret them, they are meaningless.» [V].
- **Patrón para aprender sin copiar** [I]:
  - Un personaje propio (el tarrito o la casa) cuyo estado resume el mes, y que también lo dice en palabras para el lector de pantalla.
  - Un «mes difícil» que pausa el plan sin castigar ni borrar el progreso.
  - Medir contra uno mismo («este mes pagaste más que el pasado»), nunca contra otros.
- **Dura o moda**: dura.

### 4.2 How We Feel · primero el color, después la palabra

- **Premios y uso**: ADA 2024 finalista Social Impact [V]. 30 mil calificaciones, 4,9 en EE. UU.; más de 500 mil descargas en Play [V]. Gratis, sin compras; la sostienen donaciones [V]. Hecha con el Centro de Inteligencia Emocional de Yale [V].
- **Qué se ve**:
  - El registro va en dos pasos. Primero elegís un color: energía alta o baja, agradable o desagradable. Después, una palabra dentro de ese color [V nota de la App Store].
  - Ejemplo de Apple: «Feeling low-energy but pleasant? Tap into a sea of green icons» [V].
  - «The deeper the color, the more intense the emotion» [V].
  - Son cuatro cuadrantes y 144 palabras [R].
  - Después salen las tendencias en gráficos. Hay widgets [V].
- **Privacidad**: la descripción dice que todo queda en el teléfono, salvo que aceptés mandar datos anónimos [V]. Pero la etiqueta de la ficha declara datos ligados a vos (nombre, ID de usuario) y hay una pestaña de amigos para compartir cómo te sentís [V]. No es «sin cuenta».
- **Por qué es vanguardia**: premiada por Apple, nota altísima, ONG sin anuncios.
- **¿Le sirve a Homecoming?** El patrón sí [I]: primero lo grueso, después lo fino. Sirve para quien no sabe la palabra técnica. Ojo: Homecoming no tiene registro de ánimo. El «check-in mensual» está en pendientes, para después de la beta y con investigación primero.
- **Patrón** [I]: preguntar en dos toques, con color y palabra juntos (nunca solo color). Por ejemplo, «¿Cómo te fue este mes?» con tres o cuatro opciones grandes antes de los números.
- **Dura o moda**: dura (el «Mood Meter» de Yale es anterior a la app [R]).

### 4.3 Tiimo · el día como una línea de colores tranquilos

- **Premios y uso**: iPhone App of the Year 2025 [V]. ADA 2024 finalista Inclusivity [V]. 21 mil calificaciones, 4,6 en EE. UU.; más de 100 mil descargas en Play [V]. El desarrollador dice «4+ Million downloads» [V que lo dice · NV el número].
- **Qué se ve** [V ficha y editores]:
  - El día como una **línea de tiempo** con colores e íconos.
  - Las tareas se arrastran y se sueltan.
  - Un temporizador con una cuenta regresiva «calming».
  - Widgets en la pantalla de bloqueo.
  - Un asistente con IA que ordena tareas.
  - Los editores de Apple: «Turning the chaos of your calendar into a timeline with soothing colors» [V].
- **Accesibilidad declarada**: VoiceOver, Control por voz, texto al 200 % o más, oscuro [V].
- **Privacidad**: la ficha dice que usa identificadores para rastrear entre apps [V]. Homecoming no rastrea.
- **Por qué es vanguardia**: la app del año en iPhone. Su público (TDAH, autismo) comparte con el de Homecoming el agobio ante listas y fechas [I].
- **¿Le sirve a Homecoming?** El patrón sí; la IA no [I].
- **Patrón** [I]: mostrar «Cuando te pagan, en este orden» y el calendario de pagos como una línea del mes con colores calmos, no como una tabla.
- **Dura o moda**: la línea de tiempo dura; el asistente con IA es moda de 2025–2026.

### 4.4 Duolingo · una sola ruta y personajes que festejan

- **Premios y uso**: ADA 2023 ganadora Delight and Fun y finalista Social Impact [V]. 5,5 millones de calificaciones en EE. UU.; #1 en Educación [V]. Más de 500 millones de descargas en Play [V].
- **Qué se ve** [V entrevista de Apple]:
  - Antes había un «árbol» con muchas rutas. Desde 2022–2023 hay **una sola ruta** («the path»). Dos personas que hacen lo mismo llegan al mismo lugar.
  - Personajes fijos (Lily, Oscar, Eddy) que se animan cuando acertás. Apple dice: «a reward in themselves».
  - Lecciones cortas.
  - Duo, el búho que insiste en que no perdás la racha.
  - Su jefe de diseño: «we're not an education company. We're a fun and motivation company.»
- **Por qué es vanguardia**: más de diez años, cientos de millones de usuarios, premiada por Apple [V].
- **¿Le sirve a Homecoming?** En parte [I].
  - Sí: una sola ruta clara (como los «próximos pasos») y festejar en el momento en que pasa algo (como los logros y stickers).
  - Cuidado: Apple misma dice que la racha va con «unapologetic encouragement» [V]. A una persona endeudada, la culpa le sobra. Una racha que se rompe puede alejarla [I; 2026-09-28/3-enganche.md ya advertía de esto].
- **Patrón** [I]: una ruta, un paso a la vez, y un festejo chico cuando se cumple. Sin racha que castigue.
- **Dura o moda**: dura.

### 4.5 Headspace · la pestaña «Hoy» le ganó a las categorías

- **Premios y uso**: ADA 2023 ganadora Social Impact [V]. 974 mil calificaciones en EE. UU.; más de 10 millones de descargas en Play [V]. La empresa dice que la usaron «more than 100 million people» [V que lo dice].
- **Qué se ve** [V entrevista]:
  - Antes había cuatro pestañas por tema (meditar, concentrarse, moverse, dormir). Por lo que vieron con usuarios, las cambiaron por una pestaña **Today**: actividades de un toque para la mañana, la tarde y la noche, sin pedirte que elijás una categoría.
  - Lo profundo queda en Explore.
  - Las colecciones se llaman por lo que hacen, no con jerga.
  - Ilustración y colores cálidos, a propósito: «demystification is a word we use a lot».
- **Por qué es vanguardia**: más de diez años marcando la pauta en salud mental [V].
- **¿Le sirve a Homecoming?** Sí [I]. Homecoming ya tiene «Hoy». Esto confirma la decisión y da una regla: «simplicity at the surface… depth underneath» [V].
- **Patrón** [I]: lo de hoy, en un toque; lo demás, más adentro. Nombres que dicen para qué sirve cada cosa.
- **Dura o moda**: dura.

### 4.6 grug · una cosa por día, dibujada a mano, sin cuenta

- **Premios y uso**: ADA 2026 ganadora Delight and Fun; Editors' Choice [V]. 3,3 mil calificaciones, 4,8 en EE. UU. [V]. Salió en septiembre de 2025 [V]. Equipo de 2 en Países Bajos [V].
- **Qué se ve** [V ficha y entrevista]:
  - Cada mañana, una frase en «lenguaje de cavernícola» («big scary just many small rock wearing fur coat»).
  - La frase se escribe sola en pantalla, con letra hecha a mano: «like ink appearing on paper».
  - **Toda** la app está dibujada a mano, hasta la barra de estado. Hicieron su propio motor de letra.
  - Podés dibujar encima de la frase y compartirla. Hay widget. Hay claro y oscuro.
  - «no login. no cloud. no follow.» La ficha dice «Data Not Collected».
  - No declara accesibilidad.
- **Por qué es vanguardia**: la ganadora más reciente. Apple: «a little masterpiece of clever simplicity» [V].
- **¿Le sirve a Homecoming?** Mucho, en filosofía [I]. Todo en el teléfono, sin cuenta, una sola cosa por día. Y lo que dijo el equipo: «make the useful thing feel small enough to start» [V]. Homecoming ya tiene 56 frases que rotan.
- **Patrón** [I]: la frase del día como algo que te deja un personaje propio, con animación de trazo. Ojo, regla 8: el arte lo hace el modelo de imagen; animar un trazo de letra en código es otra cosa, y la decide Wilmer.
- **Riesgo**: tiene un año; no sabemos si dura. Sin datos de accesibilidad.
- **Dura o moda**: la filosofía dura; el estilo rayado es más bien de este año [I].

### 4.7 Bears Gratitude · tarjetas dibujadas y stickers por lo logrado

- **Premios y uso**: ADA 2024 ganadora Delight and Fun [V]. Solo 862 calificaciones en EE. UU., 4,8 [V]: es chica. La versión 1.0 aparece en octubre de 2022 [V].
- **Qué se ve** [V ficha y Apple]:
  - Cada día, una tarjeta con un oso dibujado a mano: más de 100 dibujos en colores pastel.
  - Cada tarjeta trae unas palabras de ánimo.
  - Stickers como premio por lo logrado ese día, «big or small».
  - Los osos «turn up in delightfully unexpected places».
- **Por qué es vanguardia**: Apple la premió por encima de apps grandes. Muestra que el arte propio y cálido gana premios [I].
- **¿Le sirve a Homecoming?** Es lo más parecido a los stickers y al álbum de Homecoming [I]. Confirma el camino. Pero una app chica no prueba que los stickers hagan que alguien pague deudas. Lo que más ayuda es recordar y ver el progreso (2026-09-28/3-enganche.md).
- **Patrón** [I]: el personaje aparece donde no lo esperás, no solo en los logros.
- **Dura o moda**: dura.

### 4.8 Katha Room · una interfaz hecha con arte local

- **Premios y uso**: ADA 2026 finalista Social Impact [V]. No pude abrir su ficha: la App Store da 404 en EE. UU., India y Reino Unido. El enlace que pone la propia página de Apple (id6463834306) también da 404: puede que ya no esté en la tienda [V 404 · I motivo]. No sé cuánta gente la usa.
- **Qué se ve** [V solo el texto de Apple]: cuentos del folclor indio para dormir. La interfaz entera está dibujada en el estilo del **arte gond**: «its intricate patterns and vibrant colors bringing warmth to every screen». Mucho diseño de sonido.
- **Por qué es vanguardia**: Apple premia una interfaz que sale de un arte de su país, no de una plantilla [V].
- **¿Le sirve a Homecoming?** Sí, como dirección [I]. D3 encontró que ninguna app de finanzas «cuenta una historia con dibujos de su país». Homecoming ya tiene la casa tica.
- **Patrón** [I]: que los adornos de la interfaz (bordes, separadores, fondos de tarjeta) salgan de la misma tradición que la casa. Lo haría el modelo de imagen (regla 8), con respeto y sin caricatura. Lo decide Wilmer.
- **Dura o moda**: dura. Despelote, de Ecuador, va por el mismo lado: ganó Cultural Impact 2025 y es finalista ADA 2026 por contar lo propio [V].

### Otras que vale tener a mano (corto)

- **Harvee** (2026): un personaje en el centro como avatar de tu estado. Declara 5 funciones de accesibilidad: VoiceOver, texto grande, oscuro, contraste y reducir movimiento [V]. 153 calificaciones: muy chica.
- **Focus Friend** (Cultural Impact 2025): es «by Hank Green», divulgador con mucho público [V nombre · I alcance]; un frijolito teje mientras te concentrás. Si cortás, «they'll be really really sad» [V]. Más de un millón de descargas en Play [V]. Para plata, la tristeza como castigo es riesgosa [I].
- **Structured** (2026 y 2025): 167 mil calificaciones, las 7 funciones de accesibilidad y letra para dislexia [V].
- **Mela** y **Crouton**: el paso de ahora, resaltado y a mano [V].
- **Pine Hearts**: muestra las opciones de accesibilidad antes de empezar [V]. Idea para la bienvenida de Homecoming [I].

---

## 5. Vanguardia que dura y moda de este año

### Vanguardia que dura (aparece 3 años o más en los premios)

| Patrón | Dónde aparece (años) | ¿Le sirve a Homecoming? [I] |
|---|---|---|
| Número con interpretación humana | Any Distance 2023, Gentler Streak 2024, Harvee, The Outsiders y Tide Guide 2026; 2025 sin ejemplo claro | Sí. Es el corazón de las horas de vida |
| Personaje que refleja tu estado | Duolingo 2023, Gentler Streak 2024, Focus Friend 2025, Harvee 2026 | Sí, sin culpa ni tristeza como castigo |
| Tono amable, sin presión | Headspace 2023, Gentler Streak 2024, Evolve y Tiimo 2025, Structured 2026 | Sí. Ya es la línea de Homecoming |
| Una pantalla «Hoy» o una sola ruta | Headspace y Duolingo 2023; «Go Gentler» de Gentler Streak 2024 | Sí. Ya existe «Hoy». En los premios, solo dos años [I] |
| El paso de ahora, resaltado | Crouton 2024, Mela 2025 | Sí, para «Armá tu plan» (dos años) [I] |
| Accesibilidad dicha y probada | Inclusivity en los cuatro años (es una categoría fija: que salga no prueba tendencia); Speechify, Structured, Guitar Wiz | Sí. Hueco que D3 ya marcó |
| Arte propio, a veces local | Bears Gratitude 2024, Vocabulary 2025, grug y Katha Room 2026 | Sí. Ya existe; es ventaja |
| Una bienvenida clara y paciente | Afterplace y stitch. 2023, Rytmos 2024, Skate City 2025, Moonlitt y Pine Hearts 2026 [V] | Sí. Bienvenida y «Armá tu plan» |
| Datos en el teléfono, sin cuenta | grug 2026 y Bears Gratitude 2024 («Data Not Collected»); Apple lo dice solo en 2026 (grug, Harvee) | Sí, pero no es un patrón de tres años en los premios; es un valor de Homecoming [I] |
| Cero lectura para entrar | Crayola Adventures 2024 («full narration for non-readers») [V]; Sago Mini Jinja's Garden 2026, en dos categorías [V]; la marca ya era finalista en 2023 con otra app [V] (que esa también sea sin lectura es [I]) | En parte: menos palabras (D-interfaz: 41–58 por pantalla) |

### Moda de este año (2025–2026)

| Moda | Dónde | ¿Le sirve a Homecoming? [I] |
|---|---|---|
| Liquid Glass (vidrio de iOS 26) | Moonlitt y Tide Guide 2026 | No por ahora. En una PWA sería imitación, y el vidrio puede bajar el contraste [NV] |
| IA de Apple dentro del teléfono (Foundation Models, desde 2025; la IA en general sale desde SwingVision 2023) | Hearing Buddy, Structured, Detail, Harvee 2026; Tiimo 2025 | No para los números: la matemática tiene que ser exacta (regla 10) |
| Retro, «DIY», vibras fuertes | Blippo+, (Not Boring) Camera y Ball x Pit 2026; Rooms 2024; Afterplace 2023 | No. Es estilo, no claridad. Ojo: sale los cuatro años; no es de este año |
| visionOS y lo espacial | Varias de 2024 a 2026 | No aplica |
| Widgets, Live Activities, Dynamic Island | Flighty 2023, Lumy, Mela, Tiimo, Structured | Duran en iOS, pero una PWA en iPhone no los tiene [I] |

---

## 6. Ideas para el spec (no son cambios; regla 1: spec primero y vos decidís)

Todas [I]. Ninguna está comprobada en iPhone ni con personas.

1. **Un estado del mes en palabras y en dibujo**, como Yorhart. Ejemplo: el tarrito o la casa con tres ánimos («vas bien», «mes apretado», «arrancando»), siempre con palabra, también para el lector de pantalla.
2. **«Mes difícil»**: un botón que pausa el plan sin castigar ni borrar el progreso. Es la idea de Gentler Streak.
3. **El calendario de pagos como una línea del mes**, con colores calmos, en vez de lista. Es la idea de Tiimo.
4. **La frase del día** como regalo de un personaje propio, con más presencia en Hoy. Es la idea de grug.
5. **Adornos de la interfaz** con la misma tradición visual de la casa tica, hechos por el modelo de imagen. Es la idea de Katha Room.
6. **Opciones de accesibilidad en la bienvenida** (texto grande, menos movimiento), antes de empezar. Es la idea de Pine Hearts.

Lo que **no** conviene traer: rachas que se rompen, personajes que se ponen tristes si fallás, vidrio de moda e IA para los números.

---

## Fuentes evaluadas

| Fuente | Qué es · quién la publica | Sesgo o interés | ¿Primaria? | ¿La abrí? |
|---|---|---|---|---|
| developer.apple.com/design/awards (2023, 2024, 2025, 2026) | Listas oficiales de ganadores y finalistas, con textos de Apple | Apple premia a quien usa sus tecnologías; solo apps de la App Store | Sí | Sí (curl) |
| developer.apple.com/app-store/app-store-awards-2025/ | Lista oficial de los App Store Awards 2025 | Igual; los eligen editores de Apple | Sí | Sí |
| developer.apple.com/news «Behind the Design»: grug, Gentler Streak, Duolingo, Headspace | Entrevistas de Apple a los equipos | Promoción de Apple y del equipo; sin críticas | Casi (palabras de los equipos, editadas por Apple) | Sí |
| apps.apple.com: fichas de Copilot, grug, Gentler Streak, Tiimo, Bears Gratitude, Harvee, Duolingo, How We Feel, Focus Friend, Structured, Headspace (tienda de EE. UU.) | Texto del desarrollador, nota de editores, calificaciones, etiqueta de accesibilidad y privacidad | Marketing; la etiqueta de accesibilidad la llena el desarrollador y Apple no la verifica | Sí | Sí |
| apps.apple.com/story/id1638393948 («Get Insight Into Your Emotions») | Nota de editores de la App Store sobre How We Feel | Promoción | Sí | Sí |
| apps.apple.com, ficha de Katha Room | — | — | — | **No: 404** en EE. UU., India y Reino Unido |
| play.google.com: Tiimo, How We Feel, Structured, Focus Friend, Duolingo, Headspace | Descargas y nota en EE. UU. | Rangos («500M+»), no cifras exactas | Sí | Sí |
| Apple Newsroom 2023 y 2024 (App Store Awards) | Comunicados de Apple | Promoción | Sí | **No: bloqueado** → [R] |
| Resúmenes del buscador (MacRumors, 9to5Mac, AppleInsider, Business Wire, Pocket Gamer, GameSpot) | Medios que repiten el comunicado | Bajo, pero de segunda mano | No | Solo resumen [R] |
| Resúmenes del buscador sobre Gentler Streak (screensdesign.com, docs.gentler.app) y How We Feel (blogs, Grokipedia) | Terceros y ayuda del propio Gentler | Mezcla; Grokipedia es generada por IA | No | Solo resumen [R] |
| Íconos de developer.apple.com/design/awards | Imágenes que publica Apple | Son íconos, no interfaz | Sí | Sí (bajados y recortados) |

## Hosts bloqueados

- `www.apple.com` (Newsroom; también con WebFetch: EGRESS_BLOCKED)
- `www.macrumors.com`, `9to5mac.com`, `www.businesswire.com`, `www.iclarified.com`, `www.macstories.net`, `www.pocketgamer.biz`, `appleinsider.com`, `www.macworld.com`, `www.techradar.com`, `www.yankodesign.com` (el proxy rechaza la conexión)
- `blog.duolingo.com`, `gentler.app` (WebFetch: EGRESS_BLOCKED)
- `www.gentlerstreak.com`, `docs.gentler.app`, `gentlerstories.com`, `screensdesign.com`, `www.tiimoapp.com`, `howwefeel.org`, `ocho.so`, `harvee.app`, `www.bearsgratitude.com`, `copilot.money`, `www.duolingo.com`, `www.headspace.com`, `structured.app` (el proxy rechaza la conexión)
- `kathroom.com`, `www.katharoom.com`: dominios adivinados; no respondieron y no sé si existen.
- `is1-ssl.mzstatic.com` (capturas de la App Store): ya bloqueado en D3; no lo volví a probar.
- No es bloqueo, pero conviene saberlo: `developer.apple.com/design/awards/2026/` da 404 (la de 2026 vive en `/design/awards/`), y `apps.apple.com` a veces responde 429 si se piden varias fichas seguidas.

## Lo que no sé

- **Cómo se ven de verdad** estas apps por dentro. No vi una sola captura. Lo de la interfaz sale de textos de Apple, de las fichas y de entrevistas. La franja de Gentler Streak y los 144 nombres de How We Feel son [R].
- Los App Store Awards de 2023 y 2024 son [R]. No vi los finalistas de esos años. No confirmé «Do You Really Want to Know 2».
- Cuánta gente usa Katha Room, o si sigue en la tienda.
- Si estos patrones les sirven a personas sin educación financiera en Costa Rica. Los premios los dan editores de Apple en EE. UU., no gente como el público de Homecoming.
- Qué piensan los jurados más allá del texto de cada categoría. Apple no publica sus criterios detallados.
- Si un personaje con «ánimo» ayuda o estorba cuando se habla de deudas. Hay que probarlo con 5 personas.
- No comprobé nada en iPhone.

## Cómo llegué aquí

- **Supuestos**: que las páginas de Apple están completas y bien leídas. Las saqué con un script; en 2026 la estructura me hizo trastabillar tres nombres (PowerWash Simulator, Civilization VII, Despelote) y los corregí a mano contra el texto. Supuse que en 2025 y 2026 la primera app después de «Winner» es la ganadora y las otras dos son finalistas: así lo muestra la página, y solo la ganadora trae «Read more about».
- **Lo que pesé más**: los textos de Apple y las entrevistas, porque son primarios. También que un patrón se repita en varios años: eso separa lo que dura de la moda.
- **Dudas**: ¿Copilot es la única de finanzas porque Apple no premia finanzas, o porque las apps de finanzas no son buenas en diseño? No lo sé. Para elegir las 8 usé mi criterio, no uno de Wilmer. Otro investigador habría podido escoger Structured o Harvee en vez de Bears Gratitude o Katha Room.
- **Sesgos**:
  - Apple premia a quien usa sus tecnologías. Una PWA como Homecoming no puede ganar, y eso infla lo que Homecoming no puede hacer (widgets, Live Activities, vidrio).
  - Busqué lo que confirma el rumbo de Homecoming (arte propio, «Hoy», sin cuenta). Puede que haya leído los premios con ese lente. Lo que no calza (rachas, IA, vidrio) lo dejé dicho igual.
  - Las apps con entrevista de Apple (grug, Gentler Streak, Duolingo, Headspace) salen más detalladas porque había más que leer, no porque sean mejores.
- No copié textos ni imágenes a Homecoming. Las citas en inglés son textuales, cortas y con su fuente. No toqué `app/`, `pruebas/`, `servidor/` ni el spec.
