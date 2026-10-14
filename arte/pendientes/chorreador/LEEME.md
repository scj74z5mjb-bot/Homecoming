# Chorreador de café (A5, pieza 3, hecha en Astra) · 14 oct

- `chorreador-original.png`: 1448 × 1086, RGBA, tal como la mandó Wilmer (sin tocar).
- `chorreador-limpio.png`: lo mismo con los 19 146 píxeles de alfa 1 a 7 puestos en 0 (alfa 0, color 0). Los píxeles con alfa 8 o más están intactos (comprobado). Es la copia que se usaría.

Comprobado con Pillow y numpy el 14 oct:
- Fondo transparente de verdad: 68,3 % de los píxeles con alfa 0 y las cuatro esquinas con alfa 0.
- Las «manchas amarillas» que se ven en algunos visores son 6 061 píxeles de color (254, 247, 14) con alfa de 1 a 7 de 255 (casi invisibles), debajo de la sombra (y de 1030 a 1085, x de 221 a 1311). Compuestos sobre fondo claro y oscuro no se ven; se quitaron en la copia limpia. No hace falta otra ronda por eso.
- Dibujo: la caja del dibujo (alfa > 0, ya limpia) va de x 222 a 1314 y de y 247 a 1040: 75 % del ancho, 23 % vacío arriba, nada cortado.

Contra el prompt (A5, chorreador). **Wilmer aclaró (14 oct) que la taza de peltre con flor la pidió él y que la hizo en Astra, no en ChatGPT: la taza queda y no cuenta como desvío.** Lo demás:
- La flor mide unos 100 px de ancho (más del 3 % del ancho): a 96 × 72 px puede verse como una mancha durazno (sin probar).
- El café dentro de la olla es albaricoque (252, 170, 117) y no el elipse durazno #F8DCC8 del prompt.
- Cumple: tres gotas albaricoque en línea, olla índigo con borde crema (la masa índigo grande), bolsa de tela crema con aro celeste, sombra albaricoque, contorno de tinta parejo, sin texto.
- Las «manchas amarillas» de la limpieza no son las gotas: son píxeles casi invisibles debajo de la sombra (y > 1030).

No comprobado: cómo se ve a 96 × 72 px dentro de la tarjeta de Hoy.
