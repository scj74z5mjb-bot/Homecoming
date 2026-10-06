# Escéptico · C1 «Cómo hacen tantos idiomas finerd y otras apps»

2026-10-06. Reviso el informe del 5 oct sin cambiarlo. Marcas: [V] fuente primaria leída por mí · [R] solo resumen del buscador · [I] inferencia mía · [NV] no verificado.

Cómo revisé: abrí el HTML crudo de la App Store de finerd (`<li>` por `<li>`), volví a bajar en vivo las fichas de Nu (EE. UU., México, Colombia, Brasil) y Revolut, abrí en crudo la transcripción de WWDC26 213, WWDC25 225 y WWDC19 403, las notas de Xcode 27, cuatro páginas de Android y cuatro de MDN, el README y el script de Cashew, el README de Ivy, y medí de nuevo el diccionario de la copia v7.55 con mi propio script (sin la línea `const WEBP=`). Repetí en Node 22 cada llamada de `Intl` y la tabla de largos de Cashew.

## Lo corto

- El grueso aguanta: la lista de 29 idiomas, la versión 1.25.0 del 3 oct, las citas de Apple, Android y MDN, las cifras de Cashew e Ivy, y las medidas del diccionario de Homecoming salen tal cual de las fuentes.
- **Lo más grave:** el informe dice «agentes de **Xcode 26**». Apple dice textual «Beginning in **Xcode 27**». Y el argumento «finerd exige iOS 26… Encaja» no prueba nada: pedir iOS 26 no dice con qué Xcode compilan.
- **«26 versiones en 4 meses»**: son 25, y la lista de la App Store está cortada. La app es más vieja.
- **«(R7-04)… Está bien hoy»**: R7-04 es el borrador de la bienvenida. El respaldo lo valida `okFile` (v7.45), que **rechaza el archivo entero** con otro idioma. C2 dice lo contrario que C1 sobre si «está bien hoy».
- **«setiembre», que el CLDR no usa**: falso. El CLDR lo usa para Perú y Uruguay. Para `es-CR` da «septiembre». Toca una decisión pendiente de Wilmer.
- **Falta lo que toca la plata:** con un tercer idioma, la deuda de la bienvenida («Todas mis deudas») deja de reconocerse, porque el código compara su nombre solo con español e inglés.
- Regla de voseo: una vez «súmele» (usted).

## Tabla de afirmaciones

| # | Afirmación del informe | Veredicto | Evidencia |
|---|---|---|---|
| 1 | finerd pasó a 29 idiomas en la 1.25.0, del 3 oct 2026 | confirmada | En `appstore.html` cada `<li>` trae la nota y después `<span>1.25.0</span> <time datetime="2026-10-03">` [V]. |
| 2 | La nota repetida tras «1.7.1 · Jun 8» es «el carrusel que repite la primera nota» | refutada en el porqué (la conclusión vale) | El `<li>` de 1.7.1 tiene su propia nota («A collection of small refinements…»). Lo que viene después es el recuadro «What's New» (`aria-labelledby="mostRecentVersion"`), que en el HTML va después del historial. No es un carrusel [V]. El `.txt` sin etiquetas corre las notas un lugar (el escéptico de A1 ya lo avisó). |
| 3 | Lista textual de los 29 idiomas | confirmada | Sección «Languages» de `appstore.html` [V]. |
| 4 | Sin árabe, hebreo ni ruso; un solo «Spanish» | confirmada | Misma lista [V]. |
| 5 | «Es la elección barata: idiomas que no rompen el diseño» [I] | refutada como inferencia | Traen tailandés, que Apple pone de ejemplo de letra que se corta («vertical clipping of text for tall languages like Thai», WWDC26 213) [V], y chino, japonés y coreano. Y dejan fuera el ruso aunque traen ucraniano, con la misma letra cirílica: eso no es por diseño [I]. Lo único que sí evitan es derecha a izquierda. |
| 6 | Primera versión en la lista 1.7.1 (8 jun); «26 versiones en 4 meses» | refutada | Conté 25 pares versión/fecha en el HTML, de 1.7.1 a 1.25.0 [V]. A1 dice que la lista está cortada; la app tiene id 6743011710 y política de privacidad vigente desde jul 2025 (A1) [I]. «En 4 meses» hace creer que la app tiene 4 meses. |
| 7 | El sitio solo tiene EN y UA | confirmada | `finerd-home.html.txt`: botones «EN» y «UA» [V]. |
| 8 | Requiere iOS 26; 1,2 GB | confirmada | `appstore.html`: «Requires iOS 26.0 or later», «1.2 GB» [V]. |
| 9 | finerd multimoneda | confirmada | Página propia de comparación con Monarch: «Accounts and transactions can be in any currency» (`monarch.html.txt`) [V]; Play: «Multi-currency accounts» [V]. |
| 10 | WWDC26: «Translate your app using agents in Xcode»; lotes, subagentes, contexto del código | confirmada | Transcripción en `developer.apple.com/videos/play/wwdc2026/213/` [V]: «The agent splits the strings into batches, delegating… to individual subagents». |
| 11 | «Que usaron los agentes de **Xcode 26**» [I] | refutada (versión) | La misma sesión: «Beginning in Xcode 27, you can now translate your strings directly in Xcode using coding agents» [V]. Notas de Xcode 27: «Added new MCP tools to read, plan, and edit translations in String Catalog files» [V]. |
| 12 | «La pista más fuerte»: finerd exige iOS 26, es chico, saltó 20 idiomas en otoño. Encaja | refutada como argumento | Exigir iOS 26 no dice nada del Xcode con que compilan [I]. Lo único que sí calza en fechas: la 1.23.0 (17 set) dice «Updated for iOS 27», o sea que ya usaban Xcode 27 [V nota · I conclusión]. Pero desde 2024–2025 hay muchas herramientas de IA para String Catalogs (AITranslate, XliffTranslator, Localizee, AI Localizer) [R], y finerd ya trabaja con modelos (MCP, ChatGPT, Claude). No es «la más fuerte»; es una entre varias. |
| 13 | Cita «Modern LLMs… are great at general-purpose translation, but they can still struggle with software localization when they don't have the right context.» | confirmada | Letra por letra en la transcripción; los «…» cubren «have solved several of these problems and» [V]. |
| 14 | Apple: `TRANSLATION.md` con glosario, palabras que no se traducen y tono; modelos de contexto largo; nativos con TestFlight; `leveraged-mt` | confirmada | Transcripción WWDC26 213 [V]. El XML de ejemplo trae `state-qualifier = "leveraged-mt"` [V]. |
| 15 | Apple avisa que algunos idiomas salen peor | confirmada | «some languages appear less frequently than others in the training data» [V]. |
| 16 | Revisar tailandés cortado y árabe mal alineado | confirmada | Transcripción [V]. |
| 17 | Xcode 26 escribe los comentarios para el traductor con un modelo en el dispositivo | confirmada | WWDC25 225: «Xcode uses an on-device model to analyze your code and can now write comments for you» [V]. |
| 18 | Xcode «Vary by Plural»: One/Other en inglés, One/Few/Many/Other al sumar ruso | confirmada | Documento de Apple «Localizing and varying text with a string catalog» (JSON en el scratchpad) [V]. |
| 19 | iOS nativo: idioma del sistema o el elegido por app [I] | confirmada, y se puede subir a [V] | WWDC19 403 (developer.apple.com sí responde): «support per-app language settings in iOS 13» [V]. Para una PWA ese ajuste no existe [I]: no comprobado en iPhone. |
| 20 | Android 13+: idioma por app, `localeConfig`, AppCompat 1.6 | confirmada | «Per-app language preferences»: «Android 13 introduces…», «Appcompat 1.6.0 or higher» [V]. |
| 21 | Sin recurso por defecto, la app no corre | confirmada | «Localize your app»: «your app doesn't run and shows an error» [V]. |
| 22 | Android: dar siempre «one» y «other»; «zero» se ignora en inglés; `%d` también en «one» | confirmada | «String resources»: «you should always supply "one" and "other"… Always include %d in "one"» (comentario del ejemplo) y «In English, a string for zero is ignored» [V]. |
| 23 | Android pide posiciones `%1$s`, `%2$d` | confirmada | Ejemplo «Hello, %1$s! You have %2$d new messages.» [V]. «Para que el traductor las reordene» es [I]. |
| 24 | Seudoidiomas `en-XA` y `ar-XB` | confirmada | «Pseudolocales» [V]. |
| 25 | MDN: `navigator.languages`, Safari limita la lista, evento `languagechange` | confirmada | MDN: «such as in Safari (always)… where only one language is listed» [V]. Más exacto: Safari da **un solo** idioma. |
| 26 | `dir="rtl"` mejor que CSS `direction` | confirmada | MDN, atributo `dir`: «semantically related to its content and not to its presentation» [V]. |
| 27 | `currency` obligatorio; decimales de ISO 4217; PluralRules «widely available» desde sept. 2019 | confirmada | MDN `NumberFormat()` y `PluralRules` [V]. |
| 28 | Tabla de `Intl` en Node 22 (ICU 77.1, CLDR 47) | confirmada, con un detalle malo | Repetí las 9 llamadas: salen igual [V]. Pero `es-CR` no usa «espacio fino»: usa U+00A0, espacio duro (lo vi código por código) [V]. `ar-EG` además antepone una marca invisible U+200F [V]. |
| 29 | «Intl.DateTimeFormat ya los da, salvo «setiembre», que el CLDR no usa» | refutada | Node 22 / CLDR 47: `es-PE` y `es-UY` → «30 de setiembre de 2026»; `es-CR`, `es`, `es-419` → «septiembre» [V]. |
| 30 | Plurales CLDR: inglés 2, español one/many/other, ruso 4 (21 → one), polaco 4, árabe 6, japonés 1 | confirmada | `Intl.PluralRules(...).resolvedOptions()` en Node 22 [V]. |
| 31 | Cashew: 46 idiomas en tienda, un desarrollador | confirmada | Ficha EE. UU. guardada: «English and 45 more»; vendedor «James Kokoska» [V]. En vivo dio 429 (límite de pedidos). |
| 32 | Cashew: hoja de Google → `generate-translations.py` → JSON por idioma; celda vacía se salta | confirmada | README y script en raw.githubusercontent.com: `if row[current_lang_index]=="": continue` [V]. «Cae al inglés» no está en el script: [I]. |
| 33 | Cashew: «48 columnas, 4 casi vacías» | refutada en el detalle | 48 columnas de idioma, sí. Casi vacías son 3: kxd (0), si (166) y mk (232) de 1 182; afrikáans tiene 605, la mitad [V]. |
| 34 | Hindi: `{app}` → `{ऐप}` en 6 frases | confirmada | 6 en hindi, 0 `{app}` intactas; el inglés tiene 6 con `{app}` [V]. Que se vea roto en pantalla es [I]. |
| 35 | Tabla de largos de Cashew (es +25 %, p90 +67 %, etc.) | confirmada | Reproduje los siete idiomas exacto: «Promedio» es largo total contra largo total; el p90 calza al punto [V]. |
| 36 | «Frases cortas, alemán y finés: el 10 % más largo duplica» | confirmada pero incompleta | También español y francés (+100 %) y ruso (+124 %) [V]. Para Homecoming, que parte del español, eso importa. |
| 37 | Ivy: 13 + inglés; sin mantenimiento desde el 5 nov 2024; 495 / 444 / 453 frases | confirmada | README: «As of Nov 5th, 2024, this project is no longer maintained» [V]; conteo de `<string` en los XML [V]. |
| 38 | Monefy 16, Spendee 27, Money Manager 19, Revolut 24, Nu 3 | confirmada | Fichas EE. UU.; Revolut y Nu otra vez en vivo hoy (Revolut 10.150 del 5 oct) [V]. |
| 39 | Nubank: 3 idiomas pero localiza por país | confirmada, con un dato que suma | Es **la misma app** (id 814456780, vendedor NU PAGAMENTOS) en Brasil, México y Colombia; en México y Colombia sale como «App Nu: Haz más con tu dinero», «Español y 2 más» [V]. El artículo de Nubank sigue [R] (bloqueado). |
| 40 | Moneda de Monefy, Spendee y Money Manager: [R] o [NV] | confirmada, y se puede subir a [V] | Las tres fichas dicen «Multi-currency support», «Multiple Currencies», «Use multiple currencies» [V]. |
| 41 | Homecoming: 862 claves, ~6 900 palabras, paridad 1:1 | confirmada | 862 = 862 [V]. Palabras: 6 910 separando por espacios sin HTML ni variables [V]. |
| 42 | 225 claves con variables, 0 distintas; 0 HTML distinto; 0 vacías | confirmada | Mi script [V]. |
| 43 | «podés» 22, «plata» 18, «marchamo» 5 → «car tax», «aguinaldo» 11 se deja, «pulpería» → «corner store» | confirmada | Mi script [V]; «plata» → «money» en 16 y «cash» en 2. |
| 44 | `money()` y `hrs()` con `'en-US'` fijo y «₡ pegado» | confirmada a medias | `'en-US'` fijo, sí [V]. El símbolo no es fijo: sale de `S.cur` (₡, $, €, £, MX$) [V]. Con «€» también sale «€1,234,567», con coma a la inglesa [I]. |
| 45 | `plural()` arregla «1 meses» con expresiones regulares | confirmada | Línea 1296 de la copia [V]. Usa `(?!\d)` (mirar adelante), no `(?<` [V]. |
| 46 | «14 ternarios `S.lang==='es'?…` (11 con 'es', 3 con 'en')» | refutada en el detalle | Son 14 comparaciones (11 'es', 3 'en'), pero ternarios son 11; hay 1 `if` (en `plural()`) y 2 `aria-pressed` [V]. C2 cuenta «unos 20 lugares». |
| 47 | «La validación de respaldo acepta solo `es`/`en` (R7-04). Está bien hoy» | refutada | R7-04 es el borrador de la bienvenida, que ignora un idioma raro (`if(o.l==='es'||o.l==='en')`) [V]. El respaldo es `okFile` (comentario v7.51 R1-02; v7.45 según C2): `d.lang===undefined||d.lang==='es'||d.lang==='en'` y si no, rechaza **todo** el archivo [V]. C2 lo llama «lo que hoy ya cierra la puerta». |
| 48 | `i18nCheck()` solo revisa claves; «lo único que se revisa hoy» | confirmada a medias | `i18nCheck()` solo claves, sí [V]. Pero `invariantes.py` i6 busca palabras inglesas en las pestañas en español y `v725test.py` revisa que el inglés no traiga «» [V]. |
| 49 | 213 de 862 claves no aparecen tal cual en el código | no pude reproducir exacto | Con mi método dan 218–219 [V]. Mismo orden; el informe ya dice que no sabe cuántas sobran. |
| 50 | Homecoming «no detecta: siempre español» (spec 6l A, D1 b) | confirmada para v7.55, cita corrida | La copia v7.55 no usa `navigator.language` [V]. La v7.51 de `app/` sí: `/^en/i.test(navigator.language)` [V]. La decisión está en spec 6l **F2** («lo compartido de A») y D1 b del `ABANICO.md` [V]. |
| 51 | «su inglés mide +3 % de letras que el español» | confirmada (≈) | Medí +4,4 % de letras y +3,8 % de caracteres [V]. Pero la frase de al lado, «el español ya es largo», no sale de ese dato: en Homecoming el inglés es más largo que el español [I]. |
| 52 | Costos por idioma (US$200–550, 550–1 050, 1 050–2 100) | aritmética confirmada | 6 900 × tarifas [R] da esos rangos [I]. Las tarifas siguen siendo de agencias que venden el servicio. |

## Lo que faltó

1. **Lo que toca la plata (regla 10).** `onbNames()`, `restIn()` y `restOut()` reconocen la deuda de la bienvenida comparando su nombre solo con `I18N.es` e `I18N.en` [V, líneas 1379–1380 y 2043 de la copia]. Con un tercer idioma, «Todas mis deudas» deja de reconocerse y vuelve el total doble que ya costó arreglar (spec 6l) [I]. C2 lo trae; C1 no.
2. **Sin idioma de respaldo.** `t()` no cae al español: muestra «⟨clave⟩» y escribe un error [V, línea 1293]. Un idioma a medias se ve roto, no en español. Distinto de Cashew e Ivy, que caen al inglés.
3. **Safari viejo.** `currencyDisplay:'narrowSymbol'` necesita Safari de iOS 14.5 o más [V, browser-compat-data 8.1.4]. `maximumFractionDigits:0` solo, sin `minimumFractionDigits:0`, daba error en motores viejos [NV]. El informe propone las dos sin avisarlo. No comprobado en iPhone.
4. **La app de Android de finerd** se actualizó el 2 oct 2026 [V, Play]. Si también trae los 29 idiomas, Xcode solo no lo explica. No lo pude ver: Play no lista idiomas [NV].
5. **Herramientas de IA anteriores a Xcode 27** para traducir String Catalogs (2024–2025) [R]. Bajan el peso de «la pista más fuerte».
6. **Una PWA no tiene idioma por app** en Ajustes de iOS [I], y Safari da un solo idioma en `navigator.languages` [V MDN]. Si algún día Homecoming detecta, va a ver un idioma, no la lista. No comprobado en iPhone.
7. **Traducir desde el español.** Homecoming parte del español; las tarifas citadas son casi todas desde el inglés. Lo práctico sería pasar por el inglés, que ya existe, y eso suma un paso de error [I].
8. **docs/investigacion/2026-09-28/** no contradice a C1. Su LEEME dice que la beta cierra «sin bugs de idioma» (spec §7) [V]: cada idioma nuevo agranda ese riesgo [I]. C1 no lo conecta.

## Correcciones concretas

Texto exacto a cambiar en `C1-idiomas-apps.md` (lo decide quien mantiene el informe):

1. Línea 9. Cambiar «La pista más fuerte, y es inferencia: Apple publicó en la WWDC26 la sesión «Translate your app using agents in Xcode»: Xcode traduce los String Catalogs con agentes, en lotes, con contexto del código. [V] finerd exige iOS 26, es chico y saltó 20 idiomas de un golpe en otoño de 2026. Encaja, pero **no hay prueba de que lo hayan usado**. [I]» por «Una pista, débil, y es inferencia: Apple presentó en la WWDC26 la sesión «Translate your app using agents in Xcode»: desde **Xcode 27**, Xcode traduce los String Catalogs con agentes, en lotes, con contexto del código. [V] finerd ya compilaba para iOS 27 desde la 1.23.0 (17 set) y sumó 20 idiomas el 3 oct. Calza en fechas, pero desde 2024 hay otras herramientas de IA para eso [R]: **no hay prueba de que lo hayan usado**. [I]»
2. Línea 25. Cambiar «Que usaron los agentes de Xcode 26» por «Que usaron los agentes de Xcode 27».
3. Línea 21. Cambiar «Primera versión en la lista: 1.7.1, 8 jun 2026; 26 versiones en 4 meses» por «Primera versión en la lista: 1.7.1, 8 jun 2026; la lista trae 25 versiones y está cortada (la app es anterior)».
4. Línea 7. Cambiar «la de «1.7.1 · Jun 8» es el carrusel que repite la primera nota» por «la que aparece después de «1.7.1 · Jun 8» es el recuadro «What's New» de la versión actual, que en el HTML va después del historial».
5. Línea 10. Cambiar «Es la elección barata: idiomas que no rompen el diseño. [I]» por «Evitan derecha a izquierda, lo más caro de diseñar. [I] Pero traen tailandés, que Apple pone de ejemplo de letra que se corta [V], y dejan fuera el ruso aunque traen ucraniano, con la misma letra: lo del ruso no es por diseño. [I]»
6. Línea 82. Cambiar «(espacio fino, coma decimal, 2 decimales)» por «(espacio duro U+00A0, coma decimal, 2 decimales)».
7. Línea 92. Cambiar «Homecoming redondea a entero, así que habría que pedir `maximumFractionDigits:0`. [I]» por «Homecoming redondea a entero, así que habría que pedir `minimumFractionDigits:0` y `maximumFractionDigits:0` juntos. [I] `narrowSymbol` pide Safari de iOS 14.5 o más [V]. No comprobado en iPhone.»
8. Línea 163. Cambiar «salvo «setiembre», que el CLDR no usa» por «salvo «setiembre»: el CLDR lo usa para Perú y Uruguay (`es-PE`, `es-UY`), no para `es-CR`, que da «septiembre» [V]».
9. Línea 162. Cambiar «La validación de respaldo acepta solo `es`/`en` (R7-04). [V] Está bien hoy; un tercer idioma tiene que entrar ahí.» por «El archivo de respaldo (`okFile`, v7.45) acepta solo `es`/`en` y **rechaza el archivo entero** si trae otro; el borrador de la bienvenida (R7-04) lo ignora. [V] Un tercer idioma tiene que entrar en los dos.»
10. Después de la línea 164, agregar: «7. `onbNames()`, `restIn()` y `restOut()` reconocen la deuda de la bienvenida por su nombre en español o inglés. Con otro idioma, «Todas mis deudas» deja de reconocerse y el total puede contar doble. [V] código · [I] efecto. 8. `t()` no cae al español: una frase que falta sale como «⟨clave⟩». [V]»
11. Línea 161. Cambiar «14 ternarios `S.lang==='es'?…` (11 con 'es', 3 con 'en')» por «14 comparaciones con `S.lang` (11 con 'es', 3 con 'en'; 11 son ternarios, 1 `if` y 2 `aria-pressed`)». En la línea 13, cambiar «14 lugares con `S.lang==='es'?…:…`» por «14 comparaciones con `S.lang`».
12. Línea 36. Cambiar «48 columnas en su hoja, 4 casi vacías» por «48 columnas de idioma; 3 casi vacías (kxd 0, si 166, mk 232 de 1 182) y afrikáans a la mitad (605)».
13. Línea 43. Cambiar «`₡` + `toLocaleString('en-US')` → «₡1,234,567»» por «símbolo elegido en Ajustes (₡, $, €, £, MX$) + `toLocaleString('en-US')` → «₡1,234,567»». En la misma fila, cambiar «(spec 6l A, decisión D1 b)» por «(spec 6l F2, D1 b del abanico); la v7.51 de `app/` sí sigue al teléfono».
14. Línea 64. Cambiar «Frases cortas (menos de 10 letras), alemán y finés: el 10 % más largo **duplica** el inglés.» por «Frases cortas (menos de 10 caracteres): en español, francés, alemán y finés el 10 % más largo **duplica** el inglés; en ruso, +124 %.»
15. Línea 66. Cambiar «Y Homecoming parte del español, que ya es largo: su inglés mide +3 % de letras que el español.» por «En Homecoming pasa al revés que en Cashew: su inglés mide +4 % de letras que su español.»
16. Línea 72. Cambiar «[I] (no leí la página de Apple; support.apple.com bloqueado).» por «[V] desde iOS 13 (WWDC19, sesión 403, developer.apple.com). Una PWA no tiene ese ajuste [I]: no comprobado en iPhone.»
17. Línea 118. Cambiar «(lo único que se revisa hoy)» por «(lo que revisa `i18nCheck()`; además `invariantes.py` i6 busca inglés en las pestañas en español)».
18. Línea 154. Cambiar «A eso súmele» por «A eso sumale».
19. Columna «Moneda» de Monefy, Spendee y Money Manager: poner [V] (las tres fichas lo dicen).
20. Hosts bloqueados. Cambiar «google.play» por «play.google». Sacar «help.realbyteapps.com (no lo intenté…)»: lo que no se intentó no va como bloqueado.
21. Fuentes 7–9. Cambiar «Abierta con WebFetch (resumen de un modelo chico…)» por «Abierta con WebFetch; un escéptico revisó la transcripción en el HTML crudo y las citas calzan».

## Imágenes y reglas

- C1 no guardó imágenes [V: ninguna en `imagenes/` es de C1]. Cumple.
- Citas de finerd en inglés solo como cita textual en el informe, no van a Homecoming. Cumple.
- Voseo: una falla («súmele»). El resto, bien.
- Secciones finales completas. Usa «no comprobado en iPhone» donde toca `Intl`.

## Fuentes evaluadas

1. **App Store EE. UU., ficha de finerd** (`finerd-src/appstore.html`, HTML crudo). Apple publica; el texto es de finerd, que vende. Primaria para versiones, fechas, idiomas y requisitos. Abierta.
2. **App Store de Nu en EE. UU., México, Colombia y Brasil**, y **Revolut EE. UU.** (bajadas hoy en vivo). Igual que arriba. Primarias para idiomas y vendedor. Abiertas.
3. **Fichas guardadas de Cashew, Monefy, Spendee, Money Manager** (`scratchpad/c1/`). Primarias. Abiertas. Cashew en vivo dio 429.
4. **Google Play, finerd** (`finerd-src/play.html`). Google publica; texto de finerd. Primaria para fecha de actualización. Abierta.
5. **finerd.ai: inicio y comparación con Monarch** (copias locales). finerd publica; sesgo de marketing. Primaria para lo que dice de sí. Abiertas.
6. **Apple, WWDC26 sesión 213** (developer.apple.com). Primaria; promociona Xcode. Abierta, transcripción completa en crudo.
7. **Apple, WWDC25 sesión 225** y **WWDC19 sesión 403**. Primarias. Abiertas en crudo.
8. **Apple, notas de Xcode 27** (JSON de developer.apple.com). Primaria. Abierta.
9. **Apple, «Localizing and varying text with a string catalog»** (JSON del scratchpad). Primaria. Abierta.
10. **Android: «Localize your app», «String resources», «Per-app language preferences», «Pseudolocales»** (developer.android.com). Primarias de Google, que empuja sus herramientas. Abiertas en crudo.
11. **MDN: `navigator.languages`, `Intl.PluralRules`, `Intl.NumberFormat()`, atributo `dir`**. Mozilla y comunidad; no es el estándar, pero es fiable. Abiertas en crudo.
12. **browser-compat-data 8.1.4** (`bcd.json` del scratchpad, 1 oct 2026). Datos de MDN sobre soporte por navegador. Secundaria fiable. Abierta.
13. **Node 22.22.0, ICU 77.1, CLDR 47** (contenedor). Primaria para lo que hace V8; no es Safari.
14. **Cashew: README, `generate-translations.py`** (raw.githubusercontent.com, hoy) y **`translations.csv`** (copia del scratchpad). El autor publica. Primarias. Abiertas.
15. **Ivy Wallet: README** (raw.githubusercontent.com, hoy) y **`strings.xml`** (copias del scratchpad). Primarias. Abiertas.
16. **Copia de Homecoming v7.55** (sin la línea `const WEBP=`) y **`app/index.html` v7.51** (solo la línea de `navigator.language`). Primarias. Medidas con mi script.
17. **Spec y `ABANICO.md`** (docs/). Primarias del proyecto. Abiertos.
18. **Buscador: herramientas de IA para String Catalogs; artículo de Nubank; búsquedas de finerd**. Solo resumen [R]. Los blogs de herramientas venden su producto.

## Hosts bloqueados

- github.com y api.github.com: 403 (la tarea decía 400; hoy dieron 403). raw.githubusercontent.com sí abre.
- itunes.apple.com, play.google, tc39.es, www.w3.org, cldr.unicode.org, building.nubank.com, medium.com: sin conexión por el proxy (código 000).
- apps.apple.com: un 429 (demasiados pedidos) con Cashew; las demás fichas abrieron.

## Lo que no sé

- Cómo tradujo finerd sus 20 idiomas. Nadie lo sabe en público.
- Si la app de Android de finerd trae los mismos 29 idiomas.
- Cuántas versiones tuvo finerd antes de la 1.7.1.
- Si `maximumFractionDigits:0` solo da error en el Safari más viejo que Homecoming quiere aguantar: no comprobado en iPhone.
- Si Safari en iPhone da los mismos resultados de `Intl` que Node (espacio duro en `es-CR`, «₡» con `narrowSymbol`): no comprobado en iPhone.
- Si el `{ऐप}` de Cashew se ve roto en pantalla: no abrí su código Dart.

## Cómo llegué aquí

- **Supuestos:** que las copias del scratchpad son fieles (lo comprobé en vivo con Nu y Revolut); que el `<li>` del HTML de Apple agrupa nota y versión (lo vi en el código); que la copia v7.55 es la que Wilmer probó.
- **Qué pesé más:** el HTML crudo y mis propias medidas sobre el resumen de WebFetch que usó C1. Por eso subí varios [V] de C1 a «confirmada»: las citas calzan, aunque el método era débil.
- **Dudas:** lo del Xcode es versión y argumento, no hecho de finerd; no cambia ninguna decisión de Wilmer, pero el informe lo vendía como «la pista más fuerte». Lo de `onbNames()` sí puede cambiar una decisión: es lo primero que hay que tocar si algún día hay un tercer idioma.
- **Sesgos:** buscaba errores, así que tiendo a pesar de más los detalles (espacio duro, 25 contra 26). Los separé: arriba lo que importa, abajo lo menor. Soy un modelo de IA, igual que el autor; puedo compartir sus puntos ciegos sobre la traducción con IA.
- **Skills:** no cargué ninguno. Era un informe en Markdown en una ruta fija; los de artefacto, gráfico, documentos y revisión de código no aplicaban.
