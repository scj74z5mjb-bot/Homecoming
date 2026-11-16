# v7.103: probá esto en el iPhone

Enlace: https://beta-prueba--nacatamal.netlify.app (caché `homecoming-v7.103`). Si ves la versión vieja, cerrá la app del todo y abrila otra vez.

La v7.103 trae todo lo de la v7.102 (lista en `v7102-proba-esto.md`), más las dos cosas que elegiste el 6 nov con tus capturas.

## 1. La barra de cada grupo, con su color
- En Tu plata, abrí Comida, Gustos o cualquier grupo con color. La barra debajo de «Hasta tu día de pago» va del color del grupo (el mismo de su puntito).
- Otros no tiene color: su barra sigue gris.
- Probalo también de noche.

## 2. «Lo que anotaste» con los grupos armados
- En Tu plata, debajo de «Otros, hasta tu día de pago», ahora está la fila «Lo que anotaste» con el total y ›. Abre la hoja con todos los gastos.
- Ese total es el mismo número de «de ₡… que gastaste en total» en la hoja de cada grupo.
- Si no tenés nada en Otros, la fila va directo debajo de las cajitas, con el mismo aire que lleva Otros.
- Si no anotaste nada, la fila no sale.

## Para decidir viéndolo
- **A 320 px (iPhone SE) con la letra ancha**, «Lo que anotaste» se parte en dos renglones. «Otros, hasta tu día de pago» también. No se sale de la pantalla. La fila sin grupos ya hacía lo mismo antes. A 360 px o más cabe en uno. En tu iPhone (440) cabe.

## Revisado
- Prueba nueva de otro agente: v7103test, 7 de 7 con las dos letras. Falla con la v7.102.
- Dos revisiones aparte: `revision/v7103-revisor-2026-11-06.md` (Fable) y `revision/v7103-revisor2-2026-11-06.md` (modelo grande). Las dos dicen que se puede subir.
- Fable halló que sin Otros la fila quedaba pegada a las cajitas (0 px). Ya va con 12 px. El modelo grande lo midió y otro agente le hizo una prueba que falla sin el arreglo.

## No comprobado en el iPhone
Todo lo probé en Chromium. La letra de Apple (SF Pro) puede partir las filas en dos renglones a 320.
