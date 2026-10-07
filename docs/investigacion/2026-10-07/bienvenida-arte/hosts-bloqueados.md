# Hosts bloqueados en el research de la bienvenida y el arte (7 oct 2026)

Lista única de los 8 informes finales (F1 a F8) y de sus 8 escépticos. **No se rodeó ningún bloqueo.** Cada host se probó una sola vez con `curl -sS -o /dev/null -m 15 -w '%{http_code}' https://HOST/`. Formato y criterio: `docs/investigacion/2026-10-05/finerd/hosts-bloqueados.md`.

**Prueba:** 7 oct 2026, de 18:50:42 a 18:50:53 UTC (los 360 hosts). Aparte, a las 18:54 UTC, `www.nacion.com` y `www.teletica.com` (no estaban en las tablas; se probaron porque la decisión nombra a La Nación y Teletica): los dos dieron 200.

> **Nota del 7 oct, 20:47 y 20:52 UTC: Wilmer abrió una tanda de hosts y siete verificadores los leyeron** (`verificacion/VA` a `VG`). Lo que sigue manda sobre las tablas de abajo, que son de las 18:50 UTC. Las tablas no se reescribieron; las filas afectadas llevan una marca «[7 oct]».
>
> - **Respondieron** (se leyeron con `curl`): `baccredomatic.com`, `bancobcr.com`, `support.ynab.com`, `debtpayoffplanner.com` y `www.debtpayoffplanner.com`, `bufetedecostarica.com`, `www.wipo.int`, `prodhab.go.cr` (VF dice que `www.prodhab.go.cr` también abre; VB lo vio rechazado; no se pudo cerrar el choque), `observador.cr`, `semanariouniversidad.com`, `www.lateja.cr`, `revistas.ucr.ac.cr` (ruta `/index.php/ciep`), `assets.nacion.com`, `crhoy.com`, `www.mcj.go.cr`, `techcrunch.com`, `rive.app`, `lottiefiles.com`, `docs.lottiefiles.com`, `lottie.github.io`, `capacitorjs.com`, `docs.expo.dev`, `docs.flutter.dev`, `reactnative.dev`, `dontkillmyapp.com`, `play.google`, `support.google.com`, `itunes.apple.com`, `is1-ssl.mzstatic.com`, `gs.statcounter.com`, `mobbin.com` y la entrada de `bncontrol.bncr.fi.cr`. `www.instagram.com` y `www.tiktok.com` responden, pero sin cuenta solo se ve el perfil.
> - **Responden 200, pero el propio sitio pone un reto o rechaza:** `ich.unesco.org` (prueba de «soy humano»), `pmc.ncbi.nlm.nih.gov` (la raíz abre; los artículos piden reCAPTCHA), `www.rnpdigital.com` («Request Rejected»), `branddb.wipo.int` (reto anti-robot), `promerica.fi.cr` (403 con reto de bot) y `somos.bancobcr.com` (401, inicio de sesión de Microsoft). No se resolvió ningún reto.
> - **Siguen fallando desde el propio sitio:** `sinalevi.go.cr` (403), `www.registronacional.go.cr` (000, sin respuesta), `www.bn.com.cr` y `davibank.cr` (502; VA los vio en 000), `docs.rive.app` (000), las fotos de Teletica (`teletica-static.ray.media`, 403), `www.androidauthority.com` y `undebt.it` (406). Abrirlos desde acá no sirve: cada uno rechaza o no contesta.
> - **Siguen cerrados en la red:** `ayuda.baccredomatic.com`, `bienvenido.davivienda.cr`, `archivo.revistas.ucr.ac.cr`, `historico.semanariouniversidad.com`, `dotlottie.io`, `developers.lottiefiles.com`, `lottie.airbnb.tech` y los hosts de imágenes de Mobbin (`bytescale.mobbin.com` y uno de Supabase).
> - **La herramienta de lectura de los agentes rechaza estos hosts** (`EGRESS_BLOCKED`) aunque la red los deje pasar. Los verificadores los leyeron con `curl`. Es el mismo caso de «Lo que esta prueba no dice», más abajo.

## 1. Qué hay y cómo abrirlo

### Cuántos hay

| Clase | Hosts | Qué hacer |
|---|---|---|
| Hosts únicos probados | **360** (349 sitios si se juntan `www.x.com` y `x.com`; se probaron los dos cuando aparecían los dos) | |
| **Red bloqueada** (`curl` da `000` y el proxy contesta 403 al CONNECT; ninguno falló por TLS) | **341** | Solo Wilmer puede abrirlos. Secciones 2 y 3. |
| **La red deja pasar** (los informes los dieron por bloqueados) | **19** | No hace falta abrir nada. Sección 4: 8 se leen con `curl`; 11 los rechaza el propio sitio. |

Los 341 bloqueados salen así: 15 en la sección 2 (los que más cambian la investigación) y 326 en la sección 3.

### Cómo abrirlos

Menú del entorno en la barra del título de la sesión → Editar → Acceso a red → Personalizado → Dominios permitidos, **dejando la lista de gestores de paquetes**. Pasos: https://code.claude.com/docs/en/cloud-environments#network-access.

**Comodines.** Si el campo los acepta (no comprobado), estos cubren varios de los 341 a la vez:

| Comodín | Cubre (de los 341) | Ojo |
|---|---|---|
| `*.go.cr` | 20 | abre todo el gobierno de Costa Rica, más de lo que pide el research |
| `*.ac.cr` | 12 | abre todas las universidades públicas |
| `*.wipo.int` | 4 |  |
| `rive.app` y `*.rive.app` | 4 | el comodín puede no cubrir el dominio sin subdominio: poner los dos |
| `*.lottiefiles.com` | 2 | poner también `lottiefiles.com` |
| `*.duolingo.com` | 4 |  |
| `*.wikimedia.org` | 2 |  |
| `*.apple.com` | 4 | abre también los hosts de Apple que ya responden |
| `*.ray.media` | 2 |  |
| `*.flutter.dev` | 3 | poner también `flutter.dev` |
| `*.openai.com` | 4 | poner también `openai.com` |

**Lo que esta prueba no dice.** Solo prueba la raíz `/` de cada host, desde el proxy del entorno. Una raíz que responde no garantiza que cada página se pueda leer. Y la herramienta de lectura de los agentes tiene su propia lista: Wilmer abrió `support.apple.com`, `discussions.apple.com` y `support.google.com` el 6 oct, la red los deja pasar hoy, y aun así el lector de F8 los vio cerrados el 7 oct. **No comprobado:** que abrir un host en el entorno alcance para que el lector de los agentes lo lea. Si no alcanza, queda `curl` (sección 4).

### Qué cambia frente a lo que dijeron los informes

- `support.google.com`, `support.apple.com` y `discussions.apple.com` responden (200, 200 y 301). F8 sospechó que esta ronda no traía la lista que Wilmer abrió el 6 oct: la red sí la trae; lo que los rechazó fue el lector.
- `github.com` da 400 y `api.github.com` da 200. F5 y F7 vieron 403; F1 y F6 lo vieron abrir. Un 400 en la raíz cuenta como abierto.
- `delfino.cr` responde 200. F2 lo anotó bloqueado; F1, F5 y F6 lo leyeron. `www.delfino.cr` sí está cerrado.
- `idmsa.apple.com` (F8: «no está bloqueado») y `www.theguardian.com` (F2: «rechazado por la herramienta de lectura») están bloqueados en la red.
- Ocho sitios (seis de editoriales y repositorios de artículos, `www.npmjs.com` y el INEC) dan 403 desde el propio sitio (Cloudflare, Akamai), y el Banco Nacional corta la conexión. Abrirlos no sirve. F2 pidió abrir `journals.sagepub.com` en su pregunta 9: no ayuda.
- `baccredomatic.com`, `itunes.apple.com` y `www.facebook.com` figuraban como «respondieron» en la lista del 5 oct (era una lista mecánica). Hoy están cerrados.
- Ninguno de los hosts que Wilmer abrió el 6 oct figura como bloqueado en esta ronda. De los 341 cerrados, 44 ya estaban en la lista del 5 oct y siguen cerrados.

## 2. Los que más cambian la investigación (15)

Ordenados por cuánto tocan decisiones de Wilmer: quién puede publicar en las tiendas, las leyes, la cultura tica, el arte de la bienvenida, Rive y Lottie. Cada host tiene una sola fila en el archivo: los de su misma familia están en la sección 3. Las marcas [R], [NV], [V] y [I] son las de los informes; «§» es la sección del informe del frente.

Los dos hosts que más pesan para las tiendas, `support.google.com` y `support.apple.com`, **no están acá porque ya abren con `curl`** (sección 4).

| # | Host | Qué abre | Qué pasa de [R] o [NV] a [V] |
|---|---|---|---|
| 1 | `play.google` | La política de Google Play sobre servicios financieros (`/privacy-security-deception/financial-services/`) **[7 oct: `play.google` abre, pero esa ruta redirige a la tienda de juegos; el texto salió de `support.google.com/googleplay/android-developer/answer/9876821` y `/17190352`]**: la definición de «productos y servicios financieros», la declaración de funciones financieras y qué dice de la cuenta de organización. | F7, «Quién puede publicar» (subsección 6, Google Play) y §5 (Políticas de las tiendas); F8 §4: si Google «recomienda» o «exige» cuenta de organización (hoy es una lectura por `curl` contra resúmenes [R], sin fuente primaria que se reproduzca); qué casilla de la declaración le toca a un planificador de deudas [NV]; si «asesoría personalizada» alcanza a un plan que sugiere qué deuda pagar primero [I]. Las páginas de `support.google.com` ya se leen con `curl` (sección 4): `play.google` es la política misma. |
| 2 | `sinalevi.go.cr` | El texto oficial de leyes y decretos (Procuraduría). `pgrweb.go.cr` y `pgr.go.cr` redirigen o apuntan ahí (sección 3). | F6 §1 y §3: Decreto 37824-C (cerámica chorotega) y Leyes 7978 (art. 7) y 6683 [NV]. F8 §6: Ley 8968 y su reglamento, arts. 2, 5, 9 y 10 [NV]. F3 §2: Decreto 35867 (qué debe traer el estado de cuenta), hoy solo en una copia de terceros. Lo que se le lleva al abogado deja de ser de segunda mano; la lectura legal sigue siendo suya. |
| 3 | `www.prodhab.go.cr` | PRODHAB (protección de datos): Ley 8968 y el registro de bases de datos. `prodhab.go.cr`, sin `www`, también está cerrado (sección 3). | F7, «Quién puede publicar» (subsección 7, qué le toca a un abogado) y §5 Huecos; F8 §6 Gaps: si hay que inscribir la base de datos (el respaldo cifrado sube paquetes) y qué significa «uso personal» cuando el desarrollador provee la app [NV]; art. 2 («uso exclusivamente interno, personal o doméstico») y art. 5 (consentimiento por escrito) [NV]. Toca la promesa de la beta (`cruces.md` 21). F7 (pregunta 1) dice que los hosts de Google y este son los que pueden frenar la publicación. **[7 oct: choque entre verificaciones. VF abrió `www.prodhab.go.cr` con 200 y leyó la página; VB lo vio rechazado y leyó `prodhab.go.cr` y `bufetedecostarica.com`. Las dos lecturas coinciden en el texto de la Ley 8968. Quedan las dos como «abre»; la diferencia puede ser de hora o de ruta.]** |
| 4 | `itunes.apple.com` | La API de búsqueda de la App Store por país (Costa Rica, México, Chile): lista de apps, vendedor, categoría e ícono. | Cuatro frentes la pidieron (F2, F3, F6, F7). F7 «Quién puede publicar» §5: cuántos planificadores de deuda hay en la tienda de CR y si los publican personas o sociedades (hoy cinco fichas sueltas, «sobrevivientes»). F6 §2 y F3 §1: qué apps de CR y México usan tarro, alcancía o cerdito en el ícono; si Desdeuda es tica [NV]. Hoy se lee ficha por ficha en `apps.apple.com`, que sí abre. La lista del 5 oct la daba por abierta: hoy está cerrada. |
| 5 | `ich.unesco.org` | La ficha de la UNESCO «Oxherding and oxcart traditions in Costa Rica». | F1 §4 y F5 §1 (carreta): el año de inscripción en la Lista Representativa (2008) frente a la proclamación de 2005, y la descripción oficial de la pintura y los estilos regionales [R]. Los dos escépticos la toparon cerrada. Sostiene o tumba el candidato «carreta» para el camino y el sticker. |
| 6 | `crhoy.com` | Una de las dos más pedidas de este research (cinco frentes; la otra es `observador.cr`). La nota «Costa Rica tiene un nuevo símbolo nacional: las casas de adobe y bahareque»; el informe de apps de la UCR; Monetarium; SINPE 2028. | F1 §4: fecha de sanción y artículos de la Ley 10.693, y si describe la casa como la describe Teletica («paredes gruesas, techo de teja, corredores» hoy [NV]; la casa aprobada tiene cemento y lámina). F4 §2: la base del 98 % de WhatsApp (adultos o personas con teléfono, muestra, año) [NV]. F2 §5: personajes bancarios «para niños» (Leoncitos de BAC, Monetarium) [NV]. F8 §5: SINPE 2028 y banca abierta. El texto íntegro de la ley está en `bufetedecostarica.com` (sección 3). |
| 7 | `mobbin.com` | Pantallas de bienvenida reales de apps de finanzas (palabras y área de arte de adentro). **[7 oct: pide cuenta; sin ella el texto de las páginas casi no trae pantallas, y las imágenes viven en `bytescale.mobbin.com` y un host de Supabase, cerrados.]** | F1 §1: «Bienvenidas reales» [R] (Duolingo, Headspace, Finch, Nubank, YNAB) y el hueco «sin bienvenida real vista, ni por el investigador ni por el escéptico»; sirve también para recontar las palabras de la bienvenida de hoy (47 contra 53). Los teardowns de apps están en la sección 3 (`screensdesign.com`, `lazyweb.com`, `goodux.appcues.com`, `tearthemdown.substack.com`, `craftinnovations.global`). |
| 8 | `rive.app` | La documentación y el sitio de Rive: imágenes raster con mallas, tamaño de los runtimes, licencia y precio del editor, máquinas de estado. `help.rive.app`, `docs.rive.app` y `playground.rive.app` están en la sección 3. | F5 §7 [NV] (Rive tiene runtime nativo para iOS y Android y máquinas de estado con entradas); F6 §5 [NV] (Duolingo animaría con Rive; archivos «10 a 15 veces más chicos», cifras de quien vende Rive); F7 §3 Huecos [NV] (licencia, precio, tamaño de los runtimes). Pesa para elegir entre Rive y Lottie cuando se decida la tecnología. |
| 9 | `lottiefiles.com` | El sitio y la documentación de Lottie: imágenes embebidas, funciones de After Effects que no soporta cada reproductor, tamaños de `.lottie`. `docs.lottiefiles.com`, `lottie.github.io`, `airbnb.io` y `dotlottie.io` están en la sección 3. | F5 §7 [NV] (Lottie con imágenes en base64 infla el JSON; lottie-ios no soporta algunas funciones; la especificación sí se leyó en `raw.githubusercontent.com` y no lista WebP); F6 §5 [NV] (comparación de tamaños); F7 §3 Huecos [NV] (documentación de `airbnb.io`). |
| 10 | `gs.statcounter.com` | Cuota Android/iOS, marcas y tamaños de pantalla en Costa Rica. | F4 §2 y Gaps [NV] (64,02 / 35,97 en agosto de 2026; «las cuatro cifras no concuerdan»; tamaños de pantalla sin otra fuente); F8 §5 Gaps [NV] (64/36 contra 69/31). Decide la pregunta 4 de F7, «¿primero iPhone, primero Android o los dos?» (la parte de iPhone va de ~8 % a ~42 % según la fuente). Ojo: StatCounter mide tráfico web, no personas. |
| 11 | `www.registronacional.go.cr` | El Registro Nacional: búsqueda de marcas. `www.rnpdigital.com`, `www.wipo.int` y `branddb.wipo.int` son el complemento (sección 3). | F6 §3 Gaps y pregunta 3: anterioridades del tarrito (con lentes) y del chanchito, clases 9, 36 y 42 [I]; «la búsqueda que ni el investigador ni el escéptico pudieron hacer». F2 pregunta 6. Ojo: es un buscador con formulario; abrir el host puede no bastar para leerlo. La decisión de registrar es del abogado. |
| 12 | `techcrunch.com` | Charlie (EE. UU., 2021): el pingüino, el tono, la fecha, la tracción, si sigue activa. Siete sitios más dan lo mismo: `americanbanker.com`, `inverse.com`, `www.builtinsf.com`, `www.aol.com`, `www.businesswire.com`, `www.badcredit.org` y `www.finextra.com` (sección 3). | F2 §1, F4 §3 y F6 §2: «No hay app de deudas con mascota» es falso porque existe Charlie, pero todo es resumen de buscador [R] (`cruces.md` 4). Hay dos versiones del final (la compró Chime o cerró en agosto de 2021) y no se sabe si sigue activa. Pasa a [V] la única evidencia directa de «mascota + deuda». |
| 13 | `pmc.ncbi.nlm.nih.gov` | Texto completo de artículos biomédicos y de ciencias sociales. Cinco frentes lo necesitaron. | F1 §2 (PMC4863498 y PMC11142986: apariencia, confianza y carga cognitiva) [R]. F2 §2 y §3 (estigma de deuda PMC13038143, agentes conversacionales PMC12491886, gamificación y depresión PMC8669581, deuda y salud mental PMC13089121) [NV]. F3 §5 (el experimento de Colombia: 28 %, 43 %, ~10 000 y el texto de los mensajes) [R]. F4 §3 (Galesic, Houts). F6 §4 Gaps y §6 (lentes de sol y confianza: muestra y tamaño del efecto) [R]. |
| 14 | `www.mcj.go.cr` | El Ministerio de Cultura y Juventud: textos oficiales sobre ilustración, historieta y patrimonio. `www.musarco.go.cr`, `www.madc.cr` y `www.museosdelbancocentral.org` van aparte (sección 3). | F5 §1: lo oficial del Día Nacional de la Historieta (decreto 44686-C; hoy solo por prensa) y los portafolios de los ilustradores, que no se hallaron abiertos [NV]. F6 §1: patrimonio inmaterial y cerámica (Decreto 37824-C). F1 §4: la Ley 10.693 manda al MEP, al MCJ y al ICT a promover la casa de adobe. |
| 15 | `teletica-static.ray.media` | Las fotos de las notas de Teletica (chanchitos de Alajuelita pintados, talleres). Las páginas de `www.teletica.com` y `www.nacion.com` abren (200); lo cerrado son sus servidores de imágenes: `assets-teletica.ray.media`, `static3.teletica.com` y `assets.nacion.com` (sección 3). | F5 §5 y F6 §1 (chanchito de barro de Alajuelita): el color y el reparto del rojo y el verde salen de una sola foto de prensa; las fotos de Wilmer no están en el repo ni las vio ningún agente. Con las imágenes de las otras notas hay más muestras. No reemplazan las fotos de Wilmer. |

Se sacó de esta tabla, por quedar en la sección 3 con su familia: `bufetedecostarica.com` (texto íntegro de la Ley 10.693, F1 §4), `baccredomatic.com` y `promerica.fi.cr` («Ya pagué» y vocabulario de los bancos, F3 §1 y §2), `www.ftc.gov`, `blog.duolingo.com` y `www.sec.gov` (cifras de Duolingo y de Cleo, F2 §1 y §2).

## 3. Red bloqueada, el resto

326 hosts en 14 temas. Dentro de cada tema van en orden alfabético. La columna «Frentes» dice qué informes lo nombraron en su sección de hosts. Donde un informe agrupó varios hosts, la fila repite lo que dice el grupo y lo avisa entre paréntesis. En el tema B, F8 no separó qué buscaba en cada host del grupo de la Ley 8968: esas filas dicen solo «Ley 8968».

### A. Tiendas, políticas y sistemas operativos (13)

| Host | Qué abre | Frentes |
|---|---|---|
| `bugfender.com` | resumen de los cambios de política de Play de 2024 | F7 |
| `developer-mdn.apple.com` | espejo de la guía de diseño de Apple (ajustes) | F3 |
| `developer.huawei.com` | alarmas y avisos con ahorro de batería agresivo (Huawei) | F7 |
| `developers.google.com` | ahorro de WebP frente a PNG y JPEG (F1); verificación de ámbitos de Gmail (F8) | F1, F8 |
| `dontkillmyapp.com` | alarmas y avisos con ahorro de batería agresivo (Samsung, Xiaomi, Huawei) | F7, F8 |
| `groups.google.com` | correo de la actualización de política de Play de julio de 2024 | F7 |
| `idmsa.apple.com` | formulario de FinanceKit (pide iniciar sesión en Apple); F8 dijo que no estaba bloqueado, la red dice que sí | F8 |
| `macrumors.com` | fecha de salida de iOS 27 (se usó la página de lanzamientos de Apple) | F7 |
| `orangeoma.zendesk.com` | copia de la política de Play, para confirmar el texto sin tocar Google | F7 |
| `ptkd.com` | blog sobre una «política restringida» de Play para el acceso a notificaciones | F8 |
| `source.android.com` | alarmas y avisos con ahorro de batería agresivo | F7 |
| `www.androidauthority.com` | cómo detecta Android 15 los códigos de un solo uso en avisos y si falla con avisos de banco | F8 |
| `www.apple.com` | notas de prensa de los premios de diseño de Apple de 2025 | F1, F2 |

### B. Leyes, registros y gobierno de Costa Rica (30)

| Host | Qué abre | Frentes |
|---|---|---|
| `archivonacional.go.cr` | Ley 8968 (F8 no separó qué buscaba en cada host) | F8 |
| `branddb.wipo.int` | búsqueda de marcas en WIPO | F6 |
| `bufetedecostarica.com` | facsímil del texto íntegro de la Ley 10.693 (casa de adobe y bahareque); Ley 8968 (F8) | F1, F8 |
| `cdn.nestjs.wipolex.wji.prd.web1.wipo.int` | textos de leyes en WIPO Lex | F6 |
| `cijulenlinea.ucr.ac.cr` | texto de las leyes 7978 y 6683 y del Decreto 37824-C | F6 |
| `consentstack.io` | Ley 8968 | F8 |
| `costarica.eregulations.org` | textos de las leyes 7978 y 6683 y búsqueda de marcas (F6 no separó qué buscaba en cada host) | F6 |
| `devmep.mep.go.cr` | Ley 8968 | F8 |
| `es.wikisource.org` | texto de las leyes 7978 y 6683 | F6 |
| `faolex.fao.org` | texto de las leyes 7978 y 6683 y del Decreto 37824-C | F6 |
| `iapp.org` | Ley 8968 | F8 |
| `micitt.go.cr` | Ley 8968 | F8 |
| `patentscope.wipo.int` | WIPO (F6 no separó qué buscaba en cada host) | F6 |
| `pgr.go.cr` | Ley 8968 y su reglamento (F8 no separó qué buscaba en cada host) | F8 |
| `pgrweb.go.cr` | redirige a `sinalevi.go.cr`: leyes 7978 y 6683, decretos 35867 y 37824-C | F3, F6 |
| `prodhab.go.cr` | Ley 8968 y registro de bases de datos (sin `www`) | F8 |
| `proyectos.conare.ac.cr` | texto del proyecto de ley 24.429 (F8); textos de leyes y del decreto 37824-C (F6) | F6, F8 |
| `pwc.com` | Ley 8968 (resumen de la ley por una consultora) | F8 |
| `scielo.sa.cr` | Ley 8968 (revista) | F8 |
| `sutel.go.cr` | Ley 8968 | F8 |
| `tse.go.cr` | Ley 8968 | F8 |
| `www.asamblea.go.cr` | texto de las leyes 7978 y 6683 y del Decreto 37824-C | F6 |
| `www.copyright.gov` | informe de la Oficina de Derechos de Autor de EE. UU. sobre obras hechas con modelos de imagen | F6 |
| `www.leybook.com` | copia del reglamento de tarjetas y del decreto 35867 | F3 |
| `www.leyes.go.cr` | texto de las leyes 7978 y 6683 y del Decreto 37824-C | F6 |
| `www.mag.go.cr` | Ley 7978 en PDF (MAG) | F6 |
| `www.ompi.int` | texto de las leyes 7978 y 6683; búsqueda de marcas en WIPO (versión en español de la OMPI) | F6 |
| `www.rnpdigital.com` | búsqueda de marcas en el Registro Nacional | F6 |
| `www.wipo.int` | texto de las leyes 7978 y 6683; búsqueda de marcas en WIPO | F6 |
| `www.wipo.org` | texto de las leyes 7978 y 6683; búsqueda de marcas en WIPO | F6 |

### C. Cultura, patrimonio e imagen de Costa Rica (23)

| Host | Qué abre | Frentes |
|---|---|---|
| `kimuk.conare.ac.cr` | repositorio de CONARE: «Costa Rican green exceptionality», estampillas, pulperías | F1, F5, F6 |
| `nobrow.net` | portafolios de Edo Brenes y de Pupila (F5 no separó qué host era para cuál) | F5 |
| `old.lambiek.net` | portafolios de Edo Brenes y de Pupila | F5 |
| `pupila.co` | portafolios de Edo Brenes y de Pupila | F5 |
| `repositorio.una.ac.cr` | Museo de Cultura Popular (UNA): cerámica y alcancías | F6 |
| `repositoriotec.tec.ac.cr` | tesis del TEC sobre carretas y arquitectura en tierra y madera | F1 |
| `revista.drclas.harvard.edu` | «Behold the Tropical Arcadia»: cómo se construyó la imagen turística | F1 |
| `revistas.ucr.ac.cr` | crítica del «excepcionalismo verde» y del «pura vida»; carreta pintada; pulperías | F1, F5, F6 |
| `revistas.uned.ac.cr` | estudio de la mascota «El Verdugo» (1983–2025) | F2 |
| `revistas.utn.ac.cr` | estudios sobre «pura vida» y marca país | F5 |
| `www.atlasobscura.com` | imagen turística oficial y notas sobre la carreta | F5 |
| `www.britannica.com` | imagen turística oficial y notas sobre la carreta (F5 no separó qué host era para cuál) | F5 |
| `www.dircultura.go.cr` | Dirección de Cultura (MCJ): documento sobre boyeo y carreta | F1 |
| `www.ice.go.cr` | «Behold the Tropical Arcadia»: cómo se construyó la imagen turística | F5 |
| `www.kerwa.ucr.ac.cr` | catálogo de ilustración científica | F5 |
| `www.loc.gov` | imagen turística oficial y notas sobre la carreta | F5 |
| `www.madc.cr` | textos oficiales sobre ilustración, historieta y patrimonio | F5 |
| `www.mep.go.cr` | «Diseños con identidad cultural» (jul. 2026), inspirado en la carreta | F1 |
| `www.musarco.go.cr` | textos oficiales sobre ilustración, historieta y patrimonio | F5 |
| `www.museocultura.una.ac.cr` | Museo de Cultura Popular (UNA): cerámica y alcancías | F6 |
| `www.museosdelbancocentral.org` | textos oficiales sobre ilustración, historieta y patrimonio | F5 |
| `www.ucr.ac.cr` | estudios de la UCR sobre cerámica y alcancías | F6 |
| `www.visitcostarica.com` | «Behold the Tropical Arcadia»: cómo se construyó la imagen turística | F5 |

### D. Prensa de Costa Rica y sus imágenes (23)

| Host | Qué abre | Frentes |
|---|---|---|
| `assets-teletica.ray.media` | fotos de las notas de Teletica | F5 |
| `assets.nacion.com` | fotos de notas (F5 lo agrupa con las imágenes de Delfino y de Teletica) | F5 |
| `d1qqtien6gys07.cloudfront.net` | imágenes de las notas de Delfino (F5); texto del proyecto 24.429 (F8) | F5, F8 |
| `diarioextra.com` | notas de prensa citadas como [R] (el informe no dice cuál) | F4, F8 |
| `elmundo.cr` | Día Nacional del Boyero, «colocho sarchiseño»; cobertura del censo 2022 (61 %) | F1, F5, F8 |
| `hechopormujeres.cr` | artículo de La Teja sobre el chanchito de barro, ficha de Alfarería Estrella de Sur y tienda de Los Gorditos Alcancías | F6 |
| `observador.cr` | símbolos nacionales (el colibrí, el 19.º); encuesta OCF «36 % / 29 %» | F1, F4, F5, F6, F8 |
| `revistaeyn.com` | informalidad (INEC vía prensa) | F4 |
| `semanariouniversidad.com` | denuncias de gota a gota (OIJ); Holalola y Lizano; chanchitos | F4, F5, F6 |
| `static3.teletica.com` | fotos de los artículos de Teletica sobre chanchitos de Alajuelita | F6 |
| `sumerlabs.com` | artículo de La Teja sobre el chanchito de barro, ficha de Alfarería Estrella de Sur y tienda de Los Gorditos Alcancías | F6 |
| `ticotimes.net` | notas sobre la carreta y chanchitos | F5, F6 |
| `www.bbva.com` | nota sobre los nombres regionales de la alcancía («chanchito» en Argentina y Chile) | F6 |
| `www.delfino.cr` | texto del proyecto 24.429 (`delfino.cr`, sin `www`, abre) | F8 |
| `www.diarioextra.com` | prensa sobre chanchitos y Guaitil | F6 |
| `www.elmundo.cr` | más prensa tica sobre chanchitos, Guaitil y marcas | F6 |
| `www.elobservador.cr` | símbolos nacionales (el colibrí, el 19.º); encuesta OCF «36 % / 29 %» | F5 |
| `www.lateja.cr` | artículo de La Teja sobre el chanchito de barro, ficha de Alfarería Estrella de Sur y tienda de Los Gorditos Alcancías (F6 no separó qué host era para cuál) | F6 |
| `www.latercera.com` | prensa de Chile: nombres regionales de la alcancía y fotos de chanchitos | F6 |
| `www.repretel.com` | informalidad | F5 |
| `www.revistaeyn.com` | informalidad | F5 |
| `www.ticotimes.net` | notas sobre Holalola, Lizano, el Día de la Historieta y el pabellón de Costa Rica en Ciudad de México (F5 no separó qué host era para cuál) | F5 |
| `www.timeoutmexico.mx` | informalidad | F5 |

### E. Bancos ticos, pagos y banca abierta (14)

| Host | Qué abre | Frentes |
|---|---|---|
| `armor-aml.com` | demanda de empresarios por una norma de banca abierta pendiente | F8 |
| `baccredomatic.com` | folleto de tarjeta de BAC: pago mínimo, intereses y capital; regla del 3,5 % de amortización mínima **[7 oct: abre. El 3,5 % es de BAC Nicaragua, no de Costa Rica; el contrato v03 de BAC CR da el orden del pago: cargos y comisiones, intereses, y al final el principal (el BCR pone otro orden, pero también el principal al final) [corregido tras la tercera revisión]]** | F3 |
| `bncontrol.bncr.fi.cr` | avisos del BN | F8 |
| `cdn.agilitycms.com` | folleto «Super Club» de Scotiabank CR: orden en que se aplica un pago | F3 |
| `davibank.cr` | avisos de DAVIbank | F8 |
| `davivienda.cr` | avisos de Davivienda | F8 |
| `fiskil.com` | prensa y datos: banca abierta | F8 |
| `promerica.fi.cr` | folleto de tarjetas y reglamentos («abono extraordinario»); avisos de Promerica | F3, F8 |
| `somos.bancobcr.com` | blog del BCR sobre pago mínimo y abono **[7 oct: 401 con inicio de sesión de Microsoft; no se lee. El orden del pago de BCR salió de `bancobcr.com`]** | F3 |
| `tilopay.com` | prensa y datos: banca abierta | F8 |
| `www.banamex.com` | columnas «capital» e «intereses» de una tabla de amortización (México) | F3 |
| `www.bn.com.cr` | sitio del Banco Nacional | F2 |
| `www.lawinsider.com` | contratos de Scotiabank CR: cláusulas de imputación del pago | F3 |
| `www.popular.cr` | sitio del Banco Popular | F2 |

### F. Apps de deudas, presupuesto y captura de pagos (14)

| Host | Qué abre | Frentes |
|---|---|---|
| `apt.izzysoft.de` | Apps y Atajos: campos de «Transacción», Bluecoins y Wallet de BudgetBakers | F8 |
| `getfinny.app` | Apps y Atajos: campos de «Transacción», Bluecoins y Wallet de BudgetBakers | F8 |
| `help.finerd.ai` | Apps y Atajos: campos de «Transacción», Bluecoins y Wallet de BudgetBakers (F8 no separó qué buscaba en cada host) | F8 |
| `help.monarch.com` | ayuda de Monarch: metas de pago de deuda y cuentas manuales | F3 |
| `help.travel-spend.com` | Apps y Atajos: campos de «Transacción», Bluecoins y Wallet de BudgetBakers | F8 |
| `new.bluecoinsapp.com` | Apps y Atajos: campos de «Transacción», Bluecoins y Wallet de BudgetBakers | F8 |
| `onesignal.com` | Apps y Atajos: campos de «Transacción», Bluecoins y Wallet de BudgetBakers | F8 |
| `ram.bluecoinsapp.com` | Apps y Atajos: campos de «Transacción», Bluecoins y Wallet de BudgetBakers | F8 |
| `support.budgetbakers.com` | Apps y Atajos: campos de «Transacción», Bluecoins y Wallet de BudgetBakers | F8 |
| `support.ynab.com` | ayuda de YNAB: cuentas de préstamo, interés calculado y su corrección | F3 |
| `undebt.it` | Undebt.it: cómo se anota un pago y cómo trata los intereses | F3 |
| `www.debtpayoffplanner.com` | cómo registra un pago Debt Payoff Planner (capital y estimación del plan) **[7 oct: abre]** | F3 |
| `www.idropnews.com` | Apps y Atajos: campos de «Transacción», Bluecoins y Wallet de BudgetBakers | F8 |
| `www.undebt.it` | si Undebt.it tiene app nativa y quién la opera | F7 |

### G. Animación y tecnología para la app nativa (26)

| Host | Qué abre | Frentes |
|---|---|---|
| `airbnb.io` | documentación de Lottie (Airbnb) | F5, F6, F7 |
| `api.flutter.dev` | documentación de Flutter | F7 |
| `blog.jetbrains.com` | anuncio de Compose Multiplatform 1.8.0 estable en iOS (número y fecha) | F7 |
| `callstack.com` | comparación de Lottie y Rive (tamaños, Metal y Core Animation) | F6 |
| `calmtech.com` | principios de tecnología calmada | F4 |
| `capacitorjs.com` | documentación de Capacitor: guía de iOS y consejos de envío a la App Store | F7 |
| `chromium.googlesource.com` | WebAPK y servicios de Google Play (documentación de Chromium) | F4 |
| `dev.to` | comparaciones de Lottie y Rive | F6 |
| `docs.expo.dev` | documentación de Expo | F7 |
| `docs.flutter.dev` | documentación de Flutter | F7 |
| `docs.lottiefiles.com` | documentación de Lottie: imágenes embebidas y funciones no soportadas | F5 |
| `docs.netlify.com` | funciones programadas: límites y cron | F3 |
| `docs.rive.app` | documentación de Rive | F6 |
| `dotlottie.io` | formato dotLottie | F7 |
| `expo.dev` | documentación de Expo | F7 |
| `firt.dev` | notas de compatibilidad de PWA (Firtman) | F4 |
| `flutter.dev` | documentación de Flutter | F7 |
| `help.rive.app` | documentación de Rive: imágenes raster con mallas, tamaños, licencia y precio | F5, F7 |
| `ionic.io` | documentación de tecnologías para la app nativa (F7) | F7 |
| `lottie.github.io` | especificación y documentación de Lottie | F5, F7 |
| `open-web-advocacy.org` | compatibilidad de PWA | F4 |
| `playground.rive.app` | documentación de Rive | F7 |
| `react.dev` | documentación de React | F7 |
| `reactnative.dev` | documentación de React Native | F7 |
| `spine.esotericsoftware.com` | animación 2D con capas | F7 |
| `www.jetbrains.com` | anuncio de Compose Multiplatform 1.8.0 estable en iOS | F7 |

### H. Bienvenidas reales y sistemas de diseño (17)

| Host | Qué abre | Frentes |
|---|---|---|
| `atlassian.design` | reglas de ilustración en modales | F1 |
| `carbondesignsystem.com` | reglas de ilustración en modales | F1 |
| `craftinnovations.global` | bienvenidas de apps, entre ellas Nubank | F1 |
| `goodux.appcues.com` | bienvenidas de apps | F1 |
| `horizon.servicenow.com` | reglas de ilustración en modales | F1 |
| `lazyweb.com` | bienvenidas de apps (palabras y arte reales) | F1 |
| `m3.material.io` | Material 3: hojas inferiores, diálogos, indicadores de progreso, tarjetas | F1, F3, F7 |
| `material.io` | Material 3: hojas inferiores, diálogos, indicadores de progreso, tarjetas | F7 |
| `medium.com` | casos de diseño | F2 |
| `primer.style` | barra de progreso del sistema de diseño de GitHub (alturas) | F3 |
| `screensdesign.com` | bienvenidas de Duolingo y Finch (palabras y arte reales de adentro) | F1 |
| `tearthemdown.substack.com` | bienvenida de Headspace (carrusel de ventajas y 17 pasos) | F1 |
| `uxdesign.cc` | casos de diseño | F2 |
| `w3c.github.io` | WCAG 2.2: los mismos «Understanding» | F3 |
| `www.interaction-design.org` | sitio de diseño de interacción | F2 |
| `www.smashingmagazine.com` | casos de diseño | F2 |
| `www.w3.org` | WCAG 2.2: animación (2.3.3, 2.2.2) y contraste de 1.4.11 / tamaño de 2.5.8 | F2, F3 |

### I. Mascotas y marcas: prensa, redes y empresas (57)

| Host | Qué abre | Frentes |
|---|---|---|
| `americanbanker.com` | Charlie: pingüino, tono, fecha, tracción y si sigue activa | F2, F6 |
| `api.vam.ac.uk` | cerdos de NatWest, mascotas de bancos y pato de Aflac | F6 |
| `blog.duolingo.com` | racha, avisos y cifras propias de Duo (2,4 y 3,6 veces con racha de 7 días); si anima con Rive | F2, F6 |
| `blog.hubspot.com` | estrategia social de Duolingo y otras marcas | F6 |
| `campaignlive.com` | estrategia social de Duolingo y otras marcas | F6 |
| `chocale.cl` | Juemes, el perro de Fintual: fecha, qué publica, qué vende | F6 |
| `collections.hampshireculture.org.uk` | cerdos de NatWest, mascotas de bancos y pato de Aflac | F6 |
| `collectusall.substack.com` | cerdos de NatWest, mascotas de bancos y pato de Aflac | F6 |
| `digiday.com` | estrategia social de Duolingo y otras marcas | F6 |
| `fabrikbrands.com` | cerdos de NatWest, mascotas de bancos y pato de Aflac | F6 |
| `feedbagel.com` | FinKitty: si de verdad tiene mascota y deuda | F2 |
| `finchcare.com` | Finch (sitio de la app) | F2 |
| `finkitty.com` | FinKitty: si de verdad tiene mascota y deuda | F2 |
| `habitica.com` | Habitica (sitio de la app) | F2 |
| `hbr.org` | prensa sobre Duo, Cleo y Finch | F2 |
| `hunted.space` | FinKitty: si de verdad tiene mascota y deuda | F2 |
| `inverse.com` | Charlie: pingüino, tono, fecha, tracción y si sigue activa | F2, F6 |
| `investors.duolingo.com` | cartas, eficacia y ciencia de Duolingo | F2 |
| `kvia.com` | cerdos de NatWest, mascotas de bancos y pato de Aflac | F6 |
| `mwm.ai` | ficha de «Owed+» (mascota «Gus», cerdito, deudas entre personas) | F2 |
| `nubank.com.br` | sitios de marcas financieras: si usan personaje | F6 |
| `research.duolingo.com` | cartas, eficacia y ciencia de Duolingo | F2 |
| `sifted.eu` | artículo sobre los comediantes que escriben a Cleo | F2 |
| `stories.logrocket.com` | «cortisol UI» | F2 |
| `thefinancialbrand.com` | cerdos de NatWest, mascotas de bancos y pato de Aflac | F6 |
| `thefinanser.com` | cerdos de NatWest, mascotas de bancos y pato de Aflac | F6 |
| `thehustle.co` | estrategia social de Duolingo y otras marcas | F6 |
| `www.aol.com` | Charlie: pingüino, tono, fecha, tracción y si sigue activa | F2 |
| `www.badcredit.org` | Charlie: pingüino, tono, fecha, tracción y si sigue activa | F2 |
| `www.bbc.com` | prensa sobre Duo, Cleo y Finch | F2 |
| `www.builtinsf.com` | Charlie: pingüino, tono, fecha, tracción y si sigue activa | F2 |
| `www.businessinsider.com` | prensa sobre Duo, Cleo y Finch | F2 |
| `www.businesswire.com` | Charlie: pingüino, tono, fecha, tracción y si sigue activa | F6 |
| `www.deceptive.design` | catálogo de patrones engañosos («confirmshaming») | F2 |
| `www.duolingo.com` | cartas, eficacia y ciencia de Duolingo (F2 no separó qué host era para cuál) | F2 |
| `www.finextra.com` | Charlie: pingüino, tono, fecha, tracción y si sigue activa | F2 |
| `www.fintechfutures.com` | «Debt, shame, and the promise of AI» | F2 |
| `www.forestapp.cc` | Forest (sitio de la app) | F2 |
| `www.ftc.gov` | comunicado de Cleo (17 millones de dólares) | F2 |
| `www.globenewswire.com` | Duolingo: usuarios activos de 2026 | F2 |
| `www.goodmans.ca` | Charlie: pingüino, tono, fecha, tracción y si sigue activa | F2 |
| `www.meetcleo.com` | Cleo (sitio de la app) | F2 |
| `www.meltwater.com` | cifras de la campaña «Duo ha muerto» | F2 |
| `www.mercadopago.com` | sitios de marcas financieras: si usan personaje | F6 |
| `www.modip.ac.uk` | cerdos de NatWest, mascotas de bancos y pato de Aflac | F6 |
| `www.natwest.com` | NatWest (sitio) | F6 |
| `www.npr.org` | prensa sobre Duo, Cleo y Finch | F2 |
| `www.nubank.com.br` | sitios de marcas financieras: si usan personaje | F2 |
| `www.nubank.com.mx` | sitios de marcas financieras: si usan personaje | F6 |
| `www.sec.gov` | cartas a accionistas de Duolingo: usuarios activos de 2026 | F2 |
| `www.thedrum.com` | estrategia social de Duolingo y otras marcas | F6 |
| `www.theguardian.com` | prensa sobre Duo, Cleo y Finch (F2 creyó que solo la herramienta de lectura lo rechazaba: la red también) | F2 |
| `www.theverge.com` | prensa sobre Duo, Cleo y Finch | F2 |
| `www.uala.com.ar` | sitios de marcas financieras: si usan personaje | F6 |
| `www.warc.com` | cerdos de NatWest, mascotas de bancos y pato de Aflac (campañas con personaje y cuota de mercado) | F6 |
| `www.wired.com` | prensa sobre Duo, Cleo y Finch | F2 |
| `www.wral.com` | cerdos de NatWest, mascotas de bancos y pato de Aflac | F6 |

### J. Estudios sobre deuda, vergüenza, confianza y personajes (49)

| Host | Qué abre | Frentes |
|---|---|---|
| `abr.journals.publicknowledgeproject.org` | «Brand Personification and Money» | F2 |
| `arxiv.org` | FocusBuddy, gamificación que arruina el aprendizaje, patrones oscuros; culpa en Duolingo | F2, F4 |
| `cepr.org` | resumen de «The Ostrich in Us» con cifras de Meniga | F2 |
| `credibility.stanford.edu` | proyecto de credibilidad web de Stanford (Fogg): 46,1 % de comentarios sobre el «look» | F1 |
| `ejournal-social.upi.edu` | confianza visual en apps fintech de Indonesia | F1 |
| `emerald.com` | Pitardi y otros: texto completo | F2 |
| `faculty.wharton.upenn.edu` | Dai, Milkman y Riis (empezar de cero) | F2 |
| `games.jmir.org` | revistas científicas | F2 |
| `journal.asia.edu.tw` | estudios de mascotas, confianza y personajes: Wood, Garretson y Niedrich, Aggarwal y McGill | F6 |
| `journals.plos.org` | revistas científicas | F2 |
| `jsm.ut.ac.ir` | estudios de mascotas, confianza y personajes: Wood, Garretson y Niedrich, Aggarwal y McGill | F6 |
| `library.iated.org` | qué es exactamente «PENG2020AME» | F2 |
| `makeabilitylab.cs.washington.edu` | PDF de UbiFit Garden (CHI 2008) | F1 |
| `mhealth.jmir.org` | revistas científicas | F2 |
| `msbfile03.usc.edu` | PDF de Nunes y Drèze (progreso regalado) | F1 |
| `pages.stern.nyu.edu` | Hershfield (futuro yo), PDF | F2 |
| `proceedings.emac-online.org` | Zehnle y Hildebrand | F2 |
| `repository.lib.ncsu.edu` | Michnowicz, Despain y Gorham (2016): el voseo por edad y contexto | F2 |
| `repository.lsu.edu` | Garretson y Niedrich (2004): rasgos del personaje y confianza | F2, F6 |
| `research.chalmers.se` | autoetnografía de 9 meses con una mascota de autocuidado (Finch) | F2 |
| `research.hanken.fi` | Pitardi y otros: texto completo | F2 |
| `system1group.com` | estudios de mascotas, confianza y personajes: Wood, Garretson y Niedrich, Aggarwal y McGill (F6 no separó qué host era para cuál) | F6 |
| `tawannadillahunt.com` | PDF del oso polar virtual (Dillahunt) | F2 |
| `udspace.udel.edu` | Silverman y Barasch | F2 |
| `wealthprofessional.ca` | Moorhouse y otros (prensa) | F2 |
| `winnipeg.ctvnews.ca` | Moorhouse y otros | F2 |
| `wlu.ca` | comunicado sobre estigma de la deuda y apoyo entre pares | F2 |
| `www.arxiv.org` | `arxiv.org/abs/2204.10858` (el buscador lo traía junto a confianza e interfaces) | F1 |
| `www.bostonfed.org` | «The Gamification Effect» (Reserva Federal de Boston) | F2 |
| `www.cambridge.org` | revistas científicas | F2 |
| `www.cfpb.gov` | deuda y salud mental | F2 |
| `www.chicagobooth.edu` | estudios de mascotas, confianza y personajes: Wood, Garretson y Niedrich, Aggarwal y McGill | F6 |
| `www.colorado.edu` | Silverman y Barasch (rachas rotas) | F2 |
| `www.emerald.com` | Pitardi y otros: texto completo | F6 |
| `www.frontiersin.org` | estudio de agentes pedagógicos | F2 |
| `www.ivey.uwo.ca` | Moorhouse y otros: el ~20 % preocupado, la muestra, comunitaria contra privada | F2 |
| `www.jmir.org` | revistas científicas | F2 |
| `www.kellogg.northwestern.edu` | Gal y McShane (pagar primero la deuda chica); Hershfield y Roese (2015) | F2, F4 |
| `www.mdpi.com` | revistas científicas | F2 |
| `www.moneyandmentalhealth.org` | deuda y salud mental | F2 |
| `www.nature.com` | revistas científicas | F2 |
| `www.newyorkfed.org` | informe de juegos y capacidad financiera (Reserva Federal de Nueva York) | F2 |
| `www.pnas.org` | revistas científicas | F2 |
| `www.psychologicalscience.org` | efecto de empezar de cero | F2 |
| `www.psychologytoday.com` | Breines y Chen (autocompasión) | F2 |
| `www.science.org` | revistas científicas | F2 |
| `www.stepchange.org` | deuda y salud mental | F2 |
| `www.stern.nyu.edu` | Hershfield (futuro yo), resumen | F2 |
| `www.tandfonline.com` | revistas científicas | F2 |

### K. Estudios sobre educación financiera, números y recordatorios (20)

| Host | Qué abre | Frentes |
|---|---|---|
| `blogs.worldbank.org` | Berg y Zia (blog) | F4 |
| `bps.org.uk` | efecto unidad, Peters, Stewart 2009, Bartels 2018 | F4 |
| `business.columbia.edu` | Kivetz, Urminsky y Zheng 2006: «illusionary goal progress» | F3 |
| `cgap.org` | gamificación y diseño para personas de bajos ingresos (Wilmer abrió `www.cgap.org` el 6 oct; este es el dominio sin `www`) | F2 |
| `csd.wustl.edu` | página del experimento de Colombia (se usó RePEc) | F3 |
| `cutimes.com` | encuesta de 2019 sobre avisos y borrado de apps | F3 |
| `dspace.mit.edu` | Berg y Zia | F4 |
| `home.uchicago.edu` | efecto unidad, Peters, Stewart 2009, Bartels 2018 | F4 |
| `povertyactionlab.org` | Berg y Zia | F4 |
| `repository.essex.ac.uk` | Navarro-Martinez y otros (2011): el abstract original | F4 |
| `repository.tilburguniversity.edu` | efecto unidad, Peters, Stewart 2009, Bartels 2018 | F4 |
| `researchonline.lse.ac.uk` | Drexler, Fischer y Schoar (PDF) | F4 |
| `ssir.org` | Financial Diaries: 2,2 y 2,4 meses contra 2,5 y 2,6 | F4 |
| `static.usc.edu` | documento de trabajo del mismo experimento (WP_2015_018) | F3 |
| `warwick.ac.uk` | Stewart (2009): el resumen original y la metodología | F4 |
| `wrap.warwick.ac.uk` | Stewart (2009): el resumen original y la metodología | F4 |
| `www.centerforfinancialinclusion.org` | IA generativa e inclusión | F4 |
| `www.decisionresearch.org` | efecto unidad, Peters, Stewart 2009, Bartels 2018 | F4 |
| `www.hks.harvard.edu` | ficha del experimento de Colombia (recordatorios de ahorro) | F3 |
| `www.netspar.nl` | Kettle y otros (se abrió en RePEc) | F4 |

### L. Buscadores e índices de artículos (12)

| Host | Qué abre | Frentes |
|---|---|---|
| `api.crossref.org` | artículos y resúmenes alternativos | F2, F4 |
| `api.openalex.org` | artículos y resúmenes alternativos | F4 |
| `api.semanticscholar.org` | artículos y resúmenes alternativos | F4, F6 |
| `core.ac.uk` | artículos y resúmenes alternativos | F4 |
| `doi.org` | artículos y resúmenes alternativos | F2, F4 |
| `europepmc.org` | artículos y resúmenes alternativos | F4 |
| `eutils.ncbi.nlm.nih.gov` | artículos y resúmenes alternativos (resúmenes de Galesic 2009 y Houts 2006) | F4 |
| `openalex.org` | artículos y resúmenes alternativos (mismo servicio, otro nombre de host) | F2, F4 |
| `osf.io` | artículos y resúmenes alternativos | F2 |
| `ssrn.com` | artículos y resúmenes alternativos | F2 |
| `www.ebi.ac.uk` | Europe PMC (lentes de sol y confianza; Galesic y Houts) | F4, F6 |
| `www.researchgate.net` | artículos y resúmenes alternativos | F2, F4, F5, F6 |

### M. Datos de mercado y de Costa Rica (9)

| Host | Qué abre | Frentes |
|---|---|---|
| `canaltech.com.br` | prensa y datos: SINPE 2028, banca abierta, cuota por sistema | F8 |
| `cicom.ucr.ac.cr` | informe de apps de la UCR: base de la cifra de WhatsApp (muestra, método, año) | F4 |
| `datareportal.com` | WhatsApp, velocidad móvil y redes en Costa Rica | F4 |
| `mobiletime.la` | encuesta MICITT (celular propio, internet móvil) | F4 |
| `telecomlead.com` | datos de Omdia (envíos de teléfonos) | F4 |
| `www.oecd-ilibrary.org` | ficha PISA 2022 de Costa Rica | F4 |
| `www.oecd.org` | ficha PISA 2022 de Costa Rica (educación financiera) | F1, F4 |
| `www.speedtest.net` | velocidad móvil mediana (para pesar los 5,3 MB) | F4 |
| `www.sutel.go.cr` | informe anual de SUTEL | F4 |

### N. Fotos libres, archivo, redes y guías de arte generado (19)

| Host | Qué abre | Frentes |
|---|---|---|
| `archive.org` | páginas archivadas | F2 |
| `commons.wikimedia.org` | fotos con licencia libre (carretas, pulperías, casas de barrio, chanchitos) | F5, F6 |
| `cookbook.openai.com` | guía oficial de prompts de imagen del fabricante del generador | F5 |
| `developers.openai.com` | guía oficial de prompts de imagen del fabricante del generador | F5 |
| `openai.com` | guía oficial de prompts de imagen del fabricante del generador (se resolvió con `raw.githubusercontent.com`) | F5 |
| `pixabay.com` | fotos libres de lugares de Costa Rica | F5 |
| `platform.openai.com` | guía oficial de prompts de imagen del fabricante del generador | F5 |
| `unsplash.com` | fotos libres de lugares de Costa Rica | F5 |
| `upload.wikimedia.org` | fotos con licencia libre | F5, F6 |
| `web.archive.org` | páginas archivadas | F2 |
| `www.behance.net` | portafolios de ilustradores y estudios ticos | F5 |
| `www.etsy.com` | fotos de chanchitos y talleres | F6 |
| `www.facebook.com` | cuentas de marcas | F6 |
| `www.flickr.com` | fotos de chanchitos y talleres | F5, F6 |
| `www.instagram.com` | portafolios y cuentas de marcas | F5, F6 |
| `www.pexels.com` | fotos libres de lugares de Costa Rica | F5 |
| `www.pinterest.com` | portafolios, fotos de chanchitos y talleres | F5, F6 |
| `www.tiktok.com` | cuentas de marcas (Duolingo y otras) | F2, F6 |
| `www.youtube.com` | videos | F2, F6 |

## 4. La red deja pasar (no hace falta abrirlos)

19 hosts. Los informes los dieron por bloqueados, pero `curl` llega. En la próxima verificación se pueden leer con `curl` (así leyó F7 las páginas de `support.google.com`). No se leyó ninguna página: solo se midió el alcance.

### 4.1. Se leen con `curl`

| Host | `curl` | Qué frente lo dio por bloqueado | Nota |
|---|---|---|---|
| `support.google.com` | 200 | F7, F8 (lector: `EGRESS_BLOCKED`; F7 lo leyó por `curl`) | Páginas que se pidieron: 13634885, 9876821, 16597822, 13849271, 14993590, 10788890, 10787469, 14151465, 10144311, 10208820, 10964491, 9888170, 9306917, 6334282, 9859372, 11926878. |
| `support.apple.com` | 200 | F8 (lector: `EGRESS_BLOCKED`) | Guías de Atajos: la lista completa de automatizaciones que corren sin preguntar y los disparadores Transaction, Communication y Event. |
| `discussions.apple.com` | 301 (a `/welcome`) | F8 | La raíz redirige a la página de bienvenida. Los hilos de Atajos y Wallet no se probaron. |
| `github.com` | 400 | F5, F7 (403) | La raíz da 400 del proxy de GitHub: cuenta como abierto. F1 y F6 también lo vieron abrir. |
| `api.github.com` | 200 | F5, F7 (403) |  |
| `delfino.cr` | 200 | F2 | F1, F5 y F6 lo leyeron. `www.delfino.cr` sí está cerrado (sección 3, tema D). |
| `developer.android.com` | 200 | F8 | F8 dice que abre, pero el lector no llegó al texto de `NotificationListenerService` (337 000 caracteres, tres intentos). Se puede leer por partes con `curl`. |
| `www.ncbi.nlm.nih.gov` | 200 | F6 (PMC) | Solo se probó la raíz. `pmc.ncbi.nlm.nih.gov` sigue cerrado (sección 2, fila 13). |

### 4.2. La red pasa, pero el propio sitio rechaza a `curl` o pide cookies

Abrirlos en el entorno **no cambia nada**: el rechazo viene del sitio, no del proxy. No se probó ningún rodeo.

| Host | `curl` | Qué frente lo dio por bloqueado | Qué pasa |
|---|---|---|---|
| `academic.oup.com` | 403 | F2, F4 | 403 del sitio: reto de Cloudflare (`cf-mitigated: challenge`). |
| `dl.acm.org` | 403 | F2 | Ídem. |
| `journals.sagepub.com` | 403 | F2, F4 | Ídem. F2 pregunta 9 pide abrirlo: no sirve. |
| `onlinelibrary.wiley.com` | 403 | F2 | Ídem. |
| `papers.ssrn.com` | 403 | F4 | Ídem. |
| `www.npmjs.com` | 403 | F7 | Ídem. |
| `www.sciencedirect.com` | 403 | F2 | 403 del sitio (Cloudflare). |
| `inec.cr` | 403 | F4 | 403 del sitio (cabeceras de Akamai). |
| `www.bncr.fi.cr` | 000 (el túnel abre; `curl` sale con error 92) | F2, F8 (F3: 503) | El sitio corta la conexión HTTP/2. La red no lo bloquea. |
| `link.springer.com` | 303 (a `idp.springer.com`) | F6 | El sitio manda a fijar una cookie. No se siguió la redirección. |
| `pubmed.ncbi.nlm.nih.gov` | 200 | F4, F6 (F2: «pared de cookies») | La raíz responde. F2, F4 y F6 vieron una pared de cookies o de JavaScript en los resúmenes: no se probó. |

## 5. Qué se verifica cuando Wilmer los abra

Afirmaciones que cada informe dejó en [R], [NV] o como hueco por un host cerrado. «§» es la sección del informe. Entre paréntesis, el host que las destrabaría. Lo que ya se puede repasar con `curl` va al final.

### F1 · Bienvenida y más arte (`F1-bienvenida.md`)

- §1 «Bienvenidas reales» [R]: palabras, pasos y arte de las bienvenidas de Duolingo, Headspace y Finch; y el hueco «sin bienvenida real vista» (`mobbin.com`, `screensdesign.com`, `tearthemdown.substack.com`, `lazyweb.com`, `goodux.appcues.com`, `craftinnovations.global`).
- §2 «Estudios cercanos sobre apariencia y confianza» [R, todos]: Fogg/Stanford (46,1 % de comentarios sobre el «look»), el estudio de Indonesia, PMC4863498, el estudio EEG PMC11142986, `arxiv.org/abs/2204.10858`; y PISA 2022 de Costa Rica (418 puntos, 43 % bajo el nivel base) [R] (`credibility.stanford.edu`, `ejournal-social.upi.edu`, `pmc.ncbi.nlm.nih.gov`, `www.arxiv.org`, `www.oecd.org`).
- §3 Gaps: porcentajes oficiales de ahorro de WebP y AVIF (`developers.google.com`).
- §4 Identidad: la Ley 10.693 y si dice «paredes gruesas, techos de teja y corredores» o solo lo dice Teletica [NV] (`crhoy.com`, `bufetedecostarica.com`); carreta, proclamación de 2005 contra inscripción de 2008 [R] (`ich.unesco.org`); «colocho sarchiseño» y viajes de café [R] (`elmundo.cr`); lista y fechas de símbolos nacionales [R] (`observador.cr`); crítica del «excepcionalismo verde» [R] (`revistas.ucr.ac.cr`, `kimuk.conare.ac.cr`, `revista.drclas.harvard.edu`); una guía oficial de identidad visual, hoy sin fuente (`www.mep.go.cr`, `www.dircultura.go.cr`).
- §5 Progreso: UbiFit Garden (CHI 2008) y Nunes y Drèze, del resumen [R] o [V*] al PDF original (`makeabilitylab.cs.washington.edu`, `msbfile03.usc.edu`).
- §6 Hojas: las guías actuales de Material 3, Atlassian, ServiceNow y Carbon sobre ilustración en modales (`m3.material.io`, `atlassian.design`, `horizon.servicenow.com`, `carbondesignsystem.com`).

### F2 · El tarrito como compañero (`F2-tarrito.md`)

- §1 Charlie: el pingüino, el tono, la fecha de cierre, si la compró Chime, si sigue activa [R] (`techcrunch.com` y los siete que van con él, fila 12 de la sección 2); FinKitty, «monstruo de la deuda» [R] (`finkitty.com`, `feedbagel.com`, `hunted.space`); Owed+ y «Gus» (`mwm.ai`); Cleo, los 17 millones de dólares [NV] (`www.ftc.gov`) y los comediantes que le escriben (`sifted.eu`).
- §2 Evidencia: culpa en Duolingo (arXiv 2203.16175) [NV] (`arxiv.org`); rachas rotas, siete estudios (`www.colorado.edu`, `udspace.udel.edu`); patrones oscuros (arXiv 1907.07032); futuro yo, Hershfield 2011 y la réplica de 2020 [NV] (`pages.stern.nyu.edu`, `www.stern.nyu.edu`); oso polar virtual (`tawannadillahunt.com`); agentes pedagógicos (`www.frontiersin.org`); Pitardi y otros (`emerald.com`, `research.hanken.fi`); juegos, gamificación y capacidad financiera (`cgap.org`, `www.bostonfed.org`, `www.newyorkfed.org`); Duolingo, 2,4 y 3,6 veces con racha de 7 días (`blog.duolingo.com`) y usuarios activos de 2026 (`www.sec.gov`, `www.globenewswire.com`).
- §3 Deuda y estrés: Moorhouse y otros, el ~20 % preocupado, la muestra y comunitaria contra privada [NV] (`www.ivey.uwo.ca`, `wlu.ca`, `wealthprofessional.ca`, `winnipeg.ctvnews.ca`); Dai, Milkman y Riis, «empezar de cero» [NV] (`faculty.wharton.upenn.edu`); estigma de deuda y salud mental (`pmc.ncbi.nlm.nih.gov`).
- §5 Encaje cultural: «los personajes de educación financiera en Costa Rica son para niños» [NV] (`crhoy.com`); el voseo cae entre menores de 30, dato de 2016 [R] (`repository.lib.ncsu.edu`); la mascota «El Verdugo» (`revistas.uned.ac.cr`).
- «Caminos nuevos» y «La posición contraria»: Finch durante 9 meses (`research.chalmers.se`); Garretson y Niedrich, la confianza en el personaje pesa más con marca nueva [R] (`repository.lsu.edu`); «confirmshaming» (`www.deceptive.design`).
- Pregunta 9 del informe: pide abrir 12 hosts. Once sirven. `journals.sagepub.com` no, porque lo rechaza el propio sitio (sección 4.2).

### F3 · Las pantallas rediseñadas (`F3-pantallas.md`)

- §1 «Ya pagué»: la ayuda de YNAB, el interés se calcula solo y se corrige [NV] (`support.ynab.com`); Undebt.it [NV] (`undebt.it`); Debt Payoff Planner pide el capital con una estimación sugerida [R] (`www.debtpayoffplanner.com`); Monarch (`help.monarch.com`). **[7 oct: `support.ynab.com` y `debtpayoffplanner.com` abrieron y se leyeron; `undebt.it` da 406 desde el propio sitio y sigue sin leerse.]**
- §2 Bancos ticos: BAC, vocabulario y regla del 3,5 % de amortización mínima [R] o sin leer (`baccredomatic.com`) **[7 oct: BAC se leyó; el 3,5 % es de BAC Nicaragua; Promerica da 403 con reto de bot, sigue sin leerse]**; Promerica, «abono extraordinario» (`promerica.fi.cr`); Scotiabank, orden en que se aplica un pago (`cdn.agilitycms.com`, `www.lawinsider.com`); BCR (`somos.bancobcr.com`); el Decreto 35867 oficial, hoy solo una copia (`sinalevi.go.cr`, `www.leybook.com`).
- §5 Consejos que rotan: el experimento de Colombia, 28 %, 43 %, ~10 000 y el texto de los mensajes [R] (`pmc.ncbi.nlm.nih.gov`, `www.hks.harvard.edu`, `static.usc.edu`); Kivetz y otros 2006 [R] (`business.columbia.edu`); la encuesta de 2019 sobre avisos y borrado de apps [NV] (`cutimes.com`).
- §6 Barra de avance: si la pista necesita 3:1 (WCAG 1.4.11 y 2.5.8, «Understanding») (`www.w3.org`, `w3c.github.io`); la barra de Material 3 y la de Primer (`m3.material.io`, `primer.style`).
- «Web push»: funciones programadas de Netlify, límites y cron (`docs.netlify.com`).

### F4 · Caminos nuevos y la posición contraria (`F4-caminos.md`)

- §1 PWA: WebAPK y servicios de Google Play, que cae a un acceso directo sin ellos [R] (`chromium.googlesource.com`); notas de compatibilidad (`firt.dev`, `open-web-advocacy.org`); IA e inclusión [R] (`www.centerforfinancialinclusion.org`; Wilmer ya abrió `www.cgap.org`).
- §2 Contexto tico: WhatsApp 98 %, su base, muestra y año [NV] (`cicom.ucr.ac.cr`, `crhoy.com`); Android 64,02 % contra iOS 35,97 % y los tamaños de pantalla [NV] (`gs.statcounter.com`); OCF «36 % / 29 %» [NV] (`observador.cr`); PISA 2022 [R] (`www.oecd.org`, `www.oecd-ilibrary.org`); celular propio 92,9 % [R] (`mobiletime.la`); envíos de Samsung [R] (`telecomlead.com`); informalidad (`revistaeyn.com`).
- §3 Posición contraria: Stewart 2009, «70 % menos» [NV] (`wrap.warwick.ac.uk`); Hershfield y Roese 2015 y Navarro-Martinez 2011 [NV] (`www.kellogg.northwestern.edu`, `repository.essex.ac.uk`); Houts, Galesic, Peters y Rey [NV] (`pmc.ncbi.nlm.nih.gov`, `eutils.ncbi.nlm.nih.gov`, `repository.tilburguniversity.edu`, `www.decisionresearch.org`, `home.uchicago.edu`); Financial Diaries, 2,2 y 2,4 meses contra 2,5 y 2,6 [NV] (`ssir.org`).
- §4 Caminos: el camino 4, Drexler, Fischer y Schoar [R] (`researchonline.lse.ac.uk`) y Berg y Zia (`blogs.worldbank.org`); el camino 8, banca abierta [R] (los hosts que anotó F8: `armor-aml.com`, `fiskil.com`, `tilopay.com`).

### F5 · Dirección de arte tica (`F5-arte-tico.md`)

- §1 Base visual: crítica del «excepcionalismo verde» [NV] (`revistas.ucr.ac.cr`); la ficha de la carreta (`ich.unesco.org`); portafolios de ilustradores, que no se hallaron abiertos [NV] (`pupila.co`, `nobrow.net`, `www.behance.net`); textos oficiales del MCJ y los museos (`www.mcj.go.cr`, `www.musarco.go.cr`, `www.madc.cr`, `www.museosdelbancocentral.org`); fotos libres de carretas, pulperías y casas (`commons.wikimedia.org`, `upload.wikimedia.org`).
- §5 Personaje de marca: «hay muchos cerditos en marcas de finanzas», solo se comprobó uno [NV]; fotos de los talleres (`teletica-static.ray.media`, `static3.teletica.com`).
- §7 App nativa: Lottie con imágenes en base64 y funciones que no soporta [NV] (`docs.lottiefiles.com`); Rive, runtimes y máquinas de estado [NV] (`rive.app`).
- §8 y §9 Prompts: la guía oficial de prompts de imagen del fabricante del generador, para comprobar si «redibuja y no respeta tamaños» viene de la guía o del uso (`openai.com`, `platform.openai.com`, `cookbook.openai.com`, `developers.openai.com`). El cuaderno de ejemplos sí se leyó en `raw.githubusercontent.com`.
- §10 Sesgo regional: la cobertura parcial (61 %) del censo 2022 y los porcentajes de población indígena y afrodescendiente (`elmundo.cr`).

### F6 · Personaje de marca (`F6-personaje.md`)

- §1 Chanchito de barro: el Decreto 37824-C, solo prensa [NV] (`sinalevi.go.cr`); «chanchito» como alcancía en Argentina y Chile [NV] (`www.bbva.com`, `www.latercera.com`); los talleres de Alajuelita y Santa Ana (`www.lateja.cr`, `sumerlabs.com`, `hechopormujeres.cr`).
- §2 Marcas con personaje: Charlie, dos versiones del final [R] (`techcrunch.com`); Fintual y «Juemes» [R] (`chocale.cl`); Garretson y Niedrich [NV] (`repository.lsu.edu`); Duolingo anima con Rive [NV] (`blog.duolingo.com`); el pato de Aflac y los cerdos de NatWest (`www.warc.com`, `thefinanser.com`).
- §3 Legal, todo [NV] o [I]: Ley 7978 art. 7 y Ley 6683 (`sinalevi.go.cr`, `www.mag.go.cr`, `www.wipo.int`); anterioridades del tarrito y del chanchito (`www.registronacional.go.cr`, `branddb.wipo.int`); de quién es un dibujo hecho con un modelo de imagen (`www.copyright.gov`).
- §4 Gaps y §6: si un personaje con lentes oscuros da desconfianza, la muestra y el tamaño del efecto [R] (`pmc.ncbi.nlm.nih.gov`, `www.ebi.ac.uk`, `www.researchgate.net`; `link.springer.com` pide cookie).
- §5 Rive o Lottie: tamaños «10 a 15 veces» y Metal contra Core Animation [NV] (`callstack.com`, `rive.app`, `lottiefiles.com`).

### F7 · App nativa (`F7-nativa.md`)

- «Quién puede publicar», punto 4 de «Lo que se sabe y lo que no» y subsección 6 (Google Play): si la cuenta de organización es «recomendada» o «exigida» desde el 17 jul 2024 («must register as an Organization») [R] contra la lectura por `curl`; declaración de funciones financieras y Data safety [R] (`play.google`, `orangeoma.zendesk.com`, `groups.google.com`, `bugfender.com`; con `curl`, `support.google.com`).
- «Quién puede publicar», subsecciones 2 y 5 (Apple): si una persona física puede inscribirse desde Costa Rica [NV] (ningún host lo cierra: va al abogado); los planificadores de deuda publicados por personas y si Undebt.it tiene app nativa [R] (`itunes.apple.com`, `www.undebt.it`).
- §1 Superficies: avisos y alarmas con ahorro de batería agresivo en Samsung, Xiaomi y Huawei [NV] (`dontkillmyapp.com`, `developer.huawei.com`, `source.android.com`).
- §3 Animación: licencia, precio del editor y tamaño de los runtimes de Rive [NV] (`rive.app`); documentación de Lottie (`airbnb.io`).
- §5 Políticas: Ley 8968 y PRODHAB, solo un resumen del buscador [NV] (`www.prodhab.go.cr`).
- §6 Tecnología: el número y la fecha de Compose Multiplatform 1.8.0 estable en iOS [NV] (`blog.jetbrains.com`); la documentación oficial de React Native, Flutter, Expo y Capacitor (`reactnative.dev`, `docs.flutter.dev`, `docs.expo.dev`, `capacitorjs.com`); la fecha de salida de iOS 27 (`macrumors.com`).
- Pregunta 1 del informe: recomienda abrir `support.google.com` y `play.google`. El primero ya abre con `curl`; falta el segundo.

### F8 · Captura automática en una app nativa (`F8-captura.md`)

- §1 iPhone: la lista completa «The following automations can be run automatically» (si «Notification» está, el nombre «Do Not Disturb», la versión y la fecha de la guía) y las guías de Transaction, Communication y Event triggers en iOS 27 [NV] (`support.apple.com`, con `curl`); los hilos de Atajos y Wallet (`discussions.apple.com`, con `curl`).
- §2 FinanceKit: los criterios completos del formulario [NV] (`idmsa.apple.com` pide iniciar sesión: no cambia nada).
- §4 Android: la palabra «temporal» en la excepción de SMS (página 10208820), «lo autónomo está prohibido» (10964491), información sensible (9888170), Data safety (10787469) y si hay una regla propia para el acceso a notificaciones [NV] (`support.google.com`, con `curl`; `play.google`); si Android 15 tacha los números de autorización de los avisos de compra [NV] (`www.androidauthority.com`); la «política restringida» de Play [NV] (`ptkd.com`); `NotificationListenerService` en perfiles de trabajo, poca RAM y Android Q [NV] (`developer.android.com`, con `curl` por partes).
- §5 Bancos: los términos de BN Alertas Financieras, el PDF dio 503 [NV] (`bncontrol.bncr.fi.cr`; `www.bncr.fi.cr` corta la conexión); los avisos de Promerica, Davivienda y DAVIbank [NV] (`promerica.fi.cr`, `davivienda.cr`, `davibank.cr`); banca abierta [NV] (`armor-aml.com`, `fiskil.com`, `tilopay.com`); cuota Android/iOS, 64/36 contra 69/31 [NV] (`gs.statcounter.com`); SINPE 2028 (`crhoy.com`, `canaltech.com.br`).
- §6 Privacidad: Ley 8968 y su reglamento, arts. 2, 5, 9 y 10, solo de segunda mano [NV] (`prodhab.go.cr`, `sinalevi.go.cr`, `pgr.go.cr`, `archivonacional.go.cr`, `micitt.go.cr`, `tse.go.cr`, `sutel.go.cr`, `devmep.mep.go.cr`, `pwc.com`, `bufetedecostarica.com`, `consentstack.io`, `iapp.org`, `scielo.sa.cr`; el informe no separó qué buscaba en cada uno).
- Apps de captura (Bluecoins, Wallet de BudgetBakers, finerd): campos de «Transacción» y notificaciones (`ram.bluecoinsapp.com`, `new.bluecoinsapp.com`, `support.budgetbakers.com`, `help.finerd.ai`, `getfinny.app`, `www.idropnews.com`, `help.travel-spend.com`, `apt.izzysoft.de`, `onesignal.com`).

### Lo que se puede repasar hoy con `curl` (no depende de Wilmer)

- F7 «Quién puede publicar» (punto 4 y subsección 6) y F8 §4: las páginas de `support.google.com` (la lectura que F7 hizo por `curl` y el escéptico de F7 no pudo reproducir). La cuenta de organización pasa de [curl]/[R] a [V] si un segundo agente reproduce la lectura.
- F8 §1: `support.apple.com` (la lista de automatizaciones que corren sin preguntar). Sin esa lista completa, «Notification» no se puede dar por ausente.
- F8 §4: `developer.android.com`, el texto de `NotificationListenerService` leído por partes.

## Cómo llegué aquí

- **Qué supuse.** Que `curl` por el proxy del entorno dice lo que ve un agente en la red: `000` con CONNECT 403 es bloqueo de red, 2xx a 4xx del sitio es red abierta. Que el 403 de los ocho sitios que lo dan viene de ellos y no del proxy: lo comprobé en las cabeceras (Cloudflare y Akamai) y en que el CONNECT dio 200. Que los hosts de las tablas de cada informe son los que ese frente dio por bloqueados; saqué los hosts de la primera columna de cada tabla y de las líneas que los informes llaman bloqueos, y revisé a mano contra los totales que ellos mismos reportan (F1 30, F2 104, F3 25 más `pgrweb.go.cr`, F4 50, F5 52, F6 94, F7 36, F8 48).
- **Qué pesé más.** El código de `curl` y la cabecera del proxy, antes que lo que dijo cada informe. Por eso la sección 4 contradice a seis informes.
- **Dónde tengo dudas.** (1) Probé solo la raíz de cada host y desde un momento: un host que hoy responde puede rechazar ciertas páginas, y uno cerrado puede abrirse si Wilmer cambia la lista. (2) La asignación de cada host a un tema y la redacción de «qué abre» es mía, a partir de lo que cada informe dijo que iba a buscar; en F8 el investigador no separó qué buscaba en cada host de un grupo. (3) El orden de la sección 2 es criterio mío, no evidencia. (4) No comprobé que el entorno acepte comodines ni que abrir un host alcance para que el lector de los agentes lo lea.
- **Sesgos.** Prioricé lo que toca decisiones de Wilmer que nombró la tarea (tiendas, cultura tica, Rive y Lottie, leyes, bienvenidas), y eso puede haber subido hosts de un solo frente por encima de hosts que cinco frentes pidieron (por ejemplo `crhoy.com` y `pmc.ncbi.nlm.nih.gov`, que sí quedaron en la sección 2).
- **Skills.** Revisé la lista y no cargué ninguno: el entregable es una nota en Markdown en una ruta del repo y los de página, gráfico o documento compartido no aplican. Este archivo no pasó por `revisor-entrega` (regla 12): lo hace la coordinación.
