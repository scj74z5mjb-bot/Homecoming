# F · Opciones nuevas de interfaz, combinando E1, E2 y E3 (brief del modelo que dirige, 6 oct 2026)

## Lo que dijo Wilmer (6 oct)
«Me encanta como en E2 veo todo, no sé si muy simplista… me encanta E2 por su simplicidad, E1 con las cajitas de abajo y E3 por cómo se ve el realce del arte. Pensá en opciones con estas. Exploremos más para darle el refresh necesario al app.»
«El único problema que me da E3 es cómo estamos perdiendo información de la pantalla y habría que scrollear.»
«Las deudas en carrusel se parece al orden que tiene el BCR en sobres, eso está fascinante. Se ve más completo esa opción que en lista porque se pueden ver los números en grande.»
Esto es exploración para elegir rumbo antes de diseñar a fondo esta semana: maquetas en copias, nunca en `app/`.

## Decisiones que ya están y que las tres respetan
- **Horas como la cifra grande de Hoy** (spec 6l, D2-A, decidido): el número grande de Hoy son las horas de trabajo que te faltan para salir de deudas («a casa»), no el pago. Las horas viven solo en Hoy y en Progreso; en Deudas y Tu plata no se muestran.
- **«¿Ya pagaste?»** (decidido el 6 oct): el día que toca, Hoy muestra la pregunta con «Sí, pagué» y «Otro monto». En la maqueta basta con mostrar la tarjeta del próximo pago con su botón «Ya pagué» (ya existe) donde iría esa pregunta.
- Las reglas de `E-brief.md` («Reglas que no se rompen en las maquetas») siguen todas: tokens de `:root` sin cambiar, logo y barra de 4 pestañas igual, regla 8 (el código no dibuja arte: solo se reusa el que ya está), regla 7 (textos nuevos en ES y EN; mejor reusar claves), sin `(?<`, nunca imprimir la línea `const WEBP=`, día y noche, 390/360/320 sin desborde, sin errores de consola, matemática y datos sin tocar (solo CSS y las funciones que dibujan), ediciones exactas.

## La pregunta que cada opción tiene que contestar con medidas
**¿Qué se ve sin bajar?** En tres pantallas: 390×844 (iPhone 13/14), 375×667 (iPhone SE de 2.ª y 3.ª generación) y 320×568. Para Hoy, medí si se ven completos, sin bajar: la cifra de horas, la tarjeta del próximo pago con «Ya pagué» y las cajitas. Para Deudas, si se ve «Debés en total» y al menos una deuda entera con su saldo. Contá cuántas tarjetas o filas quedan visibles completas. Un elemento cuenta como visible si su rectángulo entero queda por encima de la barra de pestañas.

## F1 · «Todo a la vista» (E2 + cajitas de E1)
Idea: la simplicidad de E2, con el orden de E1. Hoy cabe en una pantalla de 390×844 sin bajar.
- Base: la copia de E2 (`maq-E2/app`). Del E1 se toman las dos cajitas en fila (grid de 2 columnas; a 320 también 2 si caben sin cortar texto, si no 1).
- Hoy, de arriba a abajo: (1) cabecera compacta con «Te faltan» + horas grande (44 px) + «horas de trabajo para salir» en una línea; sin arte; (2) la fila destacada del próximo pago (E2) con «Ya pagué»; (3) las dos cajitas: «Hasta que te paguen» y «Lo que te queda» (o las dos que mejor quepan sin repetir lo de arriba; decilo); (4) filas de E2 para lo demás (los 3 pagos del mes, plata extra).
- Deudas: lista de E2 con barra fina, pero el saldo de cada fila a 22 px (números más grandes, que es lo que le gustó del carrusel).
- Tu plata: igual que E2 con las cajitas de E1 arriba.
- Arte: solo el tarrito en Tu plata, como E2.

## F2 · «Sobres» (carrusel tipo BCR + cajitas de E1)
Idea: cada deuda es un sobre grande con sus números; se pasa de lado. Hoy ordenado como E1.
- Base: la copia de E1 (`maq-E1/app`); el carrusel sale de E3 (`maquetas/E3/index.html.patch` y `maq-E3/app`).
- Deudas: «Debés en total» arriba (44 px); debajo, el carrusel de sobres al 82 % del ancho, con el borde del siguiente sobre asomando (para que se sepa que hay más), puntitos y «1 de 3». Cada sobre: franja de color de su anillo, nombre, **saldo a 40 px**, «toca pagar el 15 · ₡140,000 al mes», barra de avance y botón «Ya pagué» dentro del sobre. Debajo del carrusel, una fila «Ver todas en lista» que cambia a la lista de E2 (y vuelve). Mirá la referencia: los sobres del BCR (`imagenes/cap-cr-bcr-1.jpg`, `cap-cr-bcr-2.jpg`): copiá la idea de orden, no su diseño ni su marca.
- Hoy: horas grande arriba (como F1, sin arte), la tarjeta del próximo pago de E1, y las dos cajitas de E1.
- Tu plata: E1.
- Arte: el de cada fila de deuda, chico, dentro del sobre si ya existe; si no, sin arte.

## F3 · «Arte que se encoge» (E3 sin perder información)
Idea: el arte de E3 se queda, pero no empuja lo importante para abajo.
- Base: la copia de E3 (`maq-E3/app`).
- Hoy: el arte de la ventana arriba, como banda de 200 px a 390 (160 a 320), con la cifra de horas encima (velo de E3 para que se lea). Al bajar, la banda se encoge hasta 64 px y queda pegada arriba con la cifra chica (sticky + transformación por scroll; con `prefers-reduced-motion`, la banda arranca en su tamaño chico y no se mueve). Debajo de la banda, sin bajar: la tarjeta del próximo pago con «Ya pagué» y las dos cajitas de E1.
- Deudas: los sobres de F2 (tomá el mismo diseño: si F2 no está listo, armalo vos con la misma regla), con el arte chico de cada deuda.
- Tu plata: la banda de la mesa, que también se encoge.
- Contestá en NOTAS.md, con las medidas: ¿se resolvió el problema de E3 (perder información y tener que bajar) en 375×667?

## Qué entrega cada opción
- `scratchpad/maq-F{n}/app/` (la copia), `scratchpad/maq-F{n}/capturas/` con `hoy|deudas|plata-{390,360,320}-{dia,noche}.png` (`python3 ../shot.py app capturas 390,360,320`) y, para Hoy y Deudas, también a 375×667: `ALTO=667 python3 ../shot.py app capturas-se 375`.
- `scratchpad/maq-F{n}/NOTAS.md`: qué cambió (función y CSS), la tabla «¿Qué se ve sin bajar?» en las tres pantallas con números, pros y contras, qué pruebas del repo romperían (por nombre; no hace falta correrlas todas), textos nuevos (si hay), errores de consola y desbordes medidos, «no comprobado en iPhone».
- Al final, `python3 ../verificar-maq.py F{n}` y `python3 ../medir-maq.py F{n}` tienen que dar sin desborde y sin errores; mostrá también que `medir-maq.py F{n} --romper` sí falla (la prueba puede fallar).
- Un parche contra la v7.55 sin la línea `const WEBP=`, como los de E: `maquetas/F{n}/index.html.patch` en el repo, más NOTAS.md copiado ahí.
