# Verificación independiente de M1 · Inventario de texto

Medido el 2026-09-30 con reloj fijo, en español, tema claro, en 320×568 y 390×844. Usé un contador mío (`contar.js`), escrito desde cero. No abrí `medir.py`. Del medidor solo leí sus resultados (`pantallas.json` y `textos.json`) para poder comparar. No toqué el repo. Hubo cero errores de consola y el servidor quedó apagado.

**Veredicto: confiable, con correcciones.** En las 12 pantallas, el conteo de palabras coincide casi siempre a la palabra exacta. Las 6 pantallas al azar coinciden en todo. Hay que corregir siete cosas:

- Las palabras de Armá tu plan, pantalla 2.
- Lo que «se lee detrás» del recorrido.
- Que Progreso sea «la pantalla más densa». No lo es: es la más **larga**, porque esconde un segundo desplazamiento.
- Cuánto texto pone el álbum.
- Cuántas veces sale «plan».
- Los porcentajes globales de letra y gris.
- Las palabras visibles al abrir Progreso a 320.

Todas se explican abajo, con la captura que decide quién tiene razón.

## 1. Cómo medí (y en qué me diferencio del medidor)

- **Palabra:** un pedazo sin espacios que se ve en pantalla. Mido cada palabra con su propia caja. Si dos pedazos quedan pegados en la misma línea, cuentan como una sola palabra (por ejemplo «₡40,000» dentro de una negrita). No cuento el texto dibujado dentro de los stickers ni los «¢» de las monedas del tarrito, porque son parte del dibujo. Lo que queda dentro de un desplegable cerrado tampoco cuenta.
- **Visible sin desplazar:** el centro de la palabra está dentro de la pantalla. Además, no puede estar debajo de la barra de pestañas ni debajo de la tarjeta del recorrido, porque ambas son opacas.
- **Bajo 16 px:** el tamaño real de la letra de cada palabra (`getComputedStyle`).
- **Gris:** letra de color #53596A, que es el token `--muted`. Además recorté la letra de las capturas y medí el color que de verdad se pinta.
- **Las 12 pantallas:** 6 con ★ y 6 al azar. Las 6 al azar salieron de un sorteo con semilla 2285101350 entre las 27 pantallas sin ★ de la tabla «base» (`sorteo.txt`).

## 2. Las 12 pantallas: informe al lado de lo mío

Palabras visibles medidas a 320×568. Cada celda dice «informe / mío».

| # | Pantalla | Palabras | Visibles sin desplazar a 320 | Bajo 16 px | ¿Coincide? |
|---|---|---:|---:|---:|---|
| ★1 | Bienvenida | 56 / 56 | 33 / 33 | 40 / 40 | Sí |
| ★2 | Pregunta 1 · 2 · 3 | 27·36·68 / 27·36·68 | 27·36·68 / 27·36·68 | 22·26·60 / 22·26·60 | Sí |
| ★3 | Hoy, persona nueva | 177 / 177 | 35 / 35 | 139 / 139 | Sí |
| ★3b | Detrás de las 4 tarjetas del recorrido (Hoy, 320) | — | 56·35·63·63 / **19·6·8·8** | — | **No** (sección 3.2) |
| ★4 | Armá tu plan, pantalla 2 («Deuda 4») | 135 / **113** | 42 / 42 | 126 / **104** | **No** (sección 3.1) |
| ★5 | Elegir camino | 164 / 164 | 81 / 77 | 145 / 145 | Sí (5 %) |
| ★5b | «¿Qué es?» Bola de nieve · Avalancha | 130·131 / 130·131 | 106·107 / 108·109 | 125·126 / 125·126 | Sí |
| ★6 | Progreso con datos de ejemplo | 453 / 453 | 15 / **13** | 446 / 446 | Palabras sí; visibles 13 % menos (sección 3.5) |
| ★6b | Progreso, persona nueva | 467 / 467 | 15 / **13** | 460 / 460 | Igual que ★6 |
| ★6c | Progreso con «small», «cards», «house», «tight», «split» | 568·564·544·519·517 / 562·555·538·515·511 | 21·24·21·19·21 / **13** en los cinco | 561…510 / 559…507 | Palabras sí (≤2 %); visibles no |
| 7 | Ajustes → confirmar clave | 14 / 14 | 14 / 14 | 10 / 10 | Sí |
| 8 | Progreso → sticker ganado («Primer pago anotado») | 13 / 13 | 13 / 13 | 9 / 9 | Sí |
| 9 | ¿Y si…? gasto sorpresa | 45 / 45 | 45 / 45 | 43 / 43 | Sí |
| 10 | Gasto del año → editar («Gasto anual») | 21 / 21 | 21 / 21 | 14 / 14 | Sí |
| 11 | Tu plata → Usar el ahorro | 12 / 12 | 12 / 12 | 8 / 8 | Sí |
| 12 | Deudas → Cambiar mi pago | 29 / 29 | 29 / 29 | 19 / 19 | Sí |

Otros números que salen de estas mismas pantallas:

- **Botones:** coinciden en todas. Por ejemplo, 5 en la bienvenida, 10 en Hoy, 12 en la pantalla 2, 33 en Progreso y de 41 a 48 en los escenarios.
- **Gris:** coincide en todas. Por ejemplo, 105 de 159 en Hoy con datos de ejemplo y 120 de 164 en Elegir camino.
- **Pantallas de alto:** coinciden en todas, con una excepción grave: Progreso (sección 3.3).

## 3. Discrepancias (más de 10 %)

### 3.1 Armá tu plan, pantalla 2: 135 palabras → **113**

- El informe suma 22 palabras que no se ven. Están dentro de «¿Dónde la encuentro?», que abre cerrado: «En el estado de cuenta… Si solo ves la tasa mensual, multiplicala por 12.».
- En la captura (`caps/base-390-plan-pantalla2-completa.png`) el desplegable está cerrado y ese texto no aparece. Si la persona lo abre, se ven 135.
- Con eso cambian dos números más:
  - Bajo 16 px: 126 → **104**.
  - «76 de sus palabras están a 13 px»: bajo 14 px quedan **54**, y exactamente a 13 px quedan **47**. Con la ayuda abierta vuelven a ser 76 y 69.
- **Tengo razón yo** para lo que se ve al abrir. Los 5 campos, la casilla «No la sé» y los 12 botones sí coinciden.
- «Muchas cajas» se sostiene igual: 5 campos más 1 casilla más la lista de 3 deudas, cada una con su «Quitar».

### 3.2 «Detrás siguen legibles 35–63 palabras» → **6 a 19** a 320, y oscurecidas

- El informe contó todas las palabras de Hoy que caen en la pantalla, **incluidas las que quedan debajo de la tarjeta**. La tarjeta es opaca.
- En `caps/nueva-320-hoy-recorrido1-tarjeta.png` alrededor de la tarjeta solo se lee esto:
  - un pedazo cortado de «Hoy es miércoles 30 de septiembre»;
  - «Me cayó plata extra»;
  - «Tu deuda en horas de tu vida»;
  - «121 h», cortado a la mitad.

  Son 19 palabras.
- En los pasos 2, 3 y 4 quedan 6, 8 y 8 palabras («Ya pagué», «Me cayó plata extra», «…sabemos cuánto te queda. Hasta que te paguen»).
- A 390 son 45–53 palabras, no 93–109.
- Fuera de la ventana iluminada, el texto queda detrás de un velo negro al 62 %. El contraste baja de 6,6–13,3:1 a **2,2–3,1:1**. Se lee con buena vista, pero cuesta.
- **Tengo razón yo.**
- Dato que calza con la sesión: a 390, en el paso 1, alrededor de la tarjeta se leen «Tus próximos pasos», «0 de 4 listos», «01 Armá tu plan» y «Anotá tus deudas una por una…». Eso es justo lo que ella empezó a leer.

### 3.3 Progreso no es «la pantalla más densa»: es la más **larga**

- La lista de Logros es una caja de 460 px con **su propio desplazamiento**. Por dentro mide 2.535 px a 390 y 2.949 px a 320.
- En la captura completa (`caps/nueva-390-progreso-completa.png`) se ven 4 de los 26 logros. Luego viene un degradado y el resto queda escondido dentro de la caja.
- El informe dividió 467 palabras entre la altura de la página **sin** ese contenido escondido. Por eso le dio 212 palabras por pantalla.

| Progreso | Pantallas de alto (informe) | Pantallas de alto contando la caja | Palabras por pantalla (informe → real) |
|---|---:|---:|---:|
| Persona nueva, 390 | 2,2 | **4,7** | 212 → **100** |
| Persona nueva, 320 | 3,4 | **7,8** | 136 → **60** |
| Datos de ejemplo, 390 | 2,6 | **5,1** | 172 → **89** |
| Datos de ejemplo, 320 | 4,0 | **8,3** | 112 → **55** |
| Escenarios «small»…«split», 320 | 5,1–6,1 | **9,3–10,4** | — |

- Hay otra forma de medir la densidad: la pantalla más cargada que te toca leer al ir bajando, es decir, el máximo de palabras en el alto de una pantalla, sin stickers ni «¢». Con esa medida el orden cambia:
  - **A 390:** Ajustes con 194, Progreso (datos de ejemplo) con 168, Elegir camino con 158, Progreso (persona nueva) con 155, Deudas con 141 y «¿Qué es?» con 130–131.
  - **A 320:** «¿Qué es?» con 129–130, Ajustes con 121, Progreso (datos de ejemplo) con 116, Elegir camino con 110, «Hasta que te paguen» con 108 y Progreso (persona nueva) con 94.
- Mirando las capturas: Progreso se ve aireado (tarrito grande, tarjetas separadas). La hoja «¿Qué es?» y Ajustes se ven apretadas.
- **Tengo razón yo** en que Progreso no es la más densa. El informe tiene razón en que es la que más texto tiene (453–566 palabras). Y la queja «tuvo que desplazarse muchísimo» sale **más fuerte**: son 8 a 10 pantallas a 320, con dos desplazamientos, uno dentro del otro.

### 3.4 «El álbum de 26 cajitas aporta 158 palabras» → **370** (79 % de Progreso)

- Esas 158 son solo «homecoming No. NN» (78) más los nombres de los logros (80).
- Faltan la frase de cada logro, a 13 px («Guardaste tu primer ahorro de emergencia.»), los contadores a 12 px («0 de 3 meses») y los 7 títulos de grupo.
- Toda la caja suma 370 de las 467 palabras de la persona nueva: 290 de ellas bajo 14 px. Con «Logros», «0 de 26» y la frase de arriba son 385.
- **Tengo razón yo** si «álbum» es la lista de logros, que es lo que ella ve como un solo bloque.

### 3.5 «Al abrir a 320 se ven solo 15 palabras» en Progreso → **13**

- En `caps/base-320-progreso.png` se ven «Progreso», «Cada pago que registrás trae horas de vuelta.» y «¿Cómo funciona esta pantalla?». Son 13 palabras.
- Las otras 2 que contó el informe («58 h») quedan debajo de la barra de pestañas.
- En los escenarios, el informe da 19–24 porque suma los «¢» de las monedas del tarrito. Palabras reales: 13 en los cinco.
- **Tengo razón yo.** La conclusión no cambia: casi nada.

Lo mismo pasa en otras pantallas: el informe cuenta como visibles las palabras tapadas por la barra de pestañas.

- Hoy con datos de ejemplo a 320: 40 → **33**.
- Hoy de la persona nueva a 390: 82 → **64**.
- Deudas de la persona nueva a 390: 82 → **58**.

Hoy de la persona nueva a 320 no cambia: son 35 en las dos mediciones.

### 3.6 «“plan” aparece dos veces antes de que exista» → **tres veces**, más «planeá»

Las tres veces son:

- «Tu ritmo. Tu plan.» (bienvenida);
- «Un plan puede cambiar. Tu valor no.» (bienvenida), que el informe no contó;
- «Tu plan empieza con este número.» (pregunta 2).

Además, «planeá» sale en «Entendé tu deuda, planeá según tu vida…».

### 3.7 Porcentajes globales de letra y gris: Progreso cuenta seis veces

- Los números por pantalla coinciden con los míos en todas las pantallas comparables. La suma también cuadra: 6.191 palabras, 49 %, 93 % y 62 %.
- El problema es qué se suma. De esas 6.191 palabras, **2.702 (44 %) son los 5 escenarios de Progreso**. Con Progreso base son 3.155 (51 %).
- Contando cada pantalla una sola vez, sin los 5 escenarios repetidos, quedan 47 pantallas y 3.489 palabras:

| Número | Informe | Con cada pantalla una vez |
|---|---:|---:|
| Palabras bajo 14 px | 49 % | **40 %** |
| Palabras bajo 16 px | 93 % | **89 %** |
| Palabras a 13 px | 37 % | **33 %** |
| Palabras grises | 62 % | **66 %** |

- «Las cajitas del álbum tienen 196 palabras a 11 px» es la suma de 6 copias de Progreso. En una sola pantalla hay **34** (datos de ejemplo) o **52** (persona nueva, 26 × «No. 01»).
- La conclusión no cambia: casi todo está bajo 16 px y dos tercios son grises.

## 4. Lo que el medidor tiene bien (con mis números)

- **Primer uso, 553 palabras:** bienvenida 56 + nombre 22 + preguntas 27, 36 y 68 + «Tus horas» 67 = 276 palabras y 16 botones. Hoy suma 177 y las 4 tarjetas 27 + 23 + 24 + 26 = 100. Los 6 consejos de las otras pestañas suman 20 + 25 + 30 + 23 + 25 + 20 = 143. Todo igual.
- **Hoy a 320:**
  - 3,7 pantallas y 35 de 177 palabras al abrir. Igual.
  - La tarjeta mide 314–340 px de 568, es decir 55–60 %. Igual.
  - Lo iluminado queda cortado en 2 de los 4 pasos (el 1 y el 3): la ventana llega a 490 px y la tarjeta iluminada sigue hasta 594 y 656.
  - «Saltar» queda entre 188 y 241 px y «Siguiente» entre 251 y 301 px de 568. Es decir, en la mitad de arriba y dentro de la tarjeta. A 390 están los dos a 166–188 px.
- **Elegir camino:** 164 palabras y 120 grises (73 %). Las dos tarjetas repiten exactamente estas 27 palabras: «Primera en caer: Tarjeta BAC, en 5 meses (enero de 2027). Terminás todo en 41 meses (enero de 2030). Intereses: ₡4,125,247, unas 492 horas de tu trabajo.». El cuadro dice «Con tus deudas, los dos caminos dan lo mismo: la más pequeña también es la más cara. Elegí cualquiera.».
- **«¿Qué es?»:** 130 y 131 palabras. El último párrafo, «Cómo sugiero: …», tiene 46 palabras a 13 px. Antes van tres párrafos grises a 15 px (24, 26 y 17 palabras) y una línea en negrita oscura: «Con tus deudas, este camino empieza por Tarjeta BAC.».
- **Pregunta 3:** la pista «Si te pagan por quincena…» tiene 30 palabras a 13 px. El «34» de la sección 2 del informe son las palabras bajo 14 px: suma también «Paso 3 de 3», que va a 12 px.
- **«mínimos»:** no aparece en las 3 preguntas ni en Hoy. Para la persona nueva sale por primera vez en Deudas: «Pagás ₡40,000 al mes: justo los mínimos.». O sea, la app llama «mínimos» a lo que ella contestó en la pregunta 2 sin haberle preguntado por mínimos.
- **Bienvenida:**
  - El selector «Español | English» empieza a 733 px, fuera de la pantalla de 568. El informe dice 748; la conclusión es la misma.
  - El idioma sale del teléfono. El código lo decide así: `S.lang=/^en/i.test(navigator.language||'')?'en':'es'`.
- **Progreso:** 453 palabras y 33 botones. Los escenarios tienen 511–562 palabras y 41–48 botones. Todo igual, salvo lo de las secciones 3.3 a 3.5.

## 5. Revisión a ojo de 5 capturas: ¿el gris se ve gris?

Recorté la letra en 5 pantallas a 320 (`caps/gris/`). Medí el color más oscuro que pinta la letra y el color promedio de la tinta, que incluye el borde suavizado.

| Captura | Texto | Tamaño | Tinta promedio | Contraste real |
|---|---|---:|---|---:|
| Pregunta 3 | Título «¿Cuánto te llega al mes?» (principal) | 29,6 px | #383D4A | 9,6:1 |
| Pregunta 3 | «Tu salario neto…» (gris) | 15 px | #707281 | 4,2:1 |
| Pregunta 3 | «Si te pagan por quincena…» (gris) | 13 px | #747685 | 4,0:1 |
| Hoy, persona nueva | «Hola» (principal) | 34,4 px | #343946 | 10,3:1 |
| Hoy, persona nueva | «Hoy es miércoles…» (gris) | 15 px | #6F7382 | 4,2:1 |
| Hoy, persona nueva | «Vence el 15…», gris sobre celeste | 15 px | #6A6F82 | 3,9:1 |
| Elegir camino | «Terminás todo en…» (gris) | 15 px | #717484 | 4,4:1 |
| Elegir camino | «¿Qué es?» (gris) | 11 px | #7E7F8D | 3,7:1 |
| «¿Qué es?» | «Pagás el mínimo…» (gris) | 15 px | #727484 | 4,4:1 |
| «¿Qué es?» | «Cómo sugiero…» (gris) | 13 px | #767988 | 4,1:1 |
| Progreso, persona nueva | «Primer colchón» (principal) | 15,2 px | #444854 | 8,6:1 |
| Progreso, persona nueva | «Guardaste tu primer…» (gris) | 13 px | #747884 | 4,2:1 |

- **Sí, se ve gris de verdad.** En las cinco capturas el texto que el informe llama gris se ve claramente más claro que los títulos y las negritas.
- El gris pequeño se ve **más claro** que lo que dice el token. El informe da 6,6:1, que es el color del código. En pantalla, la tinta promedio de la letra de 13 px queda en unos 4:1, contra 8,6–10,3:1 del texto principal.
- Esto es una medida mía, aproximada: mezcla el centro de la letra con su borde. Aun así, apunta a lo que ella contó: «textos muy pequeños que competían unos con otros».

¿La pantalla más densa lo es? **No.** Ver la sección 3.3.

## 6. Contra la sesión de la beta tester

- **Bienvenida en inglés:** confirmado por el código. A 320 el selector queda fuera de la pantalla. No sé qué teléfono usó ella.
- **Las 3 preguntas:** confirmado.
  - La pregunta 3 dice «Tu salario neto: lo que te depositan después de las cargas sociales.». No menciona renta ni pensión. Eso es **de su caso**.
  - «mínimos» no sale en las preguntas: sale después, en Deudas, para nombrar lo que ella contestó. Eso es **general**.
  - «plan» sale tres veces antes de que exista un plan. **General.**
- **Recorrido:** lo que ella leyó abajo («próximos pasos», «Armá tu plan») es lo que queda legible, oscurecido, alrededor de la tarjeta a 390. **General.**
- **«Muchas cajas»:** confirmado con 5 campos, 1 casilla y 12 botones. Pero son 113 palabras, no 135. **General.**
- **Progreso, «desplazarse muchísimo»:** más grave de lo que dice el informe, por la caja de logros con su propio desplazamiento. **General.**
- **Letra pequeña y gris:** confirmado en píxeles. Pesa más para alguien con anteojos, pero Wilmer también lo vio. **General.**

## 7. Archivos (todo en `scratchpad/simplificar/v1-verif-m1/`)

- **Scripts:**
  - `contar.js` es el contador propio.
  - `verificar.py` recorre las 12 pantallas. Levanta `http.server` en un puerto al azar y lo apaga al final.
  - `extra.py` mide la densidad por pantalla y el gris en píxeles.
  - `caja_logros.py` y `caja_logros_esc.py` miden la caja de logros.
- **Datos:** `medidas.json` (una fila por medición, con el texto completo y el texto visible), `extra.json`, `caja_logros*.json`, `sorteo.txt` (la semilla y las 6 pantallas al azar) y `errores.json` (vacío).
- **Capturas:** 102 en `caps/`, a 320 y 390, varias de página completa, y los recortes de letra en `caps/gris/`.

## Cómo llegué aquí

- **Supuse:**
  - Que «visible» quiere decir que se puede leer. Por eso resté lo que queda debajo de la barra de pestañas y de la tarjeta del recorrido.
  - Que el texto de los stickers y los «¢» de las monedas son dibujo, igual que el informe con los stickers.
  - La misma persona nueva que el informe: ₡350.000 de deuda, ₡40.000 al mes, ₡500.000 de salario y sin nombre.
- **Pesé más:**
  - Lo que se ve en la captura. Donde el número y la captura no coincidían, ganó la captura.
  - Las pantallas que ella señaló. Las 6 al azar salieron todas hojas cortas (12–45 palabras), que son fáciles de contar bien. Prueban que el contador del medidor es sólido, pero no prueban mucho de las pantallas grandes.
- **Dudas:**
  - «Densidad» depende de cómo se mida. Di dos medidas y ninguna es «la» verdad.
  - El contraste en píxeles lo medí en Chromium, no en un iPhone.
  - No sé qué teléfono usó ella: a 390 y a 320 cambian mucho lo visible y lo que se lee detrás del recorrido.
  - El 733 contra 748 px del selector de idioma puede ser la forma de medir (arriba o centro); no lo investigué más.
- **Sesgos:**
  - Como verificador busqué errores. Es fácil pasar de corregir a pedir precisión de más. Por eso separé lo que cambia la conclusión (secciones 3.2, 3.3 y 3.4) de lo que solo cambia el número (3.5, 3.6 y 3.7).
  - También pudo influir que ya conocía la queja de «desplazarse muchísimo» cuando encontré la caja de logros. La medí con números para no quedarme en la impresión.
