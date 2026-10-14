# La fecha (paso 02 del mapa): ¿cuándo puede abrir la beta?

**Lo que este informe NO hace:** el paso 02 pedía medir el tamaño de cada versión contra el código. No lo medí, y no se puede medir sin construirlas. Esto es una cuenta por ritmo: cuántas versiones faltan, por los días que tardaron las anteriores. Sirve para saber en qué orden de magnitud estamos, no para prometer una fecha.

Hecha el 14 oct 2026 por el hilo de App con lo que dice git. Todas las horas están en UTC (Costa Rica es UTC menos 6). Revisada por un agente aparte (modelo grande, esfuerzo high), que halló errores en el primer borrador; este es el segundo.

## La cuenta en una línea

**fecha = 14 oct + (versiones por construir × días por versión) + 3 días de ensayo.**

Versiones por construir: **13**: v7.60.2 (paso 5 sin balanza y con cajitas, si elegís una opción en la tarjeta de hoy), v7.61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 72 y 74. Fuera de la cuenta: v7.73 (dólares, flexible: se salta sin atrasar), v7.71 (solo si el PRO se parte), los stickers (van en cualquier versión) y **cualquier versión de arreglo**: en las últimas cuatro hubo dos (v7.59.1 y v7.60.1). Si sigue igual, se suman unas seis. **Los 3 días de ensayo son un supuesto mío, sin medir** (tu iPhone de día y de noche, más un Android prestado).

## De dónde salen los días por versión

El cierre de una versión no es el commit que sube el caché: la revisión y los arreglos llegan después. Por eso tomé como fin el cierre real de la v7.60 (la subida de `beta-prueba` del 13 oct, 18:51 UTC = 12:51 p. m. hora de Costa Rica) y como inicio el caché de la v7.54 (3 oct, 00:58).

- **1,16 días por versión, sin la parada.** De v7.54 a v7.60 pasaron 10,75 días para 6 versiones. Quitando los 3,81 días en que se paró el chat de App por el límite de uso (8 oct, 23:25 a 12 oct, 18:50), quedan 6,94 días: 1,16 por versión. Ojo: v7.54 a v7.56 eran versiones del prototipo, hechas antes del cierre que hoy pide el spec (pruebas de otro agente, `beta-prueba`, tu sí, restaurar el respaldo). Con ese cierre completo el ritmo real puede ser más lento.
- **1,79 días por versión, con una parada de 3,81 días cada 6 versiones.** Es la misma medida sin quitar la parada: 10,75 / 6. Supone que vendrá otra parada de ese tamaño por cada 6 versiones, algo que no sabemos (depende de cuánto uso te queda).
- **5,7 días en una sola versión: el peor tramo medido.** De la v7.59 cerrada (8 oct, 01:58) a la v7.60 cerrada (13 oct, 18:51). Incluye la parada, la tanda D (8 oct), los puntos H6 a H10 (12 oct) y las correcciones por la letra (13 oct). No lo uso como ritmo; muestra que una versión puede tardar cinco veces más que el promedio.

| Ritmo | 13 versiones | Con ensayo (3 días) |
|---|---|---|
| 1,16 días (sin parada) | 29 oct | **1 nov** |
| 1,79 días (con parada) | 6 nov | **9 nov** |

**La meta blanda del 31 oct queda justo en el borde:** el ritmo que la alcanza es 1,08 días por versión, (31 − 14 − 3) / 13. Con el mejor ritmo medido (1,16) cae el 1 nov; una espera de más, o una sola versión de arreglo, la pasa.

## Qué tan parecidas son las versiones que faltan a las que ya hicimos

Por cantidad de puntos del spec (no por tamaño en código): v7.58 llevó 9 puntos más W4, W5, W6 y W8; v7.59, 4 de 6l S más W1, W2 y U2 (7; U2 es un punto grande: párrafo, saldo de cualquier mes, tope de tasa y un caso nuevo de `mathcheck.py`). Las que faltan: v7.63 tiene 11 puntos (P7 a P17); v7.64, 9 (P18 a P24, C25 y P39); v7.65, 9 (P25 a P33); v7.66, dos pantallas (S1b y H1). Contar puntos no dice el tamaño, y no pude abrir el plan de Diseño (spec 6m) para ver qué es cada punto. **Lo que no sé:** si cada punto de «Piel» y «Pantallas» cuesta lo mismo que los de textos, porque tocan CSS de muchas pantallas y obligan a correr `botonestest`, `margenestest` y `letratest` con las dos letras en cada una.

Versiones distintas por su naturaleza:
- **v7.61 y v7.70 (matemática):** las construye el modelo grande y la revisión de cuentas corre en un chat aparte con el esfuerzo máximo de revisión (tu respuesta A a la tarjeta p11). Esa revisión suma días. La v7.59 también la tuvo, y cayó en el tramo de la v7.60.
- **v7.72 (bienvenida viva):** depende del arte que generás vos con ChatGPT. Es la versión con más riesgo de espera que no es de código.
- **v7.67 (ingreso sin día fijo):** espera las respuestas del barbero (X3) y PM9.
- **v7.73 (dólares):** espera 10 decisiones y los términos del BCCR; se salta.

## Lo que esta cuenta no sabe

1. **Ninguna versión ha hecho el ciclo completo del spec.** El spec pide `beta-prueba`, tu sí y después `beta`. La rama `beta` no existe todavía (`git ls-remote` solo muestra `beta-prueba`). Todos los tiempos de arriba terminan en `beta-prueba`.
2. **Créditos de Netlify: no comprobado.** Lo que hay: el 6 oct se habían gastado 150 créditos, 10 «Production deploys» de 15 cada una (ESTADO, línea 4); después de subir `beta-prueba` ese día seguían quedando 107,5, o sea que esa subida de rama no costó 15. La documentación que cita `docs/investigacion/2026-10-06/beta5/p1-beta.md` dice que los deploys de rama son gratis. Diseño escribió «cada subida de versión cuesta 15» sin fuente. El saldo de 107,5 es del 6 oct y el período se reinicia el 11 (supuesto), así que no es el saldo de hoy. El spec manda cada versión a `beta-prueba` y a `beta` (al menos 26 subidas), y cada push a la rama publica de nuevo: el 13 oct se unieron tres commits en ella (d9b70d3, 09e16d7 y f9e0c2d), y no sé cuántos de esos publicaron por separado. **No sé si los créditos frenan antes que el código.** Lo comprueba una captura de la página «Usage» del sitio `nacatamal`.
3. **Cuánto uso te queda esta semana y cuándo se reinicia.** La parada del 8 al 12 oct fue del chat de App; el chat de Diseño siguió con decenas de commits. Sin ese dato, el ritmo con parada es un supuesto.
4. **Cuánto tarda cada sí tuyo.** Cada versión espera que la mires en el iPhone. No separé cuánto de los 5,7 días de la v7.60 fue espera tuya y cuánto fue construcción: en esos días se construyó la tanda D, H6 a H10 y las correcciones de la letra.
5. **Entradas de Diseño y tuyas que frenan versiones** (códigos de tus libros: C19, O10, PM2 a PM15, X2, X4, el formato de montos). Cada una atrasa su versión hasta que llegue.

## Para que la fecha tenga menos duda hace falta
Una captura de «Usage» de Netlify; cuánto uso te queda esta semana; y que Diseño diga cuáles de las entradas de arriba llegan antes de que su versión empiece. Y, para cumplir el paso 02 como estaba escrito, construir una versión chica y medir su tamaño contra el código, algo que no se puede hacer sin gastar uso.

Skills (regla 11): no cargué ninguno; no comprobé la lista de skills en este informe.

## Cómo llegué aquí
Supuse que las fechas de git son UTC (el revisor lo comprobó: +0000). Pesé más medir lo que sí tenemos (cierres de versiones en git) que inventar un ritmo; por eso quité el ritmo «lento» del primer borrador, que era un juicio mío sin medición. Dudo de todo lo que depende de ti y de tu uso, y de si Piel y Pantallas pesan como las versiones de textos. El sesgo más probable es el mío: tendí a escribir un ritmo optimista en el primer borrador, y el revisor lo mostró.
