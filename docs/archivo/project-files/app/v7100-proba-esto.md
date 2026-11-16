# v7.100: probá esto en el iPhone

Enlace: https://beta-prueba--nacatamal.netlify.app (caché `homecoming-v7.100`). Si sigue la versión vieja, cerrá la app del todo y abrila otra vez.

La v7.100 trae también todo lo de la v7.99 (bienvenida sin «Tu compañero financiero», carro de noche, hojas con el teclado). Esa lista está en `v799-proba-esto.md`.

## 1. El recorrido de Progreso (spec 6az.3)
Vos ya viste el recorrido viejo, así que no sale solo (lo elegiste así). Para verlo: Progreso, bajá hasta el final y tocá «¿Cómo funciona esta pantalla?».
- Son 4 pasos: «Tu tarrito» (la tarjeta entera, con las horas y la barra), «Tu lista», «Tu ahorro de emergencia» (la tarjeta del ahorro hasta «Agregué» y «Usé») y «Si te equivocaste».
- Fijate que la tarjeta del recorrido quede pegada al marco, sin espacio gris en medio.

## 2. El recorrido del PRO (spec 6az.4)
Como ya tenés los grupos guardados, tampoco sale solo. Para verlo, con el PRO activo: Ajustes › Más › «Ver el recorrido otra vez». Empieza por Hoy; al llegar a Tu plata, después de sus 2 pasos siguen los 3 pasos del PRO: «Tus grupos», «Anotá un gasto» (con el puntito que late en Comida) y «Cambiá los montos».
- Fijate si el puntito sobre el monto de Comida te molesta: cae encima de las cifras.

## 3. «Pegar lo del banco» ya no está (spec 6az.8)
En Tu plata no sale el botón, con el PRO y sin el PRO. El código se queda para después de la beta.

## Para decidir viéndolo
- En tu iPhone, el paso «Tus grupos» ilumina la tarjeta de los grupos hasta la segunda fila de cajitas. La tercera fila (Gustos y «Cambiar montos») queda oscura, porque la tarjeta no cabe entera con el recuadro del recorrido.
- En un teléfono chiquito (320 × 568, como el iPhone SE viejo) es peor: en «Tus grupos» no se ve ninguna cajita, y en «Tu ahorro de emergencia» «Agregué» y «Usé» quedan debajo del recuadro.

## No comprobado en el iPhone
Todo lo probé en Chromium. Lo que más puede cambiar en el iPhone es la letra (SF Pro) y cómo Safari corre la pantalla.
