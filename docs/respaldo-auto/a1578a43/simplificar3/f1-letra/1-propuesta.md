# Frente 1 · Letra y contraste: tres variantes para que Homecoming se lea sin esfuerzo

2026-09-30 · medido sobre v7.50 con copias locales de `app/index.html` (el repo no se tocó). Reloj fijo 2026-09-30, ejemplo «Dos caminos distintos», 430×932 (iPhone 17 Pro Max instalado, aprox.) y 320×568, día y noche. Cero errores de consola en las seis corridas.

## 0. En corto

- Hoy, en las 5 pantallas que importan (Hoy, Deudas, Tu plata, Progreso, elegir camino), **el 92 % de las palabras está bajo 16 px y el 66 % es gris**. Es lo que la beta tester vio como «letra pequeña que compite». Wilmer, con vista 20/20, lo vio igual.
- Este frente **no cambia ni una palabra**. Cambia el tamaño y el color de las que ya están. Las 1.386 palabras de las 5 pantallas quedan en 1.386.
- Tres variantes, cada una completa en sí misma:
  - **A · Mínima.** Lo que se lee, a 16 px. El gris queda solo para rótulos y datos secundarios. No toca ningún token. Las pantallas crecen 3–11 %.
  - **B · Tres tamaños.** Una escala nueva: 14 (rótulo), 17 (lectura), 22 (título), más el título de pantalla y el número grande. De 9–10 tamaños por pantalla pasa a 5–7. Crecen 5–18 %.
  - **C · Tres tamaños que siguen al iPhone.** Igual que B, pero 1 rem = el tamaño de letra que la persona eligió en Ajustes del iPhone. Con letra normal se ve idéntica a B; al 150 % y al 200 % la app aguanta sin salirse de la pantalla (medido).
- Ninguna variante alcanza 7:1 (AAA) en el gris de día: el token `--muted` #53596A da 5,49–6,59:1 y no lo toqué. Lo que cambia es **cuánto texto es gris**: de 66 % a 19–21 %. Si Wilmer quiere AAA, hay un cambio de token aparte (sección 6).
- **Todo es CSS.** Ninguna variante mueve el JavaScript ni los textos. A no toca el diseño aprobado; B y C sí (una escala nueva es diseño) y necesitan nota en el spec y aprobación de Wilmer.

Cómo se juzga: **intuitivo primero.** La letra no hace que la persona sepa qué hacer; pero la letra pequeña y gris hace que no lea lo que sí se lo diría. Este frente quita ese estorbo. Lo que dice cada pantalla y en qué orden lo arreglan los otros frentes.

## 1. Qué medí y cómo

- Copias en `copias/base|A|B|C/index.html`: el `index.html` de v7.50 con un bloque de CSS insertado antes de `</style>`. El bloque de cada variante está aparte en `copias/<v>/variante.css`.
- `medir.py` levanta `http.server` en un puerto al azar (50000–59999), carga el ejemplo «Dos caminos distintos», marca el recorrido y los consejos como vistos, y por cada pantalla mide: alto total de la página, palabras por tamaño de letra, palabras en gris (`--muted`), contraste WCAG de cada texto contra su primer fondo opaco, elementos que se salen por la derecha, y palabras visibles al abrir (arriba de la barra de pestañas). Apaga el servidor al terminar.
- Para C simulé el tamaño del sistema con `html{font-size:17px}` (letra normal del iPhone), `25.5px` (150 %) y `34px` (200 %). Chromium no tiene Dynamic Type: **en el iPhone real hay que confirmarlo** (sección 5).
- Las 120 capturas están en `caps/<variante>/<ancho>-<tema>-<pantalla>.png`; las hojas de contacto en `contacto/`; los detalles del álbum y de la lista de deudas en `caps/detalle/`. Los números crudos en `medidas-<variante>.json`.

## 2. Punto de partida (base, v7.50)

Tamaños que usa la app hoy, en px con la base fija de 16 px:

| px | Dónde | Palabras (5 pantallas, 430) |
|---|---|---|
| 11 | «SUGERIDO», «No. 01» del álbum, «¿Qué es?» (11,1) | 35 |
| 12 | rótulos en mayúsculas («TU DEUDA EN HORAS DE TU VIDA»), «PASO 4 DE 4», grupos del álbum, marcas del ahorro, «01» de los pasos, «Cambiar» del recibo | 128 |
| 13 | pistas de los campos, «mín.» y datos bajo los montos, frases del álbum, etiquetas de pestañas, «0 de 4 listos» | 351 |
| 14–14,4 | chips, «Agregar», etiquetas de campos, recibo | 46 |
| 15–15,2 | **todo el texto de lectura**: párrafos, filas, resultados, tarjeta del recorrido, «¿Qué es?», títulos del álbum | 714 |
| 16 | botones, campos, «₡4,222,431 · a ₡5,202 la hora» | 42 |
| 17 | título de cada paso, confirmaciones | 11 |
| 18,4–24 | títulos de tarjeta, de sección, de hoja | 45 |
| 26,4 | logo | 5 |
| 29,6–34,4 | título de pantalla, pregunta del onboarding | 11 |
| 33,6–48 | número grande | 9 |

- Bajo 16 px: **1.274 de 1.386 (92 %)**. Bajo 14 px: 514 (37 %).
- Tamaños distintos por pantalla: Hoy 10, Deudas 9, Tu plata 9, Progreso 9, elegir camino 9.
- Gris (`--muted`): **913 palabras (66 %)**. En elegir camino, 120 de 187 (64 %).
- Contraste del gris de día: 6,21:1 sobre papel, 6,59 sobre tarjeta, 5,67 sobre `--ink-2`, **5,49 sobre la tarjeta celeste** (`--accent-soft`, la de «Lo que sigue» y la del resultado en elegir camino). Pasa AA (4,5), no AAA (7). De noche: 6,86–10,1:1.
- Texto principal (`--text`): 11,1–13,3:1 de día, 9,2–13,6 de noche.
- `html{font-size:16px}`: el ajuste «Tamaño del texto» del iPhone no cambia nada. En la app instalada no hay botón «aA», así que **la persona no tiene ninguna forma de agrandar la letra**.

## 3. Las tres variantes

Las tres comparten una regla: **una frase completa nunca va en gris.** El gris queda para rótulos (los de mayúsculas), datos secundarios de una fila («mín. ₡20,000», «Casa, comida, pasajes»), etiquetas de pestañas apagadas y marcas. Es lo que la evidencia apoya (r1, C6: el gris hace que la persona se eche la culpa) y lo que calza con «competían unos con otros».

### A · Mínima

**Una línea:** lo que se lee sube a 16 px, lo secundario a 14, y el gris se queda solo en rótulos. Ni un token cambia.

| Qué | Antes | Después |
|---|---|---|
| Texto de lectura (`.body`, `.lead`, `.focus-body`, filas, resultados, recorrido, «¿Qué es?» de la hoja, títulos y frases del álbum, etiquetas de campos) | 15 / 15,2 / 14 px | **16 px** |
| Pistas de los campos (`.hint`) | 13 | **16** |
| Datos secundarios (`small` bajo montos, «mín.», meses del hito, «0 de 4 listos») | 13 | **14** |
| Chips, «Agregar», etiquetas de pestañas | 14 / 14 / 13 | 14 / 14 / **14** |
| «¿Qué es?» de elegir camino (`.term-q`) | 11,1 | **16** (hereda) |
| Rótulos en mayúsculas, «01», «PASO 4 DE 4», marcas del ahorro | 12 | 12 (igual) |
| «SUGERIDO», «No. 01» | 11 | 11 (igual) |
| Títulos, botones, campos, número grande, logo | igual | igual |
| Color de frases completas (`.body`, `.lead`, `.focus-body`, `.hint`, descripción de pasos, tarjeta del recorrido, frases del álbum, resultado) | `--muted` | **`--text`** |
| Color de rótulos y datos secundarios | `--muted` | `--muted` (igual) |

Resultado medido (430, día; base → A):

| Pantalla | Alto | Bajo 16 px | Gris | Tamaños distintos | Contraste mín. del gris |
|---|---|---|---|---|---|
| Hoy | 1658 → 1718 (+4 %) | 137 → 29 | 107 → 38 | 10 → 9 | 5,49 → 6,21 |
| Deudas | 1971 → 2095 (+6 %) | 224 → 59 | 189 → 67 | 9 → 7 | 6,21 |
| Tu plata | 2309 → 2465 (+7 %) | 237 → 66 | 193 → 66 | 9 → 7 | 6,21 |
| Progreso | 2814 → 2886 (+3 %) | 509 → 162 | 304 → 115 | 9 → 9 | 5,67 → 6,21 |
| Elegir camino | 1181 → 1314 (+11 %) | 167 → 8 | 120 → 11 | 9 → 6 | 6,21 |

A 320 las pantallas crecen +4 % (Hoy), +9 % (Deudas), +6 % (Tu plata), +10 % (Progreso), +4 % (elegir camino). Total: bajo 16 px pasa de 92 % a **23 %** (lo que queda son rótulos de 12–14 px); gris de 66 % a **21 %**. Palabras visibles al abrir: iguales que hoy (Hoy 71/34 a 430/320), salvo Progreso a 320 (14 en vez de 30: el dibujo del tarrito empuja el texto).

- **Solo CSS:** 5 reglas, 0 tokens, 0 textos. Lo puedo escribir en un commit.
- **¿Mueve el diseño?** No los tokens ni la jerarquía de títulos. Sí cambia el peso visual: las pantallas se ven más «negras» porque las frases dejan de ser grises. Es una decisión de Wilmer aunque no toque tokens.
- **Lo que no arregla:** siguen 9 tamaños por pantalla; los rótulos de 12 px y los «No. 01» de 11 px siguen bajo lo que r1 pide (R2: nada bajo 14). En el álbum, título y frase se distinguen solo por el peso (antes también por el color).
- **Necesita:** aprobación de Wilmer; una línea en el spec («texto de lectura: 16 px, nunca gris»). No cambia el spec de diseño.

Maquetas: `copias/A/index.html` (con `variante.css`), capturas `caps/A/`.

### B · Tres tamaños

**Una línea:** una escala nueva de tres tamaños para todo el texto: rótulo 14, lectura 17, título 22. El título de pantalla (34) y el número grande (34–48) quedan como excepciones fijas.

| Qué | Antes | Después |
|---|---|---|
| **Lectura** (párrafos, filas, resultados, recorrido, botones, campos, etiquetas de campos, chips, «Agregar», títulos y frases del álbum, confirmaciones, «Cambiar mi pago», «₡4,222,431 · a ₡5,202 la hora») | 13–17 (siete tamaños) | **17 px** (`--t-lectura: 1.0625rem`) |
| **Rótulo** (mayúsculas, «PASO 4 DE 4», «01», `small` bajo montos, meses del hito, «0 de 4 listos», etiquetas de pestañas, «SUGERIDO», «No. 01», «Cambiar» del recibo, grupos del álbum, marcas del ahorro) | 11–13 (cuatro tamaños) | **14 px** (`--t-rotulo: .875rem`) |
| **Título** (de tarjeta, de sección, de hoja, del recorrido, de cada camino) | 18,4 / 20,8 / 21,6 / 24 | **22 px** (`--t-titulo: 1.375rem`) |
| Título de pantalla (`h1`) | 34,4 | 34,4 (igual) |
| Número grande (`.big`) | 33,6–48 | igual |
| Logo | 26,4 | igual |
| Pregunta del onboarding (`.onb-q`) | 29,6 | igual (fuera de estas 5 pantallas) |
| Color | como A: gris solo en rótulos | igual que A, más `.money` y los chips apagados pasan a `--text` |

Resultado medido (430, día; base → B):

| Pantalla | Alto | Bajo 16 px | Gris | Tamaños distintos | Contraste mín. del gris |
|---|---|---|---|---|---|
| Hoy | 1658 → 1781 (+7 %) | 137 → 29 | 107 → 32 | 10 → 7 | 5,49 → 6,21 |
| Deudas | 1971 → 2180 (+11 %) | 224 → 47 | 189 → 49 | 9 → 6 | 6,21 |
| Tu plata | 2309 → 2538 (+10 %) | 237 → 61 | 193 → 59 | 9 → 6 | 6,21 |
| Progreso | 2814 → 2955 (+5 %) | 509 → 162 | 304 → 115 | 9 → 6 | 5,67 → 6,21 |
| Elegir camino | 1181 → 1389 (+18 %) | 167 → 8 | 120 → 11 | 9 → 5 | 6,21 |

A 320: +14 % (Hoy), +14 % (Deudas), +13 % (Tu plata), +16 % (Progreso), +12 % (elegir camino). Bajo 16 px: 92 % → **22 %** (todo lo que queda es rótulo de 14 px; **nada bajo 14**). Gris: 66 % → **19 %**. Los 5–7 tamaños que quedan por pantalla son: 14, 17, 22, el logo (26,4), el título (34,4) y el número grande.

- **Solo CSS:** 3 variables nuevas más 5 reglas. 0 textos, 0 JavaScript.
- **¿Mueve el diseño? Sí.** Es una escala tipográfica nueva. Los tokens de color no cambian, pero los tamaños son parte del diseño aprobado. **Cambio de diseño que aprueba Wilmer**, con nota en el spec.
- **Consecuencia visible que hay que decidir:** a 320, los rótulos de las tarjetas que llevan dibujo se parten en dos líneas («DEBÉS EN / TOTAL», «LO QUE TE / QUEDA»), porque el rótulo de 14 px en mayúsculas con espaciado no cabe al lado del dibujo de 96 px. Ver `caps/B/320-light-deudas.png`. Opciones: (1) dejarlo así; (2) esos rótulos en 12 px como hoy (rompe la regla de tres tamaños solo ahí); (3) bajar el dibujo de 96 a 80 px en esas tarjetas. A 430 no pasa.
- **Lo que no arregla:** la app sigue sin seguir el tamaño del iPhone. Y las pantallas crecen más que con A: elegir camino sube 18 % a 430.
- **Necesita:** spec (sección de diseño: escala de 3 tamaños) y aprobación.

Maquetas: `copias/B/index.html`, capturas `caps/B/`.

### C · Tres tamaños que siguen al iPhone

**Una línea:** la escala de B, pero medida sobre el tamaño de letra que la persona eligió en el iPhone (Dynamic Type). Con letra normal se ve igual que B; si la persona agranda la letra, la app agranda con ella y no se sale de la pantalla hasta el 200 %.

Cómo: `html{font-size:100%}` y `html{font:-apple-system-body}` (Safari lo entiende; los demás lo ignoran). Los tres tamaños quedan en rem sobre esa base: lectura 1 rem, rótulo 0,8235 rem, título 1,2941 rem. Con la base de 17 px del iPhone son 17 / 14 / 22, idéntico a B. Además:

| Qué | Por qué |
|---|---|
| Logo fijo en 26 px | Es marca, no lectura. Apple tampoco agranda el nombre de la app. |
| Etiquetas de las pestañas: 14 px, tope 15 | Con letra al 200 % «Progreso» a 28 px se salía; Apple deja las etiquetas de la barra casi fijas y ofrece otra cosa (vista grande al mantener pulsado), que no propongo aquí. |
| Número grande: `min(clamp(2rem,5vw,2.8rem), max(10vw,1.15rem))` | Un número nunca se parte (v7.25). Al 200 % a 320 px, «₡4,222,431» a 68 px no cabe; con el tope queda en 39 px, siempre más grande que la lectura. |
| Filas de dos campos: `repeat(auto-fit, minmax(8rem,1fr))` | Al 150 % y 200 % se apilan en vez de salirse. Con letra normal son dos columnas, igual que hoy. |
| Botones de «Lo que sigue»: `max-width:100%` y el margen entre ellos pasa al de la izquierda | Al 200 % «Me cayó plata extra» se salía 10 px. |
| Filas con monto (`.brk-row`, `.wz-row`, `.runway`, `.step`, `.row-btn`, `.ms`): `flex-wrap`, y los montos pueden partirse en dos renglones (`overflow-wrap:anywhere`) | Al 200 % los montos empujaban el texto fuera de la pantalla. Con letra normal no cambia nada. |
| Álbum: `.ach-t{overflow-wrap:anywhere}` | Al 200 % «Terminaste» quedaba cortado dentro de la caja. |
| Marcas del ahorro (`.fundmarks span`): pueden partirse | Al 200 % a 320 px, «3 meses» se salía 20 px. Fue el último desborde que quedó tras la primera corrida. |

Resultado medido (430 día; base → C):

| Letra del sistema | Pantalla | Alto 430 (base → C) | Alto 320 (base → C) | Bajo 16 px | Se sale (430 / 320) |
|---|---|---|---|---|---|
| Normal (17 px) | Hoy | 1658 → 1783 (+8 %) | 2013 → 2290 (+14 %) | 29 | 0 / 0 |
| | Deudas | +11 % | +14 % | 47 | 0 / 0 |
| | Tu plata | +10 % | +13 % | 61 | 0 / 0 |
| | Progreso | +5 % | +16 % | 162 | 0 / 0 |
| | Elegir camino | +18 % | +12 % | 8 | 0 / 0 |
| 150 % (25,5 px) | Hoy | 2828 (+71 %) | 3498 (+74 %) | 5 | 0 / 0 |
| | Deudas | 3478 (+76 %) | 5202 (+118 %) | 5 | 0 / 0 |
| | Tu plata | 3844 (+66 %) | 5317 (+95 %) | 5 | 0 / 0 |
| | Progreso | 3957 (+41 %) | 5256 (+83 %) | 5 | 0 / 0 |
| | Elegir camino | 2148 (+82 %) | 3030 (+109 %) | 0 | 0 / 0 |
| 200 % (34 px) | Hoy | 5638 (+240 %) | 5719 (+184 %) | 5 | 0 / 0 |
| | Deudas | 5432 (+176 %) | 11753 (+393 %) | 5 | 0 / 0 |
| | Tu plata | 5702 (+147 %) | 9657 (+255 %) | 5 | 0 / 0 |
| | Progreso | 5270 (+87 %) | 9480 (+230 %) | 5 | 0 / 0 |
| | Elegir camino | 3575 (+203 %) | 4756 (+228 %) | 0 | 0 / 0 |

Las 5 palabras bajo 16 px al 150 % y 200 % son las etiquetas de las pestañas (tope de 15 px). Palabras visibles al abrir a 430: con letra normal, Hoy 71; al 150 %, 43; al 200 %, 30. A 320 y 200 %, Deudas mide 11.753 px de alto: 20 pantallas. Es el costo de la letra grande: más desplazamiento, como en cualquier app de Apple con letra grande.

- **Solo CSS:** todo lo de B más 9 reglas de resistencia. 0 textos, 0 JavaScript.
- **¿Mueve el diseño? Sí**, igual que B, y además una decisión nueva: **la app deja de tener un tamaño único.** Wilmer va a ver la app distinta en su iPhone que en el de la tester si ella tiene la letra en «Grande».
- **Lo que no pude medir:** que Safari aplique de verdad `font:-apple-system-body` dentro de la app instalada. Es la técnica documentada por Apple y WebKit, pero solo se confirma en el iPhone: Ajustes → Pantalla y brillo → Tamaño del texto, mover, volver a la app. Si no funciona, C se comporta exactamente como B (base 16 en vez de 17: todo un 6 % más pequeño que B).
- **Arriba del 200 %** (los tamaños de Accesibilidad del iPhone llegan a ~310 %) la app se va a salir por los lados. No se puede poner un tope desde CSS sin pasar todos los tamaños a `em`. WCAG pide 200 %; Apple «idealmente» más. Lo dejo dicho.
- **Necesita:** spec (escala + «la app sigue el tamaño del sistema») y aprobación; prueba en el iPhone de Wilmer con letra normal, «Grande» y la más grande de las normales.

Maquetas: `copias/C/index.html`, capturas `caps/C-17/`, `caps/C-25.5/`, `caps/C-34/`.

## 4. Las tres, lado a lado

| | Base | A · Mínima | B · Tres tamaños | C · Siguen al iPhone |
|---|---|---|---|---|
| Palabras bajo 16 px (5 pantallas) | 92 % | 23 % | 22 % | 22 % con letra normal; 1 % al 150 % |
| Palabras bajo 14 px | 37 % | 12 % (rótulos de 12, «No. 01» de 11) | **0 %** | 0 % |
| Palabras en gris | 66 % | 21 % | 19 % | 19 % |
| Tamaños por pantalla | 9–10 | 6–9 | 5–7 | 5 (con letra normal) |
| Contraste del gris, día | 5,49–6,59 | igual (token intacto) | igual | igual |
| Alto de Hoy, 430 / 320 | 1658 / 2013 | +4 % / +4 % | +7 % / +14 % | +8 % / +14 %; al 150 % +71 % / +132 % |
| Alto de elegir camino, 430 / 320 | 1181 / 1450 | +11 % / +4 % | +18 % / +12 % | +18 % / +12 % |
| Sigue el tamaño del iPhone | No | No | No | **Sí** (por confirmar en iPhone) |
| Toca tokens | — | No | No (tamaños sí) | No (tamaños sí) |
| Toca textos o JS | — | No | No | No |
| Mueve el diseño aprobado | — | Solo el peso visual | **Sí** (escala) | **Sí** (escala + tamaño variable) |
| Rótulos con dibujo a 320 | una línea | una línea | se parten en dos | se parten en dos |
| Palabras antes → después | 1.386 | 1.386 | 1.386 | 1.386 |
| Necesita spec + aprobación | — | Aprobación (spec: una línea) | Sí | Sí |

Capturas para comparar de un vistazo: `contacto/430-light.png`, `contacto/430-dark.png`, `contacto/320-light.png`, `contacto/320-dark.png` (una fila por variante, una columna por pantalla) y `contacto/detalle-*.png` (álbum y lista de deudas, con C al 150 % y al 200 %).

## 5. Qué es solo CSS y qué mueve el diseño

**Solo CSS, sin decisión de diseño** (entra en cualquiera de las tres):
- `.term-q{font-size:inherit}`: el «¿Qué es?» de elegir camino deja de ser el texto más pequeño de la pantalla (11,1 px).
- Frases completas en `--text` y no en `--muted`.
- `.ach-t span{line-height:1.5}`: r1 (R4) encontró 133 palabras con interlineado 1,4 en Progreso.

**CSS que es decisión de diseño** (Wilmer):
- Cualquier tamaño nuevo (A: 16 para lectura; B y C: 14/17/22).
- Que la app siga el tamaño del sistema (C).
- El logo fijo en px y el tope de las etiquetas de pestañas (C).
- Los rótulos que se parten a 320 (B y C).

**Fuera de este frente, pero lo vi:**
- Los textos dentro del anillo de «Debés en total» están en px dentro del SVG (10, 11 y 12–16 px) y no siguen ninguna escala. Son 3 elementos; se pueden subir a 12/13 sin tocar el dibujo.
- Los «¢» de las monedas del tarrito son arte (regla 8): el medidor los marca como 14 px con contraste 1,1:1 porque no ve la moneda debajo. Ignorar.
- El ícono de Tu plata («medusa o campana») es interfaz, no arte: se puede proponer otro SVG simple. Va en otro frente.

## 6. El contraste, aparte

Ninguna variante cambia `--muted`. Con el gris solo en rótulos, lo que queda gris es corto y en mayúsculas o al lado de un número, donde AA (4,5:1) alcanza según Apple y WCAG. Pero r1 (R3) pide 7:1 para texto de lectura con vista de persona mayor. Si Wilmer quiere AAA también en los rótulos, es un cambio de token de día (de noche ya se cumple salvo sobre el celeste oscuro, 6,86):

| `--muted` de día | papel | tarjeta | `--ink-2` | celeste |
|---|---|---|---|---|
| #53596A (hoy) | 6,21 | 6,59 | 5,67 | 5,49 |
| #4A5061 | 7,14 | 7,58 | 6,53 | 6,31 |
| #464C5C | 7,62 | 8,09 | 6,96 | 6,73 |
| #434958 | 8,00 | 8,49 | 7,31 | **7,07** |

#434958 es el primero que pasa 7:1 sobre los cuatro fondos. De noche, #D8DBE4 en vez de #CFD2DC sube el celeste oscuro de 6,86 a 7,49. **Cambio de diseño que aprueba Wilmer**; no lo metí en ninguna variante porque el spec dice que los tokens no se cambian sin aprobación y las variantes tienen que poder juzgarse sin eso.

## 7. Qué necesita spec y qué necesita decisión

1. **Elegir A, B o C** (o A ahora y C después: A no estorba a C, porque C reescribe las mismas reglas).
2. **Si B o C:** qué hacer con los rótulos de las tarjetas con dibujo a 320 (una línea de 12 px, dos líneas de 14, o dibujo más pequeño).
3. **Si C:** probar en su iPhone que la letra sigue al sistema; decidir si se acepta que arriba del 200 % la app se salga por los lados.
4. **Token del gris** (sección 6): sí o no, aparte de la variante.
5. **Spec antes que código** (regla 1): una nota nueva en la sección de diseño («Letra»: tamaños, quién va en gris, y si sigue al sistema). Después: subir el caché (`homecoming-v7.51`), correr las pruebas de desbordes (`botonestest`, `margenestest`, `v710`, `campostest`), porque cualquier tamaño nuevo puede mover un botón a 320.

Lo que no propongo aquí: cambiar palabras, quitar texto, mover tarjetas, cambiar íconos. Eso es de los otros frentes.

## Archivos

| Qué | Dónde |
|---|---|
| Este informe | `1-propuesta.md` |
| Arma las copias | `armar.py` (el CSS de cada variante está adentro y también en `copias/<v>/variante.css`) |
| Mide | `medir.py`, `resumen.py`, `contacto.py`, `detalle.py` |
| Medidas crudas | `medidas-base.json`, `medidas-A.json`, `medidas-B.json`, `medidas-C-17.json`, `medidas-C-25.5.json`, `medidas-C-34.json` |
| Capturas | `caps/<variante>/` (5 pantallas × 2 anchos × 2 temas), `caps/detalle/`, `contacto/` |
| Registro de las corridas | `corrida3.log` (base, A, B), `corrida4.log` (C con letra normal y 150 %), `corrida5.log` (C al 200 %, corrida final sin desbordes) |

## Cómo llegué aquí

- **Supuse** que el iPhone 17 Pro Max instalado mide 430 px de ancho CSS con unos 932 de alto útil; que la letra normal del iPhone es 17 px (Apple HIG); y que «texto de lectura» es cualquier frase, aunque sea corta, y «rótulo» lo que va en mayúsculas o pegado a un número. Esa línea la tracé yo; se puede mover.
- **Pesé más** lo medido en píxeles (alto, tamaños, gris, desbordes) que lo que se ve bonito en la captura. Y pesé más la evidencia de visión (r1: tamaño crítico, contraste por edad) que las guías de estilo, porque la visión no depende del idioma ni del país.
- **Dudas:**
  - Chromium no es Safari: la letra del sistema es otra (Liberation Sans en vez de SF), así que los altos en el iPhone van a diferir unos puntos porcentuales. Y Dynamic Type no se puede probar aquí.
  - El medidor cuenta contraste contra el primer fondo con color; no ve imágenes debajo (por eso marca los «¢» del tarrito).
  - Las 5 pantallas no son toda la app: no medí hojas, Ajustes ni Armá tu plan pasos 1–3. Las reglas de CSS son globales y les aplican, pero no las vi con estos ojos. Antes de un commit habría que correr `botonestest` y `margenestest` sobre la variante elegida.
  - «B alarga elegir camino 18 %» suena mal, pero esa pantalla la va a recortar otro frente; el porcentaje sobre el texto nuevo será distinto.
- **Sesgos:** yo escribí parte de este CSS, y me tienta pensar que con solo agrandar se arregla. No: la tester no entendió «mínimos» ni el recorrido, y eso no lo cambia ningún tamaño. También me tienta recomendar C porque es «lo correcto» técnicamente; por eso puse la fila de costos (tamaño variable, tope del 200 %, prueba en iPhone pendiente) en la tabla, para que Wilmer decida con todo a la vista.
