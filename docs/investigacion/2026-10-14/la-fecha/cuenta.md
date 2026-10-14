# La fecha (paso 02 del mapa): ¿cuándo puede abrir la beta?

Hecha el 14 oct 2026 por el hilo de App, con lo que dice git. Es una cuenta que se puede rehacer: cada número sale de `datos-git.txt` o de la tabla «Orden de construcción» del spec. Lo que no se pudo medir está al final.

## La cuenta en una línea

**fecha = hoy + (versiones por construir × días por versión) + ensayo.** Versiones por construir: 12 (v7.61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 72 y 74). Fuera de la cuenta: v7.73 (dólares, flexible: se salta sin atrasar), v7.71 (solo si el PRO se parte) y los stickers (van en cualquier versión). Ensayo: 3 días, supuesto mío (Wilmer en su iPhone, de día y de noche, más un Android prestado).

## De dónde salen los días por versión

Cada versión se marca con el commit que sube el caché en `app/sw.js`.

- **Ritmo rápido, 0,9 días por versión.** Promedio entre v7.54 y v7.60 (0,36; 2,36; 0,73; 0,57; 0,82; 0,55 días). Es el tiempo de construir; no incluye esperar a Wilmer ni el límite de uso.
- **Ritmo medio, 2,0 días por versión.** De v7.56 (5 oct, 18:17) a la v7.60 publicada en `beta-prueba` (13 oct, 12:58 hora de Costa Rica = 18:58 UTC) pasaron 8,0 días para 4 versiones (v7.57 a v7.60). Incluye los 4 días que se paró todo por el límite de uso (8 al 12 oct) y la espera del chequeo de iPhone. Es lo único que tenemos medido de punta a punta.
- **Ritmo lento, 3,0 días por versión.** Es un juicio mío, sin medición: el ritmo medio con un segundo corte por el límite de uso o con versiones más pesadas. Sirve para mostrar el peor caso razonable, no es una predicción.

| Ritmo | 12 versiones | Con ensayo (3 días) |
|---|---|---|
| Rápido (0,9) | 24 oct | **27 oct** |
| Medio (2,0) | 7 nov | **10 nov** |
| Lento (3,0) | 19 nov | **22 nov** |

Contando desde el 14 oct. **La meta blanda del 31 oct solo se alcanza con el ritmo rápido y sin una sola espera.** Con el único ritmo medido de punta a punta (medio), la fecha cae alrededor del 10 nov.

## Qué tan parecidas son las versiones que faltan a las que ya hicimos

Comparación por cantidad de puntos del spec (no por líneas de código): v7.58 llevó unos 9 puntos más W4, W5, W6 y W8; v7.59 unos 4 de 6l S más W1, W2 y U2 (7). Las que faltan: v7.63 tiene 11 puntos (P7 a P17), v7.64 siete (P18 a P24), v7.65 nueve (P25 a P33), v7.66 dos pantallas (S1b y H1). Por cantidad se parecen. **Lo que no sé:** si cada punto de «Piel» y «Pantallas» cuesta lo mismo que los de textos, porque tocan CSS de muchas pantallas y obligan a correr `botonestest`, `margenestest` y `letratest` con las dos letras en cada una. No lo medí.

Versiones distintas por su naturaleza:
- **v7.61 y v7.70 (matemática):** la construye el modelo grande y la revisión de cuentas corre en un chat aparte con esfuerzo xhigh (p11 A). Esa revisión no la hace este hilo y suma días que no están en el ritmo medido (v7.59 sí tuvo revisión de matemática, y está dentro del 0,82).
- **v7.72 (bienvenida viva):** depende del arte que genera Wilmer (hoy, la casa viva en ChatGPT va por el paso 1 de 5; de los otros pasos no sé el tiempo). Es la versión con más riesgo de espera que no es de código.
- **v7.67 (ingreso sin día fijo):** espera las respuestas del barbero (X3) y PM9.
- **v7.73 (dólares):** espera 10 decisiones y los términos del BCCR; se salta.

## Lo que esta cuenta no sabe (y quién lo sabe)

1. **Créditos de Netlify: no comprobado.** Las fuentes se contradicen (App: los deploys de rama no cobran; Diseño: «cada subida cuesta 15»). Este hilo no tiene acceso a Netlify. Lo comprueba Wilmer con una captura de la página «Usage» del sitio `nacatamal` (saldo, y si bajó después de la subida de `beta-prueba` del 13 oct, 12:58 hora de Costa Rica, y de la de la v7.60.1 del 14 oct, 04:16 UTC). Si cada subida cuesta 15 y hay 12 subidas, son 180 créditos; el saldo conocido más nuevo es 107,5 del 6 oct (supuesto: se recarga el 11 de cada mes). Con esos números, la cuenta de créditos puede frenar antes que el código.
2. **Límite de uso de Wilmer.** Se cortó el 8 oct. Sin saber cuánto le queda esta semana y cuándo se reinicia, el ritmo medio es un supuesto.
3. **Cuánto tarda Wilmer en mirar cada versión en su iPhone.** Cada versión pasa por `beta-prueba` y espera su sí. En la v7.60 pasaron 5 días entre el commit del caché (8 oct, 10:33) y la subida (13 oct, 12:58 p. m. hora de Costa Rica), con el límite de uso de por medio; no separé cuánto fue espera suya.
4. **El tamaño real de cada versión contra el código.** Medí versiones pasadas en líneas de `index.html` (`datos-git.txt`: de 83 a 287 líneas nuevas por versión entre v7.54 y v7.60), pero no hay forma honesta de pasar «11 puntos de Piel» a líneas sin construir.
5. **Entradas de Diseño y de Wilmer** que frenan versiones: C19, O10, PM2 a PM15, formato de montos, X2, X4. Cada una atrasa su versión hasta que llegue.

## Qué haría falta para que la fecha tenga menos duda
Una captura de «Usage» de Netlify; cuánto le queda a Wilmer de uso esta semana; y que Diseño diga cuáles de las entradas de arriba llegan antes de que su versión empiece.
