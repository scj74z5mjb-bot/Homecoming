# Camino C: tres rediseños del paso 4 (spec 6l, B.3)

Maquetas estáticas, una carpeta por opción, con la letra B de la unión (`app.css` copiado de `.claude/worktrees/union`, commit bdb94fb; 14 / 17 / 22 y el título serif de siempre). Ningún token cambia. Cada `index.html` trae los cuatro estados (`#normal`, `#igual`, `#barata`, `#revisar`) y un selector abajo para cambiarlos a mano (no sale en las capturas).

## Con qué números

- **Ejemplo «Tarjeta cara» de la app**, cargado en la unión con `loadDemo('cards')` y el reloj en 2026-09-30 10:00. Con esa fecha sale el ₡404,354 del spec. Con la fecha de hoy (1 de octubre) el mismo ejemplo da ₡405,021 y «5 meses»: el historial de ejemplo se arma desde la fecha.
- **Los nombres son los del ejemplo:** Préstamo de la cooperativa, Tarjeta principal, Préstamo familiar, Préstamo personal. «Tarjeta BAC» es del ejemplo «El de siempre», no de «Tarjeta cara». El texto de B.3 (b) mezcla los dos.
- **Los cuatro estados.** «Normal» y «al revisar» son el ejemplo tal cual: el ejemplo trae el plan armado por la más pequeña, así que al revisar arranca esa. Los otros dos estados no salen con «Tarjeta cara» ni con ninguno de los 7 ejemplos (los corrí todos). Los armé cambiando dos datos del mismo ejemplo. Los números los calculó el motor de la unión (`simulate`, `wizTarget`, `wizWhy`); no escribí ninguno a mano.
  - **Casi igual:** Tarjeta principal debe ₡600,000 (no ₡4,807,123) y Préstamo personal ₡100,000 (no ₡3,055,777). Diferencia: ₡3,173 de intereses, 0,46 horas de trabajo. Se sugiere Préstamo personal: queda en cero en 1 mes. Si se empieza por la tarjeta, esa queda en cero en 3 meses.
  - **La pequeña también es la barata:** la cooperativa cobra una póliza de ₡15,000 al mes y Préstamo personal debe ₡6,110,000. Empezar por la cooperativa ahorra ₡40,229 de intereses. La cooperativa queda en cero en 5 meses; empezando por la tarjeta, esa tarda 26.
- **El porqué** es el texto de la unión (`wizWhy`) letra por letra, salvo donde una opción lo acorta. En cada opción digo qué cambió.

## Resumen

| | Normal | Casi igual | Barata | Al revisar | A 320 × 568 |
|---|---|---|---|---|---|
| C base (lo que construyó la unión) | 47 | — | — | 55 | «Más abajo» tapa texto |
| (a) Tarjeta y un sí | 52 | 46 | 49 | 60 | la otra opción queda debajo del borde; «Más abajo» tapa 1–2 líneas del porqué |
| (b) Frase y dos botones | 35 | 36 | 39 | 35 | cabe entera y sobra espacio |
| (c) Dos filas | 36 | 40 | 36 | 38 | cabe por 1 a 10 px |

Las palabras son todo el texto de la pantalla, incluidas «‹ Atrás» y «Paso 4 de 4 · Cómo pagar» (7 palabras que tienen las tres). Tamaños de letra medidos: (a) y (b) usan 14, 17, 22 y el título; (c) usa 14, 17 y el título. Ninguna tiene letra bajo 14. Ninguna se sale de la pantalla ni da errores de consola en las 48 capturas.

## (a) Tarjeta y un sí

**Qué cambia frente al C base.** El título pasa a ser la pregunta «¿Cuál deuda querés terminar primero?» (`wz4_h`, ya existe). La propuesta va en la tarjeta azul de Hoy A (`.focus-card`). Adentro van el rótulo «Te sugiero empezar por», el nombre de la deuda a 22, el porqué a 17 y «Dale, por esa». Debajo siguen las mismas dos filas-puerta: «Mejor empezar por {otra} ›» y «¿Cuál me conviene? ›». Al revisar, el rótulo dice «Tu plan empieza por», el botón «Seguir con Préstamo de la cooperativa» y la fila-puerta «Mejor empezar por Tarjeta principal · Es la que te sugiero».

**Palabras:** 52 / 46 / 49 / 60. Son 5 más que el C base, por la pregunta.

**Qué se gana.**
- El nombre de la deuda deja de partir el título serif. En el C base, a 320, «Préstamo de la cooperativa» ocupa 2 o 3 líneas grandes; acá va a 22 sin serif.
- La propuesta se ve como una sola cosa que se acepta o no. Es lo que la tester prefirió: «me dicen cuál y me piden un sí».
- La otra opción queda a 44 px del botón, separada por la raya. Es difícil tocarla sin querer.

**Qué se pierde.**
- Es la más larga.
- La otra opción sigue sin número. La crítica del abanico («quien quiera comparar no puede») sigue en pie.
- Al revisar, «Seguir con Préstamo de la cooperativa» ocupa dos líneas incluso a 430 (76 px de alto).

**A 320.** «Dale, por esa» se ve: termina en 483–536, y al revisar en 560 de 568. «Mejor empezar por…» y «¿Cuál me conviene?» quedan debajo del borde en los cuatro estados (empiezan en 527–604). Sale «Más abajo» y tapa 1 o 2 líneas del porqué: en el estado barata, «frente a empezar por la más cara»; al revisar, parte de «₡404,354». Ese tapado viene de la regla de la unión, que esquiva botones pero no texto, y hoy también pasa en el C base (capturas de referencia en `_app/ref-*.png`).

## (b) Una frase y dos botones

**Qué cambia.**
- Título: «Empezamos por Tarjeta principal. ¿Dale?».
- Una línea a 17: «Es la más cara: te ahorra ₡404,354 de intereses frente a empezar por la más pequeña.».
- Dos botones lado a lado: «Dale» (lleno, se estira) y «Mejor la otra» (suave, del ancho de su texto). Debajo, «¿Cuál me conviene? ›».
- Al revisar: «Tu plan empieza por Préstamo de la cooperativa. ¿Seguimos así?», «Empezar por la más cara te ahorraría ₡404,354 de intereses.» y los botones «Seguir así» / «Mejor la otra».

**Lo que acorté del texto de la unión.** En normal saqué «(36 % al año)» y cambié «Es la que cobra más intereses» por «Es la más cara». Al revisar saqué «Es la más pequeña: la ves en cero en 4 meses», porque el título ya la nombra. Casi igual y barata llevan el texto entero.

**Comportamiento que propongo** (cambia código, no solo la vista): «Mejor la otra» arma el plan con la otra y pasa al paso 5 en un toque. En el C base, la fila-puerta vuelve a pintar el paso 4 con la otra arriba y hay que confirmar otra vez.

**Palabras:** 35 / 36 / 39 / 35. Es la más corta: 12 palabras menos que el C base en normal y 20 menos al revisar.

**Qué se gana.**
- Cabe entera a 320 en los cuatro estados, de día y de noche. Los botones van en 376–437 y «¿Cuál me conviene?» termina en 495–504, con 64 px o más de aire. No sale «Más abajo».
- La otra opción es un botón: se ve como algo que se toca, sin leer una fila de texto azul.
- Para la sugerida es un toque; para la otra, otro toque.

**Qué se pierde.**
- «Mejor la otra» no dice cuál es la otra. La línea la describe («la más pequeña», «la más cara») pero no la nombra, y el toque cambia el plan sin que se vea el nombre. Lo ve en el paso 5 y puede volver con «Atrás».
- Los dos botones quedan a 10 px. Tocar «Mejor la otra» sin querer le cambia el orden a todo el plan sin un paso que lo muestre antes, y eso es justo lo que 6e7 A quiere evitar.
- «¿Dale?» en el título y «Dale» en el botón se repiten. Es a propósito (pregunta y respuesta), pero en inglés no sé si funciona: no lo maqueté en inglés.
- Al revisar, «Seguir así» reemplaza «Seguir con {el tuyo}» del spec: es un texto que tenés que aprobar.
- El título ocupa 3 líneas a 320 (4 al revisar).

## (c) Dos filas con un número cada una

**Qué cambia.**
- El título es la pregunta.
- Dos filas que se tocan. La elegida lleva punto y borde azul. Cada fila tiene el nombre, «La más cara» o «La más pequeña» y un número en negrita: «te ahorra ₡404,354» / «la ves en cero en 4 meses».
- La etiqueta «Sugerida» va montada en el borde de la fila, sin ocupar una línea. Abajo, «Seguir».
- No tiene puerta a «¿Cuál me conviene?»: el spec dice «la comparación a la vista sin hoja».
- En casi igual va una línea arriba: «Da casi igual por cuál empecés.».
- Al revisar arranca elegida la tuya, con la etiqueta «Tu plan»; la otra lleva «Sugerida».
- El punto vacío usa `--muted` (6,6:1 de día, 9:1 de noche) y no `--line` (2,5:1), para que se vea qué se toca. La etiqueta da 6,5:1 de día y 8,2:1 de noche.

**Palabras:** 36 / 40 / 36 / 38.

**Qué se gana.**
- Es la única con las dos opciones, cada una con nombre y número, a la vista: se compara sin abrir nada. Contesta la crítica de que la otra no tenía número.
- Tocar una fila no cambia nada hasta tocar «Seguir». Un toque sin querer se ve y se corrige.
- Cumple 6e7 A a la vista: la tuya elegida y la sugerida marcada.

**Qué se pierde.**
- Ya no es «un sí»: se elige y se confirma. La sugerida queda en un toque y la otra en dos.
- Los dos números miden cosas distintas (plata contra meses). «La ves en cero en 4 meses» es más concreto que un ahorro y puede llevar a elegir la más pequeña. Es una elección válida, pero no la sugerida.
- En casi igual, la fila no sugerida dice «te ahorra ₡3,173». Alguien puede preguntarse por qué le sugieren la que cuesta más. «Da casi igual» lo contesta, pero hay que leerlo.
- En barata, la fila de la tarjeta dice «la ves en cero en 26 meses». Es cierto, pero no es lo que se compara.
- Sin la puerta a la hoja, quien quiere el porqué no lo tiene. Ponerla suma 3 palabras y 44 px, y a 320 ya no cabría.

**A 320.** Cabe, pero apenas. «Seguir» termina en 558 (normal, barata, al revisar) y en 567 (casi igual), de 568. En mi primera versión la etiqueta ocupaba su propia línea: «Seguir» quedaba en 541–593, debajo del borde, y «Más abajo» no salía. La regla de la unión no encuentra hueco cuando las filas llenan la parte de abajo, así que el botón quedaba escondido sin aviso. Un nombre de tres líneas o el texto en inglés lo vuelven a esconder.

## Hallazgos de paso (no son de las maquetas; para quien siga con el prototipo)

1. **«Casi igual» salta con menos de media hora, no con menos de una.** En `renderWiz`, `dh=Math.round(diff/hourly())` y después `Math.abs(dh)<1`: 0,75 h redondea a 1 y ya no es «casi igual». El comentario dice «menos de una hora». Con ₡5,170 (0,75 h; tarjeta ₡600,000 con mínimo ₡120,000 y Préstamo personal ₡150,000), la unión dice «Empezar por la más cara te ahorraría ₡5,170 de intereses, menos de una semana de tu trabajo» en vez de «Da casi igual».
2. **«La más pequeña también es la más barata» casi no pasa con este motor.** Con pagos fijos, empezar por la más cara siempre paga menos intereses. Lo probé así:
   - 20,000 variantes al azar de «Tarjeta cara» (tasas, pagos y saldos): ninguna.
   - 8,902 variantes con uno o dos cambios: 23, y las 23 con una póliza (al cerrar el préstamo, la póliza se deja de pagar y esa plata va a capital).
   - Además, la comparación cuenta solo intereses. En la variante de la maqueta, empezar por la cooperativa también ahorra ₡261,500 de pólizas (₡622,500 contra ₡361,000), y la pantalla no lo dice. Pólizas en la comparación sigue esperando tu decisión (6e5 D).
3. **La frase del spec para casi igual («la ves en cero antes») puede ser falsa.** Con Tarjeta principal en ₡480,000 y Préstamo personal en ₡310,000, la diferencia es ₡976. La app sugiere la cooperativa, que queda en cero en 3 meses, pero empezando por la tarjeta esa queda en cero en 2. La unión dice «en 3 meses», sin «antes», así que no miente, pero el porqué pierde fuerza. Para las maquetas elegí una variante donde sí es antes (1 mes contra 3).
4. **«Más abajo» tapa texto de lectura** en el C base de la unión a 320 y en (a). La regla esquiva botones, no texto.

## Recomendación

**(b), con dos condiciones.**
- Es la que menos lee: 35 palabras contra 47 del C base.
- Es la única que cabe entera a 320 con aire en los cuatro estados, sin «Más abajo».
- Mantiene lo que dijo la tester («me dicen cuál y me piden un sí»), y la otra opción queda en un toque sin leer.

Condiciones:
1. Que la línea siempre diga qué es la otra («la más pequeña», «la más cara»). En la prueba con personas hay que mirar si entienden «Mejor la otra» sin el nombre. Si no la entienden, la salida es «Mejor por {nombre}». A 320 eso probablemente pone los botones en columna, pero no lo medí.
2. Que el paso 5 diga primero por cuál empieza el plan. Así, quien tocó «Mejor la otra» sin querer lo ve y vuelve con «Atrás».

**Segunda: (c)**, si te pesa más la gente exigente con sus números (tu nota de F1 sobre contadores o gente de TI): es la única que les da los dos números sin abrir nada. Su riesgo es el 320: cabe por 1 px en casi igual.

**(a) no la recomiendo.** Es la más larga y a 320 es la única que esconde la otra opción debajo del borde, con «Más abajo» encima del porqué.

Esto lo decide la prueba con personas reales, no yo. Los agentes son el mismo modelo que escribió las opciones (spec 6l C).

## Archivos

- Maquetas: `a-tarjeta-y-un-si/index.html`, `b-frase-y-dos-botones/index.html`, `c-dos-filas/index.html`. Comparten `_comun/` (app.css de la unión, mock.css, mock.js, encabezado).
- Capturas, al lado de cada maqueta: `{estado}-{430|320}-{dia|noche}.png` (16 por opción). (a) además tiene `-todo.png` a 320 (página entera), porque ahí hay botones debajo del borde. Lista completa en `capturas.txt`; medidas en `medidas.json`.
- Datos y scripts: `_datos.json` (salida del motor), `_datos.py`, `_generar.py`, `capturar.py`. Referencia del C base de la unión: `_app/ref-*.png`.
- No toqué ningún worktree ni el repo: copié `index.html` de la unión a `_app/` y trabajé sobre la copia.
- Skills: revisé la lista y no cargué ninguno. `artifact-design` es para páginas que se publican; estas maquetas copian el CSS de la app y no se publican. `dataviz` no aplica: no hay gráficos.

## Cómo llegué aquí

- **Supuse** que «la pequeña también es la barata» es el caso `wz_rec_snow_cheaper` del abanico (la crítica lo llama así), no «la pequeña también es la más cara». Ese otro es «El de siempre», y la unión ya lo resuelve sin fila-puerta.
- **Pesé más** el 320 y la cantidad de palabras, porque F1, F2 y vos lo pidieron («me perdiste en la explicación»), y que la persona no cambie el plan sin querer (6e7 A).
- **Dudas.**
  - Poner la pregunta como título en (a) es mi lectura de «mejorada». Con «Te sugiero…» como título y la tarjeta solo con el porqué tendría 5 palabras menos y el mismo problema a 320.
  - «Sugerida», «Tu plan», «Seguir así», «Mejor la otra» y «Empezamos por… ¿Dale?» son textos nuevos sin inglés (regla 7: el inglés va antes de construir).
  - Las variantes de casi igual y barata son mías. Los números son del motor, pero los datos que cambié (saldos, una póliza de ₡15,000 en un préstamo de ₡192,400) no son de una persona real.
- **Sesgos.** Soy el mismo modelo que escribió las opciones y el C base. Tiendo a preferir lo que se mide fácil (palabras, píxeles) sobre lo que no se puede medir aquí: si «Mejor la otra» se entiende y si la comparación de (c) ayuda o confunde.
