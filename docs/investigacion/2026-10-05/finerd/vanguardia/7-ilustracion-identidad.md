# Vanguardia 7 · Ilustración e identidad cálida en apps de plata (y vecinas)

*Corregido el 6 oct con el veredicto del escéptico (`escepticos/ilustracion-identidad.md`): 20 cambios aplicados (los datos duros se sostienen, pero el «4,8 con 86 mil» de Lemonade era de Qapital, tres conclusiones iban más allá de la evidencia —las de plata «de noche», NN/g sobre dibujos repetidos y Headspace y Monzo como ejemplo de línea— y faltaban los premios de Apple de 2025 y 2026, que apuntan a dibujo a mano, arte local y personajes que muestran tu estado, lo que le da más razón a Homecoming, no menos). Además ajusté 9 pasajes viejos para que no contradigan lo corregido. Lo marcado «lo confirmó el escéptico» lo abrió él, no yo.*

Fecha: 2026-10-06. Barrido 7 de «vanguardia de UI/UX». Para Wilmer.
Marcas: [V] fuente primaria leída · [R] solo resumen del buscador · [I] inferencia mía · [NV] no verificado · [W] Wikipedia leída entera (secundaria, pero abierta; igual que en el barrido 4).

**Avisos grandes:**
- **No vi ni una captura de la interfaz por dentro.** Las imágenes de las tiendas siguen bloqueadas, y los sitios de las apps, de los estudios y de la prensa de diseño también. Lo que digo de cómo se ve cada app sale de textos: fichas de la tienda, entrevistas de Apple, Wikipedia y resúmenes del buscador.
- **El buscador del entorno llegó a su tope** (200 búsquedas por sesión, compartidas con los otros barridos) a mitad de este. Por eso Cash App, Chime, Qapital, Oportun, Plum, Emma, Daylight, Step y Greenlight quedaron casi sin datos de ilustración (sección 3).
- **Nada de esto está comprobado en iPhone.**
- No repito lo de D3 («Lo que estas apps tienen en común», «Lo que ninguna hace»), ni D-interfaz §6, ni lo de Duolingo y Headspace que ya está en el barrido 1 (una ruta, pestaña «Hoy»). Acá miro solo el **dibujo**: estilo, lugar, tamaño, noche y si envejeció.

---

## Lo esencial (1 minuto)

1. **Los que duran no cambian de estilo seguido, y cuando cambian dejan un ancla.** Monzo cambió sus ilustraciones en 2022 pero conservó el coral [R]. Headspace las cambió en 2023–2024 pero conservó el punto naranja [R]. Duolingo conservó a Duo y lo volvió un muñeco armable (2019) [R].
2. **Tres cambiaron por la misma razón: confianza y madurez.** Nubank pasó de un estilo «cartoonish» a uno «sleek» que transmita «trust and solidity» [R]. Headspace se volvió «más profesional» al sumar terapia [R]. Cleo, en 2025, dejó de ser «a scrappy app with big opinions» [R]. **Con plata, lo tierno solo no alcanza** [I].
3. **El estilo que más rápido envejeció fue el de moda: «Corporate Memphis»** (Facebook, 2017): figuras planas, brazos largos, piel morada. En 2022 las empresas ya volvían al 3D, y en 2023 se usaba como parodia [W]. Una crítica pesa para plata: hacía ver a las empresas «friendly… which is largely the opposite of what they really are» [W].
4. **Monzo huyó justo de eso**: 90 ilustraciones nuevas de una ilustradora, «away from the popular corporate style that uses flat geometry and generic people», con luz cálida y sombras [R].
5. **Moda de 2025–2026:** íconos 3D de plastilina en perspectiva (Airbnb, mayo 2025), que la gente ya copia con prompts de ChatGPT [R]; e identidades hechas con IA (Cleo 2025) [R]. Lo que se copia en semanas deja de distinguir [I]. **Ojo:** los premios de Apple de 2026 van al revés: dibujo a mano (grug, ganadora) y arte local (Katha Room, finalista) [V, lo confirmó el escéptico; sección 5].
6. **Dónde va el dibujo en las de plata:** en mensajes y momentos (explicar, celebrar, avisar), no encima del saldo [R lo que dicen Monzo y Nubank · NV en pantalla]. **Donde el dibujo manda todo el tiempo, el personaje ES el producto** (Finch, Duolingo) [V fichas]. Apple lo dice en su guía: «Ensure branding always defers to content» [V]. Para la marca sugiere, como opción, la bienvenida («you might consider displaying a welcome or onboarding screen») y pide no usar la pantalla de arranque [V].
7. **Un dato propio:** el papel y el albaricoque de Homecoming ya están en otras. El fondo de las capturas de Airbnb es #F6EFE7 (Homecoming #F6F1E7) y uno de Cleo es #F1B48A (el `--apricot` de Homecoming es #F1B38C) [V dato de la tienda]. **Lo que distingue a Homecoming son los dibujos de la casa tica, no la paleta** [I].
8. **Para E3 y los stickers** [I]: el arte grande, sí, pero en momentos; en las pantallas de todos los días, un dibujo, ≤ ~20 % de la pantalla, sin empujar «Ya pagué». Reglas para que no pase de moda en la sección 6.

---

## 1. Cómo lo hice

- **Fichas de la App Store** de 21 apps (EE. UU.; Monzo, Plum y Emma en Reino Unido; Nubank en Brasil), bajadas con curl el 6 oct [V]. Saqué: calificaciones, descripción, notas de versión, Editors' Choice, etiqueta de accesibilidad y **el color de fondo que Apple da para cada captura** (no es ver la pantalla; dice si la captura es clara u oscura) [V dato · I lectura].
- **Google Play**: rango de descargas de 13 apps [V].
- **Apple**: entrevistas «Behind the Design» de Duolingo y Headspace (2023), páginas de los ADA 2023 a 2026 (las de 2025 y 2026 las abrió el escéptico, no yo; ver «Lo que premia Apple en 2025 y 2026», sección 5), y dos páginas de la guía de diseño de Apple (marca y modo oscuro, en el JSON que publica developer.apple.com) [V]. Cuatro notas editoriales de la App Store (Cleo, Duolingo, Headspace, Qapital) [V].
- **NN/g**: tres artículos leídos con WebFetch (resumen de un modelo con citas textuales; curl está bloqueado) [V con esa salvedad].
- **Wikipedia** (texto crudo con curl): Corporate Memphis, Duolingo, Dave, Yotta, Synapse, Qapital, Flat design, Airbnb, Mailchimp [W].
- **Buscador**: rediseños de Monzo, Nubank, Cleo, Headspace, Duolingo, Airbnb, Lemonade y Finch [R]. Todos los sitios de origen están bloqueados.
- **Homecoming**: medí a ojo cuánto ocupa el arte en las capturas de la copia v7.55 y de la maqueta E3 a 390 px (`imagenes/e-comparar-hoy-390-dia.jpg`, `homecoming-bienvenida-dia.png`, `homecoming-progreso-dia.png`) [I medición a ojo].

![Hoy a 390 px, de día](../imagenes/e-comparar-hoy-390-dia.jpg)
*Hoy de la maqueta E3 a 390 px, de día · captura de Homecoming (Chromium) · [I medición a ojo]*

![Bienvenida de día](../imagenes/homecoming-bienvenida-dia.png)
*Bienvenida de Homecoming, de día · captura de la copia v7.55 · [I medición a ojo]*

![Progreso de día](../imagenes/homecoming-progreso-dia.png)
*Progreso de Homecoming, de día · captura de la copia v7.55 · [I medición a ojo]*
- No instalé apps ni abrí cuentas. No toqué `app/`, `pruebas/`, `servidor/` ni el spec.

## Imágenes

| Archivo | Qué es | Fuente |
|---|---|---|
| `imagenes/van-ilustracion-1.jpg` | El ícono de Headspace en los ADA 2023: un punto naranja **un poco irregular**, no un círculo perfecto. Es el ancla que sobrevivió a sus rediseños. | https://developer.apple.com/design/awards/2023/images/headspace_2x.jpg |
| `imagenes/van-ada-5.jpg` (ya estaba, barrido 1) | Duolingo en los ADA 2023 (ganadora en Delight and Fun y finalista en Social Impact) | https://developer.apple.com/design/awards/2023/images/duolingo_2x.jpg |

![Ícono de Headspace](../imagenes/van-ilustracion-1.jpg)
*Ícono de Headspace en los ADA 2023, punto naranja un poco irregular · página de premios de Apple*

![Duolingo (ADA 2023)](../imagenes/van-ada-5.jpg)
*Duolingo en los ADA 2023 · página de premios de Apple*

Las capturas de las apps no se pudieron bajar (`is1-ssl.mzstatic.com`, `play-lh.googleusercontent.com` y `devimages-cdn.apple.com` bloqueados). Son marcas de terceros: solo referencia interna.

---

## 2. App por app (10)

Formato fijo: **estilo · dónde aparece · cuánto ocupa · con los números · claro y oscuro · ¿envejeció? · por qué es vanguardia · ¿le sirve a este público?**

### 2.1 Monzo (Reino Unido, banco) — ilustración de autora con luz

- **Estilo** [R]: 90 ilustraciones de Ola Dobrzyńska, con el estudio Ragged Edge. «Warmer hues, sunny light flares and dramatic shadows to make things feel a bit more human». Lejos del estilo plano con «generic people».
- **Dónde** [R]: en toda la app y la publicidad, desde «simplifying complex messages to bigging up brighter moments». O sea: explicar y celebrar.
- **Cuánto ocupa y con los números**: no lo pude ver [NV].
- **Claro y oscuro**: 6 de sus 8 capturas de la tienda son oscuras (azul noche #071E50, #112331) y 2 coral #FF4F40 [V dato].
- **¿Envejeció?** Cambió en octubre de 2022 («We've had a little makeover!») [R], y **conservó la tarjeta coral** [R].
- **Vanguardia**: 16 millones de clientes y 4,9 con 359 mil calificaciones en la tienda británica [V ficha]; más de 10 millones de descargas en Play [V].
- **¿Le sirve?** Sí, la idea [I]: dibujo de una mano reconocible, con luz, para explicar y festejar. Es lo que Homecoming ya hace con ChatGPT y la paleta fija.
- **Dura o moda**: dura (la ilustración de autor); la luz con destellos es más de época [I].

### 2.2 Nubank (Brasil, banco) — del dibujito a lo sobrio

- **Estilo** [R]: «NuIS 3.0». Pasó de «cartoonish» a «sleek», para transmitir «trust and solidity». Idea central: «Transparency matters» (juega con «nu», que es nuevo y desnudo).
- **Dónde** [R]: una biblioteca de más de 150 ilustraciones «tailored to Nubank's various app messages», animadas con Rive. Versiones distintas para clientes de todos los días, empresas y premium. Seis meses de trabajo con illo (Italia) y Polar (Brasil).
- **Cuánto ocupa y con los números**: no lo pude ver [NV].
- **Claro y oscuro**: las 8 capturas de la tienda son claras (lila #D2A5FF y grises) [V dato]. Oscuro adentro: [NV].
- **¿Envejeció?** Sí, y lo cambiaron: el dibujo «cartoon» no calzaba con un banco grande [R]. El año exacto no lo confirmé (entre 2023 y 2025) [NV].
- **Vanguardia**: más de 100 millones de descargas en Play [V]; 4,8 con 1,65 millones de calificaciones en Brasil [V].
- **¿Le sirve?** Sí, como aviso [I]: cuanto más plata toca la app, más sobrio el dibujo. Los stickers pueden jugar; el arte de las pantallas de plata, menos.
- **Dura o moda**: dura (sistema con reglas y biblioteca); la animación con Rive es técnica, no estilo.

### 2.3 Lemonade (EE. UU., seguros) — línea negra y un solo color

- **Estilo** [R]: dibujos de línea negra hechos a mano, con un rosado fuerte (#FF0083) y gris. «Only using grey, pink, and white».
- **Dónde**: publicidad y app [R]. Sus 8 capturas de la tienda tienen fondo blanco #FFFFFF [V dato].
- **Con los números**: no lo pude ver [NV]. Su ficha vende con cifras: «90 secs to get a policy», «paid in 3 secs» [V].
- **Tono**: hasta las notas de versión bromean («Good things come in twos») [V].
- **¿Envejeció?** No encontré rediseño de estilo [NV]. La empresa es de abril de 2015 [W, lo confirmó el escéptico]; si el estilo es el mismo desde el principio, lleva unos 10 años [I].
- **Vanguardia**: hoy la ficha de EE. UU. no muestra calificaciones («This app hasn't received enough ratings or reviews to display an overview») [V, 6 oct; lo confirmó el escéptico]; más de 1 millón de descargas en Play [V].
- **¿Le sirve?** Mucho, como modelo de sistema [I]: línea de tinta + paleta corta + un acento. **Es casi la receta del arte de Homecoming** (tinta #252B3A, índigo, albaricoque). Funciona y es barato de ampliar.
- **Dura o moda**: dura.

### 2.4 Cleo (Reino Unido y EE. UU., «coach» de plata con IA) — personalidad con chiste, rebrand 2025

- **Estilo** [R]: rebrand de 2025. Dejó el azul («75% of fintech brands lean blue») por un café oscuro («cocoa», «trust, without the coldness»). Ilustraciones «quirky, funny, and ironic», hechas «handmade rather than polished or geometrical». La identidad se armó con herramientas de IA (Midjourney, Runway, Claude, Kling).
- **Dónde**: la personalidad vive sobre todo en el chat: «roast me», y Cleo te manda «just the right GIF to tease you» [V nota de Apple]. Ilustraciones dentro de la app: [NV].
- **Claro y oscuro**: 5 de 9 capturas oscuras, casi negras (#0E0605), y una albaricoque #F1B48A [V dato]. **Ese albaricoque es casi el `--apricot` de Homecoming (#F1B38C)** [V token · I comparación].
- **¿Envejeció?** Cambió en 2025 para dejar de ser «a scrappy app with big opinions» [R].
- **Vanguardia**: 4,7 con 264 mil calificaciones; «8+ million users» [V ficha]; más de 5 millones en Play [V].
- **¿Le sirve?** El color cálido, sí. **El chiste de burla, no** [I]: a alguien endeudado, «roast me» le puede caer como vergüenza. Y su negocio de hoy son adelantos de efectivo de hasta $250 [V ficha]: lo simpático envuelve un crédito.
- **Dura o moda**: identidad hecha con IA, moda de 2025 [I]; el café como color de fintech, un solo ejemplo, no alcanza para llamarlo moda [I]. La personalidad con voz propia dura.

### 2.5 Dave (EE. UU., adelantos de salario) — mascota que habla en las notas

- **Estilo**: su mascota es un oso con anteojos [W]. Cómo se ve dentro de la app: [NV].
- **Dónde** [V]: el oso escribe las notas de versión: «Bears love nature and that usually includes bugs. Not me though.»
- **Claro y oscuro**: 4 de 9 capturas oscuras (verde #034F1D) y el resto claro [V dato].
- **¿Envejeció?** La empresa es de 2017 [W]; desde cuándo está el oso y si cambió, no lo sé [NV].
- **Vanguardia**: 4,8 con 914 mil calificaciones [V]; más de 10 millones en Play [V].
- **¿Le sirve?** A medias [I]. Una mascota que habla cuesta poco y da calor. Pero Dave cobra por adelantos (cargo de «the greater of $5 or 5%») [V ficha]: oso tierno sobre un cargo es justo la crítica a Corporate Memphis [W]. Homecoming no vende crédito; el riesgo es menor, pero la regla queda: **el dibujo nunca para suavizar una mala noticia de plata**.
- **Dura o moda**: dura (mascota con voz); el peligro es el uso, no el estilo.

### 2.6 Copilot Money (EE. UU., presupuesto) — el contraejemplo: premiada sin ilustración

- **Estilo**: sin ilustraciones; emojis por categoría, logos y gráficos (D3) [V/R en D3].
- **Claro y oscuro**: 7 de 8 capturas oscuras, azul noche #041C40 [V dato].
- **Vanguardia**: finalista del ADA 2024 (Innovation) y Editors' Choice [V]; 4,8 con 30 mil calificaciones [V].
- **¿Le sirve?** Como recordatorio [I]: **la ilustración no es lo que hace «de vanguardia» a una app de plata.** Es una decisión de identidad. Homecoming la tomó por su público, no por moda.

### 2.7 Duolingo (educación) — formas simples, personajes que actúan

- **Estilo** [R]: desde 2019 (Johnson Banks), todo se arma con pocas formas básicas (rectángulos redondeados, círculos, triángulos), bordes redondos, nada en punta, «as few shapes as necessary». Duo es un muñeco armado con esas piezas, para animarlo.
- **Dónde** [V Apple]: en la ruta, en las lecciones (personajes que hablan) y al acertar: «Their subtle animations when people get something right are a reward in themselves». Hay un equipo que escribe las historias para que los personajes «don't contradict each other».
- **Cuánto ocupa**: grande dentro de las lecciones [NV].
- **Claro y oscuro**: las 8 capturas de la tienda son blancas (#FDFDFD) [V dato]. Oscuro adentro: [NV].
- **¿Envejeció?** Cambió en 2019 (logo y sistema) [W/R] y en 2022–2023 (ruta y personajes animados) [V Apple]. Duo se volvió meme «stalking» a la gente por las notificaciones [W]. En 2025, su anuncio de «AI-first» fue «received poorly» [W].
- **Vanguardia**: ganadora ADA 2023 en Delight and Fun y finalista en Social Impact [V]; 5,49 millones de calificaciones [V]; más de 500 millones de descargas [V]; 130 millones de usuarios al mes (2025) [W].
- **¿Le sirve?** Sí, el sistema de formas y que el personaje festeje en el momento [I]. No la presión de la racha (barrido 1 y 2026-09-28/3-enganche.md ya lo dicen).
- **Dura o moda**: dura.

### 2.8 Headspace (salud mental) — el punto naranja que aprendió a sentir

- **Estilo**: Apple premió su «recognizable, comfortable illustration style» (ADA 2023) [V]. El punto naranja del logo se vuelve cara [R] (`van-ilustracion-1.jpg`).
- **Dónde** [V Apple]: «Headspace's illustration style and color scheme are part of the app's mission to feel warm and friendly». «The root of our success from the very beginning was creating a warm feel and brand».
- **¿Envejeció?** Lo actualizaron en 2023–2024 con Italic Studio [R]: caras con «a range of emotions beyond a smile… stress, sadness, contentment», letra propia y una paleta de apoyo que «prioritizes accessibility». Se buscó una imagen «more professional», porque ahora ofrece terapia [R]. **El naranja siguió mandando** [R].
- **Claro y oscuro**: 8 de 10 capturas claras (naranja #FF7100, amarillo #FFE14F) y 2 oscuras (morado #5430A5, azul #0336C4) [V dato]; lo oscuro parece ser lo del sueño [I].
- **Vanguardia**: ganadora ADA 2023 en Social Impact [V]; 974 mil calificaciones [V]; «more than 100 million people» [V que lo dicen].
- **¿Le sirve?** Mucho [I]: el compañero no tiene que sonreír siempre. Con deudas, una cara tranquila o pensativa puede acompañar mejor que una feliz. Hay que probarlo.
- **Dura o moda**: dura.

### 2.9 Finch (autocuidado) — un pajarito que crece si te cuidás

- **Estilo**: pastel y suave [R]. 7 de las 8 capturas son del mismo celeste (#9DDCFF o #9EDDFF) y la primera es más clara (#CBECFD) [V dato].
- **Dónde** [V ficha]: todo gira alrededor de la mascota. En la mañana, una pregunta de ánimo le da energía para salir a explorar; en la noche vuelve «to share stories with you». La gente decora el cuarto del pajarito [V: evento de la ficha, oct 2026, «new wearables and decorations»; lo confirmó el escéptico].
- **Cuánto ocupa**: la mascota es la pantalla principal [V ficha · NV medida].
- **Accesibilidad**: «The developer has not yet indicated…» [V]. Pesa 536,5 MB [V].
- **Vanguardia**: 4,9 con 759.940 calificaciones y Editors' Choice [V]; más de 10 millones en Play [V].
- **¿Le sirve?** La parte de **crecer con lo que hacés**, sí: el tarrito ya es eso [I]. Lo de cuidar a un personaje que «sufre» si no entrás, no: es culpa [I, NV si Finch lo hace].
- **Dura o moda**: la mascota que crece dura (Tamagotchi, 1996 [W, lo confirmó el escéptico]); el pastel es más de época [I].

### 2.10 Airbnb (viajes) — del plano al 3D de plastilina (2025)

- **Estilo** [R]: en el rediseño de mayo de 2025, íconos 3D animados, con textura de plastilina, perspectiva de 30°, colores pastel y sombra suave, en un formato propio de video con fondo transparente («Lava»).
- **Dónde**: en los íconos y la navegación de categorías [R]. La ficha dice «Our redesigned app…» [V].
- **Claro y oscuro**: 6 de 7 capturas con fondo #F6EFE7 [V dato], **casi el papel de Homecoming (#F6F1E7)**.
- **¿Envejeció?** Es lo más nuevo. La prensa de diseño ya cuenta que la gente lo recrea «with ChatGPT prompts» [R].
- **Vanguardia**: 4,8 con 703 mil calificaciones y Editors' Choice [V]; más de 100 millones en Play [V].
- **¿Le sirve?** No el 3D [I]. Choca con la regla 8 (el arte lo genera el modelo, pero en el lenguaje de línea de Homecoming), pesa más y es lo que hoy todos copian. Sí sirve una idea: **objetos con volumen y algo de juego en los íconos de categoría**, si algún día se hacen, en la línea propia.
- **Dura o moda**: moda de 2025–2026.

### Cortos (sin ficha completa)

- **Notion**: dibujos de línea negra sobre blanco, hechos a mano [NV, de memoria; no lo pude abrir]. Sus 7 capturas son blancas [V dato]. Si es así, la línea en blanco y negro pasa a oscuro casi sola [I].
- **Calm**: paisajes de foto y video, no dibujos [NV, de memoria]. Sus 6 capturas son cielos azules (#2584DB a #7CC5F8) [V dato]. «Downloaded by 180 million people» y «Apple App of the Year» [V ficha]. Calma sin personajes: otro camino válido [I].

---

## 3. Las que no pude ver bien

Sin búsquedas disponibles y con los sitios bloqueados, solo tengo la ficha [V] y el color de las capturas [V dato] (de Cash App, también lo que trae el barrido 5 [R]):

| App | Lo que sé | Capturas |
|---|---|---|
| Cash App | 4,8 con 8,7 millones de calificaciones; tarjeta «Customizable: Make it personal»; Editors' Choice [V]; sistema 3D «Evergreen» con BUCK, 2023–2024 [R, barrido 5] | 4 de 10 oscuras; verde #00E012 |
| Chime | 4,8 con 1,6 millones [V] | 4 de 8 oscuras; verde #0C422A |
| Qapital | 4,8 con 86 mil; ficha habla de «behavioral economics» [V]; PC Magazine 2015 alabó su «lovely design» [W] | 3 de 10 oscuras; verde y menta |
| Oportun (antes Digit) | 4,7 con 289 mil; «Never money alone™» [V] | 3 de 10 oscuras |
| Plum | 4,7 con 71 mil (Reino Unido) [V] | 3 de 8 oscuras; morado y amarillo |
| Emma | 4,7 con 27 mil (Reino Unido) [V] | 8 de 10 oscuras; morado #150F29 |
| Step | 4,7 con 82 mil; «Trusted by over 7 million users» [V] | 8 de 9 oscuras; negro y rosado |
| Greenlight | 4,8 con 490 mil [V] | 6 de 8 oscuras |
| Daylight | No pude verificar nada [NV]. No la uso. | — |
| **Yotta** | Ver abajo | 5 de 5 oscuras |

**Yotta, la lección más dura** [W salvo que se diga]: nació en 2019–2020 como ahorro con premios, una identidad de «banking, but fun» [R título viejo de la ficha]. En mayo de 2024, por la caída de Synapse (la empresa de la que dependía, que entró en quiebra ese año), sus clientes perdieron acceso a la plata; en junio eran 85 mil, con $112 millones. En noviembre de 2024 le ofrecieron a 13.725 personas $11,8 millones de $64,9 millones depositados. En mayo de 2026 el regulador de California la multó por decir que las cuentas tenían seguro FDIC cuando no. Hoy la ficha se llama «Yotta: Play and Win.» y está en la categoría Juegos [V]. **Lo divertido no protegió a nadie** [I]. La caída vino de Synapse, no del estilo; lo que sí toca a la ilustración es que después se pasó a juegos tipo casino [W]. Para Homecoming: la calidez tiene que ir con honestidad dicha en palabras simples, nunca en vez de ella.

**Dato de conjunto** [V dato · I lectura]: en las 15 de plata, 66 de 128 capturas (52 %) son oscuras, y 7 de 15 usan mayoría oscura. En las 6 vecinas con ilustración o calma (Finch, Headspace, Duolingo, Calm, Airbnb, Notion), 2 de 46 (4 %). **Las de plata se reparten mitad y mitad (8 de 15 con mayoría clara); las cálidas, casi todas de día.** Ojo: es el color que calcula la tienda para la captura, que puede venir del marco publicitario y no de la app.

---

## 4. Tabla: dónde y cuánto

| App | Estilo | Bienvenida | Vacíos y avisos | Logros y festejos | Encima del número | Noche |
|---|---|---|---|---|---|---|
| Monzo | autora, luz cálida | ? | sí [R] | sí [R] | ? | capturas oscuras |
| Nubank | sobrio, animado | ? | sí, «app messages» [R] | ? | ? | ? |
| Lemonade | línea negra + rosado | ? | ? | ? | ? | ? |
| Cleo | a mano, irónico; GIFs | ? | chat [V] | ? | ? | capturas oscuras |
| Dave | mascota oso | ? | ? | ? | ? | ? |
| Copilot | sin ilustración | — | — | — | — | capturas oscuras |
| Duolingo | formas simples, personajes | sí [NV] | ? | sí [V] | no aplica | ? |
| Headspace | punto con caras | ? | ? | ? | ? | sueño en oscuro [I] |
| Finch | mascota pastel | sí [NV] | — | sí [V ficha] | la mascota es la pantalla | ? |
| Airbnb | 3D plastilina | — | — | — | íconos | ? |
| **Homecoming v7.55** | línea tinta + plano, casa tica | casa ≈18 % de la pantalla | dibujo 88×66 por tarjeta | stickers 84 px [NV en v7.55]; al tocar, hasta 320 px en pantalla (archivo de 960 px) | dibujo chico al lado (≈1 % en Hoy) | noche convertida, revisada |
| **Maqueta E3** | igual | igual | igual | igual | **dibujo detrás del número (≈20 % en Hoy)** | la más bonita de las maquetas [I] |

«?» = no lo pude ver. Las medidas de Homecoming son a ojo sobre capturas de 390 × 844: la ventana de Hoy ≈80 × 54 px; la de E3 ≈350 × 185 px; la casa de la bienvenida ≈330 × 175 px; el tarrito de Progreso ≈180 × 265 px (≈15 %) [I].

---

## 5. Vanguardia que dura y moda de este año

### Dura (3 años o más y sigue)

| Patrón | Quién | ¿Le sirve a Homecoming? [I] |
|---|---|---|
| **Paleta corta + línea + un acento** | Lemonade (empresa de abril de 2015 [W, lo confirmó el escéptico]; el estilo, [R]). Headspace y Monzo no entran: no vi sus dibujos | Sí. Ya es la regla del arte (6 colores, tinta #252B3A) |
| **Un ancla que no cambia** aunque cambie el estilo | Monzo (coral), Headspace (punto naranja), Duolingo (Duo) | Sí: la casa, la puerta del logo y el tarrito |
| **Sistema escrito** (formas, biblioteca, quién vigila) | Duolingo (formas y equipo de historias), Nubank (150+ con reglas) | Sí. Hoy está repartido entre 6c, 6i y los prompts |
| **Dibujo para explicar y festejar, no para decorar** | Monzo, Nubank [R]; NN/g: «users ignore purely decorative images» [V; estudio de fotos de 2010, llevarlo a dibujos es I] | Sí. Una ilustración que no dice nada se vuelve invisible |
| **Personaje con más de una emoción** | Gentler Streak (Yorhart; ganadora ADA 2024 [V], barrido 1), Harvee (finalista ADA 2026 [V, lo confirmó el escéptico]), Duolingo (Duo «of many moods») [V], Headspace 2024 [R] | Sí, con cuidado: nunca triste por culpa de la persona |
| **Algo que crece con lo que hacés** | Finch, Duolingo | Sí. Es el tarrito |
| **Noche hecha aparte** | Apple: «On a dark background, the same illustration has poor contrast and many details are lost» → hacer otra versión [V] | Ya se hace (noche convertida y revisada) |
| **Voz propia en lo chiquito** | Dave (notas del oso), Lemonade, Duolingo, Monzo [V notas] | Sí, en frases cortas; ya hay 56 que rotan |

### Moda (o sin fecha clara)

| Moda | Quién | ¿Le sirve? [I] |
|---|---|---|
| 3D de plastilina, isométrico, pastel | Airbnb 2025 [R] | No. Se copia con un prompt; pesa; choca con el lenguaje de línea |
| Identidad hecha con IA | Cleo 2025 [R] | Con cuidado (ver regla 9) |
| Café/marrón como «anti-azul» de fintech | Cleo 2025 [R]; un solo ejemplo, no alcanza para llamarlo moda [I] | Ya tenemos cálidos; no hace falta seguirla |
| Humor de burla («roast») | Cleo [V]; ya estaba en enero 2024 (lo confirmó el escéptico), no sé desde cuándo [NV] | No, para este público |
| Capturas oscuras «premium» | 7 de 15 de plata [V dato]; no comparé con años anteriores [I] | No hace falta: Homecoming funciona de día y de noche |
| Corporate Memphis (auge 2017–2022) | Facebook, Slack, fintechs [W] | **Pasó de moda** (en 2023 ya era parodia [W], aunque startups lo siguen usando [W]). Es el ejemplo de lo que no hay que hacer |

### Lo que premia Apple en 2025 y 2026 (lo confirmó el escéptico)

Estas páginas no las leí yo: las abrió el escéptico en la página oficial de hoy («Apple Design Awards - 2026 winners and finalists») [V, lo confirmó el escéptico]. Ya estaban en `vanguardia/1-apple-premios.md`. Para ilustración e identidad:

- **grug** (Países Bajos), ganadora Delight and Fun 2026: «scribbled design», «hand-drawn status bar»; en su ficha, «no login. no cloud. no follow.» Dibujo a mano como identidad entera.
- **Katha Room** (India), finalista Social Impact 2026: «a UI drawn from the Gond art form», «commitment to cultural representation». Es el hueco de D3 («nadie cuenta una historia con dibujos de su país»), premiado.
- **Harvee** (Reino Unido), finalista Social Impact 2026: «a friendly little guy who sits at the center of the experience and serves as an avatar». Personaje que muestra tu estado.
- **Tide Guide**, ganadora Visuals and Graphics 2026: «The app's palette is even designed to match the color of the sky throughout the day». Color que cambia con la hora; Homecoming ya tiene día y noche.
- **Vocabulary**, finalista Visuals and Graphics 2025: «charming, consistent illustrations that create a clean visual style and rhythm».
- **CapWords**, ganadora Delight and Fun 2025: convierte objetos en «interactive stickers». Toca a los stickers.

Juntas apuntan a algo distinto de la «moda» de prensa de arriba: dibujo a mano, arte local y personajes que muestran tu estado [I del escéptico]. Eso le da más razón a Homecoming, no menos.

---

## 6. Qué dice esto para E3 («arte adelante») y para los stickers

### E3

- **Lo que dicen las de plata con dibujo**: el arte va en mensajes y momentos (Monzo, Nubank) [R]. **Lo que dice Apple**: la marca cede ante el contenido; la bienvenida es un lugar posible para ella («you might consider») [V]. **Donde el arte manda siempre**, el personaje es el producto (Finch, Duolingo) [V fichas]. Homecoming es un plan con números y un compañero, no un juego. Por eso E3 en Hoy es más Finch que Monzo [I].
- **E3 de noche es lo más «Homecoming» que salió** (E-direcciones). Lo que se ve en las referencias lo apoya: dibujo propio, cálido y con noche aparte es lo que dura [I].
- **Idea para proponer en el spec** [I, decide Wilmer]: **el arte ocupa el espacio que lo urgente no usa.** Cuando hay un pago pendiente, Hoy como v7.55 o E1 (número y «Ya pagué» primero, dibujo chico). Cuando «Todo lo de este mes está pagado», la tarjeta de E3 a todo el ancho. Así nunca tapa la acción, y el dibujo grande se vuelve un premio.
- **Para la prueba con 5 personas**: medir tareas, no «¿le gusta?». NN/g: «Users are more tolerant of minor usability issues when they find an interface visually appealing» y una prueba puede salir bien solo porque es bonita [V].

### Cuánto arte es demasiado (umbrales para probar, no hechos) [I]

1. **Pantallas de todos los días** (Hoy, Deudas, Tu plata): **un dibujo** visible sin bajar, **≤ ~20 %** de la pantalla. Hoy v7.55 está en ≈1 % y E3 en ≈20 %: E3 ya toca el techo.
2. **Nunca empuja la acción**: «Ya pagué» se ve sin bajar a 320 × 568. E3 lo rompe (E-direcciones).
3. **Si el texto necesita velo para leerse sobre el dibujo, el dibujo no se hizo para eso.** Se pide con el 40 % de abajo tranquilo (ya está en el prompt de E3).
4. **Listas y formularios: sin arte.** Mandan nombres y montos.
5. **Momentos** (bienvenida, revelación de horas, deuda pagada, tarrito lleno, sticker nuevo): el arte puede ser lo principal (40–70 %), unos segundos, con salida clara.
6. **Vacíos**: dibujo chico + una frase + un botón. NN/g: «Do not default to totally empty states» y dar «direct pathways» [V].
7. **El mismo dibujo en todas las tarjetas deja de verse** [I]. NN/g no lo dice; dice que la gente ignora las fotos decorativas y las de «generic people» (estudio de fotos, 2010) [V]. Ya lo cuida 6c: ninguna escena repite objetos.
8. **Peso**: cada dibujo suma a un `index.html` de ~5,3 MB [V ESTADO]. Finch pesa 536 MB, pero es nativa [V]; una PWA no se puede dar ese lujo [I].

### Reglas para que el arte y los stickers no pasen de moda [I]

1. **Dibujar el mundo propio, no la tendencia.** Objetos de una casa tica (reloj de arena, cojines, calendario, la casa, el tarrito). Nada de 3D de plastilina (Airbnb 2025), isométrico ni figuras de brazos largos (Corporate Memphis).
2. **Sin personas genéricas.** El prompt de Astra ya dice «no faces». Monzo y Nubank huyeron de la «generic people» [R]. Si algún día hay personas, de acá y pocas.
3. **Paleta cerrada y línea de tinta**, como Lemonade [R]. Los 6 colores no se tocan.
4. **Un ancla que nunca cambia**: la casa, la puerta del logo, el tarrito. Si el estilo se actualiza, el ancla se queda (Monzo, Headspace).
5. **Una guía de arte corta en un solo lugar**: grosor de línea, formas, encuadre 60/40, qué no se repite, cómo se hace la noche, quién aprueba. Hoy está repartida (6c, 6i, prompts). Duolingo y Nubank lo hacen así [R]. Propuesta para el spec; decide Wilmer.
6. **El compañero puede tener más de una cara**, nunca triste por culpa de la persona (Headspace 2024 [R]; regla de rachas del spec). Probar con 5 personas antes.
7. **Premiar lo hecho, no castigar lo que falta.** Ningún sticker por «perder» algo.
8. **El dibujo nunca para suavizar una mala noticia de plata** (Dave, Cleo; la crítica a Corporate Memphis [W]). Las malas noticias van en palabras claras.
9. **Arte de modelo de imagen, curado como de autor.** Cleo armó su identidad con IA [R]; a Duolingo le fue mal al anunciarse «AI-first» [W]. Homecoming genera con ChatGPT/Astra (regla 8): la defensa es que todo se vea del mismo set, que Wilmer apruebe cada pieza y no decir que es hecho a mano.
10. **Stickers: chicos en el álbum (84 px), grandes solo al ganarlos o al tocarlos.** Un sticker es un objeto físico que la gente usa hace décadas [I]; lo que lo fecha es el render, no la idea.
11. **No rediseñar seguido.** Las quejas de Monzo y YNAB por cambiar las cosas de lugar ya están en D3. Un cambio de estilo grande cada varios años, no cada versión [I].
12. **La paleta no es lo que distingue.** El papel y el albaricoque ya los usan Airbnb y Cleo [V dato]. Lo propio son los dibujos de acá. (No propongo cambiar tokens: eso pide tu aprobación.)

---

## Fuentes evaluadas

| # | Fuente | Quién la publica | Sesgo o interés | ¿Primaria? | ¿La abrí? |
|---|---|---|---|---|---|
| 1 | Fichas de la App Store de 21 apps (Finch id1528595748, Headspace id493145008, Duolingo id570060128, Calm id571800810, Airbnb id401626263, Notion id1232780281, Cash App id711923939, Monzo gb id1052238659, Copilot id1447330651, Chime id836215269, Lemonade id1055653645, Cleo id1447274646, Nubank br id814456780, Dave id1193801909, Greenlight id1049340702, Yotta id1497647778, Qapital id969977669, Plum gb id1456139507, Emma gb id1270062373, Step id1438006983, Oportun id1011935076) | Cada empresa (texto) y Apple (calificaciones, Editors' Choice, color de capturas) | Texto de venta; las calificaciones las cuenta Apple | Sí | Sí, con curl [V] |
| 2 | Color de fondo de las capturas (JSON de la ficha) | Apple, calculado | No es la pantalla; puede venir del marco publicitario | Sí (dato) | Sí [V dato · I lectura] |
| 3 | Google Play, 13 fichas (descargas) | Google | Rangos («10M+»), no cifras | Sí | Sí [V] |
| 4 | developer.apple.com «Behind the Design: Duolingo» y «Headspace» (5 jun 2023) | Apple | Promoción de Apple y del equipo; sin críticas | Sí (citas del equipo) | Sí [V] |
| 5 | developer.apple.com/design/awards/2023, 2024, 2025 y la actual de 2026 (`/design/awards/`) | Apple | Premia a quien usa sus tecnologías (barrido 1) | Sí | 2023 y 2024, sí [V]; 2025 y 2026, las abrió el escéptico [V] |
| 6 | Guía de diseño de Apple: «Branding» (cambio del 9 sep 2026) y «Dark Mode» (JSON) | Apple | Normas de su plataforma | Sí | Sí [V] |
| 7 | Notas editoriales de la App Store: Cleo id1490613719, Duolingo id1605587215, Headspace id1441848937, Qapital id1491970650 | Editores de Apple | Elogio editorial | Sí (de Apple) | Sí [V] |
| 8 | NN/g: «Photos as Web Content» (2010, revisado 2026), «The Aesthetic-Usability Effect» (2024), «Designing Empty States» (2021) | Nielsen Norman Group | Consultora que vende cursos; investigación propia | Sí | Sí, con WebFetch (resumen de un modelo con citas textuales) [V con salvedad] |
| 9 | Wikipedia: Corporate Memphis (artículo bueno), Duolingo, Dave (marcado «Promotional»), Yotta Technologies, Synapse, Qapital, Flat design, Airbnb, Mailchimp; Lemonade y Tamagotchi | Voluntarios | Secundaria; Dave tiene aviso de texto promocional | No | Sí, entera [W]; Lemonade y Tamagotchi, lo confirmó el escéptico [W] |
| 10 | Monzo, «We've had a little makeover!» (17 oct 2022); It's Nice That y Creative Review sobre Ragged Edge | Monzo y prensa de diseño | La empresa habla bien de sí; la prensa repite | Monzo sí, prensa no | No: solo resumen [R] |
| 11 | Polar, illo, Behance (Luísa Videira) sobre NuIS 3.0 | Estudios que hicieron el trabajo | Portafolio: venden su trabajo | Sí, de los autores | No: solo resumen [R] |
| 12 | Blog de Cleo «What does the future look like?» | Cleo | Anuncio propio | Sí | No: solo resumen [R] |
| 13 | AdExchanger, blog de Lemonade, uxdesign.cc sobre el estilo de Lemonade | Prensa y la empresa | Mezcla | Parcial | No: solo resumen [R] |
| 14 | It's Nice That, PRINT, Design Compass sobre Headspace 2023–2024 | Prensa de diseño | Repiten el anuncio | No | No: solo resumen [R] |
| 15 | Creative Review, Design Week, Johnson Banks sobre Duolingo 2019 | Prensa y el estudio | El estudio vende su trabajo | Johnson Banks sí | No: solo resumen [R] |
| 16 | Medium, Overmatter, LinkedIn sobre el formato «Lava» de Airbnb (2025) | Diseñadores independientes | Opinión y entusiasmo de redes | No | No: solo resumen [R] |
| 17 | Pratt (crítica de diseño), Paste, Lemon8 sobre Finch | Estudiantes, prensa, usuarias | Opiniones sueltas | No | No: solo resumen [R] |
| 18 | AWN, dev.to, blog de Duolingo sobre Rive y visemas | Prensa de animación, blog técnico, la empresa | Mezcla | Parcial | No: solo resumen [R] |
| 19 | Capturas de la copia v7.55 y de E3 (`imagenes/`) | Este proyecto | Las hizo otro agente; medí a ojo | Sí | Sí [V capturas · I medidas] |

## Hosts bloqueados

Con curl (el proxy rechaza la conexión) y, donde lo probé, con WebFetch (EGRESS_BLOCKED):
- **Apps**: `cash.app`, `www.lemonade.com` (también WebFetch), `monzo.com`, `copilot.money`, `dave.com`, `www.chime.com`, `www.qapital.com`, `oportun.com`, `www.meetcleo.com`, `web.meetcleo.com`, `withplum.com`, `emma-app.com`, `www.withyotta.com`, `www.jointdaylight.com`, `step.com`, `greenlight.com`, `finchcare.com`, `design.duolingo.com` (también WebFetch), `blog.duolingo.com`, `www.calm.com`, `airbnb.design` (también WebFetch), `news.airbnb.com`, `www.notion.com`.
- **Estudios y prensa de diseño**: `www.johnsonbanks.co.uk`, `www.creativereview.co.uk`, `www.designweek.co.uk`, `www.itsnicethat.com`, `www.creativeboom.com`, `www.underconsideration.com`, `www.printmag.com`, `designcompass.org`, `www.kimp.io`, `eyeondesign.aiga.org`, `www.overmatter.design`, `www.flarup.email`, `brandingstyleguides.com`, `www.branding.news`, `ixd.prattsi.org`, `www.pastemagazine.com`, `art4d.com`, `michelerosenthal.com`, `tldr.tech`, `www.evernote.design`, `www.wearedawn.co.uk`, `www.canny-creative.com`, `illo.tv`, `luisavideira.com`, `1stave.design`, `raggededge.com`, `www.adexchanger.com`, `laurenrowe.co.uk`, `www.izzoul.com`, `lauraholmesmccarthy.com`, `www.designinsiderlive.com`, `liztran.fyi`, `www.karenyoojin.com`, `www.buck.co`, `www.wearecollins.com`, `www.pentagram.com`.
- **Galerías y redes**: `dribbble.com`, `www.behance.net`, `medium.com`, `uxdesign.cc`, `www.figma.com`, `mobbin.com`, `screensdesign.com`, `pageflows.com`, `lottiefiles.com`, `rive.app`, `www.youtube.com`, `www.reddit.com`, `www.producthunt.com`.
- **Premios**: `www.red-dot.org`, `ifdesign.com`, `www.webbyawards.com`, `www.ux-design-awards.com`, `www.awwwards.com`, `www.dandad.org`.
- **Imágenes y archivos**: `devimages-cdn.apple.com` (imágenes de «Behind the Design»), `play-lh.googleusercontent.com` (imágenes de Play), `commons.wikimedia.org`, `upload.wikimedia.org`, `web.archive.org`, `archive.org`.
- **Apple, API**: `itunes.apple.com` (búsqueda y lookup), `rss.applemarketingtools.com`, `tools.applemediaservices.com`.
- **Otros**: `www.nngroup.com` con curl (WebFetch sí entra), `material.io`, `m3.material.io`, `www.wired.com`, `www.theverge.com`, `techcrunch.com`, `www.nytimes.com`, `www.smashingmagazine.com`, `www.sec.gov`, `investor.lemonade.com`, `ir.duolingo.com`, `investors.oportun.com`.
- No es bloqueo: el buscador del entorno llegó a su tope de 200 búsquedas por sesión.

## Lo que no sé

- **Cómo se ven por dentro** estas apps: cuánto ocupa el dibujo, dónde va el número, si tienen oscuro. No vi una sola captura. Casi todo el «dónde» y el «cuánto» de la tabla es «?».
- Las fechas exactas de NuIS 3.0 (Nubank) y del rebrand de Cleo (2025 sale del resumen).
- Si Lemonade cambió de estilo alguna vez, y desde cuándo usa la línea negra.
- Si el oso de Dave o el pajarito de Finch aparecen tristes cuando no usás la app.
- Chime, Qapital, Oportun, Plum, Emma, Daylight, Step y Greenlight: estilo de ilustración, nada; de Cash App, solo el 3D «Evergreen» del barrido 5 [R]. Daylight: ni si sigue existiendo.
- Notion y Calm: lo digo de memoria [NV].
- Si estas reglas le sirven a gente sin educación financiera en Costa Rica. Los ejemplos son de EE. UU., Reino Unido y Brasil.
- Si «el arte ocupa el espacio que lo urgente no usa» se entiende o confunde (que Hoy cambie de cara según el mes). Hay que probarlo.
- Los umbrales (≤ 20 %, 40–70 % en momentos) son míos, no de una investigación. Sirven para empezar la prueba.
- No comprobé nada en iPhone.

## Cómo llegué aquí

- **Supuestos**: que el color de fondo que Apple da por captura dice algo de la estética (clara u oscura) de cada app; es un dato real, pero de las imágenes de la tienda, no de la app. Que lo que cuentan los estudios en sus portafolios (Nubank, Monzo) es cierto en la app de hoy. Que las 10 que elegí representan bien a las de plata con identidad cálida; elegí las que tenían datos, no necesariamente las mejores.
- **Lo que pesé más**: lo que se repite en varias (paleta corta, ancla, dibujo para explicar), lo que dicen las empresas con sus palabras en fuentes que pude abrir (Apple, fichas), y un caso que salió mal y está documentado (Corporate Memphis, Yotta; Yotta cayó por Synapse, no por el estilo).
- **Dudas**: casi todo lo del estilo es [R]. Si una sola fuente de prensa se equivocó, se repite en los resúmenes. El dato de que Cleo y Airbnb usan casi los mismos colores que Homecoming es exacto como dato, pero puede ser casualidad del marco publicitario.
- **Sesgos**:
  - Busqué lo que respalda el camino de Homecoming (arte propio, línea, paleta fija). Lo que no calza (que Copilot ganó sin dibujos, que la mitad de las capturas de las de plata son oscuras) lo dejé dicho.
  - Me gustan la línea y lo plano, y desconfío de lo de moda; eso pudo hacerme más duro con el 3D de Airbnb de lo que la evidencia sostiene.
  - Quedar bien con vos: E3 de noche te gustó y a mí también. Por eso puse el techo del 20 % y la regla de no empujar «Ya pagué», que E3 rompe.
  - Que se acabara el buscador sesgó la muestra hacia las apps que busqué primero (Monzo, Nubank, Cleo, Headspace, Duolingo, Airbnb, Lemonade, Finch).
  - No leí los ADA 2025 ni 2026 (lo señaló el escéptico): por eso la «moda de este año» salió solo de resúmenes de prensa.
- **No copié** textos ni imágenes a Homecoming. Las citas en inglés son cortas, textuales y con fuente. La única imagen nueva es un ícono de 300 px de una página de Apple que responde. No toqué `app/`, `pruebas/`, `servidor/` ni el spec; no hice git.
