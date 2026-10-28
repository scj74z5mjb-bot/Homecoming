# Presupuesto del PRO: 3 maquetas para elegir

28 oct 2026. Diseño. Nada de esto está construido; App no construye hasta que Wil elija.

## Qué hay en esta carpeta
- `opcion-A.jpg`, `opcion-B.jpg`, `opcion-C.jpg`: cada opción en 3 pantallas, de día y de noche, a 440 px (iPhone 17 Pro Max). Arriba de cada hoja: por qué es simple y cuántos toques lleva anotar, contados desde Tu plata ya abierta. Solo B usa cajitas; A y C van en filas, para comparar.
- `investigacion-apps.md`: cómo lo hacen YNAB, Monefy, Spendee, Wallet, Mobills, Organizze, Money Lover, Goodbudget y los bancos de Costa Rica.

## Las 3 opciones
- **A · Lo básico, por grupo.** Tarjeta en Tu plata: lo que te queda del mes arriba, el botón «Anotar un gasto» y una fila por grupo con su barra. Anotar: 3 toques y el monto.
- **B · Cajitas por grupo (recomendada).** Tarjeta en Tu plata: lo que te queda del mes y una cajita por grupo con lo que le queda. Tocás la cajita donde gastaste y anotás ahí. La última cajita es «Lo básico al mes» para cambiar los montos. Anotar: 2 toques y el monto.
- **C · Tu presupuesto, como el Excel.** Página propia con «Tu mes» (entra, lo básico, deudas, ahorro, te queda) y los grupos del Excel con sus líneas (Alquiler, Luz, Súper…). Anotar: bajar hasta la línea, 2 toques y el monto. Es la más completa y la más larga de leer. En la maqueta está en la pestaña Tu plata; dónde viviría de verdad (página aparte o dentro de Tu plata) queda por decidir.

## Por qué recomiendo B
- Lo planeado y lo gastado van juntos en la misma cajita. YNAB, Mobills, Money Lover y Goodbudget lo ponen así en la misma fila (leído en sus páginas); de Spendee y Wallet solo vi resúmenes del buscador, y allá el presupuesto va en una pantalla aparte. En la v7.70 está partido.
- Es la entrada más corta que encontramos junto con Monefy (2 toques y el monto). Según la ayuda de Monefy, parece que no tiene presupuesto por grupo; un sitio de terceros dice que sí, así que queda en duda.
- Usa las cajitas que Wil ya aprobó, y a 440 px los 5 grupos caben en una pantalla (quedan 20 px sobre la barra de abajo). A 390, 360 y 320 no lo medí.

## Lo que queda para decidir (después de elegir)
1. **Un solo juego de grupos.** La v7.70 usa Comida, Pasajes o gasolina, Recibos, Gustitos; el spec 6k usa Casa, Comida, Transporte, Familia y salud, Deudas, Ahorro. Las maquetas A y B mezclan: Casa, Comida, Pasajes o gasolina, Familia y salud, Gustitos. Recomiendo esos 5 (las deudas y el ahorro ya tienen su lugar en la app).
2. **Lo que sobra a fin de mes:** se pierde y el mes arranca limpio, o se suma al otro mes. Recomiendo arrancar limpio.
3. **Tocar «Lo básico» en Hoy y «Anotá lo que gastás»** abrirían esta tarjeta. Hoy abren la hoja de siempre y la del PRO sin presupuesto.

## Datos de las maquetas
Inventados, sobre `sample()`: lo básico ₡800,000 (Casa 380,000; Comida 220,000; Pasajes 90,000; Familia y salud 60,000; Gustitos 50,000), gastado ₡520,900, quedan ₡279,100; Gustitos pasado por ₡8,900. Una barra del mismo color para todos; albaricoque solo cuando te pasás.

C usa los grupos del Excel (spec 6k), así que sus montos no calzan con A y B: ahí Familia y salud es ₡110,000 porque incluye «Salidas en familia» (₡50,000, pasada por ₡8,900), y no hay Gustitos. El total de lo básico es el mismo, ₡800,000.

Los nombres de las líneas de C («Ayuda a mamá», «Salidas en familia», «Soda y almuerzos», etc.) y «Súper Ñandú» los inventé yo para la maqueta; no salen de tu Excel.

## No comprobado
- En A, el número grande de cada fila es lo gastado y el de arriba es lo que queda. En B todo es lo que queda. Si gana A, conviene un solo criterio.
- No comprobado en iPhone: capturas de Chromium a 440×956, DPR 3.
- Las frases nuevas son propuestas: van al diccionario en español e inglés cuando se construya.
- Los toques de las otras apps salen de sus páginas de ayuda, no de un teléfono.

## B con colores (Wil eligió B a las 06:15Z y «Las dos» a las 06:16Z del 28 oct)
- `opcion-B-colores.jpg`: B con un color por grupo y la hoja para elegirlo, de día y de noche, a 440.
- La barra grande de arriba queda en el azul de la app. El azul no se ofrece para los grupos, para que ninguna barrita se confunda con ella.
- Los colores son 5 de los 6 del anillo de «Debés en total» (naranja, verde, morado, dorado, rosado). **El spec dice que esos colores son solo para el anillo; usarlos acá necesita el sí de Wil y una nota en el spec.**
- Si te pasás, la barrita queda llena en el color del grupo y dice «te pasaste» en negrita. Ya no cambia a albaricoque, porque el albaricoque se confunde con el naranja.
- **Contraste de día:** el dorado sobre la cajita da 2,9:1, debajo del 3:1 que se pide para gráficos. Los números dicen lo mismo que la barrita, así que no se pierde información, pero un dorado más oscuro sería un color nuevo y necesita aprobación.
- Las deudas con su color van en el carrusel de Deudas, que es de App. Aquí no hay maqueta de eso.
- Pendiente: la hoja de colores no marca los que ya usa otro grupo. Medido solo a 440.

## Colores de los grupos: B contra C (Wil 06:27Z: «usemos la C primero para ver que encontramos»)
- `colores-B-contra-C.jpg`: B (los del anillo, con el dorado más oscuro de día) al lado de C (paleta nueva), de día y de noche.
- C se encontró con una búsqueda que usa el validador de color del skill `dataviz`. Pide luz y saturación parejas, contraste de 3:1 sobre la cajita, distancia del azul de la barra grande y del rojo, y que se distinga cada par. Pasa de día y de noche, con un aviso: dorado y verde se parecen para daltónicos (ΔE 7,0, en la franja de 6 a 8). Por eso cada cajita lleva su nombre y cada color de la hoja también.
- C: Casa dorado #A77612 / #B17F21, Comida verde #297A4F / #37875A, Familia y salud rosado #C0688E / #D06C98, Pasajes celeste #3D93BF / #2794C6, Gustitos violeta #8867DA / #7B5FC3 (día / noche; el mismo tono en los dos).
- B no pasa: rosado y morado se parecen a simple vista (ΔE 8,0 de día, 5,4 de noche); para daltónicos se confunden dorado con naranja y rosado con verde; el naranja da 2,95:1 sobre la cajita.
- No probé Figma para esto: sus herramientas aquí no traen un validador de color. Lo ideal sería un color nuevo validado, no uno a ojo.
- Riesgo pequeño: el dorado de C de noche y el rojo de «faltante» se parecen para daltónicos. Importa solo si quedan uno al lado del otro.
- **Decisión de Wil, 06:42:29Z: C, paleta nueva.**
