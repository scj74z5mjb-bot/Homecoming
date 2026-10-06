# Vanguardia 2 · Lo que premia Google (Google Play 2023 a 2025) y Material 3 Expressive

*Corregido el 6 oct con el veredicto del escéptico (`escepticos/google-premios.md`): 30 cambios aplicados. Lo de fondo: Google premió lo simple y cálido en EE. UU., pero la lista que ve Costa Rica fue TREBEL, HBO Max y Firefly; faltaban las categorías por aparato de 2023 (WhatsApp en relojes: un número a la vista sin abrir nada); la explicación de «se cargan con JavaScript» era falsa; Expressive es estable en relojes desde ago 2025; Partiful sí pide cuenta; Homecoming sí usa rojo cuando el pago no cubre mínimos o intereses; y lo que es moda contra lo que dura, ahora con la regla de 3 años.*

Fecha: 2026-10-06. Marcas: [V] fuente primaria leída · [R] solo resumen del buscador · [I] inferencia mía · [NV] no verificado.

Barrido 2 de «vanguardia». El 1 (Apple) está en `1-apple-premios.md`. No repito D3 ni `capturas-wilmer/D-interfaz.md` §6: donde algo ya está ahí, lo cito.

---

## Lo esencial (1 minuto)

- **En EE. UU., Google premió lo simple y cálido.** 2024: «celebrating the beauty of simplicity» [V]; la página de CR dice lo mismo: «celebramos la simplicidad» [V]. 2025: Focus Friend, «the cute, simple, and essential app we all needed this year» [V, solo EE. UU.]. 2023: Voidpet [V]. **Pero la mejor app de la lista que ve Costa Rica fue TREBEL (2023), HBO Max (2024) y Adobe Firefly (2025)** [V]: nada de eso es simple y cálido.
- **Ninguna app de finanzas ganó** en EE. UU. ni en Latinoamérica en 2023, 2024 o 2025, en lo que las páginas muestran [V, lista parcial]. No hay un «modelo de finanzas premiado por Google» que copiar.
- **Costa Rica ve la misma lista que México, Colombia y Argentina** [V]. En 2025, la mejor app para ellos fue **Adobe Firefly** (IA), no Focus Friend [V].
- **Focus Friend ganó en Google (Best App 2025, EE. UU.) y en Apple (Cultural Impact 2025, ver `1-apple-premios.md`)** [V]. Es la señal más fuerte de los dos barridos: un personaje que trabaja con vos y un cuarto que se llena.
- **El patrón que más le sirve a Homecoming viene de MacroFactor** (Best Everyday Essential 2024, EE. UU.): «You'll never see warnings, red numbers, or shaming when you go over your calorie or macro targets» [V]. Se parece a lo que Homecoming ya decidió (faltante del mes en tinta, sin racha que se rompa). Una diferencia: Homecoming sí usa rojo cuando el pago no cubre los mínimos o los intereses (spec) [V].
- **Material 3 Expressive (mayo 2025)**: resortes en vez de curvas fijas, letra «enfatizada» (más gruesa, mismo tamaño), 35 formas que se transforman una en otra, botones más grandes [V código · R investigación].
- **Pero no está listo para una PWA**: la librería web de Google está «in maintenance mode» y no trae Expressive [V]. En teléfonos Android, la versión estable de Compose (1.4.0) **quitó** las APIs Expressive. La 1.5 sigue en alfa, aunque en mayo de 2026 Google ya sacó de «experimental» los botones, los menús y el FAB [V]. En relojes sí hay versión estable con Expressive desde el 27 ago 2025 [V].
- **Lo que sí dura y sirve en iPhone**: movimiento con resorte **solo en momentos grandes**, quieto en lo que se toca seguido. Google y Apple van en la misma dirección; Apple es más estricta: evitar movimiento en lo frecuente [V los dos]. Homecoming ya lo hace con el tarrito lleno [V código].
- **No comprobado en iPhone**: nada de esto se probó en un teléfono. No vi capturas de ninguna app (las imágenes de las tiendas están bloqueadas).

---

## 1. Cómo lo hice

- Bajé con curl las páginas editoriales de Google Play de cada año, en EE. UU. (`hl=en_US`) y en México, Colombia, Argentina, Costa Rica y Brasil (`hl=es-419`; Brasil lo leí con interfaz en español) [V].
- **Límite importante:** las páginas de 2024 y 2025 muestran solo 5 o 6 categorías, y no se carga nada más: un escéptico lo comprobó con Chromium bajando toda la página [V]. Las otras (familias, relojes, tabletas, TV, carros, XR) no están en esa página; salen del buscador [R]. En 2023 sí hay páginas propias para relojes, tabletas, Chromebook, TV y carros [V].
- Para 2023 abrí también las páginas de cada categoría (`mc_bo23_apps_*`) [V].
- Fichas de Google Play de 13 apps y de la App Store de EE. UU. de 5 [V].
- Material: `developer.android.com` (con cookies responde) [V], código fuente de AndroidX y documentación de Material Components en `raw.githubusercontent.com` [V], notas de versión de Compose Material 3 [V], el README de Material Web [V], y los datos de compatibilidad de MDN (paquete npm, 1 oct 2026) [V].
- `m3.material.io`, `blog.google`, `design.google` y la prensa están bloqueados: lo de la investigación de Google es [R].

---

## 2. Lista completa por año

«Hispana» = México, Colombia, Argentina y Costa Rica: las cuatro mostraron **las mismas apps** en las categorías que vi [V].

### 2025

| Categoría | EE. UU. | Hispana (incluye CR) | Brasil |
|---|---|---|---|
| Mejor app | **Focus Friend by Hank Green** [V] | **Adobe Firefly** [V] | Adobe Firefly [V] |
| Multidispositivo | Luminar [V] | Luminar [V] | Luminar [V] |
| Entretenimiento / Fun | Edits (Instagram) [V] | Edits [V] | Edits [V] |
| Crecimiento personal | Focus Friend [V] | Fit Path [V] | Fit Path [V] |
| Día a día / Everyday Essential | Wiser (audiolibros de 15 min) [V] | **Runna** [V] | Runna [V] |
| Descubrimiento / Hidden Gem | Pingo AI [R] | Pingo AI [V] | OnSkin [V] |
| Familias | ABCmouse 2 [R] | [NV] | Telefone de Bebês [R] |
| Relojes | SleepisolBio [R] | [NV] | SleepisolBio [R] |
| Pantallas grandes | Goodnotes [R] | [NV] | Goodnotes [R] |
| Visores XR (nueva) | Calm [R] | [NV] | [NV] |
| Carros | SoundCloud [R] | [NV] | [NV] |
| Chromebook, Google TV | [NV] | [NV] | [NV] |
| Users' Choice | No existe [R]; no aparece en la página [V parcial] | No aparece [V parcial] | No aparece [V parcial] |
| Best for Good | No aparece [V parcial · R] | No aparece | No aparece |

Google dice que las elige «an editorial council» [V].

### 2024

| Categoría | EE. UU. | Hispana (incluye CR) | Brasil |
|---|---|---|---|
| Mejor app | **Partiful** [V] | **HBO Max** (también multidispositivo) [V] | HBO Max [V] |
| Multidispositivo | HBO Max [V] | HBO Max [V] | HBO Max [V] |
| Entretenimiento / Fun | Mila (ejercicio en casa) [V] | Adobe Express [V] | +SBT [V] |
| Crecimiento personal | UpStudy (resuelve mate con la cámara) [V] | **Disciplined** (hábitos) [V] | Disciplined [V] |
| Día a día | **MacroFactor** [V] | **Flo** (ciclo menstrual) [V] | Flo [V] |
| Descubrimiento | Timeleft (cenas con desconocidos) [V] | UpStudy [V] | UpStudy [V] |
| Relojes | Baby Daybook [R] | Baby Daybook [V] | Baby Daybook [V] |
| Pantallas grandes | Infinite Painter [R] | [NV] | [NV] |
| Google TV | Peacock [R] | [NV] | [NV] |
| Carros | PBS KIDS Video [R] | [NV] | [NV] |
| Familias | [NV] | [NV] | [NV] |
| Users' Choice | Ese año no hubo [R] | No aparece [V parcial] | No aparece [V parcial] |

### 2023

| Categoría | EE. UU. | Hispana (incluye CR) | Brasil |
|---|---|---|---|
| Mejor app | **Imprint: Learn Visually** [V] | **TREBEL** (música) [V; en CR solo el texto, sin la tarjeta] | Texto de TREBEL [V; en portugués sale igual, comprobado por el escéptico] |
| Users' Choice | ChatGPT [V] | TREBEL en México («Más elegida por usuarios») [V]; CR, CO y AR no lo muestran | ChatGPT [V] |
| Divertirse / Fun | Bumble, su app aparte para hacer amistades [V texto; el nombre exacto no sale: I] (mención: Reelsy) | Reelsy [V] | Reelsy [V] |
| Crecimiento personal | **Voidpet Garden** [V] (mención: Imprint) | Mind Notes [V] | Desrotulando [V] |
| Con IA | Character AI [V] | no aparece | no aparece |
| Día a día | Artifact (noticias; mención: ReciMe) [V, texto] | TREBEL [V, texto] | [NV] |
| Descubrimiento | Aware (meditación; mención: Stippl) [V] | Almaya [V] | Remodel AI [V] |
| Familias | PAW Patrol Academy [V] | no aparece | no aparece |
| **Best for Good / Impacto positivo** | **AWorld** (ONU, huella de carbono) [V] | AWorld [V] | Aparece el enlace [V] |
| Multidispositivo | Spotify [V] | Spotify [V] | [NV] |
| Relojes | WhatsApp [V] | WhatsApp [V] | [NV] |
| Tabletas | Concepts [V] | Concepts [V] | [NV] |
| Chromebook | FlipaClip [V] | FlipaClip [V] | [NV] |
| Google TV | Max (hoy «HBO Max») [V] | no aparece | [NV] |
| Carros | Prime Video [V] | no aparece | [NV] |

### Lo que dicen las tres listas juntas [I]

1. **Simpleza como premio explícito en 2024** [V], en EE. UU. y en CR. En 2025, «simple» sale solo en la nota de Focus Friend (EE. UU.); la introducción de 2025 habla de «gold standard» [V].
2. **IA en ascenso:** Character AI y ChatGPT (2023), Adobe Express y Firefly, Luminar, Pingo AI (2024–2025) [V]. En la lista hispana 2025, la mejor app es de IA.
3. **Ninguna de finanzas** en lo visible [V parcial]. El público tico ve en «Lo mejor» edición de fotos, ejercicio, idiomas y música. En 2023, «Best Apps for Good» buscaba apps para «improving financial literacy» (en CR, «desarrollar conocimientos de finanzas») [V]. Ganó AWorld. Esa categoría no aparece en 2024 ni en 2025 [V lo visible].
4. **Google premia lo que usa sus aparatos** (multidispositivo, relojes, TV, carros, XR, tabletas): cerca de la mitad de las categorías de 2025 [I, contando lo V y lo R], y 6 de 15 en 2023 [V]. Ahí no hay nada para Homecoming.
5. **Users' Choice y Best for Good desaparecieron** después de 2023 [R + V parcial].

---

## 3. Ocho apps con patrones que tocan a Homecoming

Elegí las que tienen algo que Homecoming puede aprender: **plan, progreso, culpa o no culpa, explicar con dibujos, entrar sin instalar**. Dejé fuera Firefly, Luminar, Edits, HBO Max y Pingo: son de crear, ver o aprender idiomas.

Ninguna de las cinco que miré en la App Store llenó la etiqueta de accesibilidad (Focus Friend, Partiful, MacroFactor, Runna, Imprint: «The developer has not yet indicated…») [V]. Pasa lo mismo que en D3: ganar premios no prueba accesibilidad.

### 3.1 Focus Friend · un personaje que trabaja mientras vos trabajás

- **Premio y uso:** Best App y Best for Personal Growth 2025, EE. UU. [V]. Apple: Editors' Choice y 4,8 con 8,3 mil calificaciones en EE. UU. [V], Cultural Impact 2025 (ver barrido 1). Play: 4,9, 11,3 mil reseñas, más de 1 millón de descargas [V]. Salió en julio de 2025 [Wikipedia, secundaria].
- **Qué se ve y qué pasa al tocar:** ponés un temporizador. Un frijolito («Bean») se pone a tejer. Si apagás el temporizador antes, el frijolito queda «really really sad» [V]. Al terminar te da medias y bufandas, y con eso comprás muebles para su cuarto [V]. El tiempo sigue en la pantalla bloqueada (Live Activity) [V]. Con el uso, el cuarto «come to life» [V Google]. Después agregaron baño, jardín, sala y la calle frente a la casa [V notas de versión].
- **Lección que nadie más dice:** una reseña cuenta que en pocos días el cuarto quedó completo: «So what now?» [V, reseña 15/09/2025]. El equipo respondió agregando cuartos [V].
- **¿Le sirve a Homecoming?** Sí, a medias [I]. Homecoming ya tiene casa, tarrito y álbum. Lo que suma: **el progreso como un lugar que se llena**. Lo que no: **la tristeza como castigo** (el spec prohíbe castigar; ver `2026-09-28/3-enganche.md`). Y el aviso de la reseña: salir de deudas dura años; el álbum no puede llenarse en semanas.
- **¿Dura o moda?** El mecanismo de «algo que crece mientras te concentrás» viene de Forest (2014) [R]: dura. El frijolito es de este año; el castigo no: en Forest, «your cute little tree will wither» [V ficha · R año 2014].

### 3.2 Partiful · un enlace que funciona sin instalar nada

- **Premio y uso:** Best App 2024, EE. UU. [V]. App Store: 5,0 con 263 mil calificaciones, Editors' Choice, #5 en Estilo de vida [V]. Finalista de Apple en Cultural Impact 2024 [Wikipedia, secundaria]. Fundada en 2019; las apps de iPhone y Android llegaron en 2024 [Wikipedia, secundaria]. Antes funcionaba por enlaces web [I].
- **Qué se ve y qué pasa al tocar:** armás una página de evento, elegís tema, efectos y póster [V]. La mandás con un enlace: **«guests don't need the app!»**, y el mismo enlace sirve en iPhone y Android [V]. Los invitados ven quién va y comentan con GIF y fotos [V]. Google: «fresh, intuitive design that makes sending invites a snap» [V].
- **¿Le sirve a Homecoming?** Sí, en la idea, no en lo visual [I]. Homecoming es una PWA: vive de un enlace, igual que Partiful empezó. Partiful demuestra que un producto que nace en la web puede ganar «Mejor app». Su tono juguetón (temas, efectos) es de fiestas; para deudas, no [I].
- **¿Dura o moda?** «Entrar con un enlace, sin instalar» dura (es la web) [I]. Ojo: Partiful sí pide cuenta; liga a tu identidad el teléfono, el nombre y un ID [V etiqueta de privacidad, App Store]. Los efectos animados y la cultura pop de los temas son moda [I].

### 3.3 MacroFactor · sin números rojos cuando te pasás

- **Premio y uso:** Best Everyday Essential 2024, EE. UU. [V]. Play: 4,8, 17,1 mil reseñas, más de 1 millón [V]. App Store: 4,8 con 23 mil [V]. Cuesta USD 11,99 al mes [V].
- **Qué se ve y qué pasa al tocar:** anotás comida en una línea de tiempo (no en «desayuno, almuerzo, cena») [V]. Las metas se muestran como círculos que **nunca se ponen anaranjados ni rojos** [R]. La ficha lo dice así: «You'll never see warnings, red numbers, or shaming when you go over» [V]. Una vez por semana, la app ajusta tu plan «regardless of how close you came to hitting your targets» [V]. El peso se muestra como tendencia que «cuts through the noise of daily fluctuations» [V].
- **¿Le sirve a Homecoming?** **Sí, es la más cercana** [I]. La gente que lleva sus cuentas «en la mente» se va si la app la regaña. Homecoming ya pone el faltante del mes en tinta y no tiene rachas que se rompan (salvo los logros «meses al día», pendientes en el spec); el rojo lo usa solo cuando el pago no cubre mínimos o intereses. Lo nuevo: **escribirlo como principio visible** («el rojo solo aparece cuando la deuda crece; nunca para regañar»), que calza con lo que ya dice el spec y **que el plan se recalcule solo** si un mes no pudiste pagar lo previsto, sin decirte que fallaste.
- **¿Dura o moda?** Dura [I]: es un principio, no un estilo. Desde cuándo lo usa MacroFactor no lo verifiqué [NV].

### 3.4 Runna · un plan que se acomoda cuando la vida cambia

- **Premio y uso:** Mejor app para el día a día 2025 **en la lista hispana (la que ve Costa Rica)** [V]. App Store: 4,8 con 35 mil, Editors' Choice [V]. Play: 4,6, 34 mil, más de 1 millón [V]. Strava la compró en mayo de 2025 [Wikipedia, secundaria].
- **Qué se ve y qué pasa al tocar:** un plan semana por semana [R]. En el calendario arrastrás una carrera a otro día [R, ayuda de Runna]. La ficha: «As you progress, adjust your schedule, or face unexpected changes, your Runna plan will continuously update» [V]. Cada sesión llega explicada «en partes fáciles» [R reseñas].
- **¿Le sirve a Homecoming?** Sí [I]. Es el mismo trabajo que «Armá tu plan»: una meta lejana (la carrera, la deuda pagada) partida en semanas, con lo de hoy al frente. La diferencia: Runna te deja **mover** algo y el plan se rehace. En Homecoming, el equivalente sería «este mes pago menos» y que el plan muestre la nueva fecha sin drama.
- **¿Dura o moda?** Dura [I]: el plan que se adapta es la base de las apps de entrenamiento desde hace años.

### 3.5 Flo · la cifra que importa, en el centro, con cuenta regresiva

- **Premio y uso:** Mejor app para el día a día 2024, lista hispana [V]. Play: 4,7, 5,13 millones de reseñas, más de 100 millones de descargas [V]. Existe desde 2015 [Wikipedia, secundaria].
- **Qué se ve:** en el inicio, un círculo con la letra más grande respondiendo «¿cuántos días faltan?» [R, crítica de diseño]. Alrededor, los días del ciclo con colores [R]. Más de 70 síntomas para anotar [V].
- **Ojo con la privacidad:** la ficha habla de «privacy-first design» y ofrece «Anonymous Mode» [V], que salió en 2022 [Wikipedia, secundaria]. Pero la FTC la acusó (Wikipedia dice 2020; según el escéptico, el acuerdo se anunció en enero de 2021 [NV]) de compartir datos de salud con Google y Facebook, y hubo demandas con un arreglo de USD 56 millones [Wikipedia, secundaria]. **Lección:** prometer privacidad sin cumplirla sale caro. Homecoming puede decir «todo vive en tu teléfono» porque es cierto [V CLAUDE.md].
- **¿Le sirve a Homecoming?** Sí, el patrón [I]: **una cifra que contesta la pregunta con la que abrís la app**. Para Homecoming sería algo como «te faltan N meses» o las horas. D-interfaz §6 ya dijo que las horas van chiquitas (17 px). Flo es el ejemplo con 100 millones de descargas de hacer lo contrario.
- **¿Dura o moda?** Probablemente dura, pero no lo vi: no hay captura, y no sé desde cuándo Flo muestra el círculo [R].

### 3.6 Imprint · explicar una idea difícil con dibujos, en dos minutos

- **Premio y uso:** Best App 2023, EE. UU. [V]. App Store: 4,8 con 57 mil, Editors' Choice, #6 en Educación el 6 oct 2026; el puesto cambia cada día [V].
- **Qué se ve:** capítulos de «two minutes or less» con «elegant visuals that clarify key ideas» [V]. Google: «a combination of illustrations, animations, and videos to bring concepts to life», pensado para quien «struggle[s] with traditional text-based instruction» [V].
- **¿Le sirve a Homecoming?** Sí [I]. El público de Homecoming no tiene educación financiera. La hoja «¿Qué es?» de bola de nieve y avalancha ya usa dibujos (dominó, calculadora). Imprint muestra que **explicar con una secuencia de dibujos cortos** gana premios. Encaja con la regla 8: el arte lo hace el modelo de imagen.
- **¿Dura o moda?** Dura [I]: aprender en pedacitos con ilustración es de hace una década.

### 3.7 Voidpet Garden · coleccionar lo que sentís

- **Premio y uso:** Best for Personal Growth 2023, EE. UU. [V]. Play: 4,5, 15,6 mil, más de 500 mil [V].
- **Qué se ve:** tus emociones aparecen como criaturitas mágicas; escribís en un diario con preguntas cortas y el jardín crece [V]. Google lo premió por «game-like elements, vibrant colors, and simple language» [V].
- **¿Le sirve a Homecoming?** A medias [I]. Confirma el camino del álbum de stickers (colección propia, palabras simples). Pero un diario de emociones es otra tarea, y Homecoming no debe pedir más escritura.
- **¿Dura o moda?** Coleccionar criaturas dura [I]; el diario de emociones con premio visible dura [I]; Voidpet no usa IA según su ficha [V].

### 3.8 Disciplined · el contraejemplo: la racha que duele

- **Premio y uso:** Mejor app para crecimiento personal 2024, lista hispana [V]. Play: 4,3, 11,6 mil, más de 500 mil [V].
- **Qué se ve y qué pasa al tocar:** una lista del día; marcás y crece la racha. «Your streak counter is visible the moment you open Disciplined» [V]. Y lo dicen sin pena: la app «makes breaking it feel painful»; del contador: «The longer it grows, the harder it is to stop. That's intentional» [V].
- **¿Le sirve a Homecoming?** **No** [I]. El spec prohíbe rachas que se rompen. La evidencia de daño es plausible, leída solo en resúmenes (H9, marcada «Plausible» en `2026-09-28/3-enganche.md`). Quien cobra por quincena o tiene ingresos irregulares va a «romper» meses sin culpa propia.
- **¿Dura o moda?** La racha que castiga funciona para enganchar (Duolingo) [R], pero para plata es mala idea [I]. Que Google la premie no la vuelve buena para este público.

### Resumen de las ocho

| Patrón | App | Desde | ¿Dura? | ¿Para Homecoming? |
|---|---|---|---|---|
| Progreso como un lugar que se llena | Focus Friend | 2014 (Forest) [R] | Dura | Sí, sin tristeza como castigo |
| Entrar con un enlace, sin instalar | Partiful | la web | Dura | Sí (ya es PWA) |
| Sin números rojos ni regaños | MacroFactor | [NV] | Dura (principio) | **Sí, la más cercana** |
| Plan que se rehace solo | Runna | años | Dura | Sí |
| Una cifra que contesta la pregunta | Flo [R, sin captura]; WhatsApp en relojes 2023 [V] | app de 2015; el círculo, sin fecha | Dura [R] | Sí |
| Explicar con dibujos cortos | Imprint | años | Dura | Sí |
| Colección propia, palabras simples | Voidpet | años | Dura | A medias |
| Racha que duele | Disciplined | años | Funciona, pero castiga | **No** |

---

## 4. Material 3 Expressive

### 4.1 Qué es y cuándo salió

- Lo anunció Google en mayo de 2025 para Android 16 y Wear OS 6. Llegó a los Pixel desde septiembre de 2025 [Wikipedia, secundaria].
- Android lo define como «an expansion of Material Design 3, including research-backed updates to theming, components, motion, typography, and more» [V developer.android.com, actualizado 1 oct 2026].
- Google dejó de hacer sus premios de Material (Material Design Awards) después de 2019 [R]. No hay un premio de diseño de Google vigente fuera de «Lo mejor de Google Play». Lo más cercano durante el año es la insignia Editors' Choice de Play (la llevan Voidpet y Forest) [V].

### 4.2 Qué cambia

**Tipografía** [V]
- Se mantiene la escala de 15 estilos (display, headline, title, body, label; grande, mediano, chico). Texto de lectura: 16/24 y 14/20.
- Lo nuevo es una **escala «Emphasized»**: los mismos tamaños, con letra más gruesa (Medium o Bold). Material Components lo explica así: «Emphasized styles are used to create hierarchy and are recommended for showing selection, actions, headlines, or other editorial treatments».
- Traducido [I]: **para destacar, primero engrosá; no hace falta agrandar todo.**
- Google también habla de letras variables («flexible typography») [R].

**Movimiento** [V]
- Pasa de «curva + duración» a **resortes** (física). Seis resortes: rápido, normal y lento; cada uno «espacial» (mueve cosas) o «de efectos» (color y opacidad).
- Hay dos juegos. El **estándar**, «for utilitarian UI elements and recurring interactions». El **expresivo**, «for prominent UI elements and hero interactions» (código de AndroidX).
- La diferencia en números. Resorte rápido espacial: amortiguación 0,9 en el estándar, 0,6 en el expresivo. Un valor menor que 1 rebota: 0,6 rebota a la vista [I]. El de color y opacidad no rebota nunca (1,0 en los dos), porque «a background's alpha shouldn't bounce» [V].

**Formas** [V]
- Escala de esquinas: 4, 8, 12, 16, 20, 28, 32, 48 dp y redondo. Los pasos 20 y 32 llevan nombre de «aumentado» (`LargeIncreased`, `ExtraLargeIncreased`); el de 48 se llama «extra extra grande» [V]; parecen ser lo nuevo de Expressive [I].
- Una librería de **35 formas** (Circle, Pill, Sunny, Cookie de 4 a 12 lados, Clover, Burst, Flower, Puffy, Heart…) que pueden transformarse una en otra [V código · R «shape morph»]. Google las propone para «decorative elements» [R].

**Componentes** [V nombres en notas de versión · R el conteo]
- Grupos de botones que se estiran al tocar, botón dividido que cambia de forma, barra flotante, indicador de carga con formas que cambian, barra de progreso ondulada. Google habla de «14» o «15» componentes nuevos o cambiados [R].

### 4.3 La investigación de Google [R, todo]

- 46 estudios con más de 18 mil personas: seguimiento de la mirada, encuestas, pruebas de uso.
- Con diseño «expresivo», la gente encontró lo importante **hasta 4 veces más rápido**. El ejemplo: el botón de enviar, más grande, de otro color y cerca del teclado, contra un ícono chico arriba.
- Las personas de 45 años o más, que suelen tardar más, **se igualaron con las jóvenes**.
- **Cómo pesarlo:** lo publica Google sobre su propio producto. No vi el estudio, ni muestra por país, ni revisión externa. Y «hasta 4 veces» es el mejor caso, no el promedio [I]. La dirección calza con lo que ya sabe Homecoming de personas mayores (`2026-09-30/simplificar/`): botón grande, color propio, cerca del pulgar [I].

### 4.4 Qué tan listo está (esto pesa más que la publicidad)

- **Android, Compose:** la versión estable es la 1.4.0, del 24 sep 2025 [V]. En la beta de julio de 2025, Google **quitó** de esa versión «all public APIs tagged with ExperimentalMaterial3ExpressiveApi»: había que pasarse a la 1.5.0 alfa [V]. Al 23 sep 2026 van por la 1.5.0-alpha29 [V]. En mayo de 2026 incluso revirtieron la promoción a estable de las formas y del indicador de carga [V]. **En teléfonos, la librería con Expressive sigue en alfa; en relojes es estable desde el 27 ago 2025** [V]. Dentro de la alfa, botones, menús y FAB ya salieron de «experimental» (mayo 2026) [V].
- **Web:** la librería oficial, Material Web, dice «MWC is in maintenance mode pending new maintainers» [V]. Su hoja de ruta (revisada el 31 jul 2026): «There is no current work planned for new features». Los tokens de forma y movimiento «to support building expressive Material experiences» quedaron como «what used to be planned» [V].
- **Para Homecoming** [I]: no hay un kit oficial de Expressive para una PWA. Usarlo sería copiarlo a mano.

### 4.5 Lo que dice sobre «dinámico, moderno, timeless»

- **Dinámico:** sí. Los resortes hacen que todo responda al dedo [V]. Google limita el rebote visible a los momentos grandes. Lo de todos los días igual se mueve con resorte, pero casi sin rebote: se pasa un 0,15 % [V código · I cálculo]. Apple dice lo mismo: «generally avoid adding motion to UI interactions that occur frequently», «Make motion optional» y «Let people cancel motion» [V HIG].
- **Moderno:** sí, hoy. Formas que se transforman, colores fuertes, botones gorditos [R].
- **Timeless:** **no, el estilo; sí, los principios** [I]. Material tuvo cuatro caras en once años: 2014, 2018, 2021 (Material You) y 2025 [Wikipedia, secundaria · 2014 R]. Una nueva cada 3 o 4 años. Lo que sobrevivió a los cuatro: jerarquía por tamaño y grosor de letra, tarjetas redondeadas, barra de abajo con pocas pestañas, superficies de color tranquilo. Las formas «cookie» y la barra ondulada todavía no tienen ni dos años.

### 4.6 ¿Choca con una PWA que vive en iPhone?

En lo visual, sí. En los principios, no [I].

| Idea de Expressive | ¿Sirve en una PWA en iPhone? | ¿Homecoming ya lo tiene? |
|---|---|---|
| Resorte solo en momentos grandes | Sí. Apple dice lo mismo [V] | **Sí**: rebotan el tarrito lleno (`cubic-bezier(.2,.9,.3,1.4)`) y el sticker que cae (`…1.2`); lo demás es suave [V código] |
| Respetar «reducir movimiento» | Sí. iOS lo respeta desde 10.3 [V MDN] | **Sí**: `prefers-reduced-motion` en 11 lugares (5 bloques CSS y 6 chequeos en JS), y las transiciones de pantalla se apagan con esa opción [V código] |
| Resortes de verdad en CSS (`linear()`) | Solo desde iOS 17.2 [V MDN] | No; usa curvas fijas. Las de rebote ya imitan un resorte [V código · I] |
| Transiciones entre pantallas | `startViewTransition` desde iOS 18 [V MDN] | **Sí**, con respaldo si no existe [V código] |
| Escala de esquinas fija | Sí, es solo orden | **No**: 17 valores distintos de `border-radius`: 12 en px (3, 4, 9, 10, 11, 12, 13, 14, 16, 18, 20, 22), tres formas de redondo (50 %, 99 y 999 px) y dos combinados [V código] |
| Letra «enfatizada» para la cifra clave | Sí | En parte: D-interfaz §6 vio el título casi igual a la cifra |
| Botón principal grande, de otro color, cerca del pulgar | Sí | «Ya pagué» grande en Hoy (D-interfaz §6) [V] |
| Formas que se transforman (cookie, burst) | Se ven «de Android». Y `corner-shape` no existe en Safari de iPhone [V MDN] | No. Y chocaría con los stickers de Astra y la regla 8 [I] |
| Barra de progreso ondulada, grupos de botones que se estiran | Se ven «de Android» al lado de Liquid Glass (iOS) [I] | No |
| Letra Google Sans Flex / Roboto Flex | Cambia la cara de la app | No. Homecoming usa Georgia en títulos (D-interfaz) |

Por qué choca lo visual [I]: en iPhone la gente vive con el lenguaje de Apple. La HIG actual pone «Liquid Glass» en la capa de controles y navegación [V HIG]. Una PWA con las formas y la barra ondulada de Google se ve como «app de Android metida en Safari». Homecoming ya tiene cara propia (arte, Georgia, dos paletas). Lo que conviene llevarse de Expressive son las reglas, no los adornos.

---

## 5. Vanguardia que dura y moda de este año

### Vanguardia que dura (3 años o más, sigue en 2025)

1. **Simpleza: una tarea bien hecha.** Google la premia por escrito en 2024 y 2025 [V]. Es la regla de oro de Homecoming.
2. **Sin regaño.** MacroFactor, sin números rojos [V]. En Apple, Gentler Streak (barrido 1).
3. **Plan que se rehace solo** cuando la vida cambia. Runna [V], MacroFactor [V].
4. **Una cifra que contesta la pregunta de entrada.** WhatsApp en el reloj, con los mensajes sin leer en la carátula (premio 2023) [V]; Flo [R, sin captura].
5. **Progreso que se ve como un lugar que crece.** Forest (2014) [R] → Voidpet (2023) → Focus Friend (2025) [V].
6. **Explicar con dibujos cortos.** Imprint [V].
7. **Movimiento con física, pero solo en lo importante.** Google [V] y Apple [V] coinciden.
8. **Entrar con un enlace, sin instalar.** Partiful [V], y la web misma. (Partiful sí pide cuenta con teléfono [V].)

### Moda de este año (2025–2026)

1. **Formas que se transforman, barras onduladas y botones que se estiran** (Material 3 Expressive) [V código]; estables en relojes, en alfa en teléfonos, sin versión web [V].

### Duran, pero no sirven a Homecoming

1. **IA como estrella** (2023–2025) [V].
2. **Categorías por aparato** (2023–2025) [V].
3. **Personaje o árbol que sufre si fallás** (Forest 2014 [R] → Focus Friend 2025 [V]).
4. **Racha que duele a propósito** (Duolingo [R], Disciplined 2024 [V]).

---

## 6. Ideas para el spec (no son cambios; regla 1: spec primero y vos decidís)

1. **Escribir la regla de movimiento en dos niveles** [I]: quieto y corto en lo frecuente (pestañas, abrir hojas); rebote solo en momentos grandes (deuda pagada, logro, tarrito). Homecoming ya lo hace; falta escribirlo para que no se pierda.
2. **Una escala de esquinas de 5 o 6 pasos** en vez de 17 valores [I]. No cambia la cara de la app; la ordena. Habría que medir antes y después con `margenestest.py`.
3. **La cifra principal, más gruesa además de más grande** [I]. Se suma a la idea 2 de D-interfaz §8 (horas más grandes en Hoy).
4. **«El rojo solo aparece cuando la deuda crece; nunca para regañar»**, como principio visible, quizá en la bienvenida [I]. El spec ya lo dice («Rojo solo para lo que bloquea o hace crecer la deuda»); MacroFactor pone su versión en la ficha.
5. **Que el álbum y la casa no se acaben antes que la deuda** [I]. La lección de Focus Friend: cuarto lleno en días.
6. **Probar con 5 personas si un enlace es más fácil que el código de 10 caracteres para conectar a la pareja** [I]. Solo como pregunta; toca el respaldo (6j) y su seguridad.

---

## Imágenes

No guardé ninguna. Las capturas de Google Play (`play-lh.googleusercontent.com`) y de la App Store (`is1-ssl.mzstatic.com`) están bloqueadas. Las figuras de `developer.android.com` son de Material 3 base (la app de ejemplo «Reply»), no de Expressive, y no muestran nada que no diga el texto. Las formas de Expressive las vi como nombres en el código. Google tiene un video corto en developer.android.com (guía de diseño de Wear, `principle-shape-morphing.mp4`): al tocar el «1» de un teclado de reloj, el botón redondo se vuelve más cuadrado y más claro un instante [V].

---

## Fuentes evaluadas

| Fuente | Qué es · quién la publica | Sesgo o interés | ¿Primaria? | ¿La abrí? |
|---|---|---|---|---|
| play.google.com/store/apps/editorial (Best of 2023, 2024, 2025; EE. UU., MX, CO, AR, CR, BR) | Listas oficiales de Google Play | Google premia lo que usa sus aparatos; las páginas de 2024 y 2025 solo muestran 5–6 categorías (no cargan más); las de 2023 tienen páginas propias por aparato | Sí | **Sí** (HTML con curl) |
| Páginas de categoría 2023 (`mc_bo23_apps_*`, EE. UU. y CR) | Ganador, mención y texto de los editores | Igual | Sí | Sí |
| Fichas de Google Play de 13 apps (EE. UU.) | Descripción del desarrollador, nota, descargas | Marketing; la nota cambia por país | Sí | Sí |
| Fichas de la App Store de EE. UU. de 5 apps | Nota, Editors' Choice, ranking, etiqueta de accesibilidad, reseñas, versiones | Marketing; reseñas elegidas por Apple; etiqueta autodeclarada | Sí | Sí |
| developer.android.com: «Material Design 3 in Compose» | Guía oficial de Android (act. 1 oct 2026) | Promueve Material | Sí | Sí |
| developer.android.com: notas de versión de Compose Material 3 | Historial de cambios de Google | Ninguno relevante; es un registro técnico | Sí | Sí |
| AndroidX en GitHub (`MotionScheme.kt`, tokens, `MaterialShapes.kt`) | Código fuente de Google | Ninguno: es lo que realmente corre | Sí | Sí (raw.githubusercontent.com) |
| Material Components Android: `Motion.md`, `Typography.md`, `Shape.md` | Documentación oficial | Promueve Material | Sí | Sí |
| Material Web: README y roadmap | Librería web oficial de Google | Ninguno; admite que está parada | Sí | Sí |
| MDN browser-compat-data 8.1.4 (npm, 1 oct 2026) | Datos de compatibilidad de navegadores, Mozilla y comunidad | Bajo; a veces atrasado | Casi primaria | Sí |
| Apple HIG: Motion y Materials (developer.apple.com, JSON) | Guía oficial de Apple | Apple empuja lo suyo | Sí | Sí |
| Wikipedia: Partiful, Flo, Material Design, Strava, Hank Green | Enciclopedia | Secundaria; puede tener errores | No | Sí |
| Código de Homecoming (`app/index.html`, solo lectura) | Medición mía | Ninguno | Sí | Sí |
| blog.google (Best of 2023–2025, global y Brasil) | Anuncios oficiales | Promoción | Sí | **No: bloqueado** [R] |
| m3.material.io (blog de Expressive, guías) | Sitio oficial de Material | Promoción | Sí | **No: bloqueado** [R] |
| design.google (investigación de Expressive) | Equipo de investigación de Google | Estudia su propio producto | Sí | **No: bloqueado** [R] |
| Prensa de tecnología (9to5Google, Android Authority, Android Police, Android Central, BGR, Droid-Life, Canaltech, Excelsior, Infobae, How-To Geek, Dezeen, Chrome Unboxed) | Resúmenes de los anuncios | Reciclan la nota de Google | No | Solo resumen [R] |
| Críticas de diseño de Flo (Medium, Pratt) | Estudiantes y diseñadores | Opinión, a veces ejercicios de clase | No | Solo resumen [R] |
| Ayuda de Runna, artículos de MacroFactor | Las propias empresas | Marketing | Sí | **No: bloqueados** [R] |
| Reseñas de Focus Friend (Appbot, Scary Mommy), Forest (varios blogs) | Terceros | Afiliados o marketing | No | Solo resumen [R] |

---

## Hosts bloqueados

- `blog.google` (WebFetch: EGRESS_BLOCKED), `m3.material.io` (403 y EGRESS_BLOCKED), `material.io`, `design.google`, `android-developers.googleblog.com`, `www.android.com`, `support.google.com`, `www.google.com`
- `play-lh.googleusercontent.com`, `is1-ssl.mzstatic.com` (imágenes de las tiendas; ya venían de D3)
- `github.com` (403; `raw.githubusercontent.com` sí respondió)
- Prensa: `9to5google.com`, `www.androidauthority.com`, `www.androidpolice.com`, `www.androidcentral.com`, `www.androidheadlines.com`, `www.theverge.com`, `techcrunch.com`, `www.dezeen.com`, `chromeunboxed.com`, `www.droid-life.com`, `www.neowin.net`, `www.bgr.com`, `tech.yahoo.com`, `www.phonearena.com`, `www.howtogeek.com`, `www.sammyfans.com`, `androidkenya.com`, `www.technobaboy.com`, `www.fonearena.com`, `phandroid.com`, `en.showmetech.com.br`, `editorialge.com`, `www.gadinsider.com`, `www.cnbc.com`, `www.scarymommy.com`, `appbot.co`
- Diseño: `supercharge.design`, `uxdworld.com`, `ixd.prattsi.org`
- Premios: `www.red-dot.org`, `ifdesign.com`, `www.webbyawards.com`
- Apps: `macrofactor.com`, `macrofactorapp.com`, `help.macrofactorapp.com`, `partiful.com`, `www.runna.com`, `support.runna.com`, `www.yourfocusfriend.com`, `www.imprintapp.com`, `voidpet.com`, `flo.health`, `help.flo.health`

---

## Lo que no sé

- **Las listas completas.** Las páginas de 2024 y 2025 muestran solo 5–6 categorías y no cargan más (comprobado con Chromium por el escéptico). Familias, relojes, tabletas, TV, carros y XR de EE. UU. salen del buscador [R]; en 2023 sí hay páginas propias para relojes, tabletas, Chromebook, TV y carros, en EE. UU. y en CR [V].
- Si Costa Rica tiene ganadores propios en las categorías que no se ven. En las que vi, es la misma lista que México, Colombia y Argentina.
- **Cómo se ven** Focus Friend, Partiful, MacroFactor, Runna, Flo, Imprint, Voidpet y Disciplined. No vi una sola captura. Lo de la interfaz sale de fichas [V], reseñas [V] y resúmenes [R].
- Si la investigación de Google sobre Expressive (46 estudios, «4 veces más rápido», 45+) se sostiene. No la pude abrir, y la hizo Google sobre su propio producto.
- Qué versión de iOS tienen los usuarios de Homecoming. Eso decide si sirven `linear()` (17.2+) y las transiciones de pantalla (18+).
- Si Artifact (2023) y la app aparte de Bumble para amistades siguen existiendo: en la página no apareció su tarjeta, solo el texto [V]; puede que hayan salido de la tienda [NV].
- Si Google Play dejó Users' Choice y Best for Good para siempre o solo esos años [R].
- La lista de Brasil en portugués sale igual que en español (texto de TREBEL, ChatGPT, Reelsy, Desrotulando, Remodel AI) [V, escéptico].
- **No comprobado en iPhone:** nada de lo de esta página se probó en un teléfono.

---

## Cómo llegué aquí

- **Supuestos.** Que las primeras 5–6 categorías que la página trae escritas son las que Google pone primero, y por eso las que más importan. Que «hispana» se refiere a Costa Rica porque la página con `gl=CR` mostró lo mismo que México. Que una app premiada «está a la vanguardia» por el premio, no por cuánta gente la usa. Por eso puse las descargas al lado.
- **Lo que pesé más.** Lo que se puede leer directo: las páginas de Google Play, el código de AndroidX y las notas de versión. Las notas de versión me cambiaron la conclusión: antes de leerlas, Expressive parecía «lo nuevo para usar ya». Después, es «alfa en Android y nada en web».
- **Lo que pesé poco.** La prensa (recicla a Google) y la investigación de Expressive (Google sobre Google, sin estudio a la vista).
- **Dudas.** Elegí las ocho apps pensando en Homecoming. Otra persona podría elegir Edits (Instagram), por lo de «que se sienta como Instagram». La dejé fuera porque es un editor de video. Disciplined la incluí como contraejemplo, no como modelo.
- **Sesgos.** Me pudo influir lo que Homecoming ya decidió (sin rojo, sin rachas que se rompen): MacroFactor me gustó en parte porque le da la razón al spec. También pudo influirme que los dos barridos coinciden en Focus Friend: dos premios no prueban que sirva para deudas. Y las apps con sitios bloqueados (Runna, Flo, MacroFactor) quedan descritas con menos detalle de lo que merecen.
- No copié textos largos ni imágenes. Las citas en inglés son textuales y cortas.
