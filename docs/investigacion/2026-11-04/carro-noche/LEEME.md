# Carro de noche con focos (P101)

Pedido: Wil eligió «carro de noche con focos» en la tarjeta de App (4 nov 15:58:31Z).
Base: piezas de día de `app/stk/barrio-carro-*` en `proto/v799` (e3d8ad28).

## Piezas para App (`piezas/`)
Cada pieza de noche tiene el mismo tamaño y el mismo recorte (alfa) que su pieza de día, así que va en el mismo lugar y con la misma animación:
- `barrio-carro-cuerpo-noche.png` (683×262) en lugar de `barrio-carro-cuerpo.png`
- `barrio-carro-rueda-tras-noche.png` (120×120) y `barrio-carro-rueda-del-noche.png` (118×118)
- `barrio-carro-salpica-{1..4}-noche.png` (253×185)
- `barrio-carro-pozo.png` (la sombra dentro de los guardabarros) es la misma de día: ya es tinta oscura.

Pieza nueva: `barrio-carro-luz-noche.png` (1131×196). Es el haz del foco, el charco de luz en la calle y el brillo del stop. Va dentro de `.bz-carro`, en su propio `.bz-carro-c`, como primer hijo (antes del carro y de las ruedas), para que salte junto con el carro en el hueco. CSS exacto, en % de la caja `.bz-carro` (683×310, aspect-ratio 2509/1140): `left:-4.1%; top:36.774%; width:165.593%` (left y width en % del ancho, top en % del alto; ver `colocacion.json`). El borde de abajo del charco queda a la altura de la parte de abajo de las llantas. Con el espejo de `.bz-espejo`, la luz sale hacia donde va el carro.

Ojo de diseño: el charco de luz es parte del salto de `.bz-carro-c`, así que en el hueco (0,3 s) sube y baja con el carro, y gira con él los 3,9° de la subida. Si se prefiere fijo en la calle, App lo saca de `.bz-carro-c`; Wil decide.

Ojo 2: el centro del charco es casi opaco (5.790 px con alfa ≥ 240) y al pasar tapa la poza y las rajaduras del parche. Con `mix-blend-mode:screen` en `.bz-carro-luz` la luz suma y la poza se sigue viendo (`capturas/charco_opaco_vs_screen.jpg`, 5,1 s: izquierda sin, derecha con). Recomendado: screen. `.bz-carro-luz` no necesita más CSS: lo cubre `.bz-carro img`.

Prueba: `armar_prueba.py` copia la app, mete un segundo bloque del carro con las piezas de noche al final de `.bz-capa.bz-noche` y deja el de día igual. `shot.py` congela las animaciones y saca capturas a 440×956.

## Cómo se hizo (regla 8: el código no dibuja)
- Weave dibujó el carro de noche con los focos y la luz, las ruedas y la salpicada (`weave/`, `prompts.txt`). Se gastaron 50 créditos y quedan 563,9.
- La entrada del carro (`weave/entrada_carro_c.webp`) es la caja completa de la app (683×310 al doble): pozo, ruedas en su % de la caja y cuerpo. La primera entrada ponía las ruedas en % del alto del cuerpo (262), dentro de los guardabarros, y Weave dejaba el charco 11 px CSS arriba de las llantas. La revisión lo encontró; la versión c lo corrige.
- `piezas_noche.py` reescala la salida al lienzo de entrada, la alinea (escala y corrimiento medidos por bordes con `alinea2.py`) y recorta cada pieza con el alfa de su pieza de día. La luz es lo que Weave pintó fuera del carro, convertido a capa con alfa contra el fondo plano de Weave. Solo quedan las piezas grandes (haz y charco, y brillo del stop).
- Alineación usada: carro (1; 0,9925; 0; −4), ruedas (0,995; 0,9876; −6; −8), salpicada (1; 0,9925; 0; −5), en px del lienzo 2400×1350 (el carro va al doble de tamaño).
- Se eligió la versión c del carro: entrada corregida, el charco cae a la altura de las llantas, la luz no se pinta encima del carro y quedan las líneas de la carrocería. La b tenía las ruedas mal puestas en la entrada. En la a el haz iba al aire y el carro quedaba del mismo color que la calle.
- Capa de luz: el carro se tapa con la silueta de la caja de día (ensanchada 3 px) y solo quedan manchas de 3000 px o más, ensanchadas 6 px (haz y charco, y brillo del stop). La silueta es `carro_dia_caja.png` (pozo, ruedas y cuerpo de día armados en la caja 683×310). `piezas_noche.py` necesita Pillow, numpy y scipy.
- Las gotas verdes de la salpicada 2 de día quedaron azules de noche.

## Sin comprobar
- Solo se probó en Chromium. No se comprobó en el iPhone.
- App decide el peso final y si comprime las piezas a WebP.
