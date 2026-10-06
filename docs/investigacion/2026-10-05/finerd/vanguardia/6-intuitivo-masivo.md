# Vanguardia 6 · «Intuitivo como WhatsApp»: qué lo hace fácil y qué dice la investigación para quien no sabe de finanzas ni de teléfonos

*Corregido el 6 oct con el veredicto del escéptico (`escepticos/intuitivo-masivo.md`): 20 cambios aplicados (lo de fondo: CGAP trae 8 ideas a probar y no 9, y sus 21 principios son una «versión 1.0» armada con socios y con apps que ya existían, no «probados» con gente de poca lectura; el dato de Medhi lleva la corrección de r5; «intereses» sale 59 veces en la v7.55; el doble toque es un patrón viejo y Liquid Glass es el estilo de iOS, no moda; Instagram está #2–3; y, según la guía de hojas de Apple, deslizar para cerrar es lo esperado, pero 23 de las 27 hojas no tienen botón para salir y ninguna pregunta antes de cerrar con lo escrito). Además, 10 pasajes viejos ajustados para que digan lo mismo.*

Fecha: 2026-10-06. Marcas: [V] fuente primaria leída · [R] solo resumen del buscador · [I] inferencia mía · [NV] no verificado.

Base de Homecoming: capturas de la copia v7.55 a 390 px, de día (`scratchpad/base/{hoy,deudas,plata,progreso}-390-dia.png`; las de noche no las revisé cuadro por cuadro) y el código de esa copia (`scratchpad/copia/app/index.html`), solo leído. Las mismas pantallas, cortadas a 390×844, quedan en el repo en `imagenes/homecoming-*.png` (D1). Ojo: `app/` del repo está en v7.51; todo lo de código que cito es de la v7.55. **No comprobado en iPhone.**

---

## Lo esencial (1 minuto)

1. **Lo que hace fácil a WhatsApp no es un truco nuevo: es no inventar nada.** Pestañas abajo con palabra, listas con el nombre a la izquierda y el dato a la derecha, un botón principal, ✓ para decir «listo», y entrar sin usuario ni clave: «All you need is your phone number - no usernames or logins needed» [V, ficha de la App Store]. Su lema en la tienda: «Simple. Reliable. Private.» [V]. Según un resumen, su equipo se pregunta si cada flujo tendría sentido para alguien con poca experiencia digital [R; el blog de Meta está bloqueado].
2. **Es el idioma de pantalla que la gente ya sabe.** WhatsApp y Facebook pasan los 10 mil millones de descargas en Play; Instagram, los 5 mil millones [V, Play de Costa Rica]. En Costa Rica, el 96 % usa WhatsApp, con pocas diferencias por educación (UCR, 2024) [R].
3. **Homecoming ya habla buena parte de ese idioma**: 4 pestañas abajo con ícono y palabra, «Ya pagué» como botón principal, filas con «›», ✓ con palabra («Apartado ✓»), voseo y palabras de la casa, y ayuda arriba en cada pantalla [V, capturas base].
4. **La guía más útil para este público no es de Meta. Es de CGAP (2016): 21 principios para apps de plata en teléfonos inteligentes**, sacados de prototipos con socios en Pakistán y Myanmar y de apps que ya existían. El PDF dice que es una «versión 1.0», sin ser completa, y está pensado para gente que pasaba de teléfonos de botones a táctiles [V PDF]. En el grupo de expertos estaban IDEO.org, GSMA, Dalberg, la Fundación Gates y Microsoft Research [V]. Tres frases que pesan: «Don't make users feel as if it is their fault», «Display information in digestible chunks» y «Reassure with transaction confirmations» [V].
5. **IDEO.org evitó a propósito los gestos escondidos**: «we held off on using touch-based gestures such as swipes» [V, 2016]. NN/g dice lo mismo: mantener apretado y deslizar no se descubren solos, y siempre tiene que haber otro camino a la vista [V]. Homecoming no usa «mantener apretado» (bien), pero **la hoja «Ya pagué» no tiene botón para salir**: se cierra arrastrando, tocando lo oscuro o con atrás [V, código v7.55].
6. **Le faltan cinco cosas** (sección c): Deshacer justo después de anotar un pago (WhatsApp da 5 segundos [R]; en Homecoming está en otra pestaña), una idea por tarjeta, un botón para salir de las hojas, palabra junto al sol y al engranaje, y esconder los montos con un toque.
7. **Moda de 2025–2026 que no le sirve a este público**: apps armadas alrededor del video (Instagram), pestaña de IA (WhatsApp) y reordenar pestañas. Cuando WhatsApp reordenó las suyas en octubre de 2025, la prensa tituló que le había roto la memoria de la mano a quien usa iPhone [R]. La barra de vidrio translúcido (Liquid Glass) no es moda de una app: es el estilo del sistema iOS; en una PWA, copiarla sería estilo, no facilidad [I].

---

## Cómo lo hice

- **Abrí y leí** [V]: las fichas de WhatsApp, Instagram y Facebook en la App Store (EE. UU.) y en Google Play (Costa Rica); el PDF de CGAP «Smartphones & Mobile Money: Principles for UI/UX Design (1.0)» (52 páginas, octubre 2016); cuatro blogs de CGAP (uno de IDEO.org y uno de GRID Impact en Pakistán); «Build for Billions» de Android (developer.android.com); seis páginas de la guía de diseño de Apple (pestañas, alertas, escritura, retroalimentación, deshacer, primer uso); siete artículos de Nielsen Norman Group (NN/g).
- **Bloqueados** (los marco [R]): todo lo de Meta (whatsapp.com, blog.whatsapp.com, about.fb.com, meta.com, medium.com/designatmeta), design.google, GSMA, la Fundación Gates, IDEO, el artículo SARAL y el PDF de la encuesta CAF-SUGEF-OCF. Lista al final.
- **No repito** lo que ya está: NN/g y Medhi sobre poca lectura y desplazarse (2026-09-30/simplificar, r1–r4), apps de finanzas (D2, D3, D4, D-interfaz) y premios (barridos 1–4). Los cito cuando hace falta.
- **Código**: leí la copia v7.55 para confirmar botones, avisos y textos. No toqué `app/`, `pruebas/`, `servidor/` ni el spec.

## Imágenes

| Archivo | Qué es | Fuente |
|---|---|---|
| `imagenes/van-intuitivo-1.jpg` | CGAP, principio 14. Wave Money (Myanmar): una pantalla para revisar el envío con el botón «Yes, everything is correct»; después, un «recibo» con franja verde «Success», ✓ en la foto de quien recibe y, abajo, «I made a mistake». Easypaisa (Pakistán): ✓ grande al terminar. | CGAP 2016, p. 24 · https://www.cgap.org/sites/default/files/publications/slidedeck/principlesofsmartphonedesign05oct16-161005230428.pdf |
| `imagenes/van-intuitivo-2.jpg` | CGAP, principio 17. El error sale mientras escribís el monto, en rojo debajo del campo («Your current balance is 2,500. Please send a smaller amount»), sin sacarte del paso. | mismo PDF, p. 28 |
| `imagenes/van-intuitivo-3.jpg` | Idea que CGAP propone probar: mostrar el monto con billetes dibujados para quien se enreda con puntos, comas y ceros (Karandaaz, Pakistán). | mismo PDF, p. 36 |

![Wave Money: revisar y recibo](../imagenes/van-intuitivo-1.jpg)
*Wave Money (Myanmar), revisar el envío y recibo con ✓ · CGAP 2016, p. 24 · [V]*

![Error mientras escribís el monto](../imagenes/van-intuitivo-2.jpg)
*Error en rojo bajo el campo mientras se escribe el monto · CGAP 2016, p. 28 · [V]*

![Monto con billetes dibujados](../imagenes/van-intuitivo-3.jpg)
*Monto con billetes dibujados (Karandaaz, Pakistán), idea que CGAP propone probar · CGAP 2016, p. 36 · [V]*

Recortes chicos (27–57 KB), solo de referencia. No van a Homecoming.

---

## (a) WhatsApp, Instagram y Facebook

### Lo que ellos mismos publican

| App | Qué dicen | Marca |
|---|---|---|
| WhatsApp | Ficha de la App Store: subtítulo «Simple. Reliable. Private.»; «used by over 2 billion people across 180+ countries»; funciona «even on slow connections»; «All you need is your phone number - no usernames or logins needed». | [V] |
| WhatsApp | Etiqueta de accesibilidad llena, con 7 funciones: VoiceOver, Control por voz, texto al 200 %, modo oscuro, no depender solo del color, contraste suficiente y reducir movimiento. | [V] (la llena el desarrollador; Apple no la prueba, ver D3) |
| WhatsApp | Rediseño de mayo de 2024, «Keeping WhatsApp fresh, simple and approachable» (Design at Meta). Tres principios: *Fresh* (que se sienta familiar en cada teléfono), *Approachable* (que todos se sientan cómodos) y *Simple*. Probaron más de 35 versiones de color antes de quedarse con su verde. Íconos redondeados de línea. Modo oscuro más oscuro. En Android, la barra de pestañas pasó abajo, como en iPhone. | [R] |
| WhatsApp | «Designing for inclusivity with WhatsApp's product designers» (Design at Meta): al diseñar se preguntan si un flujo tendría sentido para alguien con poca experiencia digital y cómo simplificar más (con mis palabras: viene de un resumen). Agregaron idiomas que casi ninguna app trae (amárico, oromo, hausa). | [R] |
| Instagram | Octubre de 2025: Adam Mosseri anuncia pestañas nuevas, con Reels y los mensajes al centro; según los resúmenes, dice que ordenan la app alrededor de lo que la gente más usa. Wikipedia habla de una prueba en septiembre de 2025 en India y Corea del Sur [R]. La ficha de la App Store no tiene etiqueta de accesibilidad. | [R] · [V ficha] |
| Facebook | Diciembre de 2025: el rediseño más grande en años, para «cortar el desorden». Lo más usado va a la barra de abajo (Reels, Amigos, Marketplace, Perfil) y se puede dar «me gusta» con doble toque, como en Instagram. La ficha de la App Store no tiene etiqueta de accesibilidad. | [R] · [V ficha] |

Cuánta gente las usa [V, fichas leídas el 6 oct 2026]:

| App | Google Play (tienda de Costa Rica) | App Store (EE. UU.) |
|---|---|---|
| WhatsApp | 10 mil millones+ descargas · 4,7 · 245 M reseñas | 4,7 · 19 M · #2 en Redes sociales |
| Instagram | 5 mil millones+ · 4,4 · 170 M | 4,7 · 30 M · #2–3 en Foto y video (cambia por hora) |
| Facebook | 10 mil millones+ · 4,7 · 187 M | 4,5 · 29 M · #3 en Redes sociales |

En Costa Rica: 96 % usa WhatsApp y 95 % «de manera intensa», con pocas diferencias por género, zona o nivel educativo (CICOM-UCR, «Nuestras apps de cada día 2024», según crhoy y El Observador) [R]. Por eso «como WhatsApp» es un buen norte: es lo único que casi todo el país sabe usar [I].

### Los patrones que hacen que «no haya que aprender»

| # | Patrón | Qué se ve y qué pasa al tocar | Desde cuándo · quién | ¿Lo usa Homecoming? (evidencia) | ¿Sirve o es moda? |
|---|---|---|---|---|---|
| 1 | **Pestañas abajo, con ícono y palabra** | WhatsApp: Chats, Novedades, Comunidades, Llamadas, Ajustes [R, los nombres]. Tocar cambia de sección y, al volver, estás donde te quedaste: «preserving the current navigation state» [V, Apple]. | iPhone desde 2007 [I]; WhatsApp en Android la pasó abajo en 2024 [R]. | **Sí.** Hoy, Deudas, Tu plata, Progreso, la elegida con fondo celeste [V base]. | Sirve y dura. Apple: «Use single words whenever possible» [V]. NN/g: «Icon labels should be visible at all times» [V]. |
| 2 | **Lista de filas** | Nombre a la izquierda, dato a la derecha, una línea gris abajo; toda la fila se toca. En WhatsApp: el chat, el último mensaje en gris, la hora a la derecha y el globito de no leídos [I, uso común; no vi captura]. | De siempre en iOS y Android [I]. | **Sí.** «Tus deudas», «Cuánto va a cada deuda», «Historial de pagos», «Gastos del año», con «›» [V base]. | Sirve y dura. |
| 3 | **Un botón principal a la vista** | WhatsApp: botón verde redondo para chat nuevo [I, uso común; no vi captura]. Instagram: el «+» (en 2025–26 lo subieron arriba [R]). | De siempre [I]. | **Sí.** «Ya pagué», ancho e índigo, dentro de la tarjeta del próximo pago [V base Hoy]. CGAP 5: los menús deben «focus on “doing”» [V]. | Sirve y dura. |
| 4 | **✓ como estado** | WhatsApp: un ✓ gris es enviado, dos grises es que llegó, dos azules es que lo vieron [R]. | WhatsApp, más de 10 años [I]. | **Sí.** «Apartado ✓», «Listo: {nombre} pagado ✓» y la frase «El ✓ aparece solo cuando anotás el pago o lo que apartaste» [V base Tu plata, código]. | Sirve: es el símbolo que la gente ya lee todos los días [I]. Dura. |
| 5 | **Hoja que sube desde abajo** | WhatsApp 2024: los adjuntos en una bandeja que se agranda, en vez de una pantalla entera [R]. | Apple y Android la traen de serie [I]. | **Sí.** Todas las hojas, con manija arriba («Ya pagué», «Ajustes») [V captura D1]. | Sirve. Pero ver fila 8. |
| 6 | **Deshacer en el aviso, por unos segundos** | WhatsApp «Accidental Delete» (dic. 2022): después de «Eliminar para mí», 5 segundos para tocar «Deshacer» [R]. | Gmail y otros, hace años [NV]. | **No.** Al anotar un pago sale «Pago anotado. {horas} horas a casa.» por 2,6 s, sin botón [V código]. Deshacer vive abajo, en Progreso → «Historial de pagos» [V base Progreso]. | Sirve y dura. Apple pide deshacer y no preguntar antes de lo que se puede deshacer, pero no habla de avisos de unos segundos [V]. YNAB lo trae en 2026: «one tap to undo» (según D3; lo confirmó el escéptico en ynab.com/whats-new). |
| 7 | **Mantener apretado para más acciones** | WhatsApp: reaccionar, responder, borrar [I, uso común; no vi captura]. | WhatsApp, reacciones desde 2022 [NV]. | **No hay** [V código: no hay long press]. | Bien que no. NN/g: «not all users will know this»; siempre otro camino visible [V]. |
| 8 | **Gestos: deslizar, arrastrar** | WhatsApp: deslizar un mensaje para responder [NV]. | — | **A medias.** Las hojas se cierran arrastrando o tocando lo oscuro. La hoja «Ya pagué» trae un solo botón, «Anotar el pago»; no tiene «Cancelar» ni «Cerrar» [V código v7.55; captura D1]. | Arrastrar para cerrar es lo esperado: «People expect to swipe vertically to dismiss a sheet» (Apple) [V]. El riesgo es no tener botón y perder lo escrito sin aviso. Apple: «Cancel (or Close)» «is common in most sheets», y hay que preguntar si hay cambios sin guardar [V]. IDEO.org, con una agente de Uganda que no se sentía cómoda con teléfonos inteligentes: rozaba sin querer el botón de atrás y «became confused about why the screen kept changing abruptly» [V]. CGAP en Pakistán: la «X» para cerrar no se entendía; para cancelar, sí [V]. |
| 9 | **Doble toque para «me gusta»** | Instagram; Facebook desde dic. 2025 [R]. | — | No aplica. | Patrón viejo de Instagram [NV]: dura, pero está escondido. No sirve aquí. |
| 10 | **Estado vacío que dice qué hacer** | Android: «Avoid empty states using starter, educational, or best match content» [V]. Apple: «Provide clear next steps on any blank screens» [V]. NN/g 2021: el vacío dice qué pasa, enseña y da el camino [V]. | — | **Sí en los textos**: «Todavía no tenés ahorro de emergencia. Empezá con lo que puedas: cualquier monto cuenta.», «Todavía no anotaste pagos de esta deuda.» [V código]. Si cada uno trae un botón al lado: [NV] (las capturas base tienen datos de ejemplo). | Sirve y dura. |
| 11 | **Entrar sin crear nada** | WhatsApp: solo el número [V]. | WhatsApp desde el principio [I]. | **Sí, más todavía**: ni cuenta ni número; todo en el teléfono [V CLAUDE.md]. Ya es ventaja (D3, «Lo que ninguna hace», punto 3). | Sirve y dura. |
| 12 | **Funciona con mala señal** | WhatsApp: «even on slow connections» [V]. Android: «make your app usable offline» [V]. | — | **Sí, sin internet** (PWA). Pero la primera descarga pesa ~5,3 MB (3,57 MiB comprimido), sin medir en 4G [V CLAUDE.md]. | Sirve. El peso es un pendiente que ya decide Wilmer. |
| 13 | **No mover las cosas de lugar** | El contraejemplo: WhatsApp reordenó pestañas en iPhone (oct. 2025) [R]; Instagram movió el «+» [R]. | — | Las 4 pestañas están quietas desde v7.34 [V CLAUDE.md]. | Lección que dura. Ya salía en D2 (BCR, Davivienda, Coopenae) y D3 (Monzo, YNAB). |
| 14 | **Notas de voz** | Mantener apretado el micrófono [I, uso común; no vi captura]. | — | **No hay voz** [V código: no hay `speechSynthesis`]. | Para quien casi no lee, la voz pesa mucho (Medhi, en r2; Google NBU [R]). El público de Homecoming sí lee; prioridad baja [I, igual que r2]. |

---

## (b) Investigación y guías

### Quién es quién

| Fuente | Año | Qué es | Gente detrás | Marca |
|---|---|---|---|---|
| CGAP, «Smartphones & Mobile Money: Principles for UI/UX Design (1.0)» | Oct. 2016 | 21 principios y 8 ideas a probar, con capturas de prototipos y de apps que ya existían | Prototipos con Wave Money (Myanmar) y Karandaaz/GRID Impact (Pakistán); grupo de expertos con IDEO.org, GSMA, Dalberg, Fundación Gates, Microsoft Research (Indrani Medhi Thies), bKash, Orange y otros | [V] |
| IDEO.org (John Won), «Swiping Right» | Nov. 2016 | Lo que aprendieron probando un prototipo en Uganda y mirando el uso de teléfonos en Tanzania y Camboya | Agentes y clientes de dinero móvil | [V] |
| GRID Impact (Alexandra Fiorillo), «3 Customer Insights… Pakistan» | Ene. 2017 | Investigación con más de 60 personas, sobre todo mujeres de pocos ingresos y poca lectura | Pakistán | [V] |
| CGAP, «Top 5 Customer Insights… Human-Centered Design» | Ene. 2015 | Lo que vieron en 8 mercados (el blog nombra Brasil, Pakistán e Indonesia) | Personas de pocos ingresos | [V] |
| Android, «Build for Billions» | Actualizada feb. 2026 (UI) | Guía de Google para mercados donde la red y los teléfonos son flojos | Google | [V] |
| Apple, guía de diseño (HIG) | Vigente | Pestañas, alertas, escritura, retroalimentación, deshacer, primer uso; hojas (la sumó el escéptico) | Apple | [V] |
| NN/g, siete artículos | 2007–2023 (uno revisado en ago. 2026) | Números, errores, confirmaciones, íconos, estados vacíos, menús contextuales, navegación | Consultora de EE. UU. | [V] |
| SARAL (Srivastava y otros, ACM CSCW) | 2021 | Guías para apps inclusivas de gente con poca lectura, sacadas de la literatura | Evaluado con 20 diseñadores, **no** con usuarios | [R] |
| GSMA, «Making mobile internet more accessible for people with reading or writing difficulties» | s. f. | Barreras y cuatro tipos de soluciones | Operadores móviles | [R] |
| Google Next Billion Users (NBU) | 2021–2023 | «Voice Playbook» (jun. 2021); casi 3 mil millones de personas entraron a internet entre 2015 y 2022 | Google | [R] |
| IDEO + Google NBU + Fundación Gates, «Digital Confidence Design Tools» | s. f. | Tarjetas de contexto, de principios y de inspiración para diseñar para gente nueva en internet | — | [R] |
| CAF, SUGEF y OCF, Encuesta de Capacidades Financieras de Costa Rica | 2023 | 1170 personas, en persona (ya citada en r2) | Reguladores y banco de desarrollo | [R] |

No encontré nada de la OCF ni de la SUGEF sobre cómo se usan las apps (pantallas, errores, confusiones). La página de la OCF que abrí solo enlaza la encuesta [V]. El resumen del buscador dice que la encuesta da 93,3 % para SINPE Móvil y 88,6 % para banca móvil [R]; no sé si mide uso o solo conocimiento.

### Tema por tema

#### 1. Números grandes

- **Qué dicen.** CGAP propone probar billetes dibujados: «Visual representation of bills may help those who struggle with periods, commas, and zeros» [V] (`van-intuitivo-3.jpg`). IDEO.org cuenta el error típico: mandar «1 million shillings instead of the 10,000 shillings you intended» por un cero de más [V]. NN/g (2007): escribir los números con dígitos, porque «numerals often stop the wandering eye», y explicar los muy grandes si el público es menos numérico [V]. CGAP 20: todo el detalle en una sola pantalla antes de cerrar [V].
- **Homecoming.** Montos con dígitos y grandes (33,6 px; D-interfaz §4) [V]. Antes de guardar un pago, repite el monto con comas: «Bajan ₡140,000 de Tarjeta BAC. Eso son 17 horas a casa.»; se actualiza mientras escribís [V captura D1, código]. Eso atrapa el cero de más, aunque el campo muestra «140000» sin comas [V captura D1]. **Las horas hacen lo que CGAP buscaba con los billetes**: bajan una cifra de 8 dígitos a una que se entiende (₡140,000 → 17 h) [I]. Pero en Hoy van a 17 px (ya en D-interfaz §6, punto 5).

#### 2. Íconos con texto

- **Qué dicen.** NN/g (2014): «a text label must be present alongside an icon»; los íconos universales son pocos (casa, imprimir, lupa) [V]. CGAP 7: íconos de la zona, probados ahí; en Pakistán «most research participants did not associate “?” with help», y funcionó mejor una persona con audífonos [V]. GSMA: los íconos que no tienen sentido en el lugar son una barrera [R].
- **Homecoming.** Pestañas con palabra [V base]. La ayuda va con palabras, no con «?»: «¿Cómo funciona esta pantalla?» [V base]. **Arriba a la derecha, el sol (tema) y el engranaje (ajustes) van sin palabra**; solo tienen `aria-label` para el lector de pantalla [V base, código]. La casa de «Hoy» es universal según NN/g [V]; la tarjeta de «Deudas» y la bolsa con ₡ de «Tu plata», no [I]. Se salvan por la palabra de abajo.

#### 3. Lenguaje local

- **Qué dicen.** CGAP 2015: «Talk Like People Talk» [V]. CGAP 8: «Choose words that are locally used in everyday discussion»; en Pakistán, «Find Shop» funcionó mejor que «Local Agent» [V]. Apple: palabras simples, sin jerga, y una lista de términos para hablar siempre igual [V]. Android: fechas y unidades según el teléfono [V]. **Ojo con el contrario:** en Pakistán, mujeres preferían la app en inglés porque para ellas el teléfono era algo aspiracional (GRID Impact) [V]. No asumir; probar.
- **Homecoming.** Voseo, «plata», «¿Te cayó plata extra?», «Toca pagar el 5.», «Riteve», «Marchamo», «aguinaldo» [V base]. Quedan palabras de banco a la vista: «intereses» (59 veces en el diccionario en español de la v7.55; m4 contó 40 en una versión anterior), «Lo de más», «36%», «cuota», «mínimo» [V base; m4].

#### 4. Confirmaciones

- **Qué dicen.** CGAP 14: «Allow customers to confirm steps and assure them along the way», con un «recibo» y señales visuales [V] (`van-intuitivo-1.jpg`). IDEO.org: «visual confirmation screens that use vivid color backgrounds to indicate state changes» [V]. Apple: confirmar lo importante («people appreciate getting feedback that confirms a successful Apple Pay transaction»), no lo de rutina; y «Avoid displaying alerts for common, undoable actions» [V]. NN/g (2018, revisado en ago. 2026): preguntar solo ante lo peligroso, y con botones que digan qué pasa («Delete file / Keep file»), no Sí/No [V].
- **Homecoming.** Antes de guardar, la cajita celeste con el resultado [V captura D1]. Las preguntas usan el verbo («Deshacer», «Quitar», «Cancelar») y dicen qué se toca: «¿Quitar {nombre} de tu plan? No anota ningún pago.» [V código]. Después del pago: un aviso oscuro de 2,6 s abajo y los números que ruedan [V código]. En Progreso, la captura base muestra un aviso así encima del contenido («¡Se llenó! Ganaste: Una semana de trabajo.») [V base]. No hay pantalla de «listo» ni Deshacer ahí mismo.

#### 5. Errores sin culpa

- **Qué dicen.** CGAP 17: «Don't make users feel as if it is their fault»; dar el siguiente paso [V] (`van-intuitivo-2.jpg`). CGAP 12: avisar mientras la persona escribe, no al tocar «Siguiente» [V]. NN/g (2023): no usar «invalid, illegal, or incorrect»; mostrar el error cerca del campo; no borrar lo escrito; tono positivo [V]. Apple: nada de «Error 329347»; tono «neutral, approachable», sin acusar [V].
- **Homecoming.** El diccionario no usa «inválido», «incorrecto» ni «error» en sus mensajes [V conteo]. Buenos: «Falta la tasa. Si no la sabés, marcá «No la sé».», «Sin conexión. Probá de nuevo cuando tengas internet.», «Primero anotá tus deudas.» [V]. En «Ya pagué», el aviso «Los intereses y las pólizas no pueden ser más que el pago.» sale mientras escribís [V código]. En la bienvenida, el error sale junto al campo y pone el cursor ahí [V código]. A mejorar: «No se pudo crear el archivo.» y «Ese archivo no es un respaldo de Homecoming.» dicen qué pasó, pero no qué hacer [V].

#### 6. Un paso por pantalla

- **Qué dicen.** CGAP 13: «Keep things simple, focused, and consistent»; Wave Money partió comprar saldo en dos pantallas, «who, then how much», porque en una sola «overwhelmed customers» [V]. IDEO.org: «screens that offer a single focus area for interaction» [V]. Apple: si hay más de una idea, partirla en varias pantallas [V]. SARAL: poca información en pantalla y reconocer en vez de recordar [R]. GOV.UK y Medhi, en r2.
- **Homecoming.** Las 3 preguntas de la bienvenida van una por pantalla (r2). En las pestañas, una tarjeta junta mucho: **«Tu plan» en Deudas** trae el monto, 3 filas, un párrafo, elegir orden con explicación, «¿Por qué este orden?», la lista de 3 deudas, una suma y 3 botones («Cambiar mi pago», «¿Y si…?», «Revisar mi plan paso a paso») [V base Deudas]. «Armá tu plan», paso 1, junta 8–9 cajas (r2; captura D1).

#### Tres más que salen en casi todas las guías

- **Ayuda en el momento** (CGAP 16: «Key instructions should appear at the moment it is needed»; Apple: consejos en contexto en vez de un recorrido largo) [V]. Homecoming la tiene: «¿Cómo funciona esta pantalla?» arriba en las cuatro pestañas [V base].
- **Ver y esconder el saldo** (CGAP 21: dejar «room for users to easily hide their balance on the screen away from the prying eyes of family or others») [V]. Homecoming no lo tiene [V código]. D4 lo leyó en prensa sobre Yape [R] y D2 lo leyó en la ficha de Promerica («Ocultá o mostrá»), sin ver cómo se ve. Con CGAP son tres fuentes; solo CGAP trae imagen.
- **Voz y video** (GSMA, NBU [R]; Medhi en r2). Homecoming no tiene. Prioridad baja para un público que sí lee [I].

---

## (c) Veredicto

### 5 cosas que Homecoming ya cumple

| # | Qué | Evidencia en las capturas base (v7.55, 390 px, día) | Quién lo pide |
|---|---|---|---|
| 1 | **Pestañas abajo con ícono y palabra**, siempre a la vista | Las cuatro: «Hoy», «Deudas», «Tu plata», «Progreso»; la elegida con fondo celeste y letra índigo | Apple, NN/g, WhatsApp [V] |
| 2 | **Un botón principal en Hoy** | «Ya pagué», ancho, índigo, debajo de «₡140,000 · Tarjeta BAC · Toca pagar el 5.» (`hoy-390-dia.png`) | CGAP 5, IDEO.org [V] |
| 3 | **Filas como en WhatsApp** | «Tus deudas» (nombre, «mínimo ₡55,500 · 36% · toca pagar el 5», monto a la derecha, «›»), «Historial de pagos», «Los que llegan una vez al año» | Uso común [I]; D-interfaz [V] |
| 4 | **✓ y palabra, no solo color** | «Apartado ✓»; la barra del ahorro con «1 mes · 2 meses · 3 meses» escritos debajo (`plata-390-dia.png`) | CGAP 6, NN/g, Apple [V] |
| 5 | **Palabras de la casa y ayuda en cada pantalla** | «¿Cómo funciona esta pantalla?» arriba en las cuatro; «Toca pagar el 5.», «¿Te cayó plata extra?», «Riteve», «Marchamo» | CGAP 8 y 16, «Talk Like People Talk» [V] |

De yapa, fuera de las capturas base: «Ya pagué» muestra el resultado antes de guardar (CGAP 20) [V captura D1].

### 5 cosas que le faltan

| # | Qué falta | Evidencia | Quién lo pide | Cómo podría ser (idea, no cambio) |
|---|---|---|---|---|
| 1 | **Deshacer justo donde pasó** | El aviso del pago dura 2,6 s y no trae botón [V código]. «Deshacer el último pago» vive abajo en Progreso (`progreso-390-dia.png`, tarjeta «Historial de pagos») | WhatsApp, 5 s [R]; Apple (pide deshacer; no habla de avisos de unos segundos) [V]; NN/g [V]; YNAB (según D3) [V] | «Pago anotado. 17 horas a casa. **Deshacer**» por unos segundos más. El texto «Deshacer» ya existe en el diccionario. |
| 2 | **Una idea por tarjeta** | «Tu plan» en Deudas: monto + 3 filas + párrafo + elegir orden + explicación + lista de 3 + suma + 3 botones (`deudas-390-dia.png`) | CGAP 13, IDEO.org, Apple [V] | Dejar el monto y una acción; lo demás en hojas. Choca o encaja con 6l (simplificar): decide Wilmer. |
| 3 | **Un botón para salir de las hojas** | «Ya pagué» tiene un solo botón, «Anotar el pago»; se sale arrastrando, tocando lo oscuro o con atrás [V código v7.55; captura D1]. Las capturas base no tienen hojas abiertas. De las 27 hojas del código, 23 no tienen botón para salir y ninguna pregunta antes de cerrar con lo escrito; arrastrar más de 90 px desde cualquier punto cierra [V código v7.55; no comprobado en iPhone]. | Apple, guía de hojas («Cancel (or Close)… common in most sheets»; preguntar si hay cambios sin guardar), IDEO.org, NN/g, CGAP (la «X» no se entiende para cerrar; para cancelar, sí; recorte 2: «✕ Cancel» con palabra) [V] | «Cancelar» con palabra (el texto ya existe) en las hojas con formulario. |
| 4 | **Palabra junto al sol y al engranaje** | Arriba a la derecha, en las cuatro capturas: dos botones cuadrados sin texto | NN/g, CGAP 7 [V] | «Tema» y «Ajustes» debajo, si caben a 320 px [NV]; o probar con 5 personas si se entienden. |
| 5 | **Esconder los montos con un toque** | «₡16,220,000» y «₡140,000» a la vista apenas se abre (`deudas-390-dia.png`, `hoy-390-dia.png`); no hay control para taparlos [V código] | CGAP 21 [V]; Yape y Promerica (D2, D4) | Un ojito que tape montos y deje las horas, o al revés. Preguntarle a la beta primero. |

**También siguen en v7.55** (ya en D-interfaz §6, no los cuento de nuevo): la burbuja «Más abajo» tapa texto en Hoy, Deudas y Tu plata, y las horas de Hoy van chiquitas (17 px). La burbuja ayuda a quien no sabe que hay más abajo. Ojo: de los 48 de 90 de Medhi, 40 nunca habían usado un celular (r5). El problema es dónde cae, no que exista [I].

---

## Vanguardia que dura y moda de este año

### Lo que dura (3 años o más, y sigue): convenciones, no vanguardia

Tenerlo no nos pone adelante; no tenerlo nos deja atrás.

- **Pestañas abajo con palabra.** Apple desde el primer iPhone [I]; WhatsApp en Android se pasó abajo en 2024 [R]. Todos convergen ahí.
- **Filas con el dato a la derecha** y toda la fila tocable.
- **✓ como «listo».** WhatsApp, Wave Money (2016) y los bancos ticos (D2: «✓ verde de con éxito») [V/R].
- **Deshacer por unos segundos.** WhatsApp 2022 [R], YNAB 2026 (según D3; no dice por cuántos segundos), Apple pide deshacer y no preguntar antes de lo que se puede deshacer, pero no habla de avisos de unos segundos [V].
- **Mostrar el resultado antes de guardar.** CGAP 2016 [V]; Homecoming ya lo hace.
- **Errores que no culpan y dicen qué hacer.** Heurística de NN/g de hace más de 30 años, guía de 2023 [V]; CGAP 2016 [V].
- **Entrar sin cuenta y funcionar con mala señal.** WhatsApp desde siempre [V ficha]; Android [V].
- **No mover las cosas de lugar.** Las quejas se repiten en WhatsApp, Instagram, bancos ticos, Monzo y YNAB [R/V].
- **Esconder el saldo.** CGAP 2016 [V], Yape y Promerica hoy (D2, D4).

### Moda de 2025–2026

- **Barra de vidrio translúcido** (Liquid Glass). Es el estilo del sistema iOS: Apple lo puso en su guía de pestañas en julio de 2025 y lo actualizó en diciembre de 2025 y junio de 2026 [V]. En una PWA no llega solo; copiarlo es estilo, no facilidad [I]. Ya en barrido 1.
- **App armada alrededor del video** (Instagram, Reels al centro, 2025–26 [R]). No aplica.
- **Pestaña o botón de IA** (Meta AI en WhatsApp [R]). No aplica hoy.
- **Reordenar pestañas por estrategia del negocio.** Rompe la memoria de la mano [R]. Lo contrario de lo que pide este público.

---

## Ideas para el spec (no son cambios; regla 1: spec primero y vos decidís)

1. **Deshacer en el aviso de «Pago anotado»**, por unos segundos más que hoy (2,6 s). Sin texto nuevo: «Deshacer» ya está en ES y EN. El Deshacer de Progreso se queda; el aviso no es el único lugar.
2. **«Cancelar» con palabra en las hojas con formulario**, empezando por «Ya pagué». Sin texto nuevo: «Cancelar» ya existe.
3. **Probar con 5 personas** si entienden el sol y el engranaje sin palabra, y los íconos de Deudas y Tu plata tapando la palabra (CGAP 7: «Prototype testing in local environments is critical»).
4. **Preguntar en la beta** si quieren esconder los montos (ya propuesto en D4).
5. **Partir la tarjeta «Tu plan»**: una cifra y una acción a la vista, el resto detrás de un toque. Revisar contra 6l antes.

---

## Fuentes evaluadas

| # | Fuente | Qué es · quién publica | Sesgo o interés | ¿Primaria? | ¿La abrí? |
|---|---|---|---|---|---|
| 1 | Ficha de WhatsApp en la App Store (EE. UU.) · https://apps.apple.com/us/app/whatsapp-messenger/id310633997 | Texto y etiqueta de accesibilidad del desarrollador | Marketing; la etiqueta la llena WhatsApp sin prueba de Apple | Sí | Sí (curl) |
| 2 | Fichas de Instagram y Facebook en la App Store (EE. UU.) | Igual | Igual | Sí | Sí |
| 3 | Fichas de WhatsApp, Instagram y Facebook en Google Play (`gl=cr`) | Descargas, nota y reseñas | Google elige qué reseñas mostrar; la nota cambia por país | Sí | Sí |
| 4 | Design at Meta, «Keeping WhatsApp fresh, simple and approachable» (2024) | Blog del equipo de diseño de Meta | Propio: cuenta su versión | Sí | **No: bloqueado** [R] |
| 5 | Design at Meta, «Designing for inclusivity with WhatsApp's product designers» | Igual | Igual | Sí | **No: bloqueado** [R] |
| 6 | Prensa sobre el rediseño de WhatsApp 2024 (Fast Company, Forbes, MacRumors, Creative Bloq, GSMArena) | Medios de tecnología | Repiten la nota de Meta | No | Solo resumen [R] |
| 7 | Prensa sobre «Accidental Delete» (TechCrunch, MacRumors, dic. 2022) | Medios | Repiten la nota de WhatsApp | No | Solo resumen [R] |
| 8 | piunikaweb, «WhatsApp just broke iPhone users' muscle memory» (oct. 2025); WABetaInfo | Blogs de tecnología | Buscan clics; WABetaInfo vive de filtraciones | No | Solo resumen [R] |
| 9 | Prensa sobre Instagram (oct. 2025) y Facebook (dic. 2025), y nota de Meta «Making it Easier to Create, Discover, and Share Content on Facebook» | Medios y Meta | Propio o de segunda mano | Mixta | Solo resumen [R] |
| 10 | CGAP, «Smartphones & Mobile Money: Principles for UI/UX Design (1.0)», oct. 2016 · https://www.cgap.org/sites/default/files/publications/slidedeck/principlesofsmartphonedesign05oct16-161005230428.pdf | Centro de inclusión financiera alojado en el Banco Mundial, con donantes | Promueve la inclusión financiera digital; los ejemplos son de sus socios. Es de la época del paso de teléfonos de botones a táctiles | Sí | **Sí, las 52 páginas** |
| 11 | CGAP, blog «The Power of Smartphone Interfaces for Mobile Money» (G. Chen, oct. 2016) | Igual | Igual | Sí | Sí |
| 12 | IDEO.org en el blog de CGAP, «Swiping Right» (J. Won, nov. 2016) | Brazo sin fines de lucro de IDEO | Le sirve mostrar que el diseño importa (es su oficio) | Sí | Sí |
| 13 | GRID Impact en el blog de CGAP, «3 Customer Insights for Better Mobile Money UI/UX in Pakistan» (A. Fiorillo, ene. 2017) | Consultora de diseño, socia del proyecto | Habla de su propio trabajo | Sí | Sí |
| 14 | CGAP, «Top 5 Customer Insights from CGAP's work in Human-Centered Design» (ene. 2015) | CGAP | Igual que 10 | Sí | Sí |
| 15 | Android, «Build for Billions» (portada, UI, conectividad) · https://developer.android.com/docs/quality-guidelines/build-for-billions | Google | Empuja Material Design y sus herramientas; la frase «más de la mitad en 2G» es de 2023 y suena vieja | Sí | Sí |
| 16 | Apple, HIG: Tab bars, Alerts, Writing, Feedback, Undo and redo, Onboarding; Sheets (la sumó el escéptico) · developer.apple.com | Apple | Empuja sus componentes; escrita para apps nativas, no PWA | Sí | Sí (JSON de la página); Sheets la abrió el escéptico |
| 17 | NN/g: Nielsen 2007 (números), Neusesser y Sunwall 2023 (errores), Nielsen 2018 (confirmaciones, revisado 2026), Harley 2014 (íconos), Kaplan 2021 (estados vacíos), Kaley 2019 (menús contextuales), Budiu 2015 (navegación móvil) | Consultora de usabilidad de EE. UU. | Vende cursos; casi todo con gente de EE. UU. y en computadora | Sí (sus estudios y opinión experta) | Sí |
| 18 | Srivastava y otros, «Actionable UI Design Guidelines… Low-Literate Users» (SARAL), ACM CSCW 2021 | Universidad IIIT Delhi | Académico; evaluado con 20 diseñadores, no con usuarios | Sí | **No: bloqueado** [R] |
| 19 | GSMA, «Making mobile internet more accessible for people with reading or writing difficulties» | Asociación de operadores móviles | Le conviene más uso de internet móvil | Sí | **No: bloqueado** [R] |
| 20 | Google NBU: «Voice Playbook» (2021), blog «anthology of insights» | Google | Promueve productos de voz de Google | Sí | **No: bloqueado** [R] |
| 21 | IDEO + Google + Fundación Gates, «Digital Confidence Design Tools» | Herramientas de diseño | Muestran su método | Sí | **No: bloqueado** [R] |
| 22 | CICOM-UCR, «Nuestras apps de cada día 2024», vía crhoy, El Observador y Semanario Universidad | Universidad pública de Costa Rica | Bajo; lo leí por la prensa | No (prensa) | Solo resumen [R] |
| 23 | CAF, SUGEF y OCF, Encuesta de Capacidades Financieras 2023; página de la OCF | Reguladores y banco de desarrollo | Interés en mostrar avance de inclusión | Sí | Página de la OCF sí [V]; el PDF **no: bloqueado** [R] |
| 24 | Informes propios anteriores (r2, r4, m4, D2, D3, D4, D-interfaz, barridos 1–4) | Este proyecto | Mismo equipo, mismos sesgos | No | Sí |
| 25 | Capturas base v7.55 y código de la copia v7.55 | Este proyecto | Datos de ejemplo; Chromium, no iPhone | Sí | Sí |
| 26 | Wikipedia, «Instagram» | Enciclopedia abierta | Cualquiera edita; de segunda mano | No | La leyó el escéptico con WebFetch, que resume [R] |

## Hosts bloqueados

- `blog.whatsapp.com`, `www.whatsapp.com`, `faq.whatsapp.com` (curl 403; WebFetch EGRESS_BLOCKED)
- `about.fb.com`, `www.meta.com`, `design.facebook.com`, `about.meta.com`, `engineering.fb.com`, `about.instagram.com`, `developers.facebook.com`, `www.facebook.com`
- `medium.com` (Design at Meta)
- `design.google`, `nextbillionusers.google`, `static.googleusercontent.com`, `www.google.com`, `m3.material.io`, `material.io`
- `developers.google.com` (sin conexión; `developer.android.com` sí respondió)
- `www.gsma.com`
- `www.gatesfoundation.org`, `dalberg.com`, `www.ideo.org`, `www.ideo.com`, `ecosystems.ideo.org` (403), `digitalconfidence.design`, `www.mobileagentsofchange.com`, `karandaaz.com.pk`
- `customersguide.cgap.org` (`www.cgap.org` sí respondió)
- `dl.acm.org` (403), `www.semanticscholar.org` (403), `www.shivanikapania.com`, `anupriyatuli.github.io`
- `www.fastcompany.com`, `wabetainfo.com`, `www.cultofmac.com`, `www.business-standard.com`, `www.phonearena.com`, `www.gsmarena.com`
- `crhoy.com`, `observador.cr`, `semanariouniversidad.com`, `cicom.ucr.ac.cr`, `www.ucr.ac.cr`
- `cdn.prod.website-files.com` (PDF de la encuesta CAF-SUGEF-OCF)
- `nextbillion.net`, `www.findevgateway.org`, `www.afi-global.org`, `www.cgdev.org`, `digitalprinciples.org`, `www.microsave.net`, `www.mastercardfdn.org`
- `is1-ssl.mzstatic.com` y `play-lh.googleusercontent.com` (imágenes de las tiendas; por eso no hay capturas de WhatsApp, Instagram ni Facebook)

## Lo que no sé

- **Cómo se ven hoy WhatsApp, Instagram y Facebook por dentro.** No vi una sola captura: las de las tiendas y los sitios de Meta están bloqueados. Lo de la tabla de patrones sale de las fichas [V], de la prensa [R] y del uso común [I].
- **Lo que dicen de verdad los textos de Meta** sobre diseño de WhatsApp: solo el resumen del buscador.
- **Si los principios de CGAP (2016) valen igual en Costa Rica 2026.** Se pensaron para gente que pasaba de teléfonos de botones a táctiles; acá casi todos usan WhatsApp y banca móvil [R]. Creo que los de errores, confirmaciones y una idea por pantalla siguen; los de agentes y USSD no [I].
- **Si los estados vacíos de Homecoming traen botón** junto al texto: las capturas base tienen datos de ejemplo.
- **Si «Tema» y «Ajustes» con palabra caben a 320 px.** No lo medí.
- **Si la gente tica quiere esconder montos.** CGAP lo vio en Asia y África; Yape y Promerica lo traen; nadie le preguntó a usuarios de Homecoming.
- **Qué mide el 93,3 % de SINPE Móvil** en la encuesta CAF-SUGEF-OCF: uso o conocimiento.
- Nada de esto se probó en un iPhone ni con personas. **No comprobado en iPhone.**

## Cómo llegué aquí

- **Supuestos.** Que «intuitivo como WhatsApp» quiere decir «nada que aprender», no «que se vea como WhatsApp». Que el público de Homecoming lee, pero no sabe de finanzas y se cansa con mucho texto (r1, r2, la sesión con la tester). Que la copia v7.55 es lo que Wilmer probó (lo dice E-brief).
- **Qué pesé más.** El PDF de CGAP y los blogs de IDEO.org y GRID Impact, porque son primarios y los leí completos. Ojo: el PDF es una versión 1.0 armada con lo que aportaron socios y con apps que ya existían; las pruebas con gente de pocos ingresos son las de GRID Impact en Pakistán y el prototipo de IDEO.org en Uganda. Después, las guías de Apple y Android y los artículos de NN/g, porque son primarios y cualquiera los puede revisar. Pesé poco la prensa de tecnología, que repite las notas de Meta.
- **Dudas.** Lo de Meta es casi todo [R]: no puedo citar sus principios de primera mano. La tabla de patrones de WhatsApp mezcla lo que sé por uso con lo que confirmé; marqué cada cosa. CGAP tiene diez años.
- **Sesgos que pudieron influir.** Busqué lo que le sirve a Homecoming, no lo que hace grande a WhatsApp (escala, red, efecto de que todos lo usan). Eso no se copia. Como Homecoming ya tiene mucho de esto, pude inclinarme a ver «ya cumple» donde un usuario real se trabaría. Las cinco faltas son las que tienen evidencia de dos o más fuentes; dejé fuera otras más débiles (voz, video, billetes dibujados). Y todos los informes anteriores son del mismo equipo: puedo estar repitiendo nuestras propias ideas.
- No copié textos largos ni imágenes a Homecoming. Las citas en inglés son textuales y cortas.
