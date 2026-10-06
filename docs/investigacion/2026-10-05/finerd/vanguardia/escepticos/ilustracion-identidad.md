# Escéptico · Vanguardia 7 (ilustración e identidad)

Fecha: 2026-10-06. Reviso `vanguardia/7-ilustracion-identidad.md`. No lo cambié.
Marcas: [V] fuente primaria que abrí yo hoy · [R] solo resumen · [I] inferencia mía · [NV] no verificado · [W] Wikipedia abierta (secundaria).
**Nada de esto está comprobado en iPhone.**

## En corto

- **Los datos duros están bien.** Rehice las 21 fichas que importan: calificaciones, Editors' Choice, colores de las capturas y las sumas (66 de 128, 7 de 15, 2 de 46) dan igual [V]. Las citas de Apple, de las fichas, de Wikipedia y de NN/g existen [V/W].
- **Un número está mal:** Lemonade no tiene «4,8 con 86 mil». Hoy su ficha no muestra calificaciones. 4,8 con 86 mil es Qapital [V]. Parece un error de copia.
- **La omisión grande:** el informe leyó los ADA 2023 y 2024 y no los de 2025 ni 2026. La página oficial de hoy es «2026 winners and finalists». Ahí está lo más «de vanguardia» en ilustración: grug (ganadora 2026, todo dibujado a mano), Katha Room (finalista 2026, interfaz con arte local), Harvee (finalista 2026, personaje en el centro), Vocabulary (finalista 2025, «charming, consistent illustrations») y CapWords (ganadora 2025, objetos que se vuelven stickers) [V]. Ni los menciona ni remite al barrido 1, que sí los tiene.
- **Tres conclusiones van más allá de la evidencia:** «las de plata se venden de noche» (es mitad y mitad), «el mismo dibujo en todas las tarjetas deja de verse (NN/g)» (NN/g no lo dice) y «paleta corta + línea, como Headspace y Monzo» (no vio ni un dibujo de ellas).
- **La «moda de este año» quedó corta y con poca prueba.** Se apoya en resúmenes de prensa (Airbnb, Cleo). Los premios de 2026 apuntan a otro lado: dibujo a mano, arte local y personajes que muestran tu estado [V]. Eso le da más razón a Homecoming, no menos.

## Tabla: afirmación por afirmación

| # | Afirmación del informe | Veredicto | Evidencia (lo que abrí) |
|---|---|---|---|
| 1 | Headspace ganó ADA 2023; Apple elogió su «recognizable, comfortable illustration style» | **Confirmada**, le falta la categoría | developer.apple.com/design/awards/2023: ganadora **Social Impact** (app) [V] |
| 2 | «Duolingo en los ADA 2023» (pie de imagen) | **Confirmada**, incompleta | Misma página: ganadora **Delight and Fun** y finalista en Social Impact [V] |
| 3 | Copilot Money: finalista ADA 2024 (Innovation), Editors' Choice, 4,8 con 30 mil | **Confirmada** | Página ADA 2024: finalista Innovation [V]; ficha: 4,8 con 30.513 y Editors' Choice [V] |
| 4 | Citas de «Behind the Design» Duolingo y Headspace (5 jun 2023): «reward in themselves», «don't contradict each other», «warm and friendly», «root of our success», Duo «of many moods», «more than 100 million people» | **Confirmadas** | developer.apple.com/news/?id=jhkvppla y ?id=fkfnhq8u, fechadas June 5, 2023 [V]. Ojo: «warm and friendly» es texto de Apple (pie de imagen), no del equipo |
| 5 | Guía de Apple, Branding: «Ensure branding always defers to content»; cambio del 9 sep 2026 | **Confirmada** | JSON de la guía: la frase está; «September 9, 2026 · Refined guidance for using brand color» [V] |
| 6 | Guía de Apple: «la bienvenida es el lugar para la marca» | **Refutada en el tono** | La guía dice «you might consider displaying a welcome or onboarding screen that incorporates your branding» (una opción) y «Avoid using a launch screen as a branding opportunity» [V] |
| 7 | Guía de Apple, Dark Mode: «On a dark background, the same illustration has poor contrast and many details are lost» | **Confirmada** | JSON de Dark Mode [V]. Es el pie de una imagen de ejemplo, junto a «create separate light and dark assets» |
| 8 | Lemonade: «4,8 con 86 mil calificaciones [V]» | **Refutada** | Ficha de EE. UU. (id1055653645), hoy: «This app hasn't received enough ratings or reviews to display an overview», 0 calificaciones [V]. 4,8 con 85.865 es **Qapital** [V] |
| 9 | Calificaciones: Monzo 4,9 / 359 mil; Nubank 4,8 / 1,65 M; Cleo 4,7 / 264 mil; Dave 4,8 / 914 mil; Duolingo 5,49 M; Headspace 974 mil; Finch 4,9 / 759.940; Airbnb 4,8 / 703 mil; Cash App 8,7 M; Chime, Qapital, Oportun, Plum, Emma, Step, Greenlight | **Confirmadas** | Fichas bajadas hoy [V]. Finch ya va en 760.022 (normal en un día) |
| 10 | Editors' Choice: Finch, Airbnb, Copilot, Cash App | **Confirmada** | Fichas [V]. Nubank también lo tiene; el informe no lo dice (no es error) |
| 11 | Colores de capturas: Airbnb 6 de 7 #F6EFE7; Cleo #F1B48A y 5 de 9 oscuras; Monzo 6 de 8; Copilot 7 de 8; Headspace 8 claras y 2 oscuras; Nubank, Lemonade, Duolingo, Notion claras; Calm celestes; Yotta 5 de 5 oscuras | **Confirmadas** | `backgroundColor` de cada captura en el JSON de la ficha [V] |
| 12 | Finch: «Las 8 capturas tienen el mismo celeste (#9DDCFF)» | **Refutada en el detalle** | 5 son #9DDCFF, 2 #9EDDFF y la primera #CBECFD, más clara [V] |
| 13 | 66 de 128 capturas de plata oscuras (52 %); 7 de 15 con mayoría oscura; vecinas 2 de 46 | **Confirmada** | Mismo resultado con luminancia < 0,18 [V dato · I umbral] |
| 14 | «Las de plata se venden de noche; las cálidas, de día» | **Refutada como conclusión** | 52 % es mitad. 8 de 15 tienen mayoría clara; Nubank (la más grande) y Lemonade, todas claras [V]. La muestra la eligió el autor, no es al azar [I] |
| 15 | Citas de fichas: Monzo «16 million»; Cleo «8+ million» y $250; Dave «the greater of $5 or 5%» y las notas del oso; Lemonade «90 secs», «paid in 3 secs», «Good things come in twos»; Calm «180 million» y «App of the Year»; Finch «share stories with you», 536,5 MB y accesibilidad sin indicar; Step, Oportun, Qapital, Cash App; Airbnb «Our redesigned app» | **Confirmadas** | Fichas [V]. Notas de versión de Monzo, Duolingo, Lemonade y Dave con voz propia, también [V] |
| 16 | Nota editorial de Apple sobre Cleo: «roast me», «just the right GIF to tease you» | **Confirmada** | apps.apple.com/us/story/id1490613719 [V]. Sus datos dicen publicada el 29 ene 2024 |
| 17 | Descargas en Play: Monzo 10M+, Nubank 100M+, Lemonade 1M+, Cleo 5M+, Dave 10M+, Duolingo 500M+, Finch 10M+, Airbnb 100M+ | **Confirmadas** | play.google.com, las ocho [V] |
| 18 | Corporate Memphis: Facebook 2017; brazos largos; piel morada; en 2022 vuelta al 3D; en 2023 parodia; cita «friendly… which is largely the opposite of what they really are» | **Confirmadas** | Wikipedia, texto crudo [W]. Matices: el artículo dice que el estilo viene de 2013, que la piel es «purple or blue», que lo de 2022 es «3D-like skeuomorphism», y que **todavía** lo usan startups. «Ya murió» exagera |
| 19 | Yotta: 85 mil y $112 M (junio 2024); 13.725 personas, $11,8 M de $64,9 M (nov 2024); multa de California en mayo 2026; ficha «Yotta: Play and Win.» en Juegos | **Confirmadas** | Wikipedia [W]: DFPI, mayo 2026, $1 M. Ficha y categoría [V] |
| 20 | «Lo divertido no protegió a nadie» (Yotta) | **No sostenida** como lección de ilustración | La caída fue por Synapse (quiebra, abril 2024) [W], no por el estilo. Lo que sí toca el tema: Yotta pasó a juegos tipo casino [W] |
| 21 | Duolingo: 130 M al mes (2025); meme de Duo «stalking»; «AI-first» «received poorly» | **Confirmadas** | Wikipedia [W]: «130 million MAU (Q1 2025)», «received poorly» textual |
| 22 | Dave: oso con anteojos; empresa de 2017 | **Confirmada** | Wikipedia [W]. El artículo se contradice (categoría «2016») y tiene aviso «Promotional» |
| 23 | Qapital: PC Magazine 2015, «lovely design» | **Confirmada** | Wikipedia [W] |
| 24 | NN/g: «Users are more tolerant of minor usability issues when they find an interface visually appealing» | **Confirmada** | Es el resumen bajo el título (Kate Moran, 3 feb 2024). Leído con WebFetch: pasa por un modelo |
| 25 | NN/g: «Do not default to totally empty states» y «direct pathways» | **Confirmadas** | Kate Kaplan, 19 sep 2021 (WebFetch) |
| 26 | NN/g: «users ignore purely decorative images» | **Confirmada la cita**; mal aplicada | Nielsen, 2010. El artículo habla **solo de fotos** (WebFetch). Llevarlo a dibujos es [I] |
| 27 | Regla 7: «El mismo dibujo en todas las tarjetas deja de verse (NN/g [V])» | **Refutada** | Ninguno de los tres artículos de NN/g lo dice. WebFetch sobre «Photos as Web Content»: no trata la repetición. Lo más cercano: «users ignore stock photos of generic people» |
| 28 | «Paleta corta + línea + un acento: Lemonade, Headspace (desde 2010), Monzo (coral)»; regla 3 «como Lemonade y Headspace» | **No sostenida** | El informe no vio ni un dibujo de Headspace ni de Monzo. A Monzo lo describe con «sunny light flares and dramatic shadows», no con línea y paleta corta. «Desde 2010» es la fundación de Headspace (mayo 2010 [W]), no la fecha del estilo |
| 29 | Monzo 2022 (Ola Dobrzyńska, Ragged Edge, 90 ilustraciones); NuIS 3.0 de Nubank; rebrand de Cleo 2025 con IA; Headspace con Italic Studio; íconos 3D «Lava» de Airbnb; Lemonade «grey, pink, and white»; Duolingo 2019 con Johnson Banks | **No pude verificar** | Sitios bloqueados (monzo.com y behance.net también con WebFetch) y buscador sin cupo. Wikipedia confirma que Airbnb rediseñó en mayo 2025, no los íconos 3D [W] |
| 30 | Monzo «cambió una vez» | **No pude verificar** | Con un resumen no se puede decir «una sola vez» |
| 31 | Lemonade es de 2015 [NV]; Tamagotchi 1996 [NV]; Finch «decora el cuarto» [R] | **Confirmadas** (mejor marca) | Wikipedia: Lemonade, abril de 2015; Tamagotchi desde 1996 [W]. Ficha de Finch: evento de octubre 2026 con «new wearables and decorations» [V] |
| 32 | «Moda (2024–2026)»: capturas oscuras «premium», café como anti-azul, humor «roast» | **No sostenida** | No comparó con años anteriores. Café: un solo ejemplo (Cleo). Roast: no se sabe cuándo empezó; la nota de Apple ya existía en enero 2024 [V] |
| 33 | Imagen `van-ilustracion-1.jpg` | **Confirmada** | 5,4 KB, JPG de 300 × 300. La fuente responde 200. Se ve un punto naranja algo irregular. Cumple: ≤ 400 KB y con enlace |
| 34 | Medidas de Homecoming: Hoy ≈1 %, E3 ≈20 %, casa ≈18 %, tarrito ≈15 % | **Confirmada la cuenta** | 80×54 ÷ 390×844 = 1,3 %; 350×185 = 19,7 %; 330×175 = 17,5 % [I]. Las medidas a ojo no las rehice; la captura `e-comparar-hoy-390-dia.jpg` cuadra |
| 35 | Tabla: «dibujo 88×66 por tarjeta», «stickers 84 px; 960 px al tocar» | **No pude verificar**; lo de 960 es probable error | v7.55 no está en `app/`. En `app/` (v7.51) `.card-art` mide 96×72 y el sticker grande se muestra a `min(100%,320px)`. 960 px es el tamaño del archivo (`app/stk/`), no lo que se ve |
| 36 | E3: «Ya pagué» queda bajo las pestañas a 320 × 568 | **Confirmada** | `E-direcciones.md` y `maquetas/E3/NOTAS.md`: termina en y = 552, las pestañas empiezan en 488 |
| 37 | Hosts bloqueados (premios, Monzo, Cleo, illo, Rive, itunes.apple.com…) | **Confirmados** | curl hoy: 403 del proxy en los 17 que probé |
| 38 | Reglas: voseo, citas cortas, no tocar `app/` | **Cumple** | Sin tuteo. Ninguna cita pasa de ~120 caracteres |

## Lo que faltó

1. **Los ADA 2025 y 2026.** La página oficial de hoy es «Apple Design Awards - 2026 winners and finalists» [V]. Para ilustración e identidad:
   - **grug** (Países Bajos), **ganadora Delight and Fun 2026**: «scribbled design», «hand-drawn status bar». Ficha: «no login. no cloud. no follow.» [V]. Dibujo a mano como identidad entera.
   - **Katha Room** (India), finalista Social Impact 2026: «a UI drawn from the Gond art form», «commitment to cultural representation» [V]. Es el hueco de D3 («nadie cuenta una historia con dibujos de su país»), premiado.
   - **Harvee** (Reino Unido), finalista Social Impact 2026: «a friendly little guy who sits at the center of the experience and serves as an avatar» [V]. Personaje que muestra tu estado.
   - **Tide Guide**, ganadora Visuals and Graphics 2026: «The app's palette is even designed to match the color of the sky throughout the day» [V]. Color que cambia con la hora: Homecoming ya tiene día y noche.
   - **Vocabulary**, finalista Visuals 2025: «charming, consistent illustrations that create a clean visual style and rhythm» [V].
   - **CapWords**, ganadora Delight and Fun 2025: convierte objetos en «interactive stickers» [V]. Toca a los stickers.
   - **Capybara AI Meeting Translator**, finalista Innovation 2025: «an adorable aesthetic», un capibara en pantalla mientras trabaja [V].
   - Juegos con arte propio: **puffies.** (stickers dibujados por artistas de Bangkok y Bali, 2025), **PBJ** (recortes de papel animados a mano, 2025) y **Despelote** (Ecuador, finalista 2026: «line-drawn inhabitants» sobre fotos de calle) [V].
   Todo esto ya está en `vanguardia/1-apple-premios.md`. El informe 7 dice que no repite el barrido 1, pero ni lo cita en su tema.
2. **En la página de 2024 que sí leyó:** **Gentler Streak** ganó Social Impact 2024 [V]. Su mascota Yorhart cambia de cara según cómo vas (barrido 1, entrevista). Es mejor prueba de «personaje con más de una emoción» que Headspace 2024 [R]. También quedaron fuera How We Feel y Ahead, finalistas 2024 [V].
3. **Cruce con los otros barridos:** Focus Friend (Best App de Google 2025 y Cultural Impact de Apple 2025; barrido 2), KakaoBank con personajes y MeowJot (plata con personaje; barrido 4) y el 3D «Evergreen» de Cash App con BUCK [R] (barrido 5). Con eso, el 3D no es solo Airbnb, y Cash App deja de ser «no pude ver».
4. **Imágenes que ya estaban:** `van-ada-1.jpg` (grug), `van-ada-2.jpg` (Yorhart) y `van-ada-4.jpg` (Katha Room), del barrido 1, de páginas que responden. Servían para este tema.
5. **La «moda de este año» de los premios:** en 2026 Apple premia dibujo a mano, arte local y personajes que reflejan tu estado. Y el lenguaje del sistema es Liquid Glass (Moonlitt y Tide Guide, 2026 [V]). El informe pone como moda solo lo que leyó en prensa (3D de plastilina, identidad con IA).

## Correcciones concretas (texto exacto)

1. Línea 82. Cambiar
   «- **Vanguardia**: 4,8 con 86 mil calificaciones [V]; más de 1 millón de descargas en Play [V].»
   por
   «- **Vanguardia**: hoy la ficha de EE. UU. no muestra calificaciones («This app hasn't received enough ratings or reviews to display an overview») [V, 6 oct]; más de 1 millón de descargas en Play [V].»
2. Línea 136. Cambiar «Las 8 capturas de la tienda tienen el mismo celeste (#9DDCFF) [V dato].» por «7 de las 8 capturas son del mismo celeste (#9DDCFF o #9EDDFF) y la primera es más clara (#CBECFD) [V dato].»
3. Línea 21. Cambiar «Apple lo dice en su guía: «Ensure branding always defers to content» y la bienvenida es el lugar para la marca [V].» por «Apple lo dice en su guía: «Ensure branding always defers to content» [V]. Para la marca sugiere, como opción, la bienvenida («you might consider displaying a welcome or onboarding screen») y pide no usar la pantalla de arranque [V].»
4. Línea 237. Cambiar «la marca cede ante el contenido; la bienvenida es su lugar [V].» por «la marca cede ante el contenido; la bienvenida es un lugar posible para ella («you might consider») [V].»
5. Línea 250. Cambiar «7. **El mismo dibujo en todas las tarjetas deja de verse** (NN/g [V]). Ya lo cuida 6c: ninguna escena repite objetos.» por «7. **El mismo dibujo en todas las tarjetas deja de verse** [I]. NN/g no lo dice; dice que la gente ignora las fotos decorativas y las de «generic people» (estudio de fotos, 2010) [V]. Ya lo cuida 6c: ninguna escena repite objetos.»
6. Línea 214. Cambiar «NN/g: «users ignore purely decorative images» [V]» por «NN/g: «users ignore purely decorative images» [V; estudio de fotos de 2010, llevarlo a dibujos es I]».
7. Línea 211. Cambiar «Lemonade (~10 años [I]), Headspace (desde 2010), Monzo (coral)» por «Lemonade (empresa de abril de 2015 [W]; el estilo, [R]). Headspace y Monzo no entran: no vi sus dibujos».
8. Línea 257. Cambiar «como Lemonade y Headspace» por «como Lemonade [R]».
9. Línea 180. Cambiar «**Las de plata se venden de noche; las cálidas, de día.**» por «**Las de plata se reparten mitad y mitad (8 de 15 con mayoría clara); las cálidas, casi todas de día.**»
10. Sección «Moda (2024–2026)». Cambiar el título por «Moda (o sin fecha clara)». En la fila «Capturas oscuras «premium»», cambiar «7 de 15 de plata [V dato]» por «7 de 15 de plata [V dato]; no comparé con años anteriores [I]». En «Café/marrón…», cambiar «Cleo 2025 [R]» por «Cleo 2025 [R]; un solo ejemplo, no alcanza para llamarlo moda [I]». En «Humor de burla («roast»)», cambiar «Cleo [V]» por «Cleo [V]; ya estaba en enero 2024, no sé desde cuándo [NV]».
11. Línea 229. Cambiar «**Ya murió**» por «**Pasó de moda** (en 2023 ya era parodia [W], aunque startups lo siguen usando [W])».
12. Línea 130. Cambiar «**Vanguardia**: ADA 2023 [V];» por «**Vanguardia**: ganadora ADA 2023 en Social Impact [V];». En la 2.7 (Duolingo), agregar al inicio de «Vanguardia»: «ganadora ADA 2023 en Delight and Fun y finalista en Social Impact [V];».
13. Línea 215. Cambiar «Headspace 2024 [R], Duolingo (Duo «of many moods») [V]» por «Gentler Streak (Yorhart; ganadora ADA 2024 [V], barrido 1), Harvee (finalista ADA 2026 [V]), Duolingo (Duo «of many moods») [V], Headspace 2024 [R]».
14. Línea 31 y fuente 5. Cambiar «páginas de los ADA 2023 y 2024» por «páginas de los ADA 2023 a 2026», y agregar una sección corta con grug, Katha Room, Harvee, Tide Guide, Vocabulary y CapWords (punto 1 de «Lo que faltó»).
15. Punto 5 de «Lo esencial» (línea 20). Agregar al final: «Ojo: los premios de Apple de 2026 van al revés: dibujo a mano (grug, ganadora) y arte local (Katha Room, finalista) [V]».
16. Línea 81. Cambiar «La empresa es de 2015 [NV]» por «La empresa es de abril de 2015 [W]». Línea 142: cambiar «(Tamagotchi, 1996 [NV])» por «(Tamagotchi, 1996 [W])». Línea 137: cambiar «La gente decora el cuarto del pajarito [R]» por «La gente decora el cuarto del pajarito [V: evento de la ficha, oct 2026, «new wearables and decorations»]».
17. Línea 178. Cambiar «**Lo divertido no protegió a nadie** [I].» por «**Lo divertido no protegió a nadie** [I]. La caída vino de Synapse, no del estilo; lo que sí toca a la ilustración es que después se pasó a juegos tipo casino [W].»
18. Línea 59. Cambiar «Cambió una vez, en octubre de 2022» por «Cambió en octubre de 2022».
19. Tabla de la sección 4, fila Homecoming. Cambiar «stickers 84 px; 960 px al tocar» por «stickers 84 px [NV en v7.55]; al tocar, hasta 320 px en pantalla (archivo de 960 px)».
20. Sección 3, fila Cash App. Agregar: «sistema 3D «Evergreen» con BUCK, 2023–2024 [R, barrido 5]».

## Fuentes evaluadas (las que abrí yo)

| Fuente | Quién | Sesgo o interés | ¿Primaria? | ¿La abrí? |
|---|---|---|---|---|
| developer.apple.com/design/awards (2023, 2024, 2025 y la actual de 2026) | Apple | Premia a quien usa sus tecnologías | Sí | Sí, curl [V] |
| «Behind the Design» Duolingo y Headspace (5 jun 2023) | Apple | Promoción; sin críticas | Sí (citas editadas por Apple) | Sí [V] |
| Guía de diseño de Apple, Branding y Dark Mode (JSON) | Apple | Normas de su plataforma | Sí | Sí [V] |
| Fichas de la App Store de 21 apps + grug | Empresas (texto) y Apple (datos) | Texto de venta | Sí | Sí, curl [V] |
| Notas editoriales de la App Store (Cleo, Duolingo, Headspace, Qapital) | Editores de Apple | Elogio | Sí | Sí [V] |
| Fichas de Google Play (8 apps) | Google | Rangos, no cifras | Sí | Sí [V] |
| Wikipedia: Corporate Memphis, Yotta, Duolingo, Dave, Qapital, Synapse, Monzo, Nubank, Headspace, Airbnb, Lemonade, KakaoBank, Tamagotchi | Voluntarios | Secundaria; Dave con aviso «Promotional» | No | Sí, texto crudo [W] |
| NN/g: Aesthetic-Usability, Empty States, Photos as Web Content | Nielsen Norman Group | Vende cursos; investigación propia | Sí | Con WebFetch (pasa por un modelo) [V con salvedad] |
| Barridos 1, 2, 4 y 5, D3, D-interfaz, E-direcciones, maquetas/E3 | Este proyecto | Los hicieron otros agentes | — | Sí, para cruzar |
| `app/index.html` (solo lectura de CSS) | Este proyecto | Es v7.51, no v7.55 | Sí | Sí |

## Hosts bloqueados

Probé hoy con curl (403 del proxy): `www.red-dot.org`, `ifdesign.com`, `www.dandad.org`, `www.fastcompany.com`, `www.webbyawards.com`, `www.awwwards.com`, `www.ux-design-awards.com`, `itunes.apple.com`, `monzo.com`, `www.itsnicethat.com`, `illo.tv`, `polar.design`, `rive.app`, `www.meetcleo.com`, `web.meetcleo.com`, `www.headspace.com`, `italicstudio.com`. Con WebFetch también: `monzo.com`, `www.behance.net`. `developer.apple.com/design/awards/2026/` da 403 («Page Not Found»); la de 2026 está en `/design/awards/`. El buscador (WebSearch) ya no tenía cupo (200 de 200).

## Lo que no sé

- Si los datos de rediseño que vienen de prensa (Monzo, Nubank, Cleo, Headspace, Airbnb, Lemonade, Duolingo) son ciertos. No pude abrir ninguna fuente.
- Si Lemonade tuvo «4,8 con 86 mil» alguna vez (por ejemplo, antes de reiniciar sus calificaciones). Hoy no hay nada.
- Las medidas de v7.55 (88×66, 84 px): esa copia no está en `app/` y no usé git.
- Cómo se ven por dentro estas apps. Yo tampoco vi capturas de la interfaz.
- Desde cuándo existe el «roast» de Cleo.

## Cómo llegué aquí

- **Supuestos:** que la ficha de hoy vale para un informe escrito hace unas horas; que el `backgroundColor` del JSON es el mismo dato que usó el autor (las sumas dan igual, así que sí).
- **Qué pesé más:** lo que puedo abrir y repetir (páginas de Apple, fichas, Wikipedia cruda). Después, si cada conclusión sale de su evidencia.
- **Dudas:** las citas de NN/g pasan por el modelo de WebFetch. La cita del resumen la confirmé con dos preguntas distintas, pero no la vi cruda.
- **Sesgos:** como escéptico busco errores y puedo pesar de más los chicos (Finch). La omisión de 2025–2026 la conocía por el barrido 1, y eso me hizo buscarla. Los hallazgos nuevos le dan la razón a Homecoming (dibujo propio y local); eso me gusta, y por eso lo marqué solo con citas de Apple.
- No toqué el informe original, `app/`, `pruebas/`, `servidor/` ni el spec. No hice git. No guardé imágenes nuevas.
