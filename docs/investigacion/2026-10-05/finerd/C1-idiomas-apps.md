# C1 · Cómo hacen tantos idiomas finerd y otras apps

2026-10-05. Referencia, no para construir. Marcas: [V] fuente primaria leída · [R] solo resumen del buscador · [I] inferencia mía · [NV] no verificado.

## Lo corto

*Corregido el 6 oct con el veredicto del escéptico (`escepticos/C1-idiomas-apps.md`): Xcode 27, lista de versiones cortada, ruso y tailandés, `okFile` rechaza el archivo, nombres de la deuda de la bienvenida, `t()` sin respaldo, detalles de Intl y de Cashew.*

*Verificado el 7 oct con fuentes que Wilmer abrió (C1-blog-finerd-verificado.md): 9 cambios.*

- finerd pasó a 29 idiomas en la **versión 1.25.0, del 3 de octubre de 2026** (tres días antes de este informe), no en junio. [V] (App Store: la nota va antes de la etiqueta «1.25.0 · 2d ago»; la que aparece después de «1.7.1 · Jun 8» es el recuadro «What's New» de la versión actual, que en el HTML va después del historial). Ojo: corrige lo que se venía diciendo.
- **Cómo lo hicieron: no hay rastro público.** Su blog (blog.finerd.ai, leído el 6 oct) no habla de la app ni de cómo la tradujeron. [NV] Lo que sí muestra es cómo tratan su propio contenido: una entrada salió en 24 idiomas entre el 15 y el 16 set, 20 de ellas en 37 minutos, en tandas con 41–42 s entre una y otra, y con errores de letra. [V] Calza con traducción automática publicada con un script y sin revisar, pero es el blog, no la app. [I] Detalle en `C1-blog-finerd-verificado.md`.
- Una pista, débil, y es inferencia: Apple presentó en la WWDC26 la sesión «Translate your app using agents in Xcode»: desde **Xcode 27**, Xcode traduce los String Catalogs con agentes, en lotes, con contexto del código. [V] finerd ya compilaba para iOS 27 desde la 1.23.0 (17 set) y sumó 20 idiomas el 3 oct. Calza en fechas, pero desde 2024 hay otras herramientas de IA para eso [R]: **no hay prueba de que lo hayan usado**. [I]
- Lo que sí se ve en su lista: **no hay árabe ni hebreo** (nada de derecha a izquierda), ni ruso, y el español es uno solo («Spanish», sin variante de Latinoamérica). [V] (En su blog, el español es de España: cita seg-social.es y agenciatributaria.es [V]; que la app también, [NV].) Evitan derecha a izquierda, lo más caro de diseñar. [I] Pero traen tailandés, que Apple pone de ejemplo de letra que se corta [V], y dejan fuera el ruso aunque traen ucraniano, con la misma letra: lo del ruso no es por diseño. [I]
- Las apps chicas hacen lo mismo con menos herramienta de lo que uno cree: **Cashew** (46 idiomas en la tienda, un desarrollador) usa **una hoja de Google** y un script de Python que la baja y genera un JSON por idioma. [V] Y se le nota: en hindi tradujeron la variable `{app}` como `{ऐप}` en 6 frases. [V] Error típico de traducción automática sin revisar. [I]
- Contraste: **Nubank**, enorme, tiene **3 idiomas** (inglés, portugués, español) pero localiza a fondo: «pagos fijos» en México, «cuotas» en Colombia, tú o usted según país. [V] lista · [R] artículo. **Revolut**: 24 idiomas, Lokalise, lingüistas propios más dos agencias. [V] lista · [R] proceso.
- Para Homecoming: hoy tiene 862 claves, ~6 900 palabras en español, paridad 1:1 de claves. [V] (medido en la copia v7.55). Lo que cerraría la puerta no es el diccionario: son **`toLocaleString('en-US')` fijo en la plata, un `plural()` que arregla «1 meses» con expresiones regulares y 14 comparaciones con `S.lang`**. [V] Ver «Qué deja la puerta abierta».

## 1 · finerd: qué se sabe

| Dato | Marca | Fuente |
|---|---|---|
| 29 idiomas: inglés, catalán, croata, checo, danés, neerlandés, finés, francés, alemán, griego, húngaro, indonesio, italiano, japonés, coreano, malayo, noruego bokmål, polaco, portugués, rumano, chino simplificado, eslovaco, español, sueco, tailandés, chino tradicional, turco, ucraniano, vietnamita | [V] | App Store, sección Información |
| Nota: «finerd is now available in 20 additional languages, including Dutch, Swedish, Turkish, Japanese, Korean, and Chinese — 29 languages in total.» | [V] | App Store, versión 1.25.0 (3 oct 2026) |
| Primera versión en la lista: 1.7.1, 8 jun 2026; la lista trae 25 versiones y está cortada (la app es anterior) | [V] | App Store, historial |
| El sitio y el blog solo tienen EN y UA como idiomas visibles; el blog guarda además 33 entradas en 22 idiomas que dan 404 | [V] | finerd-home.html (botón «EN»); blog.finerd.ai (configuración de Wix y lista de entradas, 6 oct) |
| Requiere iOS 26; 1,2 GB | [V] | App Store |
| Herramienta, proveedor, si hubo revisión humana | [NV] | nada público; el blog (leído 6 oct) no lo dice. En el blog, 33 traducciones de una entrada en ~20 h y con errores [V]; que la app se tradujera igual, [I] |
| Que usaron los agentes de Xcode 27 | [I] | solo coincidencia de fechas y requisitos; el blog no menciona Xcode ni Apple |

Dato raro: 9 idiomas antes (inglés, ucraniano y 7 más) y 20 de golpe. Con traducción humana eso son semanas y miles de dólares; con un modelo, horas. [I] Su blog hizo algo parecido con su propio contenido: 33 versiones en 22 idiomas en unas 20 horas (15–16 set). [V]

## 2 · Otras apps

### Tabla App × idiomas × herramienta × cómo detecta × moneda

| App | Idiomas (App Store EE. UU., hoy) | Herramienta / proceso | Cómo detecta el idioma | Moneda |
|---|---|---|---|---|
| finerd (EE. UU./UA, chica) | 29 [V] | desconocida [NV]; posible Xcode con agentes [I] | idioma del iPhone (lo normal en iOS) [I] | multimoneda [V] |
| Cashew (1 desarrollador, código abierto) | 46 en tienda [V]; 48 columnas de idioma; 3 casi vacías (kxd 0, si 166, mk 232 de 1 182) y afrikáans a la mitad (605) [V] | hoja de Google → `generate-translations.py` → un JSON por idioma; celda vacía = se salta (cae al inglés) [V] | [NV] (Flutter; no pude listar el código) | «Multi-Currency… automatic exchange rates» [V] |
| Ivy Wallet (código abierto, Android) | 13 + inglés [V] | `strings.xml` por carpeta `values-xx`; issues de GitHub por idioma («[TRANSLATION] Spanish») [R]; **sin mantenimiento desde el 5 nov 2024** [V] | idioma del sistema Android (carpetas `values-xx`) [V] | [NV] |
| Monefy (Dinamarca, chica) | 16 [V] (su sitio dice «25+» [R]) | [NV] | [NV] | «150+ currencies» [V ficha] |
| Spendee (Chequia) | 27 [V] | [NV] | [NV] | multimoneda [V ficha] |
| Money Manager (Realbyte, Corea) | 19 [V] | [NV]; tiene artículo «How to change the language» (bloqueado para leer) [R] | sistema + opción en la app [R] | multimoneda [V ficha] |
| Revolut (grande) | 24 [V] | Lokalise; dos agencias + lingüistas propios («language owners»); ciclo automático de 48 h [R] | [NV] | multimoneda [V] |
| Nu / Nubank (grande) | 3 [V] | localización profunda por país, no solo traducción [R] | [NV] | BRL, MXN, COP [I] |
| Homecoming v7.55 | 2 [V] | diccionario `I18N` dentro de `index.html`, 862 claves [V] | **no detecta: siempre español**; «English» a un toque (spec 6l F2, D1 b del abanico); la v7.51 de `app/` sí sigue al teléfono [V] | símbolo elegido en Ajustes (₡, $, €, £, MX$) + `toLocaleString('en-US')` → «₡1,234,567» [V] |

Lectura [I]:
- Muchos idiomas no significa buena traducción. Cashew tiene 48 columnas y frases con variables rotas.
- Las grandes van más lento y más hondo (Nubank: 3 idiomas, cada uno pensado por país).
- Ivy muestra el otro riesgo: el idioma queda a medias. Inglés 495 frases; árabe, búlgaro, hindi y ruso 444 (51 caen al inglés); español 453. [V]

### Lo que medí en Cashew (su hoja pública, 1 182 claves) [V]

Largo de cada idioma contra el inglés (frases de 12 letras o más):

| Idioma | Promedio | 1 de cada 10 frases llega a |
|---|---|---|
| español | +25 % | +67 % |
| francés | +29 % | +68 % |
| alemán | +21 % | +50 % |
| finés | +4 % | +39 % |
| ruso | +15 % | +53 % |
| japonés | −52 % | −25 % |
| árabe | −12 % | +21 % |

Frases cortas (menos de 10 caracteres): en español, francés, alemán y finés el 10 % más largo **duplica** el inglés; en ruso, +124 %. [V]

Conclusión [I]: el «alemán +30 %» de los blogs [R] es regla de bolsillo. Lo que rompe pantallas son los botones cortos, no los párrafos. En Homecoming pasa al revés que en Cashew: su inglés mide +4 % de letras que su español. [V] Pasar de español a alemán creció menos que de inglés a alemán. [I]

## 3 · Las piezas técnicas

### Detectar el idioma del teléfono
- Web: `navigator.languages` da la lista en orden de preferencia; `navigator.language` es el primero. Safari «siempre limita» la lista para que no sirva de huella digital. Hay un evento `languagechange`. [V] MDN.
- iOS nativo: la app usa el idioma del sistema o el que el usuario elige por app en Ajustes. [V] desde iOS 13 (WWDC19, sesión 403, developer.apple.com). Una PWA no tiene ese ajuste [I]: no comprobado en iPhone.
- Android 13+: idioma por app en Ajustes del sistema; `localeConfig`; AppCompat 1.6 para versiones viejas. [V]
- Si falta una frase: Android usa la de `res/values/` («falls back to the default»). Si falta un recurso por defecto, la app **no corre** en un idioma no soportado. [V]
- Homecoming hoy: no detecta, decidió español siempre. [V] Pasa: una PWA tica no tiene por qué seguir el teléfono. [I]

### Monedas, números, fechas (Intl, en el navegador)
Probé en Node 22 (ICU 77.1, CLDR 47). [V] En Safari puede salir distinto: **no comprobado en iPhone**.

| Llamada | Resultado |
|---|---|
| `Intl.NumberFormat('es-CR',{style:'currency',currency:'CRC'})` con 1 234 567,5 | `₡1 234 567,50` (espacio duro U+00A0, coma decimal, 2 decimales) |
| igual con `'en-US'` | `CRC 1,234,567.50` (sin `narrowSymbol` sale «CRC», no «₡») |
| `'en-US'` + `currencyDisplay:'narrowSymbol'` | `₡1,234,567.50` |
| `'es'` (sin país) | `1.234.567,50 CRC` |
| `'hi-IN'` | `CRC 12,34,567.50` (agrupa de a dos) |
| `'ar-EG'` | `١٬٢٣٤٬٥٦٧٫٥٠ CRC` (otros dígitos) |
| `DateTimeFormat('es-CR',{dateStyle:'long'})` | `30 de septiembre de 2026` («septiembre», no «setiembre») |
| `RelativeTimeFormat('es',{numeric:'auto'})` −1 día | `ayer` |
| `ListFormat('es')` | `tarjeta, préstamo y marchamo` |

- `currency` es obligatorio con `style:'currency'`; los decimales salen de ISO 4217 (el colón: 2). [V] MDN. Homecoming redondea a entero, así que habría que pedir `minimumFractionDigits:0` y `maximumFractionDigits:0` juntos. [I] `narrowSymbol` pide Safari de iOS 14.5 o más [V]. No comprobado en iPhone.
- `PluralRules`, `ListFormat`, `RelativeTimeFormat`: «widely available» (PluralRules desde sept. 2019). [V] MDN.
- Ojo tico [I]: el CLDR pone espacio en es-CR; Homecoming muestra «₡1,234,567». Cambiarlo es cambio visual: lo decide Wilmer.

### Plurales (reglas CLDR)
Medido con `Intl.PluralRules`: [V]
- inglés: one, other (2 formas)
- español: one, many, other (el «many» es para millones: «1 000 000 de…»)
- ruso: one, few, many, other (1 → one, 2 → few, 5 → many, 21 → one)
- polaco: 4 · árabe: zero, one, two, few, many, other (6) · japonés: 1 sola
- Android: siempre dar «one» y «other»; «zero» se ignora en inglés; meter `%d` también en «one» porque en otros idiomas «one» no es solo 1. [V]
- Xcode: «Vary by Plural» agrega One/Other en inglés y One/Few/Many/Other al sumar ruso, solo. [V]
- Homecoming: `plural()` corrige el texto ya armado con expresiones regulares («1 meses» → «1 mes», «1 horas» → «1 hora»). [V] Sirve para español e inglés. Con ruso o árabe no escala. [I]

### Variables en otro orden
- Android pide posiciones (`%1$s`, `%2$d`) para que el traductor las reordene. [V]
- Homecoming ya usa nombres (`{mins}`, `{rate}`): 225 claves con variables, todas iguales en ES y EN. [V] Eso aguanta cualquier orden. Lo que no hay que hacer es armar frases pegando pedazos (regla 7 ya lo prohíbe).

### Derecha a izquierda
- `dir="rtl"` en `<html>`, mejor que el CSS `direction` («semantically related to its content»). [V] MDN.
- Android trae seudoidiomas: `en-XA` alarga y pone tildes; `ar-XB` voltea a derecha a izquierda. [V] Sirven para probar sin saber el idioma.
- Apple, en su sesión de agentes, pide revisar texto cortado en idiomas «altos» como el tailandés y vistas mal alineadas en árabe. [V]
- Homecoming: márgenes y flechas pensados de izquierda a derecha. Árabe sería un rediseño, no una traducción. [I] finerd tampoco lo hizo. [V]

### Qué es «paridad 1:1» en la práctica
Hoy `i18nCheck()` solo revisa que ES y EN tengan **las mismas claves**. [V] En la práctica son cinco revisiones:
1. Claves faltantes (lo que revisa `i18nCheck()`; además `invariantes.py` i6 busca inglés en las pestañas en español). En v7.55: 0. [V]
2. Textos vacíos (Cashew los salta y cae al inglés sin avisar). En Homecoming: 0. [V]
3. Variables distintas entre idiomas (el `{ऐप}` de Cashew). En Homecoming: 0 de 225. [V]
4. HTML distinto entre idiomas (`<strong>` que se pierde). En Homecoming: 0. [V]
5. Claves sin usar. 213 de 862 no aparecen escritas tal cual en el código. Muchas se arman con prefijos (`'th_'+…`, `grp_…`), así que **no sé cuántas sobran de verdad**. [I]

Medí 2 a 5 con un script mío sobre la copia; no tocan `pruebas/`. Agregarlos a la prueba sería una mejora barata. [I]

### Traducción con IA y revisión humana
- Apple (WWDC26), textual: «Modern LLMs… are great at general-purpose translation, but they can still struggle with software localization when they don't have the right context.» [V]
- Apple recomienda: un `TRANSLATION.md` con glosario, palabras que no se traducen y tono; modelos de contexto largo; que **hablantes nativos prueben** antes de publicar (TestFlight); y marca lo traducido por máquina con `state-qualifier="leveraged-mt"` en el XLIFF. [V]
- También avisa: algunos idiomas salen peor porque los modelos los vieron menos. [V]
- Xcode 26 escribe solo los comentarios de contexto para el traductor, con un modelo en el dispositivo. [V]
- Riesgos para Homecoming [I]:
  - **Voseo y tono**: 22 frases con «podés». Un modelo neutraliza a «puedes» o a «usted» si no se le dice.
  - **Palabras ticas**: «plata» (18 frases) → hoy «cash»/«money»; «marchamo» (5) → «car tax»; «aguinaldo» (11) → se deja «aguinaldo»; «pulpería» → «corner store». En otro idioma no hay equivalente exacto: se explica o se deja.
  - **La matemática dicha en palabras**: «horas de vida», «mínimo», «avalancha». Un error de traducción ahí cambia una decisión de plata.
  - Lo que sí haría [I]: glosario fijo (no se traduce: aguinaldo, marchamo, Homecoming; se explica: horas de vida) y una persona nativa por idioma.

## 4 · Costo y tiempo por idioma

Precios de mercado 2025–2026 [R] (blogs de agencias, que venden el servicio):
- solo máquina o IA: centavos por idioma en tokens [I]
- revisión ligera de traducción automática: US$0,03–0,08 por palabra [R]
- revisión completa: US$0,08–0,15 por palabra [R]
- traducción humana: US$0,15–0,30 por palabra [R]

Con las ~6 900 palabras de Homecoming [V] (cuenta mía, sin HTML ni variables):

| Camino | Costo por idioma [I] | Tiempo [I] |
|---|---|---|
| Solo IA, sin revisión | < US$5 | horas |
| IA + revisión ligera | US$200–550 | 2–5 días |
| IA + revisión completa | US$550–1 050 | 1–2 semanas |
| Traducción humana | US$1 050–2 100 | 2–4 semanas |

A eso sumale en todos los casos [I]: probar a 320 px en ese idioma, revisar los textos dentro de los stickers de Astra (son imagen: hay que regenerarlos por idioma) y mantenerlo cada versión. Con 862 claves que cambian seguido, mantener cuesta más que traducir la primera vez.

## Qué deja la puerta abierta (sin construir nada) [I]

No es propuesta de cambio; es lo que, si se sigue haciendo, cuesta más deshacer después:
1. `money()` y `hrs()` con `'en-US'` fijo y `₡` pegado. Más adelante: un solo lugar con `Intl.NumberFormat` según idioma y moneda.
2. `plural()` con expresiones regulares. Más adelante: `Intl.PluralRules` y claves con variantes (`_one`, `_other`).
3. 14 comparaciones con `S.lang` (11 con 'es', 3 con 'en'; 11 son ternarios, 1 `if` y 2 `aria-pressed`) y `'es-CR'`/`'en'` escritos a mano en `lang` y `ListFormat`. [V] Más adelante: una tabla de idioma → locale.
4. El archivo de respaldo (`okFile`, v7.45) acepta solo `es`/`en` y **rechaza el archivo entero** si trae otro; el borrador de la bienvenida (R7-04) lo ignora. [V] Un tercer idioma tiene que entrar en los dos.
5. Meses en el diccionario (`month_names`). Funciona; `Intl.DateTimeFormat` ya los da, salvo «setiembre»: el CLDR lo usa para Perú y Uruguay (`es-PE`, `es-UY`), no para `es-CR`, que da «septiembre» [V] (decisión pendiente de Wilmer en 6e5 D).
6. Stickers con texto en la imagen: cada idioma es otro set de Astra (ya decidido: segundo set en inglés).
7. `onbNames()`, `restIn()` y `restOut()` reconocen la deuda de la bienvenida por su nombre en español o inglés. Con otro idioma, «Todas mis deudas» deja de reconocerse y el total puede contar doble. [V] código · [I] efecto.
8. `t()` no cae al español: una frase que falta sale como «⟨clave⟩». [V]

## Imágenes

No guardé capturas. No hacían falta para este tema y así no copio nada de terceros.

## Fuentes evaluadas

1. **App Store, ficha de finerd** (apps.apple.com, copia en `scratchpad/finerd-src/appstore.html`). Apple publica, el texto lo escribe finerd. Interés: vender. Primaria para lista de idiomas y fechas. Abierta.
2. **App Store, fichas de Cashew, Monefy, Spendee, Money Manager, Revolut, Nu** (apps.apple.com/us, bajadas hoy). Igual que arriba. Primaria para cuántos idiomas. Abiertas. Ivy Wallet no tiene ficha en EE. UU. (404).
3. **Repositorio de Cashew**: README, `generate-translations.py` y `translations.csv` (raw.githubusercontent.com). El autor publica. Primaria. Abiertos y medidos. github.com y la API dieron 403.
4. **Repositorio de Ivy Wallet**: README y `strings.xml` de 14 carpetas (raw.githubusercontent.com). Primaria. Abiertos. Que lo archivaron en abril 2026: [R].
5. **Apple, «Localizing and varying text with a string catalog»** (developer.apple.com, versión JSON). Primaria. Interés: que uses Xcode. Abierta.
6. **Apple, «Exporting localizations»** (developer.apple.com, JSON). Primaria. Abierta.
7. **Apple WWDC26 sesión 213, «Translate your app using agents in Xcode»** (developer.apple.com/videos). Primaria, promocional. Abierta con WebFetch; un escéptico revisó la transcripción en el HTML crudo y las citas calzan.
8. **Apple WWDC25 sesión 225, «Explore localization with Xcode»**. Primaria. Abierta igual que la 7.
9. **Android, «Localize your app»**, **«String resources»**, **«Per-app language preferences»**, **«Pseudolocales»** (developer.android.com). Primarias de Google. Abiertas con WebFetch (resumen de un modelo chico).
10. **MDN: `navigator.languages`, `Intl.PluralRules`, `Intl.NumberFormat()`, atributo `dir`** (developer.mozilla.org). Documentación de Mozilla y la comunidad, no es el estándar pero es fiable. Abiertas con WebFetch. tc39.es no respondió.
11. **Node 22 con ICU 77.1 / CLDR 47** (mi contenedor). Primaria para lo que hace Intl en Chromium/V8. No es Safari.
12. **Copia de Homecoming v7.55** (`scratchpad/copia/app/index.html`, sin la línea WEBP). Primaria. Medida con scripts.
13. **Nubank, «Nubank in Spanish: a UX Writing tale»** (building.nubank.com). Blog de la empresa. Bloqueado: [R].
14. **Revolut: casos de Lokalise, entrevista en Blend, charla en LocWorld, nota en EIN Presswire, blog en Medium**. Marketing de proveedores y de Revolut. Todo bloqueado: [R].
15. **Precios de traducción**: Smartling, Localize, Tomedes, Polilingua y otros. Agencias que venden eso: tiran a precios altos y a recomendar revisión humana. Solo resumen [R].
16. **«Alemán +30 %, finés +50 %»**: blogs de SimpleLocalize, LocaleProof y otros. Secundarios [R]; los contrasté con mi medición de Cashew.
17. **blog.finerd.ai** (índice, 6 entradas visibles, feed RSS, mapas del sitio y la lista de entradas que pide la misma página). Blog de la empresa: marketing en primera persona, sin autor con nombre. Primaria para lo que publican y cuándo; no dice nada de cómo tradujeron la app. Abierto el 6 oct. Ver `C1-blog-finerd-verificado.md`.

## Hosts bloqueados

- blog.finerd.ai: abrió el 6 oct (Wilmer lo agregó). Su página «What's New» no carga: el contenido viene de static.parastorage.com y siteassets.parastorage.com (403).
- github.com (403) y api.github.com (403); raw.githubusercontent.com sí abrió
- medium.com (blog de Revolut)
- www.getblend.com, locworld.com, www.einnews.com (Revolut)
- lokalise.com (por regla de la tarea)
- building.nubank.com
- play.google (servicio de traducción de Play Console; play.google.com redirige ahí)
- itunes.apple.com (API de búsqueda)
- tc39.es (sin respuesta), w3.org (sin respuesta), unicode.org / cldr.unicode.org (sin respuesta)
- support.apple.com

## Lo que no sé

- Cómo tradujo finerd sus 20 idiomas nuevos, y si alguien los revisó. El blog tampoco lo dice.
- Qué herramienta usan Monefy, Spendee y Money Manager.
- Cómo detecta Cashew el idioma (no pude listar su código).
- Si Safari en iPhone da los mismos resultados de Intl que Node (espacio de miles en es-CR, «₡»): **no comprobado en iPhone**.
- Cuántas de las 213 claves «no literales» de Homecoming sobran de verdad.
- Precios reales de traductores en Costa Rica: no busqué tarifas locales.
- Las cifras de Revolut (24 idiomas en tienda vs. «30+» en la charla): no sé cuál cuenta qué.

## Cómo llegué aquí

- **Supuse** que la nota del App Store pertenece a la etiqueta de versión que la sigue. Lo comprobé con dos versiones («Custom date ranges…» antes de «1.24.0»). Por eso la fecha es 3 de octubre y no 8 de junio. Si la página se lee al revés, la fecha está mal.
- **Pesé más** lo que pude medir yo (la hoja de Cashew, los `strings.xml` de Ivy, Intl en Node, el diccionario de Homecoming) que los blogs. Por eso el «+30 % del alemán» queda como regla de bolsillo.
- **Dudas**: la relación finerd–Xcode con agentes es pura coincidencia de fechas; la marqué [I] y no la usaría para decidir nada. Los precios por palabra vienen de agencias que venden el servicio.
- **Sesgos**: las fuentes técnicas son de Apple y Google, que empujan sus herramientas. Leí más de iOS que de Android. Tiendo a ver con buenos ojos la traducción con IA porque soy un modelo de IA; por eso puse los errores de Cashew y lo que Apple misma advierte.
- **No apliqué ningún skill**: era un informe en Markdown en una ruta fija; los de artefacto, gráfico y documentos no aplicaban.
