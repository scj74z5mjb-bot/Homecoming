# Escéptico · B funciones

5 oct 2026. Revisé `B-funciones.md` sin cambiarlo. Releí yo mismo las copias de finerd (`scratchpad/finerd-src/`, HTML crudo, no solo el texto ya limpio), las fichas de las otras apps (`scratchpad/b/`), la copia de la app v7.55 (sin la línea `const WEBP=`), el spec (6l, §9), los informes del 28 y 29 set y A2, A4 de esta carpeta. Abrí de nuevo: developer.apple.com (App Intents), web.dev (atajos), MDN y sus datos de compatibilidad (BCD), un folleto PDF del Banco Popular. Marcas: [V] fuente primaria leída · [R] solo resumen del buscador · [I] inferencia mía · [NV] no verificado.

**No comprobado en iPhone:** nada de esta revisión.

## Veredicto en corto

Las citas están bien copiadas y las calificaciones cuadran. Pero hay **cuatro errores que cambian lo que Wilmer decidiría**:

1. **El ítem 2 de la síntesis ya está hecho.** En v7.55, Hoy muestra «Tu próximo pago» en grande con un solo botón «Ya pagué», y la hoja se abre **ya llena con el monto del plan** (`shPay(id, amount)` → campo `pTotal` con `amount`; el botón lleva `data-amount`). Es la decisión F4 del spec 6l. El informe lo dejó como [NV] aunque dice que leyó la copia. [V código y spec]
2. **«Nunca guarda nada a escondidas [V]» es falso para las apps que cita.** finerd anota Apple Pay «automatically» (1.14.0); Cashew tiene un enlace que crea el gasto «without a UI prompt» [R]; Chronicle tiene «auto-log». Confirmar antes de guardar es una elección de Homecoming [I], no un patrón comprobado. Y la bandeja «Needs-review» de finerd es revisión **después** de guardar («mark it reviewed»), no antes.
3. **Seis versiones de finerd están corridas una posición.** El informe dice «el texto de cada versión va antes de su número», pero no lo aplicó parejo. En el HTML crudo, cada `<li>` trae la nota y después su número y su fecha. Bien: 1.25.0, 1.24.0, 1.23.0, 1.22.0, 1.21.0, 1.20.0. Mal: pegar del portapapeles es **1.18.0** (no 1.18.1); botones del Centro de control, **1.16.0** (no 1.17.0); alertas de presupuesto, **1.15.0** (no 1.16.0); tira del calendario, **1.12.0** (no 1.13.0); Plan Insights, **1.10.0** (no 1.11.0); plan «in one tap», **1.9.0** (no 1.10.0). [V appstore.html]
4. **«Correo: poco, el tico común recibe papel» contradice A4.** El papel del informe del 28 set es el tiquete de compra en la tienda. Para los avisos del banco, A4 dice que **el correo es el canal que más se repite** (BAC, BCR, BN, Popular, Promerica) [V en A4]. El correo conectado se descarta por el servidor y la privacidad, no por falta de correos.

## Tabla

| Afirmación del informe | Veredicto | Evidencia |
|---|---|---|
| En corto 2 y §2.2a: «la app llena el dato y vos solo confirmás… Nunca guarda nada a escondidas» [V] | **Refutada** | finerd 1.14.0: «log every payment in finerd automatically»; ficha: «Every Apple Pay tap… becomes a transaction» [V]. Cashew: `addTransaction` agrega «without a UI prompt», `addTransactionRoute` abre la pantalla llena [R, FAQ bloqueada]. Chronicle 14.9.5: «auto-log» [V]. Lo único de confirmar antes es el enlace con pantalla llena de Cashew y el widget de Chronicle (14.3.0: «confirm the payments the next time you launch the app») [V]. |
| §2.2a: finerd «Needs-review» como ejemplo de «vos confirmás» | **No pude verificar; probablemente refutada** | Página MCP: «Clear my Needs-review inbox — categorize what you can and mark it reviewed» [V]. Habla de marcar como revisado lo ya guardado. Si guarda antes o después no lo dice ninguna página [NV]. |
| Síntesis 2: «El pago del mes aparece solo el día que vence, ya lleno», «Bajo», y «Lo que no sé: si Ya pagué ya viene lleno» | **Refutada** (ya existe) | Copia v7.55: tarjeta `focus-card` de Hoy con `money(next.amount)` y botón `data-action="pay" … data-amount`; `shPay` pone `amount` en `pTotal` [V]. Spec 6l F4: «Lo grande es el pago que sigue, con un solo botón «Ya pagué»» [V]. Lo único nuevo posible: la pregunta con «Sí / Otro monto» el día que toca. |
| Síntesis 2, fuente: «Chronicle (auto-log con confirmación)» | **Refutada** | Son dos cosas de versiones distintas: «auto-log» es 14.9.5 (2 may 2026) y no dice que pida confirmar; la pantalla de confirmación es del widget (14.3.0, set 2023; arreglo en 14.9.2, oct 2025) [V HTML crudo]. Qué hace exactamente «auto-log» [NV]. |
| §1: versiones 1.18.1, 1.17.0, 1.16.0, 1.13.0, 1.11.0, 1.10.0 | **Refutadas** | Ver punto 3 arriba. Mapa sacado de cada `<li>`: nota → `<span>versión</span><time datetime>` [V]. |
| §1: 1.25.0 (Siri), 1.24.0 (ocultar montos), 1.23.0 (widget de Inbox compacto), 1.22.0 (datos de pago, «Pay», duplicar, modo compacto, Apple Wallet), 1.21.0 (seis meses), 1.20.0 (Inbox nuevo) | **Confirmadas** | Mismo mapa [V]. 1.25.0 es del 3 oct 2026. |
| §1.1 Correo: «Poco: el tico común recibe papel (informe 1 del 28 set)» | **Refutada** en el motivo | 28 set, informe 1: lo impreso es el tiquete al consumidor final; el mismo informe dice que los avisos del banco llegan por SMS o correo [V repo]. A4: correo por cada compra en BAC, BCR, BN, Popular y Promerica [V en A4]. |
| §1 contradicciones: presupuestos (App Store y 1.15.0 contra la página de Monarch y Play) | **Confirmada** | «Set budgets by category» (App Store), «Set budgets & analyze spending» (pricing), «Budget alerts» (1.15.0), «does not offer category-based budgeting…» (Monarch), «Budgets don't work» (Play) [V]. La cita entre comillas es de la App Store, no de pricing. |
| §1 contradicciones: «no built-in AI chat» contra «Ask finerd with Siri» | **Confirmada como cita; la contradicción es juicio** | Las dos frases existen [V]. Preguntarle a Siri no es por fuerza un chat dentro de la app [I]. |
| §1: conectores Plaid, Flinks, Salt Edge, Monobank; Vezgo; Telegram; «Italy '25»; «90 y.o.»; «what if I move to Spain»; CheckPie; 29 idiomas; «Real people…» | **Confirmadas** | security, monarch, pricing, home, App Store [V]. |
| «finerd lo dice: sin anonimizar» | **Confirmada** | data-and-ai: «We run no anonymization step» [V]. Matiz: el texto del movimiento va a OpenAI «on some transactions (known merchants reuse your past categories without AI)» [V]. |
| En corto 5 y §1.6: Siri, Spotlight, widgets, Centro de control «imposible en PWA» | **Confirmada como [I fuerte]** | App Intents: «Make content and actions discoverable by Apple Intelligence and support system experiences like Siri, Spotlight, Shortcuts, and widgets» [V developer.apple.com]. Que una web app no pueda usarlo no lo dice Apple: es inferencia. En corto lo marca bien; la tabla 1.6 y «No traer» lo dan como dato. |
| §1.6: atajos del ícono en Android [V web.dev]; Safari «iOS NV»; Samsung Internet [NV] | **Confirmada, y se puede cerrar más** | web.dev (actualizada 2020-05-20): «touch & holding the app's launcher icon on Android» [V]. Datos de compatibilidad de MDN (`manifests.webapp.shortcuts`): Chrome Android 84, **Samsung Internet 14.0**, Safari de Mac 17.4, **Safari iOS: no**, Firefox: no [V BCD]. No comprobado en iPhone. |
| §1.5 y síntesis 5: «en CR se paga la tarjeta o el préstamo por SINPE o transferencia a una cuenta IBAN» | **Confirmada en parte** | Banco Popular, folleto de tarjetas: «envíe el pago… indicado el número de cuenta cliente (IBAN) de la tarjeta» y «SINPE a través de la cuenta IBAN de la tarjeta» [V PDF]. Otros bancos [R] (BAC bloqueado). «El número de SINPE del banco» como forma de pagar una tarjeta: [NV], no encontré nada. |
| §1.2: «Calculadora dentro del campo (reseña de Play)» | **Confirmada a medias** | La reseña (en ucraniano) dice «вбудований калькулятор» (calculadora incorporada) [V]. «Dentro del campo» es tuyo [I]. |
| §2.1 calificaciones (Cashew 4,9/520; Chronicle 4,8/3.798; Money Manager 4,8/19.434; Bluecoins 4,48/40.900; Ivy 4,93/13.771; 1Money 4,23/127.951; Rocket 4,5/396.595; Cleo 4,7/264.531; Buddy 4,7/9.535) | **Confirmadas** | `ratingValue` y `reviewCount` del HTML de cada ficha [V]. |
| §2.1: Money Manager «popular en Asia y Latinoamérica»; Buddy «(Suecia)» | **No pude verificar** | La ficha de Money Manager solo trae «Asia Pacific» y «Latin America» en el pie de regiones de la tienda, no como dato de uso. Buddy: el autor es «Buddy Budgeting AB» (sufijo sueco) [V]; el país es [I]. |
| §2.2a Cashew: un enlace crea, otro abre la pantalla llena [V README] | **Confirmada, con otra marca** | El README solo dice «App Links: Automatically create transactions with pre-filled data» y «documentation below», pero no trae esa documentación [V]. Los dos tipos de enlace salen del FAQ, que está bloqueado → [R]. |
| §2.2b Cashew «Custom Titles»; Money Manager «Payment Profiles»; 1Money «All you have to enter is the amount» | **Confirmadas** | README, App Store, Play [V]. |
| §2.2c Chronicle «Due Soon… before next payday» (14.11.0, 25 set 2026); «Amount to Save» US$83,33; «Intelligent Estimated Amount Due» | **Confirmadas** | HTML crudo: 14.11.0 = 2026-09-25 [V]. Los dos últimos son de Chronicle Pro [V]. |
| «Ya está en Homecoming: Apartá {monthly} al mes» | **Confirmada** | `yearly_sub` en la copia v7.55 [V]. |
| §2.2d Bluecoins «reconcile…»; Chronicle «Balance View…»; finerd compara saldo | **Confirmadas, con matiz** | [V]. En finerd el saldo de comparación es el que manda el banco conectado o uno importado, no uno que la persona escribe [V monarch]. Para Homecoming la idea útil es la de Chronicle. |
| §2.2f/g Rocket: reseña de 2023, «Usually half…», respuesta de la empresa; «in partnership with Anthropic» | **Confirmadas** | Reseña del 28 may 2023 y respuesta del 1 jun 2023 [V]. La reseña es de una app con banco conectado y un error de «cada 30 días»; no prueba nada sobre apps sin banco [I]. |
| §2.2f: «el 29 set ya se vio que cobran 35–60 % de lo ahorrado» | **Confirmada como cita, sobredicha** | El informe del 29 set lo marcó [V/R], no [V]. Aquí pasa como hecho. |
| §2.2g Ivy Wallet «no longer maintained» desde el 5 nov 2024 | **Confirmada** | Play: «As of November 5th, 2024, Ivy Wallet is no longer maintained» [V]. |
| §2.2g Cleo: adelanto «up to $250», «build credit», Money IQ con premios en efectivo; choca con §9 | **Confirmadas** | Ficha [V]; spec §9: «recompensas aleatorias sobre dinero» no entra [V]. |
| §2.2g Cashew, dos reseñas de compra «para apoyar» | **Confirmadas** | Ficha [V]. |
| §1.1 «Telegram… (en CR se usa WhatsApp)»; «unas 45 funciones» | **No pude verificar** | Sin fuente; el encabezado de §1 dice «Todo [V] salvo que diga otra cosa», y esto queda tapado como [V]. Es [I]. |
| «OCR ya se descartó el 28 set» | **Confirmada** | LEEME del 28 set: OCR «Nunca, mientras la app sea de un archivo y sin servidor» [V]. |
| Hosts bloqueados: `itunes.apple.com` «no devolvió datos»; `cashewapp.web.app` «sin respuesta» | **Refutada en la forma** | Los dos dan **403 del proxy** hoy (CONNECT rechazado) [V curl]. Están bloqueados, no caídos. |
| Imágenes | **Cumple** | B no usa imágenes. Las 39 de `imagenes/` miden todas menos de 400 KB (la más grande, 391.349 bytes) [V ls -l]. |
| Reglas de escritura | **Cumple** | Voseo, frases cortas; el inglés va solo en citas; no copia textos de finerd a Homecoming (las frases del ítem 2 son propias). |

## Lo que faltó

- **Qué iPhone pide finerd:** «Requires iOS 26.0 or later» [V App Store]. Spotlight y Visual Intelligence solo en iOS 27 (1.24.0) y los avisos del banco por atajo también (1.23.0) [V]. El informe nombra Visual Intelligence sin decir que es de iOS 27.
- **Qué cuesta en finerd:** el seguimiento de Apple Pay es de Pro («Pro adds Financial Plan, family finances, email bills, Apple Pay tracking, AI and more», **1.21.0**) [V]; Siri también («Available with Pro», 1.25.0) [V]. Ojo: el escéptico de A2 lo pone en la 1.22.0; es la 1.21.0. Si «ocultar montos» es gratis o Pro: [NV].
- **Ocultar montos no basta con los ₡:** en Homecoming las horas, el tarrito y los porcentajes también dicen cuánto debés comparado con tu salario [I]. Hay que decidir qué se tapa además de los montos.
- **Guardar el IBAN de la tarjeta:** el informe del 29 set (comprobantes-B) ya trató el IBAN como dato delicado. Si se guarda en la deuda, viaja en el respaldo cifrado y sale en el CSV y la exportación [I]. Hay que decidirlo antes de proponerlo.
- **El ítem 3 tiene más apoyo del que da el informe:** en v7.55 el campo de intereses de «Ya pagué» arranca en 0 (`field('pInt', …, 0)`) [V código]. Quien no lo llena baja la deuda con el pago entero, y el saldo se desvía. Eso hace más fuerte la idea de cuadrar con el estado de cuenta.
- **El orden de la síntesis con el ítem 2 fuera:** queda «Por confirmar», cuadrar, ocultar montos, «Cómo se paga», recordar nombres, pegar la lista, atajos de Android.
- No se leyó el spec 6l antes de proponer, aunque el CLAUDE.md lo manda como fuente de verdad.

## Correcciones concretas

1. En corto, punto 2. Cambiar «**la app llena el dato y vos solo confirmás con un toque.** Nunca guarda nada a escondidas. [V]» por «la app llena el dato. finerd, Cashew y Chronicle también guardan solos; solo el enlace con pantalla llena de Cashew y el widget de Chronicle piden confirmar [V las notas; R los enlaces de Cashew]. Confirmar siempre antes de guardar es elección nuestra [I].»
2. En corto, punto 3. Cambiar «**el pago del mes que aparece solo el día que toca, ya lleno** (Chronicle)» por «**cuadrar el saldo** y **ocultar montos**; el pago del mes ya lleno ya está en v7.55 (spec 6l F4)».
3. Síntesis, fila 2. Reemplazar la fila entera por: «Ya está en v7.55: Hoy muestra el próximo pago con «Ya pagué» y la hoja viene llena con el monto del plan (spec 6l F4). Solo quedaría, si Wilmer quiere, preguntar «¿Ya pagaste?» con «Sí / Otro monto» el día que vence.» Y en «Lo que no sé», borrar el primer punto.
4. §2.2a, Chronicle. Cambiar «Chronicle: «Option to auto-log bills even if amount due isn't set» y una **pantalla de confirmación**…» por «Chronicle: «auto-log» (14.9.5, may 2026; no dice que pida confirmar) y, aparte, en el widget, marcar pagado y confirmar al abrir la app (14.3.0, 2023) [V].»
5. §2.2a, finerd. Cambiar «**finerd**: la bandeja «Needs-review». [V]» por «**finerd**: la bandeja «Needs-review», para revisar lo que ya entró («mark it reviewed») [V]; si guarda antes de revisar [NV].»
6. §2.2a, Cashew. Cambiar «[V README en GitHub] Que funcionen en Android y en la versión web: [R…]» por «[V README, la frase general] Los dos tipos de enlace (uno crea sin preguntar, otro abre la pantalla llena) y que funcionen en Android, iOS y web: [R, FAQ bloqueada].»
7. Versiones en §1: «(1.18.1)» → «(1.18.0)»; «(1.17.0)» → «(1.16.0)»; «Alertas de presupuesto por categoría (1.16.0)» → «(1.15.0)»; «alertas en la 1.16.0» → «alertas en la 1.15.0»; «tira compacta, 1.13.0» → «tira compacta, 1.12.0»; «(1.11.0)» de Plan Insights → «(1.10.0)»; ««in one tap» con tus datos (1.10.0)» → «(1.9.0)». En Fuentes 6, agregar: «(verificado en el HTML crudo: nota, luego número)».
8. §1.1, fila del correo. Cambiar «Poco: el tico común recibe papel (informe 1 del 28 set)» por «Sí: los bancos ticos avisan cada compra por correo (A4); el problema es que pide servidor y leer tu correo».
9. §1.6, fila de Siri, y «No traer». Cambiar «**Imposible**: App Intents es un marco nativo…» por «**Imposible** [I fuerte]: App Intents es un marco nativo…». En «No traer»: «Imposible en una PWA [I fuerte]: es App Intents o WidgetKit, nativo».
10. §1.6, fila de atajos. Cambiar «en Safari no es estándar [V MDN: «not Baseline»; iOS NV]» por «Safari en iPhone no lo tiene; Samsung Internet sí, desde la 14 [V datos de compatibilidad de MDN]; no comprobado en iPhone». En «Lo que no sé», borrar el punto de Samsung Internet.
11. §1.5 y síntesis 5. Cambiar «guardar la cuenta IBAN o el número de SINPE del banco» por «guardar la cuenta IBAN de la tarjeta o del préstamo (el Popular la publica para pagar por SINPE [V folleto]; otros bancos [R])». Y agregar en «¿Choca?»: «el IBAN viaja en el respaldo y el CSV; decide Wilmer».
12. §1, encabezado. Cambiar «Todo [V] salvo que diga otra cosa.» por «Las citas y versiones son [V]; las columnas «¿Sirve?», «Esfuerzo» y «Veredicto» son juicio mío [I].» Marcar [I] «(en CR se usa WhatsApp)», «unas 45 funciones», «popular en Asia y Latinoamérica» y «(Suecia)».
13. §2.2f. Cambiar «el 29 set ya se vio que cobran 35–60 %» por «el 29 set se anotó, con [V/R], que cobran 35–60 %».
14. Hosts bloqueados. Cambiar «`itunes.apple.com`: no devolvió datos» y «`cashewapp.web.app`: sin respuesta» por «403 del proxy (bloqueado)».

## Fuentes evaluadas

1. **App Store, finerd (HTML crudo en `finerd-src/appstore.html`).** Ficha del fabricante en la tienda de Apple. Sesgo de venta. Primaria para versiones y fechas. Abierta (copia del 5 oct; no la volví a bajar). La usé para el mapa de versiones.
2. **finerd.ai: monarch, mcp, data-and-ai, pricing, security, home (copias).** Del fabricante. Sesgo de venta, salvo data-and-ai, que es franca. Primarias. Abiertas.
3. **Google Play, finerd (copia).** Ficha y reseñas en ucraniano. Primaria para lo que dice la app; reseñas no representativas. Abierta.
4. **App Store: Cashew, Chronicle, Money Manager, Rocket Money, Cleo, Buddy (copias en `scratchpad/b/`).** Fichas de cada fabricante. Primarias para lo que dicen de sí. Reseñas elegidas por la tienda. Abiertas; revisé `ratingValue`, `reviewCount` y el `<li>` de cada versión.
5. **Google Play: Bluecoins, Ivy Wallet, 1Money, Cashew (copias).** Igual que arriba. Abiertas.
6. **README de Cashew (copia de raw.githubusercontent.com, y la bajé de nuevo: 200).** Del autor. Primaria para funciones; no trae la documentación de los enlaces que promete. Abierta.
7. **FAQ de Cashew (cashewapp.web.app).** Del autor. Primaria, pero **bloqueada** (403). Solo el resumen del buscador [R].
8. **developer.apple.com, App Intents (JSON de la documentación).** Apple. Primaria. Abierta hoy: el resumen coincide palabra por palabra.
9. **web.dev, «app-shortcuts».** Google, actualizada 2020-05-20. Primaria pero vieja. Abierta hoy.
10. **MDN, página de `shortcuts` y datos de compatibilidad (BCD, por unpkg).** Mozilla y comunidad. Secundaria muy confiable; los datos se mantienen con pruebas. Abiertas hoy.
11. **Banco Popular, «Folleto explicativo de tarjetas de crédito personales» (PDF, 2023).** El banco. Primaria para cómo pagar sus tarjetas. Abierto hoy. Puede estar desactualizado (2023).
12. **Buscador: pagar tarjetas con IBAN (BAC, BCCR) y enlaces de Cashew.** Resúmenes [R]; la página del IBAN del BCCR dio 404 y BAC está bloqueado.
13. **Copia de la app v7.55 y spec 6l y §9.** Del repo. Primarias para lo que ya existe. Abiertas (sin la línea `const WEBP=`).
14. **Informes del 28 y 29 set, A2, A4 y escépticos de A1 y A2 (esta carpeta).** Del repo, de otros agentes. Los usé para buscar choques, no como prueba de finerd.

## Hosts bloqueados

- `cashewapp.web.app`: 403 del proxy.
- `itunes.apple.com`: 403 del proxy.
- `api.github.com`: 403.
- `www.bccr.fi.cr/sistema-de-pagos/…/iban`: 404 (el host responde; la página se movió).
- `developer.chrome.com/docs/capabilities/web-apis/app-shortcuts`: 404.
- `baccredomatic.com`: bloqueado (de la lista del encargo; no lo intenté).

## Lo que no sé

- Qué hace exactamente el «auto-log» de Chronicle (si marca pagado solo o pregunta).
- Si la bandeja de finerd guarda antes o después de revisar.
- Si BAC, BCR, BN y los demás publican un IBAN propio de cada tarjeta, como el Popular. Solo [R].
- Si «ocultar montos» de finerd es gratis o Pro.
- Si los atajos del ícono funcionan con Homecoming instalada en un Android real. No lo probé.
- Todo lo de iPhone: no comprobado en iPhone.

## Cómo llegué aquí

- **Supuestos:** que las copias del scratchpad son lo que la tienda mostraba el 5 oct. No volví a bajar las fichas; leí el HTML crudo en vez del texto ya limpio, porque el texto limpio es donde se pudo correr la versión.
- **Qué pesé más:** lo que decide algo (ítem 2 de la síntesis, «nunca guarda solo», versiones) por encima de detalles de calificaciones. El código de v7.55 y el spec por encima de lo que dice el informe que existe.
- **Dudas:** la refutación de «Needs-review» se apoya en una sola frase («mark it reviewed»). El IBAN de otros bancos queda en [R].
- **Sesgos:** mi papel es buscar errores; pude ser duro con juicios que el informe sí marcó como suyos. Leí los otros escépticos antes de terminar y eso me llevó a mirar las versiones; ahí encontré también un error en el escéptico de A2 (1.22.0 por 1.21.0). Soy un modelo de Anthropic y Rocket Money se anuncia con Anthropic; no cambia nada aquí.
- **Skills:** ninguno aplicaba (no es página, gráfico ni documento para publicar; es un archivo de investigación en el repo).
