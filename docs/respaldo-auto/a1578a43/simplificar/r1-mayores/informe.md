# R1 · Lenguaje claro y personas mayores en pantallas pequeñas

Investigación + medición de Homecoming v7.50 (`app/index.html`), solo español, 2026-09-30 (reloj fijo). No toqué el repo. No propongo cómo reescribir: esta ronda mide e investiga.

Todo se compara con la única observación real: la beta tester de más de 60 años con anteojos (`docs/investigacion/2026-09-30/simplificar/00-sesion-beta-tester.md`).

---

## 0. En corto

1. **La letra de lectura de la app es más pequeña que lo que la evidencia pide.** El 92,5 % de las palabras de lectura (1.593 de 1.723, en 20 pantallas a 390 px) está bajo 16 px. El 43,7 % está en 12–13 px. El texto normal es de 15 px. Apple pone 17 pt como tamaño por defecto del iPhone. Los mayores de 40 eligen, para sus propios mensajes, una letra que equivale a unos **20 px** en un iPhone 13 (dos estudios de 2023 y 2025).
2. **Casi todo el texto de lectura es gris.** El 80,6 % de las palabras de lectura va en `--muted` #53596A. Su contraste es de 5,49:1 a 6,59:1. Pasa el mínimo AA (4,5:1). No pasa el AAA (7:1), que la WCAG calculó para la vista típica de una persona de unos 80 años.
3. **Las frases no son el problema.** De 1.015 frases del diccionario, solo 10 pasan de 20 palabras. La fórmula de legibilidad en español (INFLESZ) da de 72 a 99 en todas las pantallas medidas: «bastante fácil» a «muy fácil». Ella dijo «mucho texto». Lo que sobra es **cantidad, tamaño y gris**, no frases largas. Las fórmulas no ven palabras como «mínimos» o «bola de nieve».
4. **Mucho texto por pantalla.** Hoy tiene 159–177 palabras. Tu plata tiene 202–259. Progreso tiene 467–469. Elegir camino tiene 164, y 142 de ellas se ven sin desplazar. El único dato con número que encontré (NN/g, 2008, escritorio) dice que la gente lee la mitad del texto solo en páginas de hasta 111 palabras.
5. **Nada avisa que la pantalla sigue hacia abajo.** No hay flecha, degradado ni «más abajo». En 12 de 24 combinaciones (4 pestañas × 2 personas × 3 tamaños) ningún renglón queda cortado en el borde. En Hoy a 390 px, el borde cae en un hueco de 29 px justo después de «0 de 4 listos». Las tarjetas de «Tus próximos pasos» empiezan 2 px debajo de la barra de pestañas. Es lo que ella vivió: no supo que podía bajar hasta que vio «próximos pasos» cortado.
6. **Agrandar la letra rompe la pantalla.** La app fija `font-size:16px`, así que no sigue el tamaño de letra que la persona elige en el iPhone. Si agranda con «aA» de Safari al 150 % (ancho de 260 px), los botones de tema y Ajustes y la pestaña «Progreso» se salen por la derecha. Al 130 % (300 px) todo cabe.
7. **El idioma no se ve en teléfonos más pequeños.** En la bienvenida, «Español / English» está en y=735 a 390×844. A 375×667 (iPhone SE) y a 320×568 queda debajo del borde. Ella empezó en inglés y no encontró dónde cambiarlo.
8. **Casi toda la literatura es anglosajona.** Lo de la vista (tamaño, contraste) no depende del idioma y aplica igual en Costa Rica. Lo de frases y densidad sí depende: el español usa más sílabas por palabra (la app da 1,77) y las guías en español ponen topes más altos (20–30 palabras por frase). Para Costa Rica no encontré datos de comprensión lectora de adultos (no está en PIAAC, **no verificado**).

---

## 1. Qué hice y con qué límites

- **Búsqueda.** El proxy de este contenedor **bloquea** w3.org, PubMed Central, Frontiers, RAE, gob.mx, senado.cl, ucr.ac.cr, INEC y casi todas las revistas. Pude abrir completos solo **NN/g** (15 artículos) y la **Apple Human Interface Guidelines** (JSON oficial). Todo lo demás lo tomé del **resumen del buscador** o del resumen del artículo (abstract). Marco cada fuente así:
  - **[T]** leí el texto completo;
  - **[R]** solo el resumen del buscador o el abstract (los números salen de ahí, sin ver tablas ni métodos);
  - **[N]** no verificado.
- **Medición.** Hice tres corridas con Playwright y Chromium 1194, tema claro (más una de noche), `S.lang='es'`, reloj fijo 2026-09-30:
  - **Tamaños:** 390×844 (iPhone 13/14), 375×667 (iPhone SE 2.ª/3.ª) y 320×568.
  - **Dos personas:** «nueva» (bienvenida → 3 preguntas con ₡350.000 / ₡40.000 / ₡500.000 → Hoy) y «base» («Ver con datos de ejemplo»).
  - **Qué medí:** 66 pantallas, sin errores de consola.
  - **Chequeo cruzado:** los conteos de palabras coinciden exactos con M1 (Hoy 177, Deudas 129, Tu plata 202, Progreso 467, elegir camino 164, bola de nieve 130).
- **Qué es «texto de lectura»:** un texto de 4 palabras o más que no está dentro de un botón. «Gris» es letra sin color (saturación < 0,25) con menos contraste que el texto principal (#252B3A).
- **De px a milímetros.** 1 px CSS mide 0,1657 mm en un iPhone 13 (460 ppi, 3×) y 0,1558 mm en un SE (326 ppi, 2×). Supongo que la altura de la «x» (x-altura) es 0,52 del tamaño de letra. Eso vale para Helvetica y Arial; para la San Francisco del iPhone **no lo verifiqué**. La distancia de lectura es de 36–39 cm (Naipal 2025).
- **Archivos** en `…/simplificar/r1-mayores/`:
  - `medir_r1.py`, `medir_bloques.py`, `zoom200.py`, `zoom150.py`, `frases.py`, `inflesz.py`, `analizar.py`, `analizar2.py`;
  - datos: `medidas.json`, `medidas_bloques.json`, `tabla.json`, `zoom200.json`, `zoom150.json`, `frases.json`, `i18n_es.json`;
  - `capturas/` (66 capturas + 10 de zoom).

---

## 2. Qué dice la evidencia, tema por tema

Cada afirmación lleva fuente, año, tipo, población y si aplica a Costa Rica y al español.

### 2.1 Tamaño mínimo de letra en el teléfono (60+ con anteojos)

| # | Afirmación | Fuente, año | Tipo | Población | ¿Aplica a CR / español? |
|---|---|---|---|---|---|
| T1 | En iPhone, el tamaño por defecto es 17 pt y el mínimo 11 pt. | Apple HIG «Typography» [T] | Guía de fabricante | Ninguna declarada | Sí. Es el teléfono de Wilmer y de la beta. En Safari, 1 px CSS = 1 pt. |
| T2 | Ideal: dejar agrandar la letra al menos al 200 %. | Apple HIG «Accessibility» [T] | Guía | — | Sí |
| T3 | Material 3: mínimo de 14 sp para texto de lectura, preferido 16 sp. | Google Material 3 [R] | Guía | — | Sí (Android). **Débil:** la cifra salió de un blog que resume Material. No abrí m3.material.io. |
| T4 | La WCAG **no fija** un tamaño mínimo. Pide que el texto se pueda agrandar al 200 % sin perder contenido (1.4.4, AA). Pide interlineado de 1,5 o más en bloques de texto (1.4.8, AAA) y que la página aguante más espacio si la persona lo pone (1.4.12, AA). | W3C WCAG 2.2 [R] | Norma | — | Sí. Costa Rica no la exige a apps privadas (**no verificado**). |
| T5 | Hay un tamaño crítico: bajo él, la lectura se frena en seco. Para vista normal ronda 0,2° de x-altura (0,15°–0,3°). | Legge y Bigelow 2011, *Journal of Vision* [R] | Revisión revisada por pares | Lectores con vista normal, varios estudios | Sí. Es visión, no idioma. |
| T6 | Ese tamaño crítico sube con la edad. Es 0,08 logMAR de los 8 a los 23 años y sube despacio hasta 0,21 a los 68. De ahí sube rápido hasta 0,34 a los 81. Con x-altura a 40 cm eso da 6,0′, 8,1′ y 10,9′ de arco (mi cálculo). | Calabrèse et al. 2016, *IOVS* [R] | Estudio revisado por pares | 645 personas con vista normal, 8–81 años, EE. UU. | Sí (visión). |
| T7 | En España, con 97 personas de 50–80 años con vista normal, la velocidad de lectura baja mucho después de los 60. La agudeza no cambia. Con la edad hace falta letra más grande. | «Effects of ageing on reading acuity and speed in Spanish older adults», *Clinical and Experimental Optometry* 2026 [R] | Estudio revisado por pares | 97 adultos españoles | **Sí, y en español.** Es la única fuente en español con mayores. |
| T8 | Los mayores de 40 (con presbicia) usan letra más grande en su propio teléfono: mediana de 1,72 mm contra 1,59 mm de los menores de 40. | Boccardo et al. 2023, *PLOS ONE* [R] | Estudio revisado por pares | 157 menores de 40 + 60 mayores de 40, Italia | Sí (visión). **Ojo:** no pude ver si «tamaño de carácter» es x-altura. Si lo es, 1,72 mm ≈ **20 px** en un iPhone 13 y ≈ 21 px en un SE. |
| T9 | Con presbicia leen a 39,0 cm y usan más de 1,2 M (≈ 1,75 mm de x-altura). Sin presbicia, 35,0 cm y menos de 1,0 M. | Naipal y Rampersad 2025, *Ophthalmic Physiol Opt* [R] | Estudio revisado por pares | 107 sin presbicia + 53 con presbicia, Sudáfrica | Sí (visión). 1,2 M ≈ 20 px en un iPhone 13. |
| T10 | Personas de 19–40 años leen el teléfono a 36,2 cm (mensajes) y 32,2 cm (web). | Bababekova et al. 2011, *Optom Vis Sci* [R] | Estudio revisado por pares | Jóvenes, EE. UU. | No aplica directo a 60+ (T9 es mejor). |
| T11 | Mayores de 60–78: 14 pt se lee mejor y se prefiere a 12 pt. | Bernard, Liao y Mills 2001, CHI [R] | Estudio (resumen de congreso) | Mayores en pantalla de escritorio, EE. UU. | Parcial. Es escritorio y pt de monitor, no teléfono. |
| T12 | En una computadora de mano (2005), rendir casi no cambia por encima de 6 pt, pero se prefieren los tamaños del medio. Recomiendan 8–12 pt. | Darroch et al. 2005, INTERACT [R] | Estudio | 12 jóvenes + 12 mayores (61–78), Reino Unido | Débil. Pantallas de 2005, otros pt. Lo cito para no esconder lo que contradice. |
| T13 | Revisión sistemática: los mayores prefieren letra más grande, pero hay un tamaño desde el cual leer ya no mejora. No hay una cifra única. Sugiere medir en ángulo visual (minutos de arco). | Hou, Anicetus y He 2022, *Frontiers in Psychology* [R] | Revisión sistemática | Estudios con mayores y dispositivos móviles, sobre todo de China | Sí. Lo más honesto: **no existe un número universal**. |
| T14 | Con 123 personas de 65–89 años (EE. UU., Canadá, Australia, Alemania, Japón), la letra pequeña y clara fue un problema en todas las rondas. En el teléfono, el texto «a menudo era demasiado pequeño y de color demasiado claro». | NN/g, Kane 2019 [T] | Estudio cualitativo de una consultora | 123 personas de 65+ | Sí, con cuidado. Es cualitativo y sin latinos. |

**Qué sale de todo esto.** No hay una cifra oficial. Pero cuatro caminos distintos apuntan al mismo lado:
- Apple usa 17 como tamaño normal.
- Material 3 prefiere 16.
- Los mayores de 40 eligen el equivalente a unos 20 px.
- La visión (T5–T6) pone la letra de 12–13 px cerca del tamaño crítico de alguien de 68–81 años.

Tomar **16 px como piso** es defendible. Lo que ella necesita probablemente está en 17–20.

**Cuánto miden en el teléfono los tamaños de la app (mi cálculo, x-altura supuesta en 0,52):**

| px CSS | iPhone 13 a 39 cm | iPhone SE a 39 cm | Frente al tamaño crítico (T6) |
|---|---|---|---|
| 11 | 8,4′ | 7,9′ | por debajo del de 68 años (8,1′) en el SE |
| 12 | 9,1′ | 8,6′ | apenas sobre el de 68, bajo el de 81 (10,9′) |
| 13 | 9,9′ | 9,3′ | bajo el de 81 |
| 15 | 11,4′ | 10,7′ | cerca del de 81 |
| 16 | 12,1′ | 11,4′ | sobre el de 81, cerca de 0,2° (12′) |
| 17 | 12,9′ | 12,1′ | sobre 0,2° |
| 20 | 15,2′ | 14,3′ | lo que eligen los mayores de 40 (T8, T9) |

Lo que esto **no** prueba: el tamaño crítico viene de gráficos de lectura en papel con luz controlada. En un teléfono con reflejo, sin buena luz y con el gris de la app, el margen real es menor. Eso lo supongo; no está medido.

### 2.2 Largo de frase

| # | Afirmación | Fuente, año | Tipo | ¿Aplica a CR / español? |
|---|---|---|---|---|
| F1 | Si el promedio pasa de 20 palabras por frase, hay que sospechar de la claridad. | Senado de Chile, Guía de lenguaje claro para el ámbito legislativo, 2025 [R] | Guía oficial en español | **Sí, español.** Pensada para textos legislativos, no para una app. |
| F2 | No pasar de 30 palabras. | Argentina, Guía SAIJ de lenguaje claro (2019) [R] | Guía oficial en español | Español; textos jurídicos. |
| F3 | «Las frases de más de cuarenta palabras no son frases, son emboscadas». Párrafos de 6 renglones o menos. | Gobierno de Aragón, Manual de estilo de lenguaje claro [R] | Guía oficial en español | Español (España). Tope alto: sirve como techo, no como meta. |
| F4 | Oraciones de 15 a 25 palabras (unos 2 renglones). | MODII, guía [R] | Guía de una organización | Español. Fuente menor. |
| F5 | La Guía panhispánica de lenguaje claro y accesible (RAE y ASALE, 2024–2025) trata frases, subordinadas y pasivas. **No encontré una cifra de palabras.** | RAE [R] | Guía académica panhispánica | **Sí, y vale para Costa Rica:** la Academia Costarricense es parte de ASALE. |
| F6 | En Costa Rica, el Poder Judicial (CIJ) publicó «Lenguaje claro: Manual de redacción de textos jurídicos» con la UCR. La Asamblea Legislativa y la UCR firmaron un convenio en 2023. | Poder Judicial / UCR [R] | Guías oficiales | **Sí, Costa Rica.** Son para textos jurídicos; no abrí el manual, así que no sé si trae una cifra [N]. |
| F7 | México fue el primer país latinoamericano con «Lenguaje ciudadano» (2004, Secretaría de la Función Pública). | Manual de Lenguaje Ciudadano [R] | Guía oficial | Español. No encontré la cifra de palabras [N]. |
| F8 | GOV.UK escribe para una edad de lectura de 9 años y recomienda frases de menos de 20–25 palabras. | Guías de consejos del Reino Unido que citan a GOV.UK [R] | Guía de gobierno | Inglés. No abrí la guía de GOV.UK. |
| F9 | WCAG 3.1.5 (AAA): si un texto pide más que secundaria baja (unos 9 años de escuela), hay que ofrecer una versión más simple. | W3C [R] | Norma | Sí. No dice cómo medirlo en español. |
| F10 | «Con frases de 8 palabras se entiende el 100 %; con 14, el 90 %; con 43, menos del 10 %» (American Press Institute). | Muy citado en blogs [N] | **No verificado.** No encontré el estudio original. | No usar como argumento. |
| F11 | La gente juzga el largo de una frase por los renglones que ocupa, no por las palabras. Lo hace en 300–400 ms y acierta ~90 % de las veces. | Matthews y Folivi 2023, *PLOS ONE* [R] | Estudio revisado por pares | 88 adultos, inglés, en línea | Parcial. Sugiere que en pantalla angosta **los renglones** importan más que las palabras. |
| F12 | INFLESZ, la escala de legibilidad validada para textos en español dirigidos a pacientes: <40 muy difícil, 40–55 algo difícil, 55–65 normal, 65–80 bastante fácil, >80 muy fácil. | Barrio-Cantalejo et al. 2008, *An Sist Sanit Navar* [R] | Estudio de validación revisado por pares | Textos sanitarios en España | **Sí, es para español.** Está pensada para prosa, no para pantallas cortas. |
| F13 | Norma internacional de lenguaje claro: el texto tiene que ser fácil de encontrar, entender y usar. No trae cifras de palabras. | ISO 24495-1:2023 [R] | Norma | Hecha con 25 países y 19 idiomas; aplica. |

**Qué sale.** El consenso en español es de 20 palabras de promedio y 30 como techo. Las guías en inglés bajan a 15–20. Cuidado: casi todas estas guías son para documentos jurídicos o administrativos, no para pantallas de 390 px. En un teléfono, una frase de 20 palabras a 15 px ocupa 3–4 renglones.

### 2.3 Densidad de texto por pantalla

| # | Afirmación | Fuente, año | Tipo | Población | ¿Aplica? |
|---|---|---|---|---|---|
| D1 | En una visita, la gente alcanza a leer como mucho el 28 % de las palabras (más realista, 20 %). Lee la mitad solo en páginas de **111 palabras o menos**. | Nielsen 2008, NN/g [T] | Análisis de registros de uso | Usuarios de escritorio, 2008 | Débil para una mayor en teléfono. Es la única cifra con número que encontré. |
| D2 | Las personas con poca lectura **no hojean**: leen todo, palabra por palabra, y se saltan lo que queda fuera de su foco. | Nielsen 2005, NN/g (financiado por Pfizer) [T] | Estudio cualitativo | Personas con baja alfabetización, EE. UU. | Sí. Calza con ella: leyó lo que había debajo del recorrido y se confundió. |
| D3 | Recomendaciones: nivel de 6.º grado en las pantallas principales; menos de la mitad de las palabras del papel. | NN/g 2005 y Loranger 2017 [T] | Opinión de consultora | — | Orientativo. Los grados son de EE. UU. |
| D4 | En el teléfono, un texto fácil (404 palabras, nivel 8.º) se entiende igual que en la computadora. Uno difícil (988 palabras, nivel 12.º) se lee más lento. | Moran 2016, NN/g [T] | Cuatro estudios cuantitativos | 286 personas, EE. UU., sin mayores aparte | Parcial. |
| D5 | Con más densidad y complejidad visual, los mayores tardan más y se cansan más. | Estudios chinos de 2022 y 2025 (IJERPH con 16 personas de 55–76; PMC con adultos mayores y noticias en el teléfono) [R] | Estudios con muestras pequeñas | China | Parcial. Muestras chicas, otro idioma y otra escritura. |

### 2.4 Contraste de texto gris

| # | Afirmación | Fuente, año | Tipo | ¿Aplica? |
|---|---|---|---|---|
| C1 | **4,5:1 (AA)** compensa la pérdida de sensibilidad al contraste de una vista 20/40, que es «la agudeza típica de personas de unos 80 años». La letra grande pide 3:1 (18 pt, o 14 pt en negrita). | WCAG 2.2, Understanding 1.4.3 [R] | Norma + justificación | Sí. Es visión. |
| C2 | **7:1 (AAA)** compensa una vista 20/80. | WCAG 2.2, Understanding 1.4.6 [R] | Norma | Sí. |
| C3 | Una persona de 80 años tiene típicamente un 80 % menos de sensibilidad al contraste que una de 20. | W3C WAI «Older Users» [R] | Documento del W3C | Sí. |
| C4 | Apple usa AA como guía: 4,5:1 hasta 17 pt y 3:1 desde 18 pt. Si no se cumple, hay que ofrecer más contraste con «Aumentar contraste». | Apple HIG «Accessibility» [T] | Guía | Sí. |
| C5 | La pérdida de contraste es de lo que más cae con la edad, sobre todo en detalles finos (frecuencias altas: letra pequeña). | Owsley 2011, *Vision Research* [R] | Revisión revisada por pares | Sí. |
| C6 | El texto gris de bajo contraste cansa, se ve menos y hace que la persona **se eche la culpa**. En vez de agrisar, hay que quitar lo que no es esencial. | Sherwin 2015, NN/g [T] | Opinión con observación | Sí, con cuidado. |
| C7 | Con personas de 60–85 años, el modo claro (letra oscura sobre fondo claro) dio mejor agudeza y corrección de textos. La ventaja fue menor que en jóvenes. | Piepenbrock et al., citado en Budiu 2020, NN/g [T sobre NN/g, R sobre el estudio] | Estudio de laboratorio | Alemania | Sí. La app tiene modo noche. |
| C8 | APCA (el método que se discute para una WCAG futura): Lc 75 mínimo para texto de lectura de 18 px o más; Lc 90 preferido para 14 px o más. | Documentos de APCA (Myndex) [R] | Borrador, **no es norma** | Pendiente. |

### 2.5 Cuántas ideas por pantalla

| # | Afirmación | Fuente | Tipo | ¿Aplica? |
|---|---|---|---|---|
| I1 | La memoria de trabajo sostiene unos **4 bloques** (3–5), no los 7 de Miller. | Cowan 2001, *Behavioral and Brain Sciences* [R] | Revisión revisada por pares | Sí, general. **Pasar de «bloques de memoria» a «párrafos por pantalla» es mi inferencia**, no del autor. |
| I2 | La memoria de trabajo es de lo más sensible al envejecimiento, con mucha variación entre personas. | Revisiones varias [R] | Revisiones revisadas por pares | Sí. |
| I3 | Las ayudas encima de la pantalla (coach marks) deben enfocarse en **una sola interacción**. Varias seguidas cargan la memoria y hacen que la app parezca complicada. Lo que se lee se olvida en unos 20 segundos. | Harley 2014, NN/g [T] | Guía con estudios | Sí. Calza con los 4 pasos del recorrido de Hoy. |
| I4 | Si hay tarjetas de bienvenida: una idea por tarjeta, pocas tarjetas y un «Saltar» muy visible. Mejor, consejos en contexto. | Kendrick 2020, NN/g [T] | Guía | Sí. |
| I5 | W3C COGA (2021): texto claro, palabras fáciles, frases cortas, **bloques de texto cortos**. | W3C, *Making Content Usable…* [R] | Nota técnica (no obligatoria) | Sí. No da números. |

### 2.6 Cómo señalar que una pantalla sigue hacia abajo

| # | Afirmación | Fuente | Tipo | Población | ¿Aplica? |
|---|---|---|---|---|---|
| S1 | «Ilusión de completitud»: si lo visible parece terminado, la gente no baja. En un estudio, **6 de 8** no se dieron cuenta de que podían desplazar. Hay que mostrar algo cortado (texto o tarjeta) en el borde. Grandes espacios en blanco o líneas horizontales en el borde crean un «piso falso». | Flaherty 2016, NN/g [T] | Estudio cualitativo | Usuarios de EE. UU. | Sí. Es justo lo que le pasó a ella. |
| S2 | El **57 %** del tiempo se mira lo de la primera pantalla y el **74 %** lo de las dos primeras. | Fessenden 2018, NN/g [T] | Seguimiento de la mirada | 120 personas, **escritorio** 1920×1080 | Parcial. Es escritorio. |
| S3 | Las personas de 65 años o más fueron un 43 % más lentas y tuvieron el doble de errores (2,4 contra 1,1). | Nielsen 2013, NN/g [T] | Estudio cuantitativo | 31 mayores + 20 personas de control | Sí, como contexto. |
| S4 | No encontré un estudio revisado por pares sobre si los mayores ven o no las señales para desplazar en el teléfono. Lo más cercano son estudios de mirada con mayores en apps (arXiv 2021) y marcos teóricos. | — | **Hueco en la evidencia** | — | — |

### 2.7 Contexto de Costa Rica y del español

- **MICITT, encuesta 2024:** el 92,9 % de las personas tiene celular, pero entre los mayores de 75 solo el 77 %. Hay brechas de internet móvil en personas mayores y sin educación formal. Son 2.600 entrevistas en hogares [R].
- **PIAAC (lectura de adultos):** en México, el 43,8 % queda en nivel 1 o menos. En Chile, cerca del 53 %, contra 19–20 % del promedio de la OCDE [R, notas de país]. Costa Rica **no aparece** en esos ciclos [N]. No hay un dato tico equivalente que yo haya podido ver.
- **Español frente a inglés:** el texto traducido al español sale 15–30 % más largo (fuentes de la industria de traducción, sesgo comercial) [R]. En la app medí 1,77 sílabas por palabra.

---

## 3. La app medida contra eso

### 3.1 Tamaño de letra (390×844; las 20 pantallas distintas)

| Pantalla | Palabras de lectura | Bajo 16 px | Tamaños |
|---|---|---|---|
| Bienvenida | 39 | 35 | 13 y 15 px |
| Pregunta 3 («¿Cuánto te llega al mes?») | 61 | 56 | 12, 13 y 15 |
| «Tus horas» | 62 | 62 (100 %) | 12, 13 y 15 |
| Recorrido 1–4 | 18–22 | 14–18 | 15 |
| Hoy (nueva) | 93 | 78 | 12, 13, 15 y 16 |
| Tu plata (nueva) | 135 | 114 | 12, 13, 15 y 16 |
| Progreso (nueva) | 300 | 300 (100 %) | 12, 13, 15 y 15,2; mínimo 11 px (los «No. 01…») |
| Elegir camino | 148 | 135 | 15; «¿Qué es?» a **11,1 px** |
| Hoja «Bola de nieve» | 126 | 122 | 13 y 15 |

- **Total:** 1.593 de 1.723 palabras de lectura bajo 16 px (**92,5 %**). A 12 px hay 183 (10,6 %), a 13 px 570 (33,1 %) y a 15 px 750 (43,5 %).
- **Todo el texto, botones incluidos:** 1.161 de 2.753 palabras bajo 14 px (42 %).
- **Rótulos en mayúsculas de 12 px** («TU DEUDA EN HORAS DE TU VIDA», «LO QUE SIGUE», «PASO 2 DE 3»): 164 palabras.
- **Un dato que choca con lo que ella pidió:** en «elegir camino», el enlace que explica la palabra difícil («¿Qué es?», al lado de «Bola de nieve» y «Avalancha») es el texto **más pequeño de la pantalla** (11,1 px, en gris).
- **La letra no se puede agrandar desde el iPhone.** La app pone `html{font-size:16px}` y `-webkit-text-size-adjust:100%`, y no usa la fuente del sistema que sigue el ajuste del iPhone. El ajuste «Tamaño del texto» del iPhone no cambia nada. Sí se puede pellizcar para acercar (el viewport no lo bloquea) y usar «aA» de Safari.
- **Zoom de Safari, equivalente aproximado:**
  - 130 % (300 px): nada se sale.
  - 150 % (260 px): el botón de tema, el de Ajustes y la pestaña «Progreso» se salen por la derecha. La página mide 284 px de ancho mínimo.
  - 200 % (195 px): además «Ya pagué» y los montos grandes («₡16,220,000») se salen, y el rótulo «LO QUE SIGUE» se parte en «L / O QUE SIGUE».
  - WCAG solo exige que funcione a 320 px (1.4.10). Esto **no es un incumplimiento formal**, pero es lo que pasa si ella agranda la letra.

**Frente a la beta:** «textos que se veían muy pequeños y que competían unos con otros». Los números lo confirman para cualquier persona de 60+, no solo para su caso. Esto **no depende** de que no tenga salario.

### 3.2 Contraste del gris

- **Tema claro:** todo el texto gris es `--muted` #53596A. Sobre papel #F6F1E7 da **6,21:1**, sobre tarjeta #FBF8F1 **6,59:1**, sobre #ECE7DD **5,67:1** y sobre la tarjeta celeste #DBE5F1 **5,49:1**. Todo pasa AA. **Nada llega a 7:1 (AAA).** El texto principal #252B3A da 12,6–13,3:1.
- **Tema noche:** `--muted` #CFD2DC da 9,0–10,1:1 sobre los fondos oscuros, pero **6,86:1** sobre el celeste oscuro (#343F60).
- **Cuánto es gris:** el 80,6 % de las palabras de lectura (1.388 de 1.723). Por pantalla va del 55 % («¿Cómo te gustaría que te llame?») al 96 % («Tus horas»). La hoja «Bola de nieve» es 89 % gris.
- **Qué implica:** en casi todas las pantallas, lo que hay que leer va en gris y en letra pequeña. Solo los títulos y los números van oscuros y grandes. Eso calza con «competían unos con otros»: lo grande y oscuro jala la vista, y lo que explica queda atrás.

### 3.3 Largo de frase y dificultad (diccionario ES, 779 claves, 1.015 frases)

- **Frases:** media de 6,3 palabras, mediana de 5 y 90 % en 13 o menos. Pasan de 15 palabras 52 frases, de 20 pasan **10** y de 30 ninguna.
- **Las más largas:**
  - 28 palabras: «Con los dos caminos, la primera en quedar en cero es X: en X si pagás primero la más pequeña, en X si pagás primero la más cara.» (`cmp_first_same`)
  - 27: «Cómo sugiero: si pagar primero la más cara te ahorra una semana de trabajo (40 horas) o más en intereses, te sugiero pagar primero la más cara.» (`sheet_rule`)
  - 26: `sy_pair_b` y `rem_hint`.
  - 24: `plan_split_left`.
- **INFLESZ** (con mi contador de sílabas, error estimado de ±3 puntos):
  - Pantallas: bienvenida 87, pregunta 1 = 72, pregunta 2 = 100, pregunta 3 = 98, Hoy 86–87, Deudas 96–99, Tu plata 80–87, Progreso 86–87, elegir camino 88, bola de nieve 88.
  - Diccionario completo (entradas de 5 palabras o más): **88,6, «muy fácil»**.
- **Qué implica:** por fórmula, el texto es fácil. Ella igual no entendió «los mínimos», «el plan» ni cuánto poner. Las fórmulas cuentan sílabas y palabras por frase. **No ven** conceptos nuevos («mínimo», «bola de nieve», «avalancha», «pago del mes»). Tampoco ven cuántas frases hay juntas. El problema es de **conceptos y cantidad**, no de gramática.
- **Límite:** INFLESZ está validada para prosa; en pantallas de 20–60 palabras es inestable.

### 3.4 Densidad y cuántas ideas se ven juntas (primera vista, 390×844)

| Pantalla | Palabras en total | Se ven sin desplazar | Párrafos visibles (3+ palabras) | Tarjetas visibles | Frases visibles |
|---|---|---|---|---|---|
| Bienvenida | 56 | 56 | 5 | 0 | 7 |
| Pregunta 3 | 68 | 68 | 4 | 0 | 6 |
| Tarjeta 1 del recorrido | 27 | 27 | 2 | — | 2 |
| Detrás de esa tarjeta (Hoy) | 177 | 64 | 6 | 3 | 4 |
| Hoy (base) | 159 | 70 | 6 | 3 | 4 |
| Deudas (base) | 221 | 84 | 7 | 2 | 8 |
| Tu plata (base) | 259 | 80 | 6 | 2 | 3 |
| Progreso (base) | 469 | 62 | 4 | 2 | 4 |
| **Elegir camino** | 164 | **142** | 7 | 3 | **9** |
| **Hoja «Bola de nieve»** | 130 | **130** | 7 | 0 | **10** |

- Con el umbral de 111 palabras (D1, débil), solo pasan las 6 pantallas de la bienvenida y las tarjetas del recorrido. Todas las pestañas pasan de ese número.
- Mientras se lee la tarjeta 1 del recorrido, detrás se siguen leyendo 64 palabras de Hoy (oscurecidas, pero legibles). Ella dijo que leyó lo de abajo y se confundió.

**Frente a la beta:** «Elegir camino: cantidades grandes de texto, abrumadoras». Es la pantalla con más palabras a la vista (142), más frases juntas (9) y el «¿Qué es?» más pequeño. Eso vale para cualquier persona, no solo para su caso.

### 3.5 Señal de que la pantalla sigue

- **Indicador explícito** (flecha, degradado, «más abajo»): **ninguno** en ninguna pantalla medida.
- **Renglón cortado en el borde, en las 4 pestañas:**

| Tamaño | Pantallas con renglón cortado |
|---|---|
| 390×844 | 4 de 8 |
| 375×667 | 7 de 8 |
| 320×568 | 1 de 8 |
| **Total** | **12 de 24** |

- **Hoy, persona nueva, 390×844:** lo último que se ve es «0 de 4 listos» (termina en y=758). La barra de pestañas empieza en y=766. «Armá tu plan», la primera tarjeta, empieza en y=787. El borde cae en un hueco. Solo se asoma el marco de la tarjeta. Es el mismo punto que ella describió: supo que había más cuando notó «próximos pasos» cortado.
- **Huecos grandes justo en el borde, a 320×568:** Tu plata 113–123 px, Progreso 216–311 px (la imagen del tarrito), Deudas 69–79 px. Son «pisos falsos» según S1.
- **Bienvenida:** a 375×667 y 320×568, «Español / English» queda debajo del borde (en y=754 y y=736). A 320 también «Empezar» queda cortado.

### 3.6 El recorrido (Saltar / Siguiente)

- La tarjeta va arriba (y≈95–310 px a 390). Los botones «Saltar» y «Siguiente» (16 px, 52 px de alto) están dentro, debajo del texto.
- La tarjeta resaltada, a la que apunta el paso («TU DEUDA EN HORAS DE TU VIDA», 121 h), queda más abajo (y≈460–660).
- Ella dijo que no vio los botones «arriba». Una explicación posible: la vista baja a lo resaltado y a lo que sigue, y la tarjeta con los botones queda fuera de ese recorrido de la vista. Es una **hipótesis**; no lo medí con mirada.

---

## 4. Diez reglas medibles

Cada una se puede verificar con Playwright en 320×568, 375×667 y 390×844, en claro y en noche, solo español. «Texto de lectura» = 4 palabras o más fuera de botones.

| # | Regla | Cómo se mide | Hoy en la app | Fuente | ¿Importa que sea anglosajona? |
|---|---|---|---|---|---|
| R1 | **Ningún texto de lectura bajo 16 px.** | `getComputedStyle().fontSize` de cada nodo de texto visible. | **No cumple:** 92,5 % bajo 16 (1.593 / 1.723). | Material 3 (16 preferido); Apple 17 por defecto; Boccardo 2023 y Naipal 2025 (los mayores de 40 eligen ≈20 px); Legge 2011 y Calabrèse 2016 (tamaño crítico). | No: es visión. Los estudios son de Italia, Sudáfrica y EE. UU., y el español (T7) va en la misma dirección. |
| R2 | **Nada visible bajo 14 px**, incluidos rótulos, «Paso 2 de 3», «No. 01» y «¿Qué es?». | Igual que R1, todos los textos. | **No cumple:** 1.161 palabras bajo 14 px (42 % del total). Mínimo 11 px. | A 39 cm, 14 px en un iPhone 13 ≈ 10,6′, el tamaño crítico de alguien de 81 (Calabrèse 2016, mi cálculo); Apple mínimo 11 pt; Bernard 2001 (14 mejor que 12). | No. |
| R3 | **Texto de lectura con contraste de 7:1 o más** contra su fondo real, en claro y en noche. | Contraste WCAG entre el color del texto y el primer fondo opaco. | **No cumple:** el gris va de 5,49 a 6,59:1 en claro y de 6,86 a 10,1:1 en noche. 80,6 % de las palabras de lectura es gris. | WCAG 1.4.6 (AAA, pensada para 20/80) y 1.4.3 (AA, 20/40 ≈ 80 años); Owsley 2011. | No. |
| R4 | **Interlineado de 1,5 o más** en párrafos de 2 renglones o más (títulos de más de 20 px aparte). | `lineHeight / fontSize`. | **Casi cumple:** 133 de 1.012 palabras en párrafos de varios renglones están bajo 1,5, sobre todo spans de 13 px con 1,4 en Progreso. | WCAG 1.4.8 (AAA) y 1.4.12 (AA). | No. |
| R5 | **Ninguna frase visible de más de 20 palabras.** | Separar por «. ! ? …» y contar palabras (del diccionario y de la pantalla). | **Casi cumple:** 10 de 1.015 frases pasan de 20 (`cmp_first_same` 28, `sheet_rule` 27…). | Senado de Chile 2025 (20); SAIJ Argentina (30 como techo); GOV.UK (20–25). | **Sí importa un poco.** Las guías en español ponen topes más altos que las inglesas; 20 es el más estricto de las guías en español. |
| R6 | **INFLESZ de 65 o más** («bastante fácil») en cada pantalla de 50 palabras o más. | Szigriszt-Pazos con contador de sílabas en español. | **Cumple:** 72–100. | Barrio-Cantalejo 2008 (validada en español). | **Es la única regla nativa del español.** Aviso: se cumple y aun así ella no entendió. Esta regla sola no alcanza. |
| R7 | **Cada pantalla, contando lo que hay abajo, con 110 palabras o menos.** | Suma de palabras visibles (sin `display:none`), vista + desplazamiento. | **No cumple** en ninguna pestaña: Hoy 159–177, Deudas 129–221, Tu plata 202–259, Progreso 467–469, elegir camino 164, bola de nieve 130. | Nielsen 2008 (la mitad se lee solo hasta 111 palabras). | **Sí importa:** es de escritorio, en inglés, de 2008 y sin mayores. Es la regla con evidencia más débil. Úsenla como alarma, no como meta. |
| R8 | **4 párrafos o menos a la vista** en la primera vista (una idea principal). | Contar `p, h1–h4, label, li, .eyebrow` con 3+ palabras que cruzan la vista. | **No cumple** en 7 de 10 pantallas clave a 390: Hoy 6, Deudas 6–7, elegir camino 7, bola de nieve 7, bienvenida 5. | Cowan 2001 (4 bloques); NN/g 2014 y 2020 (una idea por ayuda o tarjeta); W3C COGA 2021 (bloques cortos). | Poco (es memoria, no idioma). **Pasar de «bloques» a «párrafos» es inferencia mía.** |
| R9 | **Si la pantalla es más alta que la vista, hay una señal en el borde de abajo:** un renglón o tarjeta con texto cortado, o un indicador explícito, y ningún hueco vacío de más de 24 px justo en el borde. | Buscar renglones que cruzan el borde (o la barra de pestañas) y medir el hueco entre el último renglón visible y el primero oculto. | **No cumple** en 12 de 24 (4 pestañas × 2 personas × 3 tamaños); huecos de 29 a 311 px; sin indicador explícito en ninguna. | Flaherty 2016 (6 de 8 no bajaron); Fessenden 2018 (57 % / 74 % del tiempo arriba). | Poco. Es comportamiento visual. Los estudios son de escritorio y sin mayores. |
| R10 | **Con la letra al 150 % y al 200 %** (ancho CSS de 260 y 195 px), nada se sale por el costado y ningún rótulo se parte a media palabra. | `scrollWidth > clientWidth` y elementos con `right > ancho`. | **No cumple:** a 260 se salen el botón de tema, el de Ajustes y «Progreso»; a 195 además «Ya pagué», los montos y «LO QUE SIGUE». A 300 cumple. | WCAG 1.4.4 (200 %); Apple HIG (200 %). | No. |

**Dos chequeos extra** (no son de los seis temas, pero salieron de la sesión):
- (a) «Español / English» visible sin desplazar en los tres tamaños. Hoy solo cumple a 390×844.
- (b) Tocables de 44×44 pt o más (Apple HIG). «¿Cómo funciona esta pantalla?» mide 23 px de alto.

---

## 5. Lo de ella y lo de todos

| Lo que le pasó | ¿Por su caso o de cualquiera? | Número que lo apoya |
|---|---|---|
| Bienvenida en inglés, no encontró el idioma | **De cualquiera** con teléfono en inglés o pantalla chica | Idioma debajo del borde a 375 y 320 |
| «Mucho texto» en las 3 preguntas | De cualquiera | 276 palabras en 6 pantallas (M1); letra de 12–15 px en gris |
| No entendió «los mínimos», «el plan» ni qué monto poner | **Mezcla.** Lo del salario es por su caso (vive de una renta). «Mínimos» y «plan» son conceptos nuevos para cualquiera sin educación financiera. | INFLESZ alto: no es gramática, son conceptos |
| No vio «Saltar / Siguiente» | Probablemente de cualquiera; **hipótesis** sin medir la mirada | Tarjeta arriba, lo resaltado abajo, 64 palabras legibles detrás |
| No sabía que podía bajar | De cualquiera | Sin indicador; en Hoy a 390, el borde cae en un hueco |
| Letra pequeña que compite | De cualquier persona de 60+; a Wilmer (20/20) también le pareció confuso | 92,5 % bajo 16 px; 80,6 % en gris; rótulos de 12 px en mayúsculas |
| Elegir camino abrumador | De cualquiera | 142 palabras a la vista, 9 frases, «¿Qué es?» a 11 px |
| La tabla de Progreso enorme | De cualquiera con datos de ejemplo; con un solo pago sería menos | 467–469 palabras; 2,2–4,0 pantallas de alto |

---

## 6. Fuentes, evaluadas

Cada fuente: quién la publica, qué gana con publicarla, población y método, sesgo probable, si aplica a Costa Rica y al español, y cómo la leí.

### Normas

1. **W3C, WCAG 2.2 y documentos «Understanding» 1.4.3, 1.4.4, 1.4.6, 1.4.8, 1.4.12 y 3.1.5** (2023; justificación de 2008).
   - **Quién y qué gana:** consorcio de la web; su autoridad y la adopción de la norma.
   - **Población y método:** consenso de expertos; la justificación de contraste usa datos de agudeza por edad.
   - **Sesgo:** pensada para web en inglés; no fija un tamaño mínimo de letra.
   - **Costa Rica y español:** los criterios visuales aplican igual.
   - **Lectura:** [R]; w3.org está bloqueado aquí.
2. **W3C WAI, «Older Users and Web Accessibility»** y su revisión de literatura (proyecto WAI-AGE, 2008–2010, actualizado después).
   - **Quién y qué gana:** el W3C; promover la WCAG.
   - **Método:** revisión de guías y estudios.
   - **Sesgo:** concluye que la WCAG ya cubre casi todo, y lo concluye quien la escribe.
   - **Costa Rica:** aplica. **Lectura:** [R].
3. **W3C, «Making Content Usable for People with Cognitive and Learning Disabilities»** (COGA, nota de 2021).
   - **Método:** grupo de trabajo con personas con discapacidad cognitiva.
   - **Sesgo:** no normativa y sin cifras.
   - **Costa Rica:** aplica. **Lectura:** [R].
4. **ISO 24495-1:2023, Lenguaje claro.**
   - **Quién y qué gana:** ISO; vende la norma.
   - **Método:** consenso de 25 países y 19 idiomas.
   - **Sesgo:** principios generales sin cifras.
   - **Costa Rica:** aplica. **Lectura:** [R].
5. **UNE 153101:2018 EX, Lectura fácil** (España).
   - **Quién y qué gana:** la asociación española de normalización (UNE) con Plena inclusión; vende la norma.
   - **Población:** personas con dificultades de lectura o discapacidad intelectual.
   - **Sesgo:** es experimental y no pude ver sus cifras.
   - **Español:** sí. **Lectura:** [R]; cifras [N].

### Guías de fabricantes

6. **Apple, Human Interface Guidelines, «Typography» y «Accessibility»** (vigente en 2026).
   - **Qué gana Apple:** apps que se vean bien en sus equipos.
   - **Método:** no declarado.
   - **Sesgo:** comercial, pero es el teléfono de la beta y de Wilmer.
   - **Costa Rica:** aplica. **Lectura:** [T], JSON oficial leído.
7. **Google, Material Design 3, tipografía.**
   - **Qué gana Google:** su ecosistema.
   - **Sesgo:** la cifra «16 sp preferido, 14 sp mínimo» la saqué de resúmenes, no de m3.material.io.
   - **Lectura:** [R], débil.

### Estudios revisados por pares

8. **Legge y Bigelow 2011, *Journal of Vision*,** «Does print size matter for reading?»
   - **Quién:** laboratorio de baja visión de Minnesota.
   - **Qué gana:** prestigio académico.
   - **Método:** revisión de psicofísica y tipografía histórica.
   - **Sesgo:** poco; habla de lectores con vista normal.
   - **Costa Rica:** aplica. **Lectura:** [R].
9. **Calabrèse et al. 2016, *IOVS*,** MNREAD de 8 a 81 años.
   - **Quién:** mismo grupo que 8, autores del test MNREAD (hay conflicto leve: promueven su test).
   - **Población:** 645 personas, EE. UU.
   - **Costa Rica:** aplica. **Lectura:** [R]; cifras de logMAR del resumen del buscador.
10. **«Effects of ageing on reading acuity and speed in Spanish older adults», *Clinical and Experimental Optometry* 2026.**
    - **Población y método:** 97 adultos de 50–80 años con las tablas Radner-Vissum.
    - **Sesgo:** muestra pequeña.
    - **Español:** **sí**. **Lectura:** [R]; no vi los tamaños exactos.
11. **Boccardo, Gurioli y Grasso 2023, *PLOS ONE*,** distancia y tamaño de carácter a lo largo de la vida.
    - **Población:** 217 personas, Italia.
    - **Sesgo:** no confirmé si «tamaño de carácter» es x-altura, y mi conversión a ≈20 px depende de eso.
    - **Lectura:** [R].
12. **Naipal y Rampersad 2025, *Ophthalmic and Physiological Optics*.**
    - **Población:** 160 personas, Sudáfrica.
    - **Lectura:** [R].
13. **Bababekova et al. 2011, *Optometry and Vision Science*.**
    - **Población:** jóvenes de 19–40, EE. UU.; no son mayores.
    - **Lectura:** [R].
14. **Bernard, Liao y Mills 2001, CHI Extended Abstracts.**
    - **Población y método:** mayores leyendo en pantalla de escritorio; resumen de congreso con revisión liviana.
    - **Sesgo:** tecnología vieja.
    - **Lectura:** [R].
15. **Darroch et al. 2005, INTERACT.**
    - **Población:** 24 personas en una computadora de mano de 2005.
    - **Sesgo:** contradice en parte a los demás (rinden igual sobre 6 pt); lo incluyo por eso.
    - **Lectura:** [R].
16. **Hou, Anicetus y He 2022, *Frontiers in Psychology*.**
    - **Método:** revisión sistemática.
    - **Sesgo:** muchos estudios chinos y métricas dispares.
    - **Lectura:** [R].
17. **Owsley 2011, *Vision Research*,** «Aging and vision».
    - **Método:** revisión de 25 años de estudios.
    - **Costa Rica:** aplica. **Lectura:** [R].
18. **Whittaker y Lovie-Kitchin 1993, *Optometry and Vision Science*.**
    - **Qué dice:** para leer con fluidez hace falta letra al doble del umbral de agudeza; para leer al máximo, 3 a 8 veces.
    - **Población:** personas con baja visión (no es la población de la app).
    - **Lectura:** [R]. Lo usé solo como contexto.
19. **Cowan 2001, *Behavioral and Brain Sciences*.**
    - **Método:** revisión de laboratorio sobre la capacidad de la memoria de trabajo.
    - **Sesgo:** pasarlo a pantallas es inferencia mía.
    - **Lectura:** [R].
20. **Matthews y Folivi 2023, *PLOS ONE*.**
    - **Población:** 88 adultos angloparlantes, en línea.
    - **Lectura:** [R].
21. **Barrio-Cantalejo et al. 2008, *Anales del Sistema Sanitario de Navarra*,** escala INFLESZ.
    - **Quién:** investigadores de salud en España.
    - **Método:** validación con textos para pacientes.
    - **Sesgo:** pensada para prosa sanitaria.
    - **Español:** **sí**. **Lectura:** [R].
22. **Estudios de interfaz con mayores en China** (IJERPH 2022, 16 personas de 55–76 con seguimiento de mirada y EEG; PMC 2025, noticias en el teléfono).
    - **Sesgo:** muestras chicas y otra escritura.
    - **Lectura:** [R].

### Guías de lenguaje claro en español

23. **Senado de Chile, Guía de lenguaje claro para el ámbito legislativo (2025);** Red de Lenguaje Claro Chile.
    - **Quién y qué gana:** el Estado chileno; imagen de transparencia.
    - **Sesgo:** es para leyes.
    - **Español:** sí. **Lectura:** [R].
24. **Argentina, Guía SAIJ de lenguaje claro** (Ministerio de Justicia, 2019).
    - **Sesgo:** textos jurídicos.
    - **Lectura:** [R].
25. **Gobierno de Aragón, Manual de estilo de lenguaje claro.**
    - **Quién:** administración regional de España.
    - **Lectura:** [R].
26. **México, Manual de Lenguaje Ciudadano** (Secretaría de la Función Pública, 2004 y versiones posteriores).
    - **Lectura:** [R]; cifras [N].
27. **RAE y ASALE, Guía panhispánica de lenguaje claro y accesible (2024–2025).**
    - **Quién y qué gana:** las Academias; autoridad normativa y venta del libro.
    - **Costa Rica:** vale para el español de Costa Rica (la Academia Costarricense es miembro).
    - **Lectura:** [R]; sin cifras vistas.
28. **Poder Judicial de Costa Rica (CIJ), «Lenguaje claro: Manual de redacción de textos jurídicos»,** y convenios con la UCR (2021 y 2023).
    - **Costa Rica:** **sí**.
    - **Sesgo:** es para textos jurídicos.
    - **Lectura:** [R]; el manual no lo abrí [N].
29. **MODII, «Guía sobre lenguaje claro».**
    - **Quién:** una organización con blog; fuente menor.
    - **Lectura:** [R].

### Consultoras y blogs

30. **Nielsen Norman Group** (Kane 2019; Nielsen 2013, 2008, 2005 y 2015; Flaherty 2016; Fessenden 2018; Sherwin 2015; Moran 2016; Harley 2014; Kendrick 2020; Loranger 2017; Budiu 2020).
    - **Quién y qué gana:** consultora privada; vende informes (el de mayores tiene 87 pautas y es de pago) y cursos.
    - **Población y método:** mezcla de estudios cualitativos, con mirada y cuantitativos. Casi todos en EE. UU. El de mayores incluye Canadá, Australia, Alemania y Japón. El de baja alfabetización lo financió Pfizer.
    - **Sesgo:** poca revisión externa y tendencia a reglas tajantes.
    - **Costa Rica:** aplica con cuidado; ningún latino en las muestras.
    - **Lectura:** [T], 15 artículos leídos completos.
31. **American Press Institute, «8 palabras = 100 %»** (citado en blogs como wyliecomm.com).
    - **Lectura:** [N]; no encontré el estudio original. **No usar.**
32. **APCA (Myndex).**
    - **Qué es:** método de contraste propuesto para una WCAG futura, por un investigador independiente.
    - **Sesgo:** es su propio método; no es norma.
    - **Lectura:** [R].
33. **Blogs de traducción** (expansión del español 15–30 %).
    - **Sesgo:** comercial, sin corpus declarado.
    - **Lectura:** [R], débil.

### Datos de población

34. **MICITT, Encuesta de Acceso y Uso de los Servicios de Telecomunicaciones 2024.**
    - **Quién:** el gobierno de Costa Rica.
    - **Método:** 2.600 hogares, mayores de 18.
    - **Costa Rica:** **sí**. **Lectura:** [R] por prensa (Delfino, El Observador y MICITT).
35. **OCDE PIAAC, notas de país de México y Chile (2016).**
    - **Quién y qué gana:** la OCDE y los ministerios; comparación internacional.
    - **Sesgo:** Costa Rica no participa [N].
    - **Lectura:** [R].
36. **INEC y UCR, informes sobre personas adultas mayores (2022–2023).**
    - **Lectura:** no pude abrirlos; sin datos de escolaridad verificados [N].

---

## 7. Lo que no pude verificar o sigue abierto

- Las cifras exactas de Material 3, GOV.UK, la guía de Chile y la RAE. Salen de resúmenes.
- Si el «tamaño de carácter» de Boccardo 2023 es x-altura. Mi «≈20 px» depende de eso.
- La x-altura real de la fuente del iPhone (supuse 0,52).
- Qué modelo de iPhone tiene la beta, cuánto brillo usa y qué tamaño de letra tiene puesto en el sistema. **Wilmer lo puede averiguar.** Cambia las conversiones del cuadro de 2.1.
- Un estudio revisado por pares sobre mayores y señales para desplazar en el teléfono. No lo encontré; puede que no exista.
- Datos de comprensión lectora de adultos mayores ticos.
- El zoom real de Safari «aA». Lo simulé angostando la vista; en Safari puede diferir unos píxeles.

---

## Cómo llegué aquí

- **Qué supuse:**
  - Que «texto de lectura» es 4 palabras o más fuera de botones.
  - Que la x-altura es 0,52 del tamaño de letra.
  - Que ella lee a unos 39 cm.
  - Que el zoom de Safari equivale a angostar la vista.
  - Que el diccionario ES del código es lo que ve la gente (lo saqué de la app corriendo, con `I18N.es`).
- **Qué pesé más:**
  - Las fuentes de visión (Legge, Calabrèse, Boccardo, Naipal, WCAG), porque no dependen del idioma y tienen población y método claros.
  - Las mediciones propias, cruzadas con M1 (coinciden exacto).
  - La única observación real.
- **Dónde tengo dudas:**
  - Casi todo lo externo lo leí por resumen, porque el proxy bloquea w3.org, PMC y las revistas. Un número en un resumen puede estar mal copiado. Por eso marqué [R] en cada fuente.
  - La regla de las 110 palabras (R7) y la de 4 párrafos (R8) tienen la evidencia más débil. La primera es de escritorio en 2008; la segunda es una inferencia mía desde la memoria de trabajo.
  - La explicación de por qué no vio «Saltar / Siguiente» es hipótesis.
- **Sesgos que pudieron influir:**
  - La sesión de la beta me predispone a encontrar «letra pequeña» y «mucho texto», y lo encontré. Para compensar busqué lo que contradice (Darroch 2005, INFLESZ alto, frases cortas) y lo dejé a la vista.
  - Casi toda la literatura es de EE. UU. y Europa. El único estudio con mayores hispanohablantes es el español de 2026, y solo por resumen.
  - NN/g aparece mucho porque era de lo poco que el proxy dejaba leer completo, no porque sea la mejor fuente.
