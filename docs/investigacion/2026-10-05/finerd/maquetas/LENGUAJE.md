# Lenguaje de diseño de Homecoming (borrador, 7 oct)

Lo que Wilmer fue decidiendo en las rondas de maquetas E, F, G y H, con sus palabras. Es la base de los encargos de las pantallas que faltan. **No es el spec:** cada punto pasa al spec (`docs/HOMECOMING-v7-SPEC.md`) antes de tocar la app (regla 1).

## Decidido

1. **Hoy es H2.** Arriba va el arte de la ventana, reducido a una franja, dentro de la tarjeta del próximo pago. La tarjeta lleva el monto grande, «Ya pagué» y «Ver los 3 pagos del mes» adentro. Debajo va «¿Te cayó plata extra?» como fila. «¿Cómo funciona esta pantalla?» va al final.
   - «g2 el arte reducido se ve top».
   - «h2 es mi gallo».
2. **Cajitas de información en 2 × 2.**
   - Toda la cajita se toca. Lleva «›» arriba a la derecha y no lleva texto de enlace.
   - En Hoy van cuatro: horas de trabajo, hasta que te paguen, ahorro de emergencia y cuánto del camino llevás.
   - Debajo de 360 px de ancho, van en columna.
   - «es más el aspecto de ponerle flechas para que el usuario lo tome».
   - «esas 4 me gustan».
3. **Densidad dinámica.**
   - Siempre normal. Con pantalla pequeña (menos de 700 px de alto o de 375 de ancho) se compacta sola.
   - Se decide al abrir y al girar el teléfono, no al bajar.
   - A quien tiene letra grande no se le achica la letra: solo se quita relleno, o las cajitas van en columna.
   - «hagámoslo dinámico, siempre normal, si detectamos letra grande del usuario o pantalla pequeña, que se compacte».
4. **Listas con dos vistas.** Deudas arranca en carrusel y cambia a lista con un toque.
   - «si me gustó la opción de verlas en lista o carrusel».
   - «que arranque en carrusel».
5. **Gráficos grandes y claros.**
   - La dona de «Debés en total» ocupa cerca del 72 % del ancho, con el total en el centro.
   - Los porcentajes van afuera, en tinta. El color del pedazo va al lado del número, nunca debajo de la letra.
   - «quiero que sea más grande como finerd».
   - «si perfecto todo».
6. **El arte lo dibuja el modelo de imagen** (regla 8). En las tarjetas va recortado en franja. De noche tiene su propia versión, por ejemplo la ventana con luna (`prompt-ventana-luna.md`, por generar).
   - «podríamos generar una imagen de noche igual pero con la luna en vez del sol».
7. **En pantallas pequeñas se baja, y está bien.** Lo que importa es que el pago y «Ya pagué» se vean sin bajar.
   - «en iphone se pues que tengan que scrollear, no?».
8. **Rechazado:**
   - Las horas como cifra gigante en Hoy (ronda F).
   - Los «sobres» del BCR como dirección de diseño: fue un comentario, no un pedido.
   - Los porcentajes dentro del aro de la dona: con los colores de ahora no se leen.

## Abierto (decide Wilmer)

- **Rótulos:** H2 mezcla dos estilos. Las tarjetas de E3 los llevan en MAYÚSCULA chica y las cajitas de E1 en minúscula. Hay que escoger uno para toda la app.
- **Filas con ícono o sin ícono:** en G1 («las opciones horizontales») las filas llevan ícono. En H2 «¿Te cayó plata extra?» no lo lleva.
- **«Ya pagué» en albaricoque** (H2, como E3) o en azul, el botón principal del resto de la app.
- **Avisos que salieron de Hoy:**
  - la tasa supuesta;
  - las compras a cuotas;
  - lo que vale tu hora.
  
  Hoy solo están en la hoja de cada deuda o en ninguna parte.
- **Cajita de ahorro con ₡0:** hoy abre una lista vacía.
- **Letra del iPhone (tamaño de texto):** hoy la app no lo sigue. ¿Debería?

## Cómo se mide (aprendido)

- **iPhone con la app instalada:** 47 px arriba (barra de estado) y 34 abajo (rayita), según los valores de Apple; no medidos en un teléfono. Las capturas sin esas barras se rotulan como tales.
- **Base de las maquetas nuevas:** la versión más nueva del prototipo, v7.57 en `proto/l-cambiar`, no la v7.55. En v7.57:
  - Tu plata trae «Tu mes».
  - «Hasta que te paguen» lleva a Tu plata, a «Cuando te pagan, en este orden». El recibo se fue.
  - Ajustes es una pantalla.
- **Para los agentes:** se les da una copia de `index.html` sin la línea `const WEBP=` y solo buscan ahí.
- **Cada medida tiene que poder fallar:** se muestra fallando una vez.

## Pantallas (v7.57) y su estado

| Pantalla | Estado |
|---|---|
| Hoy | H2 decidido, sobre v7.55: hay que pasarlo a v7.57 |
| Deudas y la dona | Decidido, sobre v7.55: hay que pasarlo a v7.57 |
| Tu plata (`vSavings`, con «Tu mes») | Falta |
| Progreso (`vProgress`: camino, tarrito, logros) | Falta |
| Hojas de todos los días: «Ya pagué» (`shPay`), pagos del mes (`shMonth`), una deuda (`shDebt`, `shHist`), plata extra (`shExtra`) | Falta |
| Armá tu plan (5 pasos, `wiz*`) | Falta |
| Bienvenida y primeras preguntas (`onb*`; la casa animada ya está aprobada) | Falta alinear |
| Ajustes (`vSettings`), respaldo (`shSync*`), gastos del año (`shYearly*`), ¿Y si…? (`shWhatIf`), álbum (`shAlbum`, `shStk`), lo básico (`shEss`), ahorro (`shFund`, `shFundLog`), camino (`shWay`) | Falta |
