# Frente 1 · Letra y contraste · Síntesis para Wilmer

2026-09-30 · Junta la propuesta (`1-propuesta.md`), las dos pruebas con personas simuladas (`2-p-mayor.md`, `2-p-hija.md`) y la crítica (`3-critica.md`). No medí nada nuevo; revisé que los cuatro informes cuadren entre sí y con la sesión real (`00-sesion-beta-tester.md`) y el LEEME. El repo no se tocó.

## 0. En corto

- Este frente no cambia ni una palabra. Cambia el tamaño y el color de las que ya están. Las 1.386 palabras de las 5 pantallas siguen siendo 1.386.
- Hoy el 92 % de la letra está bajo 16 px y el 66 % es gris. Es lo que la tester vio como «letras que compiten» y vos también con vista 20/20. Las tres variantes lo arreglan; se diferencian en cuánto ordenan y en cuánto piden de vos.
- **Ninguna hace la app más intuitiva.** Las tres dejan leer mejor lo mismo que no se entendía («mínimos», «plan», «bola de nieve», la campanita, no saber que la pantalla sigue). Eso es de los otros frentes. Lo dicen el proponente, las dos personas y la crítica. Lo repito porque es lo que te importa.
- **Las dos personas no eligieron lo mismo:** la mayor prefiere C, la hija prefiere B. No es un desacuerdo real: con letra normal en el iPhone, B y C son idénticas. La diferencia es una sola pregunta que nadie le hizo a la tester: qué tamaño de letra tiene puesto en su iPhone (sección 4).
- Las tres necesitan tu aprobación, incluso A (la app se ve «más negra»). Lo que cambia es cuánto spec y cuánto trabajo.
- Captura para comparar las tres de un vistazo, con la app de hoy en la primera fila: `contacto/430-light.png` (y `contacto/430-dark.png` de noche).

## 1. Qué es este frente y qué no

**Sí:** tamaño de letra, cuánto texto va en gris, y si la app sigue el tamaño de letra del iPhone (hoy no: la app fija 16 px y en la instalada no hay botón «aA»; la persona no tiene ninguna forma de agrandar la letra).

**No:** palabras, orden, cuántas tarjetas, el recorrido, la señal de que la pantalla sigue, el ícono de Tu plata, las minicuotas a tasa cero de la hija. Todo eso está en otros frentes o en el spec.

De los 8 puntos de la sesión con la tester, este frente resuelve el 6 (letra pequeña que compite) y, según la variante, empeora un poco el 8 (Progreso larguísimo), porque letra más grande es pantalla más larga.

## 2. El abanico

### A · Mínima

**Qué cambia.** Todo lo que se lee sube a 16 px y deja de ser gris; lo secundario («mín. ₡80,000 · 19% · día 22») sube a 14 pero sigue gris; los rótulos en mayúsculas quedan igual (12 px). Ni un color ni un texto cambia. Las pantallas crecen entre 3 % y 11 %.

**Qué dijo la tester (mayor).** Lee mejor porque las frases dejaron de ser grises. Pero el botón no elegido de «Orden de ataque» («La más cara primero») sigue gris y le parece apagado; los datos de cada deuda siguen en gris; «¿Qué es?» sigue gris y no sabe que se toca. Entendió a medias; no sabría qué hacer.

**Qué dijo la hija.** «Es la misma app un poco más negra.» Tuvo que poner la captura al lado de la de hoy para notar la diferencia. Siguen nueve tamaños por pantalla y los rótulos de 12 px arriba de cada tarjeta, así que sigue sin saber dónde mirar. Entendió a medias; no sabría qué hacer.

**Qué se pierde.** Casi nada. «¿Qué es?» y el botón no elegido siguen gris (parecen apagados). Con 8 deudas, Hoy crece 14 % a 320 (no 4 %: la propuesta midió con 3 deudas). Las pistas de los campos pasan a 16 px negro y ya no se distinguen de la etiqueta. Siguen rótulos de 11–12 px. Riesgo bajo.

**¿Mueve el diseño?** No toca tokens ni tamaños de títulos. Pero la app se ve distinta (más negra) y el spec §6 dice que cualquier cambio visual se propone y se aprueba antes. Una línea en el spec: «texto de lectura 16 px, nunca gris».

**Esfuerzo.** Chico: 5 reglas de CSS, subir el caché, correr las pruebas de desbordes.

**Mejor captura.** `caps/A/430-light-deudas.png` (Tu plan ya en negro; abajo se ve «La más cara primero» en gris, que es lo que la tester lee como apagado).

### B · Tres tamaños

**Qué cambia.** Una escala nueva: 14 px para rótulos, 17 para todo lo que se lee (párrafos, filas, botones, campos, chips), 22 para títulos de tarjeta. El título de pantalla y el número grande quedan como están. Nada queda bajo 14 px y el gris se queda solo en rótulos. De 9–10 tamaños por pantalla pasa a 5–7. Las pantallas crecen entre 5 % y 18 %.

**Qué dijo la tester (mayor).** Es lo que mejor lee con letra normal: la lista de deudas por fin legible sin acercar el teléfono, «La más cara primero» en negro, de noche el blanco de 17 px sobre azul es lo que mejor leyó de todo. Pero elegir camino crece 18 % y ella no sabía desplazar; «¿Qué es?» sigue gris; «Cambiar mi pago» se parte en dos renglones a 430. Entendió a medias; no sabría qué hacer (las palabras que la trabaron siguen igual).

**Qué dijo la hija.** La única donde, sin leer, distingue tres niveles: título, lo que hago, lo que ignoro. De noche a 320 (como la usaría ella) pasa de gris de 15 px que salta a blanco de 17 px que lee. Sabe qué tocar («Ya pagué», «Seguir con “La más pequeña primero”»). Lo roto: «Cambiar mi pago» partido a 430. Entendió; sabría qué hacer, aunque el bloque de elegir camino le sobra igual.

**Qué se pierde.** Tres cosas medidas que la propuesta no dijo: «Cambiar mi pago / ¿Y si…?» se parten a 430 en español (hoy no; `botonestest` exige que los vecinos calcen); Progreso con dos años de uso crece 22 % a 320 (12 pantallas) y Hoy con 8 deudas 30 % a 320; la clave de rescate baja de 19 a 17 px. Además: «₡4,222,431 · a ₡5,202 la hora» pasa a negro y compite con el número grande (va contra el frente «una cosa grande»); «¿Qué es?» sigue gris; a 320 los rótulos con dibujo se parten en dos («DEBÉS EN / TOTAL»). En inglés los botones largos ya se parten hoy; B no lo empeora ni lo arregla. Riesgo medio.

**¿Mueve el diseño?** Sí. Una escala tipográfica nueva es «piel», y el spec §6 dice que la piel de v6.15 se conserva. Necesita nota en el spec y tu aprobación. Los tokens de color no cambian.

**Esfuerzo.** Medio: 3 variables y 5 reglas de CSS, más cuatro arreglos antes del commit («Cambiar mi pago / ¿Y si…?» en columna o medidos en ES y EN; sacar la clave de rescate de la regla; «¿Qué es?» en azul; decidir si la cifra bajo el número grande sigue gris), decidir los rótulos a 320, y correr `botonestest`, `margenestest`, `v710`, `campostest`.

**Mejor captura.** `p-mayor/caps/B-430-light-deudas-lista.png` (la lista de deudas legible y, arriba, el botón «Cambiar mi pago» partido: lo bueno y lo roto en una sola imagen). De noche: `caps/B/430-dark-camino.png`.

### C · Tres tamaños que siguen al iPhone

**Qué cambia.** Lo mismo que B, pero medido sobre el tamaño de letra que la persona eligió en Ajustes del iPhone. Con letra normal se ve igual que B. Si la persona tiene la letra grande, la app crece con ella (medido al 150 % y al 200 %: nada se sale por los lados; logo y pestañas quedan fijos, el número grande tiene tope, las filas y los campos se apilan).

**Qué dijo la tester (mayor).** Es la única que «me hace caso»: a sus años uno pone la letra grande una vez y espera que todo obedezca. Pero eso descansa en suponer que ella tiene la letra grande, y nadie se lo preguntó. Al 150 % Deudas mide casi cuatro pantallas y al 200 % la pregunta de elegir camino llena la pantalla sola: sin una señal de que la pantalla sigue, se pierde más, no menos. Entendió a medias; no sabría qué hacer.

**Qué dijo la hija.** Con letra normal es idéntica a B (1–3 px de diferencia); no le da nada más hoy. Su valor es para quien agranda la letra (su mamá), y depende de que `font:-apple-system-body` funcione en el iPhone, que nadie comprobó. Entendió; sabría qué hacer, igual que en B.

**Qué se pierde.** Todo lo de B, más tres cosas: (1) tal como está escrita, **rompe una regla a 320 con letra normal**: las filas de dos campos («Saldo actual | Tasa anual») se apilan en una columna en el paso 1 de Armá tu plan y en la hoja de la deuda (CLAUDE.md y v7.49 piden dos campos por fila a 320; se arregla con un número, pero hay que arreglarlo); (2) lo central no se puede comprobar fuera del iPhone: si falla, C es B un 6 % más pequeña; (3) todas las pruebas del repo miden a 16 px, así que lo que ve alguien con letra «Grande» no lo cubre ninguna. Además el CSS permite partir un monto en dos renglones (no se vio ocurrir, pero contradice v7.25), y arriba del 200 % la app se sale. Riesgo alto; medio con esos tres arreglos.

**¿Mueve el diseño?** Sí, más que B: escala nueva y, además, la app deja de tener un tamaño único. Vos la vas a ver distinta en tu iPhone que en el de la tester. Es una nota nueva en el spec, no un ajuste.

**Esfuerzo.** Grande: todo lo de B, más 9 reglas de resistencia, el arreglo de las filas a 320, probar en tu iPhone (letra normal, «Grande» y la más grande de las normales), y decidir cómo se cubren en las pruebas los tamaños de letra grande.

**Mejor captura.** `caps/C-25.5/430-light-deudas.png` (Deudas con la letra al 150 %: se ve lo que gana quien tiene letra grande y cuánto se alarga). Al 200 %: `caps/C-34/430-dark-camino.png`. El problema de 320: `../f1-critica/caps/C-17-320-hojadeuda.png`.

## 3. Las tres, en una tabla

| | A · Mínima | B · Tres tamaños | C · Siguen al iPhone |
|---|---|---|---|
| Palabras bajo 16 px (hoy 92 %) | 23 % | 22 % | 22 % con letra normal |
| Palabras bajo 14 px (hoy 37 %) | 12 % | 0 % | 0 % |
| Palabras en gris (hoy 66 %) | 21 % | 19 % | 19 % |
| Tamaños por pantalla (hoy 9–10) | 6–9 | 5–7 | 5 |
| Sigue la letra del iPhone | no | no | sí (por confirmar) |
| Tester (mayor) | a medias / no sabría qué hacer | a medias / no | a medias / no |
| Hija | a medias / no | **sí / sí** | **sí / sí** |
| Botones que hoy no se parten y con la variante sí (ES, 430) | ninguno | «Cambiar mi pago», «¿Y si…?» | los mismos |
| Hoy con 8 deudas, 320 (pantallas de 568; hoy 6,3) | 7,2 | 8,2 | 8,2 |
| Progreso con dos años, 320 (hoy 10) | 10,8 | 12,1 | 12,1; al 150 %, 22 |
| Contradice el spec | nada (pide una línea) | §6 (piel) | §6 + v7.49 (dos campos a 320) + v7.25 (montos, en potencia) |
| Se comprueba en Chromium | sí | sí | lo central, no |
| Riesgo (crítica) | bajo | medio | alto (medio con tres arreglos) |
| Mueve el diseño | el peso visual | sí | sí, y tamaño variable |
| Esfuerzo | chico | medio | grande |
| Textos, matemática, tokens, arte | intactos | intactos | intactos |

## 4. Las dos personas no coinciden: por qué

- **La mayor eligió C** porque supuso que tiene la letra grande puesta en su iPhone. Lo dice ella misma en su «Cómo llegué aquí»: es lo más importante de su preferencia y no está en la sesión. Si tiene la letra normal, su preferencia es B.
- **La hija eligió B** porque con letra normal C no le da nada, y porque C depende de una prueba en el iPhone que nadie hizo.
- Las dos coinciden en lo que importa: A no vale el trámite (deja nueve tamaños y botones que parecen apagados); B ordena; C es B más una promesa. Y las dos dicen que ninguna hace la app intuitiva.
- Entonces el desacuerdo se resuelve con dos datos de 10 segundos cada uno: **qué tamaño de letra tiene la tester en su iPhone**, y **si Safari en la app instalada sigue de verdad ese tamaño** (Ajustes → Pantalla y brillo → Tamaño del texto, mover, volver a la app con la copia C cargada).

## 5. Textos

Este frente no propone ningún texto de pantalla. Las 1.386 palabras quedan iguales, el diccionario I18N no se toca en español ni en inglés (regla 7 intacta). Lo único que se escribe es la nota del spec, en español, que se escribe cuando decidás la variante (y no se traduce: el spec es solo en español). Los cuatro informes lo confirman; la crítica revisó el CSS línea por línea contra v7.50.

Lo que sí hay que medir en inglés antes de un commit, aunque no cambie texto: los botones largos («Change my payment / What if…?») ya se parten hoy a 430. Cualquier arreglo del botón en español tiene que probarse en inglés también, o el español pasa `botonestest` y el inglés no.

## 6. Recomendación (aparte de los datos; la podés ignorar)

**B ahora, con los cuatro arreglos de la crítica. C después, cuando lo pruebes en tu iPhone.** Confianza: **media**.

Por qué B y no A: A también necesita tu aprobación (la app se ve más negra) y deja lo que las dos personas señalaron como «botón apagado» y «nueve tamaños». Si vas a aprobar un cambio visual, que sea el que ordena: tres niveles que se distinguen sin leer es lo más cerca de «intuitivo» que llega este frente.

Por qué B y no C hoy: con letra normal son la misma cosa, y C tal como está rompe una regla a 320 y no se puede comprobar aquí. A no estorba a C, y B tampoco: C reescribe las mismas reglas.

Lo que pediría antes del commit de B:
1. «¿Qué es?» en azul (hereda del enlace), no gris. Una línea. Ninguna de las dos personas lo toca gris.
2. «Cambiar mi pago / ¿Y si…?» en columna a 430 (como «Revisar mi plan paso a paso») y medido en español e inglés.
3. La clave de rescate fuera de la regla de lectura (se queda en 19 px).
4. Decidir si «₡4,222,431 · a ₡5,202 la hora» sigue gris: yo la dejaría gris, para no pelear con el frente «una cosa grande».
5. A 320, achicar el dibujo de 96 a 80 px en las tarjetas con rótulo largo, no la letra (lo dijeron las dos personas).
6. Meter al mismo tiempo, o antes, la señal de que la pantalla sigue (frente del primer uso). Con letra más grande hay más pantalla que la tester no sabía que existía.

Por qué la confianza es media y no alta: la diferencia entre A y B la vieron dos personas simuladas (el mismo modelo que yo), no personas reales; lo sólido de la evidencia (letra pequeña y gris les cuesta a los mayores) lo arreglan las tres; y la tester de verdad podría tener la letra grande, en cuyo caso C es lo único que le sirve. Si en tu iPhone `font:-apple-system-body` funciona y la tester usa letra grande, la recomendación pasa a C con sus tres arreglos.

## 7. Lo que decidís vos

1. A, B o C (o B ahora y C después).
2. Si B o C: los rótulos con dibujo a 320 (una línea de 12 px, dos líneas de 14, o dibujo más pequeño).
3. Si C: probar en tu iPhone; aceptar que arriba del 200 % la app se salga; cómo cubren las pruebas la letra grande.
4. El gris más oscuro (`--muted` #434958 de día pasa 7:1 sobre los cuatro fondos): sí o no, aparte de la variante. Con el gris solo en rótulos cortos pesa menos que antes.
5. Preguntarle a la tester qué tamaño de letra tiene.

Después: nota en el spec (sección de diseño, «Letra»), subir el caché a `homecoming-v7.51`, correr las pruebas de desbordes en español e inglés.

## Archivos

| Qué | Dónde |
|---|---|
| Propuesta y medidas | `1-propuesta.md`, `medidas-*.json`, `copias/<v>/variante.css` |
| Pruebas con personas | `2-p-mayor.md` (capturas en `p-mayor/caps/`), `2-p-hija.md` (capturas en `../p-hija/caps/`) |
| Crítica y sus medidas (8 deudas, dos años, inglés, Armá tu plan) | `3-critica.md`, `../f1-critica/` |
| Comparación de un vistazo | `contacto/430-light.png`, `contacto/430-dark.png`, `contacto/320-light.png`, `contacto/320-dark.png` |

## Cómo llegué aquí

- **Supuse** que los cuatro informes midieron bien; no volví a medir. Donde la crítica corrige a la propuesta (crecimiento con 8 deudas, filas apiladas a 320 en C, clave de rescate, botón partido), usé el número de la crítica, porque midió lo que la propuesta no midió y dio archivo y selector.
- **Pesé más** la regla tuya («intuitivo») que «legible»: por eso repito que ninguna variante hace que la persona sepa qué hacer. Y pesé más la sesión real que a las dos personas simuladas: su desacuerdo se reduce a una suposición que la sesión no contiene.
- **Dudas:** todo se midió en Chromium con otra letra que la del iPhone; lo central de C solo se confirma en tu teléfono; y «B ordena, A no» es lectura de capturas por agentes, no una prueba con gente. La confianza media viene de ahí.
- **Sesgos:** soy el mismo modelo que escribió la app, la propuesta, las dos pruebas y la crítica. Me tienta cerrar en B porque es «el punto medio». Por eso dejé C como paso siguiente y no como descarte, y dije qué dato la haría ganar.
