# v7.105: probá esto en el iPhone

Enlace: https://beta-prueba--nacatamal.netlify.app (caché `homecoming-v7.105`). Si ves la versión vieja, cerrá la app del todo y abrila otra vez.

La v7.105 trae todo lo de la v7.104 (lista en `v7104-proba-esto.md`), más tres cosas que viste en tu iPhone. No hay texto nuevo ni matemática nueva.

## 1. El teclado en «Cuánto va a cada grupo» (6be.1)
- Abrí Tu plata → «Cuánto va a cada grupo» y tocá un monto. Con el teclado abierto, debajo de la hoja ya no se tiene que ver Tu plata de fondo alrededor de la barra flotante de iOS 26 (˄ ˅ ✓). Se ve el color de la hoja.
- Probalo de día y de noche. Probalo también en «Ya pagué» y en «Anotar un pago extra».
- «Guardar» sigue al final de la lista, como antes (99-Q2). Si lo querés pegado junto al total, es otra pregunta: se pierden unos 80 px de grupos.

## 2. El recorrido del PRO sale apenas lo prendés (6be.2)
- Con grupos ya guardados: apagá el PRO en su hoja y prendelo con «Activar». La app pasa a Tu plata y el recorrido del PRO sale enseguida, aunque ya lo hayas visto.
- Sin grupos (o con grupos que ya no suman lo básico): «Activar» abre «Cuánto va a cada grupo». Al guardar, el recorrido del PRO sale enseguida.
- Si todavía no viste el recorrido de Hoy, el del PRO no sale; queda pendiente para después.

## 3. El lápiz en el nombre del grupo (6be.3)
- En «Cuánto va a cada grupo» el nombre ya no tiene la raya de puntos. A la derecha va un lápiz pequeño, 2 px más arriba que el centro de las letras, como pediste.
- Tocar el lápiz es tocar el nombre: se abre la edición y el lápiz se esconde. La fila no se mueve al tocarla.
- Un nombre largo termina en «…» antes del lápiz.

## Para que decidás viéndolo (no lo cambié)
- **Distancia del lápiz:** está a 6 px del nombre. Leí «más centradito» como subirlo 2 px, no como acercarlo. Si querías otra cosa, decime.
- **H5:** si dejaste el recorrido de Tu plata a medias (en el paso 2) y después prendés el PRO, al terminar el del PRO el de Tu plata empieza otra vez en el paso 1, no donde quedó. Es raro y no es grave.
- **H6:** con el iPhone de lado en Safari (sin instalar), el fondo bajo la hoja con el teclado es más ancho que la hoja. Instalada la app queda vertical y no pasa.
- **H7:** si al prender el PRO hay otra hoja abierta en ese mismo instante, el recorrido no sale ni queda pendiente. El revisor no encontró cómo llegar ahí con el dedo.
- **PRO que llega de otro teléfono:** si el PRO se prende porque llegó del respaldo, el recorrido no sale solo. Solo sale al tocar «Activar».

## Revisado
- Pruebas nuevas de otro agente: teclado (aw-d), recorrido del PRO y lápiz (v7105test), y el foco y el área del lápiz (v7105foco, escrita por el revisor). Fallan con la v7.104.
- `mathcheck`: sin cambios de matemática en esta versión.
- Revisiones aparte: `revision/v7105-revisor-2026-11-06.md` (Fable) y `revision/v7105-revisor2-2026-11-06.md` (modelo grande, dos vueltas). Los arreglos de la primera vuelta los volvió a mirar el modelo grande.

## No comprobado en el iPhone
Todo lo probé en Chromium con un teclado simulado. El hueco del teclado de iOS 26 solo se confirma en tu iPhone. Tampoco está comprobado con la letra de Apple.
