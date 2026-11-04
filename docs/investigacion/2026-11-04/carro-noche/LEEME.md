# Carro de noche con focos (P101)

Pedido: Wil eligió «carro de noche con focos» en la tarjeta de App (4 nov 15:58:31Z).
Base: piezas de día de `app/stk/barrio-carro-*` en `proto/v799` (e3d8ad28).

## Piezas para App (`piezas/`)
Cada pieza de noche tiene el mismo tamaño y el mismo recorte (alfa) que su pieza de día, así que va en el mismo lugar y con la misma animación:
- `barrio-carro-cuerpo-noche.png` (683×262) en lugar de `barrio-carro-cuerpo.png`
- `barrio-carro-rueda-tras-noche.png` (120×120) y `barrio-carro-rueda-del-noche.png` (118×118)
- `barrio-carro-salpica-{1..4}-noche.png` (253×185)
- `barrio-carro-pozo.png` (la sombra dentro de los guardabarros) es la misma de día: ya es tinta oscura.

Pieza nueva: `barrio-carro-luz-noche.png` (1121×147). Es el haz del foco, el charco de luz en la calle y el brillo del stop. Va dentro de `.bz-carro`, en su propio `.bz-carro-c` y antes de las ruedas, para que salte junto con el carro en el hueco. La colocación en % de la caja del carro es `left:-2.782%; top:42.052%; width:164.129%` (ver `colocacion.json`; top va en % del alto de la caja 2509/1140). Con el espejo de `.bz-espejo`, la luz sale hacia donde va el carro.

Prueba: `armar_prueba.py` copia la app, mete un segundo bloque del carro con las piezas de noche al final de `.bz-capa.bz-noche` y deja el de día igual. `shot.py` congela las animaciones y saca capturas a 440×956.

## Cómo se hizo (regla 8: el código no dibuja)
- Weave dibujó el carro de noche con los focos y la luz, las ruedas y la salpicada (`weave/`, `prompts.txt`). Se gastaron 40 créditos y quedan 573,9.
- `piezas_noche.py` reescala la salida al lienzo de entrada, la alinea (escala y corrimiento medidos por bordes con `alinea2.py`) y recorta cada pieza con el alfa de su pieza de día. La luz es lo que Weave pintó fuera del carro, convertido a capa con alfa contra el fondo plano de Weave. Solo quedan las piezas grandes (haz y charco, y brillo del stop).
- Alineación usada: carro (1; 0,9925; 0; −5), ruedas (0,995; 0,9876; −6; −8), salpicada (1; 0,9925; 0; −5), en px del lienzo 2400×1350 (el carro va al doble de tamaño).
- Se eligió la versión b del carro: la luz cae en la calle. En la versión a el haz iba al aire y el carro quedaba del mismo color que la calle.
- Las gotas verdes de la salpicada 2 de día quedaron azules de noche.

## Sin comprobar
- Solo se probó en Chromium. No se comprobó en el iPhone.
- App decide el peso final y si comprime las piezas a WebP.
