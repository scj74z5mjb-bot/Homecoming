# El chanchito de las fotos de Wilmer y la tapa del tarrito (7 oct 2026)

## Lo que dijo Wilmer
«con lo del chanchito y la tapa del tarro no me gustan, parecen rastas y esa no es la muestra que te di, son líneas irregulares de verde y rojo y a veces azul, pero mira bien la foto.»

## Las fotos
Wilmer las mandó en el chat el 7 oct. Ahora están en el repo, solo como referencia interna (la segunda parece una captura de un noticiero: tiene una marca de agua):
- `imagenes/wilmer-chanchitos-1.jpg`: siete chanchitos de barro de varios tamaños sobre un piso de cerámica.
- `imagenes/wilmer-chanchitos-2.jpg`: tres chanchitos de cerca, en un taller.

## Qué muestran [V imagen, mirado el 7 oct]
- **Cuerpo:** amarillo cálido y saturado, como yema de huevo, con barniz que brilla.
- **Cara, trompa y orejas:** rojo anaranjado aplicado con pistola. Se desvanece hacia el amarillo, sin borde duro.
- **Adornos del cuerpo:** pocas líneas a mano alzada, sueltas y separadas, con mucho amarillo entre ellas:
  - zigzags temblorosos como una «W» o una «M»;
  - ondas cortas;
  - algún trazo ancho y suave.
- **Colores de las líneas:** verde, rojo anaranjado y, a veces, azul oscuro.
- **Grosor:** de fino a mediano, un poco disparejo, como una pasada rápida de pincel o de pistola.
- **Lo que no tienen:** ni rayas paralelas, ni bandas diagonales, ni un patrón que cubra todo el cuerpo.

## Por qué las pruebas de antes estaban mal
Las filas «c2 tapa tricolor» y «chanchito pintado» de `imagenes/f6-esceptico-tamano.jpg` no eran arte ni propuestas. Eran recolores rápidos que hizo el escéptico de F6 con código para una prueba de tamaño (regla 8: el código no dibuja). Además, se hicieron sin ver estas fotos: le pusieron bandas diagonales apretadas de rojo, amarillo y verde, y por eso parecen rastas.

Lo que de verdad se ve en las fotos es lo contrario: un amarillo casi limpio, con unas pocas líneas sueltas.

## Prompts para ChatGPT
Las dos imágenes son de prueba, para redes y para decidir. No entran a la app: usan colores fuera de la paleta del arte y no pasan por el script de noche. La excepción de paleta es una decisión tuya (síntesis, decisión 9).

Siguen las convenciones de `arte/prompts/`: en inglés, PNG transparente, naturaleza muerta y la sombra plana de siempre.

**Adjuntar en las dos:**
- `wilmer-chanchitos-1.jpg` y `wilmer-chanchitos-2.jpg`;
- para la P2, la imagen aprobada del chanchito: `arte/aprobadas/4-nuevas-v732/piggy-day.png`;
- para la tapa, el tarrito vacío de día: `arte/aprobadas/tarrito-v736/jar-empty-day.png`.

### P2 · El chanchito de las fotos, con el trazo de Homecoming
```
Draw ONE clay piggy bank in the Homecoming illustration style of the attached app reference (clean hand-drawn line, one uniform dark ink outline #252B3A, rounded ends, flat fills, simple 3/4 view from slightly above, like a small still life).

Copy the shape and the paint of the attached photos of Costa Rican clay piggy banks:
- Body: warm saturated yellow, like egg yolk.
- Face, snout and ears: red-orange. Where the red-orange meets the yellow, give the edge a soft, slightly wavy shape (flat colour, no gradient).
- Body decoration: only 4 to 6 loose freehand lines, spaced apart, with plenty of yellow between them: wobbly zigzags like a hand-written "W" or "M", and short waves. Colours of the lines: green, red-orange, and one dark blue. Thin to medium, slightly uneven thickness, like a quick brush stroke.
- NOT stripes, NOT parallel bands, NOT diagonal bands, NOT dense patterns, NOT flowers, NOT dots. The body is mostly plain yellow.
- Two small round eyes as simple dark dots; the coin slot on top.

One flat apricot shadow shape #F2A97E on the floor under the piggy bank.

FORMAT: square 1:1, 1440×1440 px, PNG with TRANSPARENT background (real alpha). Piggy bank centred, about 70% of the width. Nothing cropped.
AVOID: text, letters, numbers, currency symbols, logos, sunglasses or any glasses, clothes, a person, a table, a frame.
```

### Tapa · El tarrito con la tapa pintada como los chanchitos
```
Redraw the attached Homecoming jar character EXACTLY as it is (same jar, same face, same sunglasses, same line weight, same colours, same 3/4 view, same apricot floor shadow). Change ONLY the lid.

The lid: paint it like the attached Costa Rican clay piggy banks. Warm saturated yellow base. On it, 3 or 4 loose freehand lines with yellow between them: a wobbly zigzag like a hand-written "W", a short wave. Line colours: green, red-orange, and one dark blue. Thin to medium, slightly uneven thickness.
NOT stripes, NOT parallel or diagonal bands, NOT a dense pattern. The lid stays mostly plain yellow.

FORMAT: same canvas size and position as the attached jar image, PNG with TRANSPARENT background.
AVOID: text, numbers, currency symbols, logos, any change to the jar, face or glasses.
```

## Cómo revisar lo que devuelva ChatGPT
1. Ponerla al lado de las fotos. ¿Las líneas son pocas y sueltas, como en las fotos, o volvieron las bandas?
2. Bajarla a 60, 40 y 29 px, en color y en grises: es el tamaño de un ícono y de una notificación. Revisar que el amarillo y la cara roja se lean, y que las líneas no se vuelvan una mancha.
3. **Solo la tapa:**
   - Si algún día va a la app, `tarrito_niveles.py` y `cortes()` buscan la tapa por su color índigo, así que una tapa amarilla rompe ese corte.
   - El script de noche lava el verde y el rojo.
   
   Es un cambio de código y de spec, no solo de arte.

## Cómo llegué aquí
- **Qué miré:** las dos fotos, extraídas del registro de esta conversación, donde estaban en tu mensaje. La descripción sale de mirarlas, no de la prensa.
- **Qué pesé más:** tu frase «líneas irregulares… a veces azul», y lo que se ve en la foto 1: hay chanchitos con azul oscuro, y la cara y las orejas van en rojo anaranjado.
- **Supuesto:** que querés el chanchito con el trazo de Homecoming (línea tinta, colores planos), no una foto ni un dibujo realista. Si lo querés más fiel a la artesanía, con el brillo y el desvanecido de pistola, el prompt cambia.
- **Duda:** ChatGPT tiende a ordenar los patrones y convertirlos en rayas. Por eso el prompt repite qué no hacer. Puede que haga falta más de un intento.
