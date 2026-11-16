# Objetos de la bienvenida v8, hechos en Weave (13 nov 2026)

Wil aprobó dos corridas en la tarjeta del hilo (15:41:53Z, «Aprobar las dos», 21 créditos). Quedaron unos 413 créditos en el espacio (dato de la herramienta al correr).

| Juego | Modelo en Weave | Créditos | Corrida | Archivo crudo |
|---|---|---|---|---|
| «Juego suave» | GPT Image 2.6, 1536×1024, fondo transparente, calidad alta | 11 | 70baa07c-554e-4287-9a3e-d67ad85a9841 | `crudo/juego-gpt-image-26.png` |
| «Juego con brillo» | Nano Banana 2.1, 2K, 3:2, sobre verde puro | 10 | 8ed167bd-2b96-40d5-8e1a-61ca503875b3 | `crudo/juego-nano-banana-21.png` |

No se usó ninguna imagen de referencia (tampoco la captura de Cushion): el estilo va descrito con palabras.
Recraft 4.1 Vector no se pudo correr: Weave pide que Wil lo acepte una vez dentro de la app de Weave.

`cortar.py` recorta cada hoja en seis piezas con fondo transparente (`suave/`, `brillo/`; png y webp, lado mayor 480 px) y las achica. No dibuja nada. Al «Juego con brillo» le quita el verde del fondo y el que queda en el borde; sus webp van sin pérdida (con pérdida volvía un filo verdoso de 1 px).

## Pedido (el mismo para los dos; solo cambia la frase del fondo)

A sheet of six separate small illustration objects on a fully transparent background [Nano Banana: on a perfectly uniform solid pure green background (#00FF00, flat, no gradient, no vignette)], arranged in a loose 3 by 2 grid with generous empty space between them, nothing overlapping, nothing touching the edges.

Style: flat vector illustration for a modern personal finance app, in the spirit of friendly fintech onboarding art. Simple rounded geometric shapes. NO outlines, no ink line, no hand-drawn texture, no paper grain, no 3D render, no drop shadows, no ground. Each object uses only two or three flat tones of one colour, plus one soft lighter diagonal band as a highlight. Calm, warm, slightly playful. Each object is tilted a few degrees, as if floating weightless. No text, no letters, no numbers, no currency symbols, no faces, no characters, no emojis. [Nano Banana: No green anywhere inside the objects.]

Palette (use only these): apricot orange #F2A97E, soft peach #F8DCC8, cream #F6F1E7, pale sky blue #DBE5F1, indigo #304DB5 (indigo only for small accents).

The six objects:
1. An arched door standing slightly ajar, apricot orange with a peach highlight band and a small round cream knob.
2. A simple key with a round ring head and two teeth, cream with a pale sky blue shade.
3. A round clock with two plain hands and no numerals, pale sky blue face, indigo hands, cream rim.
4. A thick coin seen at a three-quarter angle, apricot with a peach rim, blank face with one plain raised circle.
5. A rounded piggy bank seen from the side with a coin slot on top, soft peach with apricot ears and feet, a single tiny indigo dot for the eye.
6. A tiny simple house with a pitched roof and one arched door, cream walls, pale sky blue roof, apricot door.

All six must look like one matching set: same level of simplicity, same corner roundness, same highlight treatment, similar visual size.

## Ronda plana (13 nov 2026, 16:39Z)

Wil, 16:38Z: «Juego suave pero haz otra ronda de imagenes flat como las cushion». Aprobó en tarjeta las dos corridas (22 créditos). La herramienta dijo que quedan unos 391 créditos.

Las dos con el modelo de imagen del «Juego suave», 1536×1024, fondo transparente, calidad alta, sin imagen de referencia. Mismos seis objetos, misma paleta, misma cuadrícula de 3×2.

- «Juego plano» (`plano/`, `crudo/juego-plano.png`, corrida `20e36815-675b-492a-b2c6-1116cb624941`). Lo que cambia en el pedido: "completely flat 2D vector illustration, like cut paper shapes. NO gradients, NO highlight bands, NO shine, NO bevels, NO 3D thickness, NO perspective, NO outlines, NO texture, NO shadows. Each object is seen straight from the front." Puerta con panel interior más oscuro y perilla crema; moneda de frente con anillo y círculo durazno al centro; chanchito de lado.
- «Juego plano con una capa» (`plano-capa/`, `crudo/juego-plano-capa.png`, corrida `f41ce4a9-7b55-4a09-b1ee-cb7aac59591e`). Igual, pero: "The only depth allowed is ONE hard-edged flat shape in a slightly darker shade of the same colour along one side of each object, like a second layer of cut paper." Puerta entreabierta con el vano durazno; moneda con un poco de ángulo.

`cortar.py` corta los cuatro juegos. Página para Wil: `pagina-plano/` (`armar.sh`, `lamina.py` pone los nombres y los fondos, `demo.py` la prueba de movimiento, `ver-demo.js` la mide a 440 y 320).
Ningún juego plano está elegido hasta que Wil escoja.

## Íconos nuevos (13 nov 2026, 18:59Z)

Wil, 18:55Z: «genera mas iconos para los objetos, como los que ya hemos generado antes pero en el estilo suave plano que tenemos ahora, es reutilzarlos». 18:58Z: «El costo es equis dale», y aprobó en tarjeta las cuatro corridas (44 créditos; la herramienta dijo que quedan unos 347). Leí «suave plano» como «Juego plano».

Cuatro hojas de seis, mismo modelo y parámetros de la ronda plana. Esta vez CON imagen de referencia de estilo: la hoja `crudo/juego-plano.png` (propia). Pedidos exactos en `pedidos-iconos.json`. Hojas en `crudo-iconos/`; piezas a tamaño natural en `iconos/<hoja>/` (`cortar-iconos.py`).

| Hoja | Corrida | Íconos |
|---|---|---|
| plata | 7f39066d-3a5a-4f8c-97ab-00edf5fd6e27 | billetera, tarjetas, recibo, calculadora, sobre, tarrito |
| casa | 8def2550-561a-44f8-b809-36fdceb939d9 | lámpara, ventana, mecedora, planta, taza, tendedero |
| tiempo | 4a6d236b-5f56-4b48-a847-4ef0bfd44328 | calendario, reloj de arena, sol, sombrilla, balanza, dominó |
| camino | 6e13b69d-5fdb-4683-ae99-33f4792ae396 | puerta entreabierta, mapa, alas, moneda en paracaídas, eslabón roto, colchón |

Fuera a propósito: tamal (pide verde) y gallo (personaje). Página para Wil: `pagina-iconos/`.

## Íconos para hoja clara y seis nuevos (13 nov 2026, 19:49Z)

Wil, chat del project, 19:38Z a 19:39Z: «agarrá los que no están apareciendo en la hoja clara e intentá hacerlos una vez más… que no se vean transparentes en la hoja clara. Si no, los desechamos y ya da igual. Lo otro que sí quiero que metas es el chorreador de café… puedes utilizar los créditos que necesites y empezar a implementarlos». «Mejor dicho el cuadro con el sloth y chanchito» «Y la perrita» «Esos tres». En el hilo, 19:48Z: «Apruebo las 4 y manda la foto para que quede lo mas parecida posible por favor» y «Es un detalle personal».

Cuatro hojas de seis, mismo modelo y parámetros de las rondas planas, con `crudo/juego-plano.png` como referencia de estilo. 44 créditos; la herramienta dijo que quedan unos 303. Pedidos exactos en `pedidos-claros.json`. Hojas en `crudo-claros/`; piezas a tamaño natural en `claros/<hoja>/` (`cortar-claros.py`).

Regla de color de estas hojas: nada de crema, blanco ni neutro muy claro. Albaricoque #F2A97E, albaricoque oscuro #E4844C, celeste #BCD0EE, índigo #304DB5; durazno solo en detalles interiores.

| Hoja | Corrida | Íconos |
|---|---|---|
| clara-1 | 2c0a95cc-b4b1-4048-95d2-179fdb1f660e | llave, reloj, casita, calendario, reloj de arena, dominó |
| clara-2 | 78176ea0-49ed-4d3f-9ee4-e39cc0c3757b | recibo, sobre, lámpara, ventana, taza, tendedero |
| clara-3 | a83ca563-6ce8-4eed-99c4-38a7083a3d67 | sombrilla, balanza, mapa, moneda en paracaídas, eslabón roto, colchón |
| nuevos | c392a71a-f95f-49e6-89b4-cd7b669a5e73 | chorreador, cuadro con perezoso y chanchito, perrita, avioncito de billete, bolsa del súper, mano con la moneda |

La hoja `nuevos` llevó una segunda imagen de referencia, solo para la perrita: la foto de Wil `diseno/zaguate-referencias/3-foto-perro-b.png` (él lo pidió). Se subió al archivo de Figma de referencias (nodo 22:2) para tener una dirección https. Para la perrita se permitió un tono fuera de la paleta: café anaranjado #B5613A.

Medida (borde de cada pieza con contraste menor que 1,15 a 1 contra la crema #F6F1E7): antes, de 38 % a 99 % en los 18; después, 0 % en los 24. El 10 % peor del borde queda entre 1,23 y 1,77 a 1 (perrita 2,91).
Página para Wil: `pagina-claros/`. «Alas» queda descartada. Sin rehacer (ya se veían completos): puerta, puerta entreabierta, moneda, chanchito, billetera, tarjetas, calculadora, tarrito, mecedora, planta, sol.


## Seis suaves rehechos y dos piezas grandes (13 nov 2026, 20:07Z)

Wil, hilo, 20:05:53Z: «lo usamos en todas las hojas» (los rehechos sin crema) y «apruebo las dos corridas… la casa con la puerta también, con el diseño que íbamos llevando como para mantener eso, pero al estilo suave plano».

Dos hojas, mismo modelo y parámetros. 22 créditos; la herramienta dijo que quedan unos 281. Pedidos exactos en `pedidos-claros.json` (`suaves`, `grandes`). Hojas en `crudo-claros/`; piezas en `claros/suaves/` y `claros/grandes/`.

| Hoja | Corrida | Piezas |
|---|---|---|
| suaves | 50178b98-0b73-4315-8f6e-7fb95636697b | planta, tarjetas, calculadora, tarrito, chanchito, chorreador-2 |
| grandes | 38415115-1a96-4784-8c90-9b5498594e5b | puerta-grande (634×721), casita-grande (673×701) |

- `suaves` usó un celeste más fuerte (#B4C9EE). Medida contra la crema (borde con contraste menor que 1,3 a 1): antes 49 % a 100 % en los cinco; después 0 %. El 10 % peor del borde queda en 1,51 a 1,62 a 1.
- `chorreador-2`: postes rectos y base; la bolsa sigue pareciendo un cono. Wil escoge entre el primero y el segundo.
- `grandes` llevó tres referencias: la hoja de estilo, la hoja `clara-1` (por la casita) y la hoja `camino` (por la puerta entreabierta). La casita salió igual a la chica. LA PUERTA SALIÓ CERRADA, con marco durazno: no es la entreabierta que se pidió. No se usa hasta que Wil decida.
- Juego final: `juego-v8/` (35 íconos y `casita-grande`). Láminas de la página: `pagina-claros/lamina2.py`.


## La puerta abierta grande, con la forma de la puerta original (13 nov 2026, 21:21Z)

Wil, chat, 21:18:15Z: «Gasta los créditos de la puerta… para que sea como la puerta que teníamos originalmente, si te parece, o no sé si es muy feo así, dime». En el mismo mensaje escogió el PRIMER chorreador («el segundo se ve feo»): `juego-v8/chorreador.*` ya es el primero.

Una hoja, mismo modelo y parámetros. 11 créditos; la herramienta dijo que quedan unos 270. Pedido exacto en `pedidos-claros.json` (`puertas`). Hoja en `crudo-claros/puertas.png`; piezas en `claros/puertas/`.

| Hoja | Corrida | Piezas |
|---|---|---|
| puertas | 6800e4af-6888-4492-9e77-8bf57c509658 | puerta-abierta-albaricoque (593×880), puerta-abierta-indigo (592×880) |

- Dos referencias: la hoja de estilo y `arte/aprobadas/1-nuevas-11-dia/door-day.png` (arte propio de la app, solo por la FORMA: marco recto, hoja abierta con dos paneles, perilla). Se subió al archivo de Figma de referencias (nodo 23:2).
- Medida (borde con contraste menor que 1,3 a 1): hoja albaricoque, 0 % sobre crema, índigo de día y noche. Hoja índigo: 48 % sobre el índigo de día (el 10 % peor del borde queda en 1,02 a 1): la hoja se pierde en ese fondo.
- Sin voto de Wil: cuál de las dos se usa. Mientras tanto no entra en `juego-v8/`, que sigue con `puerta` (arco, cerrada) y `puerta-entreabierta`.
