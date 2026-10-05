# C2 · De ES/EN a N idiomas sin romper la regla 7 ni la paridad

Fecha: 2026-10-05. Leí la copia v7.55 que probaste (`scratchpad/copia/app/index.html`), sin la línea `const WEBP=` (línea 485). Es referencia: no se construyó nada ni se tocó código.

Marcas: [V] fuente primaria leída o medida por mí en el código · [R] solo resumen del buscador · [I] inferencia mía · [NV] no verificado.

## Resumen en 6 líneas

1. Hoy hay **862 claves en español y 862 en inglés**, mismas claves, mismas variables y mismas etiquetas HTML en cada par [V]. El diccionario pesa **~54 KB por idioma** (~16 KB con gzip) [V].
2. El idioma está bien hecho para **dos**, pero tiene **unos 20 lugares que asumen que solo existen `es` y `en`** (ternarios `S.lang==='es'?…:…`, validación de archivos, nombres guardados). Con un tercer idioma, esos lugares caen en inglés en silencio o rechazan datos [V].
3. Los plurales del español y el inglés se arreglan **con expresiones regulares sobre la frase ya armada** (`plural()`). Eso no escala: el ruso o el polaco tienen 4 formas [V].
4. Recomendación [I]: **opción (a)**, seguir con un solo archivo y N idiomas, hasta unos 10. Sale barato: +~16 KB con gzip por idioma contra 3,8 MB que pesa la app comprimida (el arte). Plurales con `Intl.PluralRules` (Safari 13+) [V].
5. Lo urgente no es traducir: es **no cerrarse la puerta** (sección 3). Hay una cosa concreta que hoy ya cierra la puerta: un archivo de respaldo con un idioma que no sea `es`/`en` se rechaza entero [V].
6. El voseo tico y el tono **no se traducen solos con IA**: cada idioma necesita una persona nativa que lo revise [I].

---

## 1. Ficha de hoy (v7.55)

| Dato | Valor | Marca |
|---|---|---|
| Dónde vive | `const I18N={es:{…},en:{…}}`, líneas 494–1292 del index.html (es: 495–893, en: 894–1292) | [V] |
| Claves | 862 en `es`, 862 en `en`; 0 faltantes; 0 vacías | [V] |
| Claves con variables `{x}` | 225 (26 %); 65 variables distintas. Las más usadas: `{name}` 49, `{amount}` 41, `{n}` 21, `{months}` 17, `{mins}` 13 | [V] |
| Variables iguales en ES y EN | Sí, en las 862 (lo medí; **la prueba no lo verifica**) | [V] |
| Claves con HTML adentro (`<strong>`) | 62; mismas etiquetas en ES y EN | [V] |
| Plurales a mano | 1) `plural()` con 8 reglas regex (5 en español: «1 meses»→«1 mes», «1 horas», «unos 1 mes», «unas 1 hora», «faltan 1»; 3 en inglés). 2) ~32 claves con variante `_one`/`_many`/`_other` (p. ej. `month_one`, `cuo_end_one`, `cuo_end_many`). 3) ~12 ternarios en el código que eligen clave por cantidad (`n===1?t('one_month')`, `length===1?'cuo_end_one'`, `>1?'wz2_fact'`) | [V] |
| Ordinales a mano | `ordDay()` pone «st/nd/rd/th» en inglés; en español devuelve el número | [V] |
| Frases con números fijos | 58 claves con dígitos literales, sobre todo stickers de código («1 MES», «52 SEMANAS», «8 HORAS») y logros («1,038 horas de vuelta.») | [V] |
| Fechas en palabras | Por claves: `date_dm` «{day} de {month}» / «{month} {day}», `date_dmy`, `date_wdm`, `date_my`, más `month_names` y `days` como listas separadas por coma. `dateWords()` y `fmtDate()` las arman. Solo la hora del respaldo usa `toLocaleDateString` | [V] |
| Meses de plazo | `monthsLabel()` usa `wz_in` «{n} meses ({date})»; `monthsText()` usa `less_month`/`one_month`/`n_months` | [V] |
| Montos | `money()` = símbolo + `toLocaleString('en-US')` en los dos idiomas: «₡520,000». El símbolo sale de `S.cur` (₡, $, €, £, MX$), elegido aparte del idioma | [V] |
| Listas «A, B y C» | `Intl.ListFormat` con `es` o `en` (2 lugares, con respaldo `join(', ')` si falla) | [V] |
| Selector | Bienvenida: píldora que dice el otro idioma (`ob_lang_pill`: «English»/«Español»). Ajustes: dos botones fijos «Español» / «English» en el código | [V] |
| Idioma por defecto | Español aunque el teléfono esté en inglés (spec 6l, D1 b) | [V] |
| Qué se guarda | `S.lang` en localStorage; también en el borrador de la bienvenida (`l`). **No viaja en el respaldo compartido** (no está en `SH_KEYS`): cada teléfono tiene su idioma | [V] |
| Respaldo con idioma raro | `okFile()` acepta solo `lang` ausente, `'es'` o `'en'`. Si no, **rechaza el archivo entero** (v7.45). El borrador de la bienvenida ignora un idioma raro | [V] |
| Tamaño | ~54,5 KB ES + ~54,9 KB EN sin comprimir; ~16,6 + 16,3 KB con gzip. La app entera: 5,45 MB, 3,81 MB con gzip | [V] |
| Palabras | ~7.150 en español, ~7.290 en inglés | [V] |
| Frases con voseo visible | al menos 102 (conteo aproximado con una lista corta de verbos) | [V] aprox. |
| Frases con cosas de Costa Rica | al menos 48 (aguinaldo, quincena, póliza, plata, BCCR…) | [V] aprox. |

### Textos fuera del diccionario

Busqué cadenas con tildes o palabras comunes del español en el JS (sin comentarios) y en el HTML fijo [V]:

- **13 cadenas en español fuera de I18N.** Casi todas son **nombres de deudas de los datos de ejemplo**: «Préstamo personal», «Tarjeta principal», «Mueblería», «Préstamo de mi hermana», «Asociación solidarista». Son datos, no frases; pero con un tercer idioma el ejemplo saldría en español [I].
- «Español» y «English» del selector de Ajustes (correcto: cada idioma se nombra en su propia lengua [I]).
- `aria-label="Tema"` y `"Ajustes"` en el HTML fijo; `headLabels()` los cambia al idioma al arrancar (prueba `pruebas/v751/r6-01.py`) [V].
- `<html lang="es-CR">` fijo; se cambia en JS con `S.lang==='es'?'es-CR':'en'` [V].
- `manifest.webmanifest`: nombre y descripción solo en español (`"lang":"es-CR"`). El manifiesto no se traduce por idioma de la app [V].
- `guia.html`, `encuesta.html` y `presupuesto.html`: solo español, sin diccionario [V].
- **Arte con texto**: los stickers de Astra traen la letra dibujada en español; los de código usan claves `stk_*` [V]. Un idioma nuevo necesita su set de stickers o quedarse con los de código (CLAUDE.md ya lo prevé para inglés).
- **Datos guardados con texto traducido**: la deuda de la bienvenida se guarda con nombre traducido («Todas mis deudas», «Faltan de anotar») y el código la reconoce comparando contra la lista fija `onbNames()` = ES + EN + nombre viejo. `restIn`/`restOut` también comparan con `I18N.es`. Con un idioma nuevo hay que agregarlo ahí, o esa deuda deja de reconocerse [V].

### Lugares que asumen dos idiomas [V]

- 11 veces `S.lang==='es'` y 3 veces `S.lang==='en'` en el código: `ordDay`, `document.documentElement.lang`, la píldora (`o=S.lang==='es'?'en':'es'`), `Intl.ListFormat`, la hora del respaldo (`es-CR`/`en-US`), `setVal('lang')`, los botones de Ajustes.
- `plural()`: `if(S.lang==='es'){…}else{…inglés…}`. Un tercer idioma recibiría las reglas del inglés.
- `okFile()`: lista cerrada `es`/`en`.
- `onb-lang`: `S.lang=b.dataset.l==='en'?'en':'es'`.
- `onbNames()`, `restIn()`, `restOut()`: nombres de ES y EN escritos a mano.

### Qué prueba hay hoy

- `i18nCheck()` (en la app y en `pruebas/invariantes.py`, `out.i18n`): compara **solo los conjuntos de claves** de `es` y `en` [V]. No mira variables, etiquetas, vacíos ni plurales.
- `invariantes.py` i6: busca palabras inglesas fijas («months», «hours», «Your »…) en las 4 pestañas en español [V]. Sirve para dos idiomas; no para N.
- `pruebas/v751/r2-10.py`: envuelve `t()` y exige que la fecha, «llegás en…» y «₡17,500 al mes» salgan enteras del diccionario [V]. Esta es la buena idea para escalar.
- Spec §4 dice lo mismo que la regla 7: claves, no frases; nada concatenado; `i18nCheck()` al arrancar; «₡520,000» con coma [V].

---

## 2. Tres caminos a N idiomas

Datos para pesar [V]: navegador mínimo de cada pieza según la tabla de compatibilidad de MDN (paquete `@mdn/browser-compat-data` 8.1.4, 2026-10-01):

| Pieza | iPhone (Safari iOS) desde | Chrome Android desde |
|---|---|---|
| `Intl.NumberFormat`, `Intl.DateTimeFormat` | 10 | 25 |
| `Intl.PluralRules` (`select`) | 13 | 63 |
| `Intl.RelativeTimeFormat` | 14 | 71 |
| `Intl.ListFormat` (ya se usa) | 14.5 | 72 |
| `currencyDisplay` en NumberFormat | 14.5 | 77 |
| `?.` y `??` | 13.4 | — |
| Lookbehind `(?<=` `(?<!` | **16.4** | 62 |

Formas de plural por idioma (CLDR 47 que trae Node 22, medido con `Intl.PluralRules(...).resolvedOptions()`) [V]: español, portugués, francés, italiano: `one, many, other`; inglés y alemán: `one, other`; ruso, polaco, ucraniano, checo: `one, few, many, other`; árabe: las 6; japonés, chino, coreano: solo `other`. Ojo: el español tiene `many` para 1.000.000 («1 millón **de**»). En iPhone el CLDR depende de la versión de iOS: **no comprobado en iPhone** [NV].

### (a) Un solo archivo, I18N con N idiomas

Qué es: `const I18N={es:{…},en:{…},pt:{…},…}` como hoy.

- **Rompe:** nada de lo que funciona, si antes se limpian los ~20 lugares de dos idiomas (ver arriba). Sin esa limpieza, el tercer idioma cae en reglas del inglés sin error [V/I].
- **Peso:** +~55 KB sin comprimir y +~16 KB con gzip por idioma [V medido]. Diez idiomas = +8 × 16 ≈ **+130 KB gzip**, de 3,81 MB a ~3,94 MB (+3,5 %) [I]. El arte pesa 25 veces más.
- **Sin internet:** igual que hoy; todo viene en index.html [V].
- **Costo de código:** bajo. Cambiar `plural()` por claves con plural explícito y `Intl.PluralRules`; volver tabla los ternarios; una lista `LANGS` con nombre propio de cada idioma para el selector [I].
- **Safari viejo:** sin riesgo nuevo si no se agregan regex con lookbehind (regla 5). `Intl.PluralRules` existe desde iOS 13; para iOS 12 hace falta un respaldo de `one`/`other` [I].
- **Cómo la prueba sigue pudiendo fallar:** `i18nCheck()` extendida a N: cada idioma tiene las mismas claves que `es`; mismas variables `{x}` por clave; mismas etiquetas HTML; nada vacío; cada clave de plural tiene `other` y todas las formas que pide `Intl.PluralRules` de ese idioma. Para verla fallar: quitar una clave en un idioma, cambiar `{mins}` por `{min}`, borrar un `</strong>` [I].
- **Riesgo:** editar un archivo de 5 MB con N bloques de 862 líneas; con la regla 4 (texto a reemplazar una sola vez) hay que incluir la clave y el idioma en cada edición [I].

### (b) Un archivo por idioma, cargado cuando se elige

Qué es: `i18n/es.json` dentro de index.html (o aparte) y `i18n/pt.json`, `i18n/fr.json`… que se piden con `fetch` al elegir el idioma.

- **Rompe:** «funciona sin internet» si el usuario cambia de idioma estando sin señal y ese archivo no está guardado. Hay que dejar el español dentro de index.html como respaldo siempre [I].
- **sw.js:** hay dos formas. 1) Meter todos en `CORE` (se bajan todos igual: se pierde la gracia). 2) Guardar en caché solo el elegido cuando se pide (el `fetch` genérico de sw.js ya guarda en caché lo que baja bien) [V lectura de sw.js]. Cada versión sube el caché (regla 3) y los archivos de idioma tienen que ir con la misma versión que index.html, o una frase nueva falta en el idioma viejo guardado [I].
- **Peso:** el usuario baja solo el suyo: −16 KB gzip por idioma. Con 3,8 MB de arte, el ahorro no se nota hasta tener decenas de idiomas [I].
- **Costo:** medio. `t()` deja de ser síncrona al arrancar: hay que esperar el diccionario antes del primer `render()`; si falla, español [I].
- **Safari viejo:** `fetch` sin problema [I]. El riesgo es de carrera: pintar antes de que llegue el idioma.
- **Cómo la prueba sigue pudiendo fallar:** igual que (a) leyendo los archivos; más una prueba sin red: elegir idioma, cortar internet, recargar; tiene que salir el mismo idioma, no claves `⟨k⟩` [I].

### (c) Formato estándar: ICU MessageFormat o JSON plano con `Intl.PluralRules`

Qué es: frases como `{n, plural, one {# mes} other {# meses}}` (ICU) o JSON plano `{"month":{"one":"{n} mes","other":"{n} meses"}}` resuelto con `Intl.PluralRules`.

- **ICU con librería:** `intl-messageformat` 12.1.3 pesa 66 KB, **15,5 KB con gzip** (lo bajé de unpkg) [V]. No encontré `(?<` en el archivo [V], pero usa `?.`/`??` (iOS 13.4+) [V]. Hay que meterla entera dentro de index.html. Ventaja: es lo que entienden las plataformas de traducción [R]. Desventaja: los traductores sin experiencia rompen la sintaxis de llaves [I].
- **JSON plano + `Intl.PluralRules`:** sin librería, unas 20 líneas propias [I]. Es lo que recomiendo dentro de (a).
- **Rompe:** la sintaxis de las 225 frases con variables si se migra a ICU; `{name}` sigue igual, solo cambian las de plural [I].
- **Ojo con `Intl` para montos y fechas:** medido en Node, `Intl.NumberFormat('es-CR',{style:'currency',currency:'CRC'})` da «₡1 234 567,50» y `es-CR` con fecha da «12 de septiembre» [V]. **El spec pide «₡520,000» con coma** (§4). Pasar los montos a `Intl` cambiaría lo que ve todo usuario tico. `money()` se queda como está; el formato de número se decide aparte del idioma [I].
- **Cómo la prueba sigue pudiendo fallar:** compilar cada frase al arrancar la prueba (si la sintaxis está rota, falla); probar cada clave de plural con 0, 1, 2, 5, 21, 1.000.000 en cada idioma [I].

### Comparación rápida [I]

| | (a) un archivo | (b) por idioma | (c) ICU con librería |
|---|---|---|---|
| Sin internet | igual que hoy | hay que cuidarlo | igual que hoy |
| Peso extra por idioma (gzip) | ~16 KB | ~0 para el usuario | ~16 KB + 15,5 KB una vez |
| Cambia sw.js | no | sí | no |
| Riesgo Safari viejo | bajo | bajo (carreras) | medio (`?.`, iOS 13.4+) |
| Cuándo | 3 a ~10 idiomas | más de ~10 o si el arte baja de peso | si se contrata plataforma de traducción |

---

## 3. Qué hacer ya para no cerrarse la puerta (sin construir nada)

Convenciones para el código que se escriba desde hoy [I]:

1. **Plural explícito en la clave**, no regex sobre la frase: `months:{one:"{n} mes",other:"{n} meses"}` o claves `months_one`/`months_other`. Nunca más una regla nueva en `plural()`.
2. **Variables con nombre que diga qué son** (`{amount}`, `{date}`, `{name}`), nunca `{0}`. Ya se cumple.
3. **Nada de concatenar**, ni siquiera «₡» + número + « al mes»: frase entera con `{amount}`. Ya lo exige la regla 7 y lo prueba `r2-10.py`.
4. **Montos solo por `money()`, fechas solo por `dateWords()`/`fmtDate()`, horas por `hrs()`**. Ninguna frase del diccionario con un número de dinero o una fecha escrita.
5. **Nada de `S.lang==='es'?A:B`** en código nuevo: una tabla por idioma (`LOCALE={es:'es-CR',en:'en-US'}`) con respaldo.
6. **No guardar en los datos texto traducido.** Guardar una marca (`onb:true`, `kind:'rest'`) y traducir al mostrar. Hoy la deuda de la bienvenida guarda su nombre traducido.
7. **Que lo de afuera no se rechace por el idioma**: un respaldo de una versión futura con `lang:'pt'` hoy se rechaza entero en `okFile()` [V]. Lo sano es ignorar el idioma desconocido y abrir en español. **Esto es un cambio de código y de comportamiento: necesita spec y tu aprobación** (regla 1).
8. **Espacio para textos más largos**: el alemán o el francés suelen ser más largos que el español [I, NV]. Las pruebas de 320 px (`botonestest`, `margenestest`) tendrían que correr en cada idioma.
9. **Una prueba de seudoidioma**: un idioma falso que envuelve cada frase (`⟦Hola⟧`). Todo texto visible sin `⟦…⟧` está fuera del diccionario. Así la prueba puede fallar sin depender de una lista de palabras como i6 [I].

Qué NO hacer [I]:
- No pasar `money()` a `Intl.NumberFormat('es-CR')`: cambia «₡520,000» por «₡520 000».
- No meter regex con lookbehind para plurales (regla 5; Safari antes de 16.4 tumba la app entera) [V tabla MDN].
- No traducir con IA y publicar sin revisión (sección 5).
- No usar la bandera de un país como selector de idioma: el español no es de un solo país [I].
- No elegir idioma por el del teléfono sin pasar por el spec: hoy es español por decisión tuya (6l D1 b).
- No agregar un tercer idioma antes de limpiar los ~20 lugares que asumen dos.

---

## 4. Esfuerzo: tercer idioma y décimo

Estimaciones mías, con el tamaño real del diccionario (862 claves, ~7.150 palabras) [I]. Los precios de traducción no los verifiqué [NV].

| Trabajo | Tercer idioma (p. ej. portugués) | Décimo idioma |
|---|---|---|
| Limpieza de los ~20 lugares de dos idiomas | 1 vez: 1–2 días de código + pruebas | ya hecho |
| `plural()` → claves con plural + `Intl.PluralRules` (~32 claves + 8 reglas + ~12 ternarios) | 1 vez: 1–2 días | ya hecho |
| Prueba de paridad a N (claves, variables, etiquetas, plurales, seudoidioma) | 1 vez: 1 día | ya hecho |
| Traducir 862 claves / ~7.150 palabras | borrador con IA: horas; revisión nativa: 2–4 días de una persona | igual, por idioma |
| Revisar tono (equivalente al voseo, «te sugiero», frases cortas) | 1–2 días con la persona nativa | igual |
| Stickers con letra dibujada (26) | un set nuevo de Astra o quedarse con los de código | igual |
| Datos de ejemplo, guía, encuesta, manifiesto | ½–1 día | igual |
| Pruebas a 320/360/390 en el idioma nuevo | ½ día (si las pruebas reciben el idioma como parámetro) | ½ día |
| Peso | +16 KB gzip | +16 KB gzip (total ~+130 KB) |
| Mantenimiento | cada frase nueva se escribe en 3 idiomas antes del commit | en 10: la regla 7 se vuelve cuello de botella; hace falta un flujo con traductores |
| Idiomas difíciles | — | árabe o hebreo: escritura de derecha a izquierda, maquetación nueva; japonés/chino: sin plurales, pero ancho y saltos de línea distintos |
| **Total** | **~1–2 semanas** (la mitad es preparar el terreno una vez) | **~3–5 días por idioma** si el terreno está listo; mucho más si es de derecha a izquierda |

---

## 5. Riesgo honesto: el voseo y el tono

- El diccionario no es neutro: tiene voseo en al menos 102 frases («pongás», «podés», «anotá»), palabras ticas («plata», «quincena», «aguinaldo», «póliza») y decisiones de tono que tomaste frase por frase («la más pequeña», «te sugiero» en vez de ordenar; prohibido «reserva», «día de pago») [V].
- Una IA traduce el **sentido**, pero tiende a lo neutro y formal, a alargar y a meter palabras que vos ya prohibiste [I]. En inglés ya pasó por revisiones de código (EN, v7.51) [V]; cada idioma nuevo necesita lo mismo.
- Peor: algunas frases **no tienen equivalente** en otro país. El aguinaldo, el tope de tasa del BCCR, la quincena o la «tasa No la sé» son de Costa Rica. Traducir no basta: en otro país la matemática o los consejos podrían ser falsos [I]. Un idioma nuevo no es un mercado nuevo.
- Lo mínimo honesto: borrador con IA + una persona nativa que use la app entera en su idioma + prueba con 3–5 personas de ese idioma, igual que el plan de beta [I].
- El español mismo: si algún día hay usuarios de México o Argentina, «vos» tico no es «vos» rioplatense. Eso sería una variante (`es-AR`), no un idioma, y con las convenciones de la sección 3 cabe como un idioma más [I].

---

## Fuentes evaluadas

1. **Copia de la app v7.55** (`scratchpad/copia/app/index.html`, `sw.js`, `manifest.webmanifest`, `guia.html`, `encuesta.html`, `presupuesto.html`). Es el código que probaste. Primaria, abierta y medida con python/node. Sin sesgo externo; puede diferir de `app/` del repo (v7.51).
2. **`pruebas/invariantes.py`, `pruebas/v751/r2-10.py`, `pruebas/v751/r6-01.py`** (repo). Primarias, abiertas. Escritas por el mismo equipo que hizo el código: pueden tener los mismos puntos ciegos.
3. **`CLAUDE.md` regla 7 y `docs/HOMECOMING-v7-SPEC.md` §4.** Primarias, abiertas. Fuente de verdad del producto.
4. **MDN Browser Compat Data** (paquete npm `@mdn/browser-compat-data` 8.1.4, 2026-10-01, bajado de unpkg.com). Lo mantiene MDN/Mozilla con aportes de los navegadores. Secundaria pero la referencia estándar de compatibilidad; abierta y consultada por clave. Sesgo bajo; puede atrasarse en versiones exactas.
5. **Página MDN de `Intl.PluralRules`** (developer.mozilla.org, vía WebFetch). Documentación; la usé para las 6 categorías y el ejemplo de ordinales. Abierta (resumida por la herramienta).
6. **Node 22.22 con ICU 77.1 / CLDR 47** (ejecutado aquí). Medición directa de las categorías de plural y del formato `es-CR`. Primaria para CLDR 47; **no es Safari**: el iPhone puede traer otro CLDR.
7. **`intl-messageformat` 12.1.3** (FormatJS, en unpkg.com). Bajé el archivo y medí tamaño y sintaxis. Primaria para peso; no la probé en Safari.
8. **webkit.org/blog** (vía WebFetch). No traía nada de `Intl` ni lookbehind en la portada; no aportó.
9. Precios de traducción, largo del alemán/francés frente al español y que las plataformas de traducción entienden ICU: de memoria, sin fuente abierta. [NV]/[R].

## Hosts bloqueados

- unicode.org (CLDR, reglas de plural oficiales): bloqueado según la lista; usé la ICU de Node en su lugar.
- lokalise.com, crowdin.com, phrase.com, i18next.com: bloqueados según la lista; no los usé. Por eso lo de plataformas de traducción queda [R]/[NV].
- support.apple.com: bloqueado; no hay fuente de Apple sobre la versión de CLDR por iOS.

## Lo que no sé

- Qué versión de CLDR trae cada iOS y si `Intl.PluralRules('es')` da `many` en iPhones viejos. No comprobado en iPhone.
- Cuál es el iOS más viejo que Homecoming quiere aguantar: no está escrito en el spec. Cambia si `Intl.PluralRules` (iOS 13) sirve sin respaldo.
- Cuánto cuesta una revisión nativa profesional de ~7.150 palabras en Costa Rica [NV].
- Si `presupuesto.html` tendrá dos idiomas algún día: hoy no tiene diccionario.
- Si los 13 nombres de los datos de ejemplo se quieren traducir o dejar ticos a propósito.
- Mi búsqueda de texto fuera del diccionario es aproximada (regex con tildes y palabras comunes): puede haber frases sin tildes que se escaparon. El seudoidioma de la sección 3 lo diría seguro.

## Cómo llegué aquí

- **Supuestos:** que la copia v7.55 es lo que va a crecer; que la meta son idiomas de escritura latina primero; que el peso del arte (3,8 MB gzip) seguirá dominando; que «N» quiere decir entre 3 y 10.
- **Qué pesé más:** lo medido en el código (claves, variables, lugares de dos idiomas) sobre lo que dicen las guías. Por eso recomiendo (a): el número de 16 KB por idioma deja a (b) como solución a un problema que no tenemos.
- **Dudas:** los tiempos de la tabla 4 son estimaciones mías, no medidas. El conteo de voseo es un piso. La compatibilidad viene de MDN, no de un iPhone real.
- **Sesgos:** tiendo a preferir lo simple y lo que no cambia sw.js porque ya tuvo varias regresiones (v7.42–v7.43); eso pudo empujarme a (a). También me inclino a usar `Intl` del navegador, y al medirlo vi que `es-CR` contradice el spec en los montos: por eso lo dejo fuera de `money()`.
- **Skills:** revisé la lista; ninguno aplica a un informe .md de investigación de código (artifact-design y docs son para páginas o documentos compartidos; me pidieron un archivo en una ruta exacta). No usé ninguno. Este informe no pasó por `revisor-entrega`: eso le toca al cierre del workflow.
