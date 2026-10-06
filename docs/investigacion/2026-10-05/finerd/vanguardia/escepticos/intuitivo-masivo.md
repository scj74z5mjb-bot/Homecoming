# Escéptico · «Vanguardia 6 · Intuitivo como WhatsApp»

Fecha: 2026-10-06. Reviso `vanguardia/6-intuitivo-masivo.md`. No lo cambié.
Marcas: [V] fuente primaria leída · [R] solo resumen o fuente de segunda mano · [I] inferencia mía · [NV] no verificado.

**Cómo lo revisé.** Bajé otra vez, con curl, el PDF de CGAP (52 páginas) y lo leí página por página. Abrí los 4 blogs de CGAP, las 3 fichas de la App Store (EE. UU.) y las 3 de Play (Costa Rica), 7 páginas de la guía de Apple (las 6 que cita el informe, más «Sheets»), 3 de «Build for Billions», los 7 artículos de NN/g y la página de novedades de YNAB. Leí el código de la copia v7.55 (`scratchpad/copia/app/index.html`, solo lectura) y miré las capturas base de día y las 3 imágenes guardadas. Lo de Meta, la prensa y la UCR no lo pude abrir: hosts bloqueados y sin búsquedas (se acabó el cupo de la sesión). **Nada comprobado en iPhone.**

---

## En corto

- **Lo primario está bien citado.** Las citas de CGAP, IDEO.org, GRID Impact, Apple, Android y NN/g son textuales, con autor y año correctos. Las cifras de las tiendas calzan, salvo un puesto que cambió. Lo del código v7.55 también calza [V].
- **Lo que no se sostiene:**
  1. **CGAP trae 8 ideas a probar, no 9.**
  2. **«Probados con gente de pocos ingresos y poca lectura»** exagera. El PDF se presenta como «versión 1.0», «not meant to be comprehensive». Se apoya en lo que aportaron sus socios, y varios principios se ilustran con apps que ya existían.
  3. **Medhi, «48 de 90»**, se repite sin la corrección que ya hizo r5: 40 de esos 48 nunca habían usado un celular.
  4. **«intereses», 40 veces**: en la v7.55 son 59 en el diccionario en español.
  5. **Moda mal clasificada.** El doble toque es un patrón viejo, que dura pero no sirve aquí. Liquid Glass es el estilo del sistema iOS desde 2025, no la moda de una app.
  6. **Instagram está #2 en Foto y video**, no #3 (los puestos cambian por hora).
- **Lo que faltó de fondo:** la guía de Apple sobre **hojas** («Sheets»). Responde y es la fuente más directa para el faltante 3. Dice dos cosas a la vez. La gente espera cerrar una hoja deslizando, así que deslizar no es el riesgo. Pero un «Cancel (or Close)» «is common in most sheets», y si hay cambios sin guardar hay que preguntar antes de cerrar. En la v7.55, **23 de las 27 hojas no tienen botón para salir**, y ninguna pregunta antes de cerrar con lo escrito [V código].

---

## Afirmación por afirmación

| # | Afirmación del informe | Veredicto | Evidencia |
|---|---|---|---|
| 1 | Ficha de WhatsApp en la App Store: «Simple. Reliable. Private.», «over 2 billion people across 180+ countries», «even on slow connections», «All you need is your phone number - no usernames or logins needed» | Confirmada | Ficha de EE. UU., bajada el 6 oct ~02:30 UTC [V]. |
| 2 | WhatsApp en la App Store: 4,7 · 19 M · #2 en Redes sociales | Confirmada | [V]. |
| 3 | Instagram en la App Store: 4,7 · 30 M · #3 en Foto y video | Confirmada a medias | 4,7 y 30 M sí. En mi bajada sale **#2** [V]. Los puestos cambian por hora (ver el escéptico de top-tiendas). |
| 4 | Facebook en la App Store: 4,5 · 29 M · #3 en Redes sociales | Confirmada | [V]. |
| 5 | WhatsApp declara 7 funciones de accesibilidad; Instagram y Facebook, ninguna | Confirmada | VoiceOver, Control por voz, texto al 200 %, oscuro, no solo color, contraste, reducir movimiento. IG y FB: «has not yet indicated» [V]. |
| 6 | Play (Costa Rica): WhatsApp 10 mil M+ · 4,7 · 245 M; Instagram 5 mil M+ · 4,4 · 170 M; Facebook 10 mil M+ · 4,7 · 187 M | Confirmada | Notas guardadas en la página: 4,71 / 245 133 356; 4,43 / 169 560 332; 4,71 / 186 820 475 [V]. |
| 7 | PDF de CGAP: 52 páginas, octubre de 2016 | Confirmada | 52 páginas; creado el 6 oct 2016; autores Chen, Fiorillo y Hanouch [V]. |
| 8 | «21 principios… **probados con gente de pocos ingresos y poca lectura** en Pakistán y Myanmar» | **Exagerada** | El PDF «relies heavily on inputs from CGAP partners». Es «the first version (V1.0)», «not meant to be comprehensive», y los principios «continue to be debated, vetted» (p. 6). Varios se ilustran con apps ajenas (Saida con M-Pesa, Chillr) y no con pruebas. Sí hubo pruebas con usuarios en Pakistán, de GRID Impact (pp. 44–47) [V]. |
| 9 | «21 principios y **9** ideas a probar» | **Refutada** | Son **8** (pp. 34–42): PIN, audio, billetes dibujados, redes sociales, empezar simple, autorregistro (ocupa 2 páginas), calificar agentes y soporte por varios canales [V]. |
| 10 | Grupo de expertos con IDEO.org, GSMA, Dalberg, Fundación Gates, Microsoft Research (Medhi), bKash, Orange | Confirmada | p. 52: Won y Wild Sneller (IDEO.org), Hasnain y Camner (GSMA), Fabricant (Dalberg), Kim (BMGF), Medhi Thies (Microsoft Research), bKash, Orange Labs [V]. Son personas de esas casas, no instituciones que firman. |
| 11 | Citas de CGAP: «Don't make users feel as if it is their fault» (17), «Display… Digestible Chunks» (13), «Reassure with Transaction Confirmations» (14), «focus on “doing”» (5), «Prototype testing in local environments is critical» y «?» (7), «Find Shop» y «Local Agent» (8), «who, then how much» (13), «at the moment it is needed» (16), esconder el saldo (21), billetes dibujados | Confirmadas | Textuales, en las pp. 13, 16, 18, 23, 24, 27, 28, 32 y 36 [V]. |
| 12 | CGAP 12: avisar mientras se escribe, no al tocar «Siguiente» | Confirmada | p. 22 [V]. |
| 13 | CGAP en Pakistán: la «X» no se entendía para cerrar; para cancelar, sí | Confirmada | PDF p. 47 y blog de GRID Impact: «test users did not understand… tapping “X” to exit» [V]. |
| 14 | Imágenes `van-intuitivo-1/2/3`: pp. 24, 28 y 36, con lo que describen | Confirmadas | JPG de 26,6 a 56,9 KB, con enlace y página. Lo descrito está en cada recorte [V]. Además el recorte 2 muestra «✕ Cancel» **con palabra**, y el informe no lo usa. |
| 15 | IDEO.org, «Swiping Right» (John Won, nov. 2016): «held off on using touch-based gestures such as swipes», «became confused…», «1 million shillings…», «vivid color backgrounds», «single focus area» | Confirmadas | Blog del 28 nov 2016 [V]. |
| 16 | IDEO.org: «prototipando apps de plata en Tanzania, Uganda y Camboya» | Imprecisa | Probaron un prototipo en Uganda. En Tanzania y Camboya **observaron** cómo se usan los teléfonos [V]. |
| 17 | Anécdota de Uganda como riesgo de cerrar hojas arrastrando | Cita confirmada, uso forzado | La agente «wasn't comfortable actually using» un teléfono inteligente y rozaba el botón de atrás de Android: no era un gesto para cerrar [V]. El público de Homecoming usa WhatsApp todos los días [I]. |
| 18 | GRID Impact (Fiorillo, ene. 2017): más de 60 personas; mujeres de pocos ingresos y poca lectura; preferían el inglés porque el teléfono era aspiracional | Confirmada | «more than 60 users», «low-income and lower-literacy women», «English aligned with the aspirational nature of the phone» [V]. |
| 19 | CGAP «Top 5» (ene. 2015): «Talk Like People Talk», 8 mercados de **Asia, África y América Latina** | Confirmada a medias | Fecha, cita y «8 markets» sí. El texto solo nombra Brasil, Pakistán e Indonesia; «África» no aparece [V]. |
| 20 | Build for Billions: vacíos con contenido, «usable offline», UI actualizada en feb. 2026, «más de la mitad en 2G» de 2023, fechas según el teléfono | Confirmada | UI actualizada el 2026-02-26; conectividad, el 2023-05-09 [V]. |
| 21 | Apple: «preserving the current navigation state» y «Use single words whenever possible» (pestañas); «Avoid displaying alerts for common, undoable actions», «Error 329347» y «neutral, approachable» (alertas); Apple Pay (retroalimentación); «Provide clear next steps on any blank screens», lista de términos, varias ideas en varias pantallas (escritura); consejos en contexto (primer uso) | Confirmadas | [V]. «Error 329347» y «neutral, approachable» están en Alerts, no en Writing; el informe no dice página, así que está bien. |
| 22 | NN/g, 7 artículos: «numerals often stop the wandering eye» (2007); «invalid, illegal, or incorrect» (Sunwall y Neusesser, 2023); «Delete file / Keep file» (2018, revisado en 2026); «a text label must be present alongside an icon», casa/imprimir/lupa e «Icon labels should be visible at all times» (Harley, 2014); «not all users will know this» (Kaley, 2019); Kaplan (2021); Budiu (2015) | Confirmadas | Autores y fechas en cada página; «Confirmation Dialogs», modificado el 2026-08-07 [V]. |
| 23 | YNAB 2026: «one tap to undo» [V, D3] | Confirmada | ynab.com/whats-new, Card Mode, set. 2026 [V]. Pero el autor no la abrió: tenía que decir «según D3». Y no dice que sea por unos segundos. |
| 24 | «Deshacer por unos segundos»: WhatsApp [R], YNAB [V], **Apple [V]** | Confirmada a medias | Apple pide deshacer y que se pueda prever el resultado, y que no se pregunte antes de lo que se puede deshacer. **No habla de un aviso que dura unos segundos**: la vía de iPhone es sacudir o un botón en la barra [V]. Lo de «unos segundos» queda solo con WhatsApp [R]. |
| 25 | v7.55: «Pago anotado. {horas} horas a casa.» por 2,6 s y sin botón | Confirmada | `toast()` pone `textContent` y lo quita con `setTimeout(…,2600)` [V]. |
| 26 | «Deshacer el último pago» vive solo en Progreso | Confirmada | La acción `undo-pay` sale en `paysCardHTML`, que solo usa Progreso. Captura base [V]. |
| 27 | «Ya pagué» trae un solo botón; se sale arrastrando, tocando lo oscuro o con atrás | Confirmada | `shPay` arma un botón; el fondo oscuro tiene `data-action="close"`; arrastrar más de 90 px cierra [V]. |
| 28 | No hay «mantener apretado», no hay voz y no hay forma de esconder montos | Confirmada | No hay long press ni `contextmenu`, 0 `speechSynthesis`, y ningún control de ocultar [V]. |
| 29 | Sol y engranaje sin palabra, solo con `aria-label` | Confirmada | `aria-label="Tema"` y `"Ajustes"`; dos botones en las capturas base [V]. Hay un tercero (idioma), escondido fuera de la bienvenida. |
| 30 | El diccionario no usa «inválido», «incorrecto» ni «error» en sus mensajes | Confirmada | 0, 0 y 1. Ese «error» está en un consejo sobre el CIC, no en un mensaje [V]. |
| 31 | «intereses» (40 veces en el diccionario, m4) | **Desactualizada** | En la v7.55 son **59** en el diccionario en español, en 57 claves [V conteo]. m4 contó otra versión; su propia verificación dio 42. |
| 32 | Textos citados: «Falta la tasa…», «Sin conexión…», «Primero anotá tus deudas.», «No se pudo crear el archivo.», «Ese archivo no es…», «¿Quitar {nombre}…? No anota ningún pago.», vacíos de ahorro y de pagos; «Cancelar» y «Deshacer» en ES y EN | Confirmadas | [V código]. |
| 33 | Capturas base: «Ya pagué» ancho e índigo; «Tu plan» con 3 botones; «Apartado ✓» y «1 mes · 2 meses · 3 meses»; aviso «¡Se llenó!» encima de Progreso | Confirmadas | [V capturas]. |
| 34 | «Ya pagué» repite el monto con comas mientras escribís; el campo va sin comas | Confirmada | Captura D1 y `upd()` [V]. |
| 35 | «La burbuja es la respuesta correcta a Medhi (48 de 90 no sabían que había algo abajo)» | **Refutada como evidencia** | r5 (2026-09-30) leyó el PDF: de esos 48, **40 nunca habían usado un celular**, y eran teléfonos de botones de 2008–2010 [V r5]. El informe repite el dato sin esa corrección. |
| 36 | Costa Rica: 96 % usa WhatsApp (CICOM-UCR 2024) [R] | No pude verificar | crhoy, El Observador y UCR bloqueados; sin búsquedas. |
| 37 | Meta: rediseño de mayo de 2024, 35 versiones de color; «Would this flow make sense to someone with low digital literacy?» [R] | No pude verificar | Meta y Medium bloqueados. Ojo: es una **cita textual sacada de un resumen**. |
| 38 | WhatsApp «Accidental Delete» (dic. 2022): 5 segundos [R] | No pude verificar | blog.whatsapp.com bloqueado, también por WebFetch. Coincide con lo que recuerdo [NV]. |
| 39 | WhatsApp reordenó las pestañas en iPhone (oct. 2025): «broke iPhone users' muscle memory» [R] | No pude verificar | piunikaweb y WABetaInfo bloqueados. |
| 40 | Instagram (oct. 2025): Mosseri y «We're organizing the app around…» [R] | No pude verificar | Wikipedia (leída con WebFetch, de segunda mano) solo habla de una **prueba en septiembre de 2025, en India y Corea del Sur**: Reels como inicio y mensajes al centro. No trae esa cita [R]. |
| 41 | Facebook (dic. 2025): barra nueva y doble toque [R] | No pude verificar | Wikipedia no lo trae; about.fb.com bloqueado. |
| 42 | Doble toque como «moda de 2025–2026» | **Mal clasificada** | Facebook lo adopta en 2025, pero el patrón viene de Instagram desde hace años [NV, de memoria]. Con el criterio del propio informe (3 años o más, y sigue), dura. El problema es que está escondido, no que sea moda [I]. |
| 43 | Liquid Glass como «moda» | Discutible | Apple lo metió en su guía de pestañas en julio de 2025 y lo actualizó en diciembre de 2025 y junio de 2026: «A tab bar floats above content» [V]. Es el estilo del sistema; en las apps nativas llega solo. En una PWA no llega solo: copiarlo sería decisión de estilo, no de facilidad [I]. |
| 44 | «Gestos: deslizar, arrastrar… Riesgo» (cerrar hojas arrastrando) | Confirmada a medias | Apple (Sheets): «People expect to swipe vertically to dismiss a sheet» [V]. Arrastrar para cerrar es lo esperado. Lo que falta es el botón y la pregunta cuando hay algo escrito (ver «Lo que faltó»). |
| 45 | Esconder el saldo: CGAP + Yape (D4) + Promerica (D2) = «tres fuentes» | Confirmada a medias | Yape en D4 es [R] (prensa). Promerica en D2 es texto de ficha, sin ver cómo se ve [V texto, NV imagen]. Solo CGAP trae imagen [V]. |
| 46 | Reglas de forma: voseo, citas cortas, sin copiar textos largos | Confirmada | Voseo parejo. La cita en inglés más larga tiene 20 palabras. Imágenes chicas, con fuente y fuera de `app/` [V]. |

**Cuenta (46 filas):** 27 confirmadas, 5 a medias, 1 exagerada, 1 imprecisa, 1 con uso forzado, 1 refutada, 1 refutada como evidencia, 1 desactualizada, 1 mal clasificada, 1 discutible y 6 que no pude verificar. Algunas filas juntan varias afirmaciones.

---

## Lo que faltó

1. **La guía de Apple sobre hojas («Sheets»)**, que responde [V]. Es la fuente primaria más directa para el faltante 3 y matiza la fila 8:
   - «The Cancel (or Close) button dismisses a sheet without saving any changes. This type of button is common in most sheets.»
   - «Relying solely on the Done button implies that completing the task is the only way to exit the sheet».
   - «Support swiping to dismiss a sheet»; si hay cambios sin guardar al deslizar, preguntar antes.
   
   **En la v7.55** [V código]:
   - De las **27 hojas** que arma el código, **solo 4** traen un botón para salir («Entendido» o el de cerrar en stickers y logros). Las otras **23** se cierran solo arrastrando, tocando lo oscuro o con atrás. Esto responde el «no sé» del informe.
   - **Ninguna pregunta antes de cerrar** con algo escrito: no hay chequeo de cambios sin guardar.
   - El arrastre cierra desde **cualquier punto de la hoja** si está arriba de todo (más de 90 px), no solo desde la manija. Por lo tanto, quien intenta subir el contenido, o toca lo oscuro sin querer, puede perder el monto que ya escribió en «Ya pagué» [I; **no comprobado en iPhone**].
2. **En Deudas, el botón lleno de «Tu plan» es «¿Y si…?»**, que explora; «Cambiar mi pago» y «Revisar mi plan paso a paso» van suaves [V captura base]. El informe cuenta los 3 botones pero no dice cuál pesa más. CGAP 5 pide que el menú se centre en «doing» [V]. Si eso está bien o mal, decide Wilmer [I].
3. **El recorte 2 ya muestra «✕ Cancel» con palabra** en el prototipo de Karandaaz [V]. Es el apoyo visual más directo para la idea 2 («Cancelar» con palabra), y el informe no lo usa.
4. **La corrección de r5 sobre Medhi** (40 de 48 sin celular) no se tomó en cuenta (fila 35).
5. **Deshacer dentro de un aviso que se va solo.** 2,6 s es poco para quien lee despacio o usa lector de pantalla [I]. La idea del informe dice «unos segundos más», y está bien. Falta decir que **el Deshacer de Progreso se queda** como camino permanente, y que el aviso no puede ser el único lugar. Apple no respalda el aviso de unos segundos (fila 24).
6. **«Vanguardia» que no es vanguardia.** Casi todo lo de «Vanguardia que dura» son **convenciones**: pestañas abajo, filas, ✓. Están bien para este público, pero llamarlas «vanguardia» puede hacerle creer a Wilmer que con eso ya estamos adelante. El informe tendría que decirlo en una línea [I].
7. **Hosts bloqueados incompletos:** faltan los servidores de imágenes de las tiendas (`is1-ssl.mzstatic.com`, `play-lh.googleusercontent.com`). Son la razón de que el informe no viera «una sola captura» de WhatsApp, Instagram ni Facebook [V: los dos dan 403].
8. **Patrones descritos sin imagen y sin marca**: «botón verde redondo para chat nuevo» (en iPhone y Android está en lugares distintos [I]); «reaccionar, responder, borrar»; «Mantener apretado el micrófono». El informe admite que no vio capturas, pero esas filas no llevan [I].
9. **Citas textuales que vienen de resúmenes** (Meta, Mosseri, piunikaweb). Van entre comillas como si fueran del original. Mejor contarlas con palabras propias y [R].

---

## Correcciones concretas (texto exacto a cambiar)

1. **Línea 14.** Cambiar «**La guía más útil para este público no es de Meta. Es de CGAP (2016): 21 principios para apps de plata en teléfonos inteligentes**, probados con gente de pocos ingresos y poca lectura en Pakistán y Myanmar [V PDF].»
   por: «**La guía más útil para este público no es de Meta. Es de CGAP (2016): 21 principios para apps de plata en teléfonos inteligentes**, sacados de prototipos con socios en Pakistán y Myanmar y de apps que ya existían. El PDF dice que es una «versión 1.0», sin ser completa, y está pensado para gente que pasaba de teléfonos de botones a táctiles [V PDF].»
2. **Línea 90.** Cambiar «21 principios y 9 ideas a probar» por «21 principios y 8 ideas a probar».
3. **Línea 91.** Cambiar «Lo que aprendieron prototipando apps de plata en Tanzania, Uganda y Camboya» por «Lo que aprendieron probando un prototipo en Uganda y mirando el uso de teléfonos en Tanzania y Camboya».
4. **Línea 93.** Cambiar «Lo que vieron en 8 mercados de Asia, África y América Latina» por «Lo que vieron en 8 mercados (el blog nombra Brasil, Pakistán e Indonesia)».
5. **Línea 58.** Cambiar «4,7 · 30 M · #3 en Foto y video» por «4,7 · 30 M · #2–3 en Foto y video (cambia por hora)».
6. **Línea 74, columna «¿Sirve o es moda?».** Cambiar «Riesgo. IDEO.org: una agente en Uganda rozaba sin querer el botón de atrás y…» por: «Arrastrar para cerrar es lo esperado: «People expect to swipe vertically to dismiss a sheet» (Apple) [V]. El riesgo es no tener botón y perder lo escrito sin aviso. Apple: «Cancel (or Close)» «is common in most sheets», y hay que preguntar si hay cambios sin guardar [V]. IDEO.org, con una agente de Uganda que no se sentía cómoda con teléfonos inteligentes: rozaba sin querer el botón de atrás y…».
7. **Línea 165, columna «Quién lo pide».** Cambiar «IDEO.org, NN/g, CGAP (la «X» no se entiende para cerrar) [V]» por «Apple, guía de hojas («Cancel (or Close)… common in most sheets»; preguntar si hay cambios sin guardar), IDEO.org, NN/g, CGAP (la «X» no se entiende para cerrar; para cancelar, sí; recorte 2: «✕ Cancel» con palabra) [V]».
8. **Línea 165, columna «Evidencia».** Agregar al final: «De las 27 hojas del código, 23 no tienen botón para salir y ninguna pregunta antes de cerrar con lo escrito; arrastrar más de 90 px desde cualquier punto cierra [V código v7.55; no comprobado en iPhone].»
9. **Línea 259 («Lo que no sé»).** Borrar «**Si las otras hojas** (además de «Ya pagué») tienen botón para salir. Solo revisé esa en el código.» Ya está respondido (punto 8).
10. **Línea 120.** Cambiar ««intereses» (40 veces en el diccionario, m4)» por ««intereses» (59 veces en el diccionario en español de la v7.55; m4 contó 40 en una versión anterior)».
11. **Línea 169.** Cambiar «La burbuja es la respuesta correcta a Medhi (48 de 90 no sabían que había algo abajo); el problema es dónde cae, no que exista [I].» por «La burbuja ayuda a quien no sabe que hay más abajo. Ojo: de los 48 de 90 de Medhi, 40 nunca habían usado un celular (r5). El problema es dónde cae, no que exista [I].»
12. **Línea 72, columna «¿Sirve o es moda?», y línea 180.** Cambiar «Apple: no hace falta preguntar antes de lo que se puede deshacer [V]» y «Apple [V]» por «Apple pide deshacer y no preguntar antes de lo que se puede deshacer, pero no habla de avisos de unos segundos [V]». Al final de la idea 1 (línea 199), agregar: «El Deshacer de Progreso se queda; el aviso no es el único lugar.»
13. **Línea 75 y línea 192.** Cambiar «Moda de redes; escondido.» por «Patrón viejo de Instagram [NV]: dura, pero está escondido. No sirve aquí.». Y sacar «Doble toque y pantalla completa en Facebook (dic. 2025)» de «Moda de 2025–2026», o dejar solo «pantalla completa».
14. **Línea 189.** Cambiar «**Barra de vidrio translúcido** (Liquid Glass de Apple; WhatsApp la adoptó en 2025 [R]). Bonita; no cambia nada para quien no sabe usar apps [I].» por «**Barra de vidrio translúcido** (Liquid Glass). Es el estilo del sistema iOS: Apple lo puso en su guía de pestañas en julio de 2025 y lo actualizó en diciembre de 2025 y junio de 2026 [V]. En una PWA no llega solo; copiarlo es estilo, no facilidad [I].»
15. **Línea 140.** Cambiar «D4 lo vio en Yape y D2 en Promerica («Ocultá o mostrá»). Con CGAP son tres fuentes.» por «D4 lo leyó en prensa sobre Yape [R] y D2 lo leyó en la ficha de Promerica («Ocultá o mostrá»), sin ver cómo se ve. Con CGAP son tres fuentes; solo CGAP trae imagen.»
16. **Línea 72, columna «¿Sirve o es moda?».** Cambiar «YNAB lo trae en 2026: «one tap to undo» (D3) [V]» por «YNAB lo trae en 2026: «one tap to undo» (según D3; lo confirmé en ynab.com/whats-new)».
17. **Líneas 11, 49 y 50.** Las citas de Meta y Mosseri entre comillas vienen de resúmenes: contarlas con palabras propias y [R]. En la línea 50, agregar: «Wikipedia habla de una prueba en septiembre de 2025 en India y Corea del Sur [R].»
18. **Filas 3, 7 y 14 de la tabla de patrones (líneas 69, 73 y 80).** Agregar [I, uso común; no vi captura] después de «botón verde redondo para chat nuevo», «reaccionar, responder, borrar» y «Mantener apretado el micrófono».
19. **Línea 175.** Cambiar «### Vanguardia que dura (3 años o más, y sigue)» por «### Lo que dura (3 años o más, y sigue): convenciones, no vanguardia». Agregar una línea abajo: «Tenerlo no nos pone adelante; no tenerlo nos deja atrás.»
20. **«Hosts bloqueados».** Agregar «`is1-ssl.mzstatic.com` y `play-lh.googleusercontent.com` (imágenes de las tiendas; por eso no hay capturas de WhatsApp, Instagram ni Facebook)».

---

## Fuentes evaluadas

| # | Fuente | Qué es · quién | Sesgo o interés | ¿Primaria? | ¿La abrí? |
|---|---|---|---|---|---|
| 1 | CGAP, «Smartphones & Mobile Money: Principles for UI/UX Design (1.0)», oct. 2016 | Guía de un centro de inclusión financiera alojado en el Banco Mundial | Promueve el dinero móvil; los ejemplos son de sus socios | Sí | Sí, las 52 páginas (pdftotext) |
| 2 | Blogs de CGAP: Chen (6 oct 2016), Won/IDEO.org (28 nov 2016), Fiorillo/GRID Impact (17 ene 2017), McKay y Seltzer (6 ene 2015) | Blog de CGAP con socios | Cada uno cuenta su propio trabajo | Sí | Sí |
| 3 | Fichas de la App Store (EE. UU.): WhatsApp, Instagram, Facebook | Texto del desarrollador; etiqueta de accesibilidad autodeclarada | Marketing | Sí | Sí (curl) |
| 4 | Fichas de Google Play (`gl=cr`): las mismas tres | Descargas, nota, reseñas | Google elige qué mostrar | Sí | Sí (curl) |
| 5 | Apple HIG: Tab bars, Alerts, Writing, Feedback, Undo and redo, Onboarding, **Sheets** | Guía de Apple | Empuja sus componentes; escrita para apps nativas, no PWA | Sí | Sí (JSON de cada página) |
| 6 | Android, «Build for Billions» (portada, UI, conectividad) | Guía de Google | Empuja sus herramientas; la parte de 2G es de 2023 | Sí | Sí (curl con cookies) |
| 7 | NN/g: Nielsen 2007 y 2018, Sunwall y Neusesser 2023, Harley 2014, Kaplan 2021, Kaley 2019, Budiu 2015 | Consultora de usabilidad de EE. UU. | Vende cursos; gente de EE. UU. | Sí | Sí |
| 8 | YNAB, «What's new» | Notas de producto | Propio | Sí | Sí |
| 9 | Wikipedia, «Instagram», «WhatsApp», «Facebook» | Enciclopedia abierta | Cualquiera edita; de segunda mano | No | Con WebFetch, que resume: [R]. La API dio 429 (límite de pedidos) |
| 10 | Código de la copia v7.55 y capturas base de día | Este proyecto | Datos de ejemplo; Chromium, no iPhone | Sí | Sí, solo lectura |
| 11 | r5 (escéptico de simplificar), m4, D2, D3, D4, D-interfaz | Este proyecto | Mismo equipo | No | Sí, las partes citadas |

## Hosts bloqueados

- `blog.whatsapp.com` (curl 403; WebFetch EGRESS_BLOCKED)
- `techcrunch.com`, `www.macrumors.com`, `piunikaweb.com`, `www.theverge.com`, `9to5mac.com`, `www.engadget.com`, `design.facebook.com`, `www.wabetainfo.com` (curl 403)
- `is1-ssl.mzstatic.com`, `play-lh.googleusercontent.com` (imágenes de las tiendas; 403)
- `export.arxiv.org`, `api.crossref.org` (403; buscaba SARAL)
- No es bloqueo: `en.wikipedia.org` (la API dio 429 por exceso de pedidos) y la búsqueda web (cupo de 200 agotado en la sesión).

## Lo que no sé

- Si es cierto lo que el informe trae de Meta, de la prensa y de la UCR (filas 36–41). No pude abrir nada de eso.
- Si en un iPhone de verdad el arrastre cierra «Ya pagué» por accidente con un monto escrito. Lo leí en el código; **no comprobado en iPhone**.
- Si Wilmer quiere que el botón fuerte de «Tu plan» sea «¿Y si…?». Puede ser a propósito (spec 6e9 o 6l); no lo revisé en el spec.
- El puesto de Instagram cambia por hora: puede que a la hora del autor sí estuviera #3.

## Cómo llegué aquí

- **Supuestos.** Que la copia v7.55 del scratchpad es la que usó el autor (la versión del service worker dice v7.55). Que las fichas de hoy valen para «leídas el 6 oct».
- **Qué pesé más.** Lo que podía abrir yo mismo: el PDF completo, las páginas de Apple y NN/g en su versión original, y el código. Busqué a propósito lo que el autor no citó en una fuente que sí responde; así salió la guía de hojas de Apple.
- **Dudas.** Sin búsquedas, lo de Meta queda sin revisar. Lo del doble toque de Instagram lo digo de memoria [NV].
- **Sesgos.** Como escéptico, tiendo a buscar fallas. Por eso cuento también lo confirmado: casi todo lo primario está bien. Lo de la burbuja de Medhi lo pesé porque r5 ya lo había corregido, y repetirlo es el tipo de error que el registro de ESTADO quiere evitar. Comparto equipo y herramientas con el autor: puedo tener sus mismos puntos ciegos.
