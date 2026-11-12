# Frente 1 · Letra y contraste · Crítica: qué se pierde con cada variante

2026-09-30 · Leí la propuesta (`1-propuesta.md`), las dos pruebas (`2-p-mayor.md`, `2-p-hija.md`), la sesión con la tester, el LEEME y los informes m1, m4, r1, r4 y r6. Revisé el CSS de las tres variantes contra el de v7.50 y el spec. Y medí lo que la propuesta no midió, con copias del proponente, Chromium, reloj fijo 2026-09-30, cero errores de consola: 8 deudas con nombres largos (r6 §2.6), dos años de uso (r6 §2.5), inglés (regla 7), paso 1 de Armá tu plan, la hoja de una deuda y la clave de rescate. Scripts, medidas y capturas en `../f1-critica/` (`medir_critica.py`, `medir_wiz.py`, `medidas-*.json`, `caps/`).

## 0. En corto

- **La propuesta es honesta y el trabajo está bien hecho.** No cambia textos ni JavaScript, no toca tokens, y dice desde el principio que la letra no arregla «mínimos», «plan» ni el recorrido. Eso lo confirmo: ninguna variante hace la app más intuitiva; quitan un estorbo para leer lo que ya no se entiende.
- **De lo que le pasó a la tester, este frente resuelve un punto de ocho** (el 6: letra pequeña que compite) **y empeora un poco otro** (el 8: Progreso larguísimo). Lo demás (idioma, preguntas, recorrido, desplazamiento, cajas, elegir camino) no es de aquí.
- **A no pierde casi nada.** Lo único que le reprocho: deja «¿Qué es?» y el botón no elegido en gris (parecen apagados), y las pantallas de quien tiene muchas deudas crecen más de lo que dice la propuesta (+14 % en Hoy a 320 con 8 deudas, no +4 %).
- **B pierde tres cosas medibles:** «Cambiar mi pago / ¿Y si…?» se rompe a 430 en español (hoy no); Progreso con dos años de uso crece 22 % a 320; y la clave de rescate se achica de 19 a 17 px. Más lo que ya dijo: escala nueva (spec §6) y rótulos partidos a 320.
- **C, tal como está escrita, rompe una regla del spec con letra normal:** a 320 px y 17 px de base, las filas de dos campos («Saldo actual | Tasa anual») se apilan en una columna, en el paso 1 y en la hoja de la deuda. La propuesta dice «con letra normal son dos columnas, igual que hoy»: no a 320. Se arregla con un número (8 rem → 7,5 rem), pero hay que arreglarlo. Y sigue sin poder confirmarse fuera del iPhone.
- **Matemática (regla 10):** ninguna variante toca una cuenta. Solo CSS, lo verifiqué línea por línea. Cero riesgo ahí.
- **Regla 7:** ninguna variante toca el diccionario ni arma frases. Pero nadie midió en inglés: lo hice, y los botones largos ya se parten hoy en inglés a 430; B no lo empeora, tampoco lo arregla.

## 1. Lo que ninguna variante pierde (para ser justo)

| Qué | A | B | C |
|---|---|---|---|
| Matemática (regla 10) | intacta | intacta | intacta |
| Textos ES/EN (regla 7) | intactos | intactos | intactos |
| `esc()` (regla 6), lookbehind (regla 5) | no aplica | no aplica | no aplica |
| Tokens de color (CLAUDE.md, spec §6) | intactos | intactos | intactos |
| Arte (regla 8) | no lo toca | no lo toca | no lo toca |
| Número grande partido (v7.25) | no | no | no con letra normal ni al 150 % ni al 200 % en Deudas y en la hoja de deuda (medido); el CSS lo permite en `.brk-row` y `.wz-row`, no lo vi ocurrir |
| Desbordes por la derecha | 0 | 0 | 0 (1 px en un chip a 320 y 200 %) |
| Errores de consola | 0 | 0 | 0 |
| Estados sin deudas y todo pagado (r6 §2.7) | dicen lo mismo, más grande | igual | igual |

Sin deudas y todo pagado no cambian con la letra: los textos contradictorios que r6 encontró («Orden de ataque» con 0 deudas, «Revisá una tasa» con ₡0) siguen ahí, ahora más legibles. No es pérdida; tampoco es ganancia.

## 2. Variante A · Mínima

**Qué se pierde: poco.** Es la más segura de las tres.

| Pérdida | Cuánto | Evidencia |
|---|---|---|
| **«¿Qué es?» sigue gris.** Sube de 11 a 16 px, pero `.term-q` conserva `color:var(--muted)`: es la puerta a la única explicación de bola de nieve y avalancha, y sigue viéndose apagada. Las dos personas simuladas dijeron que no lo tocan. | Media | `medidas-critica.json`: `termQ.color = rgb(83,89,106)` en A, B y C. Es un olvido de la propuesta (r4, hallazgo 7: «para una persona de 60 con anteojos, eso casi no existe»). Arreglo: una línea más (`.term-q{color:var(--accent)}` o heredar del `.term-w`). |
| **El botón no elegido de «Orden de ataque» queda gris** (`.seg button` no se toca en A). Parece apagado. | Baja–media | `p-mayor`, sección 2. B y C sí lo ponen en `--text`. |
| **Crece más de lo que dice la propuesta cuando hay muchas deudas.** Con 3 deudas Hoy sube 4 %; con 8 deudas y nombres largos (r6) sube 14 % a 320 (3.595 → 4.092 px, de 6,3 a 7,2 pantallas) y 7 % a 430. Deudas: +12 % a 320. | Media para el perfil de la hija (8–10 minicuotas) | `medidas-critica.json`, caso `ocho`. |
| **Progreso con dos años de uso:** +8 % a 320 (5.671 → 6.129 px; 10,8 pantallas), +3 % a 430. La tester ya dijo que Progreso era «demasiado». | Baja | caso `dosanios`. |
| **Armá tu plan, paso 1, con 8 deudas anotadas:** +7 % a 320; «Ya anoté todas» baja de y = 1.499 a 1.625 (2,9 pantallas de 568). Las «muchas cajas» de la tester se ven un poco más grandes y un poco más lejos del botón. | Baja | `medidas-wiz.json`. |
| **Las pistas (`.hint`) pasan de 13 px gris a 16 px negro**, igual que la etiqueta (16, peso 550). Dentro del formulario ya no se distingue «qué es el campo» de «la ayuda». A cambio, la única explicación de «mínimo» (r4 §3.3) por fin se lee. | Neutra: pierde jerarquía, gana comprensión | CSS de A, línea 1. |
| **Sigue sin cumplir R2 de r1** (nada bajo 14 px): rótulos de 12 y «No. 01» de 11 quedan. | Baja | La propuesta lo dice. |

**Diseño (spec §6):** A no cambia tokens ni la jerarquía de títulos. Pero §6 dice «cualquier otro cambio visual se propone en este documento y se aprueba antes de tocar CSS», así que igual necesita la línea en el spec que la propuesta pide. No contradice nada.

**¿Resuelve lo de la tester?** El punto 6 (letra que compite), sí: el gris baja de 66 % a 21 % y lo que se lee sube a 16. Nada más.

**Riesgo: bajo.** Se puede hacer mañana con una línea en el spec, si Wilmer acepta que la app se vea «más negra».

## 3. Variante B · Tres tamaños

**Qué se pierde: tres cosas medibles que la propuesta no lista, más las dos que sí lista.**

| Pérdida | Cuánto | Evidencia |
|---|---|---|
| **«Cambiar mi pago» y «¿Y si…?» se parten en dos renglones a 430 px, en español.** Hoy no pasa (base y A: una línea). Lo vieron las dos personas simuladas; la propuesta no lo menciona. Es el botón para cambiar el plan, en la pantalla donde la tester se trabó. | **Media–alta**: `botonestest` (v7.47) exige que «los iguales en columna calzan»; dos botones vecinos con distinto alto se ven rotos. | `medidas-critica.json`: `B|430|*|deudas → btn2 ['Cambiar mi pago ×2', '¿Y si…? ×2']` en los tres estados (ejemplo, 8 deudas, dos años). Captura del proponente `p-mayor/caps/B-430-light-deudas-lista.png`. |
| **Progreso con dos años de uso crece 22 % a 320** (5.671 → 6.891 px: 12,1 pantallas) y 6 % a 430. La tester ya se perdió en Progreso el primer día (punto 8). | Media | caso `dosanios`. |
| **Con 8 deudas, Hoy crece 30 % a 320** (3.595 → 4.659 px: 8,2 pantallas) y 13 % a 430. Deudas +20 % a 320. La propuesta dice +14 %/+7 % porque midió con 3 deudas: el crecimiento va con el número de filas, y el perfil que Wilmer quiere (la hija) tiene 8–10. | Media | caso `ocho`. |
| **La clave de rescate se achica de 19 a 17 px** (`.sync-key` cae en la lista de «lectura»). Son 32 letras y números que la persona tiene que copiar bien una vez; es lo único que no debería bajar de tamaño. | Baja, pero es una regresión clara | `syncKeyFs: 19 → 17`. Arreglo: sacar `.sync-key` de la regla. |
| **El número de la cajita del álbum baja de 19,2 a 17 px** (`.ach-slot`). | Muy baja | `achSlotFs`. |
| **«₡4,222,431 · a ₡5,202 la hora» (`.money`) pasa de gris a negro.** Es la línea que va debajo del número grande. r4 mide 11 cifras compitiendo en Hoy y pide una cosa grande por pantalla; B le quita el gris a la cifra secundaria y la pone a competir con el número grande. Va en contra de lo que quiere el frente «una cosa grande». | Media, y se cruza con otro frente | CSS de B, última línea de color. |
| **«¿Qué es?» sigue gris** (igual que A). | Media | `termQ.color`. |
| **Rótulos partidos a 320** («DEBÉS EN / TOTAL»). | Baja: se entiende; feo | La propuesta lo dice y da 3 opciones. |
| **Los chips pasan de 14 a 17 px y los botones de 16 a 17.** Spec §6 conserva «los chips de 10 px, los botones de 13 px» (eso es el radio, no la letra), así que no contradice la letra del spec, pero cambia cómo se ven. | Baja | CSS de B. |
| **De noche** (r6 §2.8): la distancia entre texto principal y gris ya era corta (1,3–1,5×). Con las frases en `--text`, la jerarquía de noche depende solo del tamaño. En B eso funciona (14/17/22 se distinguen); en A menos (16 contra 14). | Neutra | r6 §2.8 y capturas `caps/B/*-dark-*`. |

**Diseño (spec §6):** «el lenguaje visual de v6.15 se conserva tal cual… v7 cambia el esqueleto, no la piel». Una escala tipográfica nueva es piel. La propuesta lo reconoce: cambio de diseño que aprueba Wilmer, con nota en el spec. Correcto; no hay forma de meter B sin esa aprobación.

**Regla 7:** B no toca textos. Pero el inglés es más largo y nadie lo midió: lo medí. «Change my payment / What if…?» **ya se parten hoy a 430 en base**. B no lo empeora; tampoco lo arregla. Cualquier arreglo del botón en español debe medirse en inglés también, o el ES pasa `botonestest` y el EN no.

**Comprensión (r4):** B no esconde nada, así que no cae en «esconder lo que casi todos necesitan». Al revés: los datos de cada deuda («mín. ₡80,000 · 19 % · día 22») pasan de 13 a 14 px y las dos personas dijeron que por fin los leen. Lo que no cambia: siguen siendo tres datos pegados sin nombre.

**¿Resuelve lo de la tester?** Punto 6, sí, y mejor que A (un solo tamaño pequeño, «La más cara primero» en negro). Punto 8 (Progreso), lo empeora 22 % a 320 con dos años de uso. Lo demás, no.

**Riesgo: medio.** Necesita spec y aprobación, arreglar el botón a 430 (o ponerlos en columna), sacar `.sync-key` de la regla, decidir `.money`, y correr `botonestest`, `margenestest`, `v710` y `campostest` en ES y EN.

## 4. Variante C · Tres tamaños que siguen al iPhone

**Qué se pierde: todo lo de B, más una regla del spec rota con letra normal, más una promesa que no se puede comprobar aquí.**

| Pérdida | Cuánto | Evidencia |
|---|---|---|
| **Las filas de dos campos se apilan a 320 px con letra normal.** `.two{grid-template-columns:repeat(auto-fit,minmax(min(100%,8rem),1fr))}`: con 1 rem = 17 px, 8 rem = 136 px; dos columnas más 12 px de separación piden 284 px, y a 320 hay 274–280. Resultado: una sola columna en el paso 1 de Armá tu plan (las 3 filas) y en la hoja de la deuda (las 2 filas). Con 16 px (si `-apple-system-body` no funciona) siguen siendo dos. La propuesta dice «con letra normal son dos columnas, igual que hoy»: es cierto a 430 y falso a 320. | **Alta** frente al spec: v7.49 y CLAUDE.md piden «filas de dos campos alineadas abajo, nada fuera de pantalla a 390, 360 y 320 px»; `margenestest` mide «filas de dos campos parejas». | `medidas-wiz.json`: `C-17|320|wiz1 → twoCols [{cols:1},{cols:1},{cols:1}]`, `C-17|320|hojaDeuda → cols 1`; `C-16` da 2. Captura `../f1-critica/caps/C-17-320-hojadeuda.png` (Saldo actual y Tasa anual uno debajo del otro). Arreglo: 7,5 rem o menos, y volver a medir a 320, 360 y 375. |
| **Armá tu plan, paso 1, con 8 deudas a 320:** +15 % (1.696 → 1.953 px) por el apilado; «Ya anoté todas» baja a y = 1.755 (3,1 pantallas). | Media | `medidas-wiz.json`. |
| **No se puede verificar sin el iPhone.** Si `font:-apple-system-body` no aplica en la app instalada, C es B al 94 % (base 16). La propuesta lo dice; lo repito porque es la razón de ser de C y hoy es una hipótesis. | Alta como incertidumbre, no como daño | Propuesta §3 C. |
| **La app deja de tener un tamaño único.** Todas las pruebas Playwright (botonestest, margenestest, v710, campostest) miden a 16 px; con C, lo que pasa en el teléfono de una persona con letra «Grande» no lo mide ninguna prueba del repo. Habría que agregar corridas a 20 y 25,5 px o aceptar que esa parte no está probada. | Media: costo permanente de mantenimiento | CLAUDE.md, sección Pruebas. |
| **Al 150 % y 200 % los botones y el selector se parten:** «La más pequeña primero ×2 / La más cara primero ×2» a 320 y 150 %; «Change my payment ×3» a 430 y 150 %. Nada se sale, pero no calzan entre sí. | Baja (es letra grande, la persona la eligió) | `medidas-critica.json`, `C-25.5`. |
| **El CSS permite partir un monto en dos renglones** (`.brk-row strong,.wz-row strong{white-space:normal;overflow-wrap:anywhere}`). No lo vi ocurrir en Deudas ni en la hoja de deuda al 100, 150 ni 200 %; pero la regla contradice el principio de v7.25 («un número no se parte»), y una cifra partida («₡4,222, / 431») rompe la confianza en el número. | Media como riesgo, baja como hecho medido | Spec, nota v7.25 (línea 171). Arreglo: `white-space:nowrap` con `flex-wrap` (el monto baja entero a la línea siguiente, no se corta). |
| **Progreso con dos años al 150 % a 320: 12.540 px, 22 pantallas.** Con 200 %, Deudas con 8 deudas a 320: 26.344 px, 46 pantallas. Es lo que pasa en cualquier app con letra grande, pero la tester no sabía que la pantalla seguía. C sin la señal de «sigue abajo» del frente de primer uso la esconde más. | Media, condicionada a otro frente | casos `dosanios` y `ocho` con `C-25.5` y `C-34`; `p-mayor` §4. |
| **Arriba del 200 % no hay tope** (los tamaños de accesibilidad llegan a ~310 %). | Baja: la propuesta lo dice | Propuesta §3 C. |

Lo que C **no** pierde frente a B: con letra normal a 430, C y B miden lo mismo (1–3 px de diferencia). Todo lo de B aplica a C.

**Diseño (spec §6):** lo mismo que B, más una decisión que el spec no contempla en ningún lado: que el tamaño lo ponga el sistema. Es una nota nueva, no un ajuste.

**¿Resuelve lo de la tester?** Con letra normal, exactamente lo que B. Si ella tiene la letra grande en el iPhone, es la única que le sirve de verdad; pero nadie le preguntó (lo dice `p-mayor` en «Cómo llegué aquí»), así que hoy es una apuesta sin dato.

**Riesgo: alto**, no porque la idea sea mala (es la correcta a largo plazo) sino porque tal como está escrita rompe una regla del spec a 320 con letra normal, depende de una prueba que solo Wilmer puede hacer, y deja sin cobertura las pruebas del repo. Con esas tres cosas resueltas, C baja a medio.

## 5. Las tres, en una tabla

| | A | B | C |
|---|---|---|---|
| Matemática, textos, tokens, arte | intactos | intactos | intactos |
| Spec: qué contradice | nada (pide una línea) | §6 «la piel se conserva» → cambio aprobado | §6 + v7.49 (dos campos a 320) + v7.25 (montos, en potencia) |
| Botones que hoy no se parten y con la variante sí (ES, 430) | ninguno | «Cambiar mi pago», «¿Y si…?» | los mismos |
| Hoy con 8 deudas, 320 (pantallas de 568) | 6,3 → 7,2 | 6,3 → 8,2 | 8,2 (17 px) |
| Progreso, dos años, 320 | 10,0 → 10,8 | 10,0 → 12,1 | 12,1; al 150 %, 22 |
| Clave de rescate | 19 px | 17 px | 17 px |
| «¿Qué es?» | gris, 16 | gris, 17 | gris, 17 |
| Botón no elegido de «Orden de ataque» | gris | negro | negro |
| Se puede comprobar en Chromium | sí | sí | no (lo central) |
| Pruebas del repo la cubren | sí | sí, tras arreglos | solo a 16 px |
| Riesgo | bajo | medio | alto (medio con tres arreglos) |

## 6. Lo que le pediría al proponente antes de que Wilmer decida

1. **En A, B y C:** `.term-q` en `--accent` (o heredar del `.term-w`), para que «¿Qué es?» no parezca apagado. Es una línea y ninguna persona simulada lo toca gris.
2. **En B y C:** sacar `.sync-key` de la lista de «lectura». Y decidir `.money`: si el frente «una cosa grande» va a apagar las cifras secundarias, B no debería encenderlas.
3. **En B y C:** «Cambiar mi pago / ¿Y si…?» en columna a 430 (como «Revisar mi plan paso a paso») o medir con `botonestest` en ES **y EN**.
4. **En C:** `minmax(min(100%,7.5rem),1fr)` o menos, y medir las filas de dos campos a 320, 360 y 375 con 16 y 17 px. Cambiar `overflow-wrap:anywhere` en los montos por «baja entero». Y decir en el spec qué tamaños cubren las pruebas.
5. **En todas:** volver a dar los porcentajes de crecimiento con 8 deudas y con dos años de uso, no solo con el ejemplo de 3. Es el perfil que Wilmer dijo que es «el óptimo para la app».
6. **Preguntarle a la tester** qué tamaño de letra tiene en el iPhone. Es un dato de 10 segundos y decide si C vale lo que cuesta.

## Cómo llegué aquí

- **Supuse** que las copias del proponente son fieles a v7.50 (comparé `variante.css` contra el CSS del repo, no el resto del archivo); que 320 px sigue siendo un tamaño que importa (CLAUDE.md lo pide en todas las pruebas, aunque casi nadie use un iPhone de 320 hoy); y que una persona con 8 deudas y dos años de uso es un caso real, no raro (r6 lo argumenta; Wilmer dijo que la hija tiene «muchos»).
- **Pesé más** lo que pude medir (alturas, columnas, botones partidos, tamaños puntuales) que las impresiones de las dos personas simuladas, y las pantallas donde la tester se trabó (Deudas, Progreso, Armá tu plan) más que las demás. Pesé las reglas escritas (spec §6, v7.25, v7.49, reglas 7 y 10) por encima de mi gusto.
- **Dudas:**
  - Mi contador de «nombres cortados» dio 0 en todas las variantes, y r6 encontró 5 de 8 a 320 en base. O r6 midió otra cosa (`text-overflow` en otro elemento) o mi selector no lo alcanza. No lo resolví; no afecta las conclusiones porque no lo uso para comparar variantes.
  - Los altos son de Chromium con Liberation Sans; en el iPhone con San Francisco cambian unos puntos. Las diferencias entre variantes (7 % contra 30 %) son más grandes que ese error.
  - No medí de noche por mi cuenta; usé r6 §2.8 y las capturas del proponente.
  - «Riesgo alto» para C es una lectura mía de tres hechos (regla rota a 320, no comprobable, sin cobertura de pruebas); otro crítico podría decir «medio» porque los tres tienen arreglo conocido.
- **Sesgos:** soy el mismo modelo que escribió la app, la propuesta y las dos pruebas. Me tienta ser amable con las tres variantes y también me tienta «encontrar algo» para justificar la crítica. Traté de equilibrar poniendo primero la tabla de lo que ninguna pierde, y dando cada pérdida con su número y su archivo para que se pueda refutar.
