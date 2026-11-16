# v7.102: probá esto en el iPhone

Enlace: https://beta-prueba--nacatamal.netlify.app (caché `homecoming-v7.102`). Si ves la versión vieja, cerrá la app del todo y abrila otra vez.

La v7.102 trae todo lo de la v7.101 (lista en `v7101-proba-esto.md`), más dos cosas que elegiste el 5 nov.

## 1. El historial, igual que B en todas partes
- Tocá una tarjeta, unas cuotas y un préstamo. En los tres, «Historial de pagos» va de título y «Pagaste en total» queda debajo del número grande.
- En Progreso, «Historial de pagos» también tiene «Pagaste en total» debajo del número.
- Si borraste una deuda que tenía pagos, su historial también va así.

## 2. Otros (con el PRO)
- En Tu plata, abrí Otros o cualquier grupo con gastos. Debajo de «Lo gastado» y el número vas a ver:
  - «de ₡… que gastaste en total»
  - «Hasta tu día de pago»
  - una barra gris con la parte del grupo.
- En inglés: «of ₡… you spent in total» y «Until payday».

## Para decidir viéndolo
- **«Lo que anotaste»** (la hoja con todos los gastos) no lleva esas dos líneas ni la barra. El número sería el mismo y la barra estaría llena. Lo decidí yo; si lo querés igual, se cambia.
- **La barra de los grupos con color** (Comida, Gustos…) es gris, como en la maqueta que viste de Otros. Si la querés del color del grupo, se cambia.
- **En un teléfono angosto (320 px)**, «de ₡… que gastaste en total» se parte en dos renglones cuando el monto pasa de ₡1,000,000. A 360 px o más cabe en uno.
- **Con los grupos armados**, Tu plata no muestra la fila «Lo que anotaste». Así, el total «de ₡… que gastaste en total» no aparece en otro lado de esa pantalla.

## Revisado
- Prueba nueva de otro agente: v7102test, 7 de 7 con las dos letras. Falla con la v7.101.
- Esa prueba halló un error mío: un comentario de código se veía como texto en las hojas de los grupos. Ya está arreglado.
- Revisiones aparte: `revision/v7102-revisor-2026-11-05.md` (Fable) y `revision/v7102-revisor2-2026-11-05.md` (modelo grande).

## No comprobado en el iPhone
Todo lo probé en Chromium. La letra de Apple (SF Pro) puede partir la línea en inglés en dos renglones.
