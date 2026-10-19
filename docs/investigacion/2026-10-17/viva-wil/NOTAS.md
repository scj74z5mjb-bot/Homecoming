# Bienvenida viva: lo que pidió Wilmer al verla (17 oct, 22:19Z; libro VIVA-17)

Pedido con sus palabras en `docs/DECISIONES.md`, fila VIVA-17. Arte en Weave con su permiso del 17 oct, 17:34Z («Genéralo todo con cada detalle, no importa los créditos»). Salidas en `/mnt/project-files/diseno/weave-17oct-viva/` (no en git por peso). Regla 8: el código recorta, alinea y mueve; no dibuja.

## Vuelo: qué dicen las fuentes
- Los pájaros chicos alternan aleteo con pausas de alas cerradas (vuelo «bounding»); los zorzales mezclan aleteo y pausas, y la guía de aves describe el vuelo del zorzal común como «jerky, and not very undulated» (Usherwood 2016, PMC5042028; Cochran et al., zorzales del Nuevo Mundo; birdid.no). No hallé un estudio del yigüirro mismo.
- Animación: un ciclo de aleteo tiene unas 8 fases, mitad bajada y mitad subida; las alas grandes y abiertas al bajar, chicas y dobladas al subir; la cabeza quieta (DreamWorks, «Flap Flap Away»; Animation Mentor; Tuts+). Animar solo arriba y abajo es el error común.
- El vuelo de hoy: 4 cuadros que cambian de cuerpo entre sí (1-2-3-2-1-4-4, 90 ms), siempre al mismo ritmo y en línea recta: el «clap, clap» que vio Wilmer.

## Corridas (el modelo de imagen de siempre en Weave salvo que se diga; créditos)
| Qué | Corrida | Créditos | Resultado |
|---|---|---|---|
| Hoja de 8 cuadros (2K) | 5e405d61 | 5 | `aleteo-nb21.png`: cuadros 1≈2 y 3≈4; el cuerpo cambia |
| Hoja de 8 cuadros (el modelo de imagen más caro de Weave, 2K) | 883d47e6 | 11 | `aleteo-pro.png`: algo mejor (subida y plegado), mismo problema |
| Cuadro a cuadro desde el plegado de la hoja del modelo caro (1K): a arriba, b 45°, c nivel, d abajo, e subida plegando, f subida alta, g plegado | 13562d9c, e1f5d0d4, 262b4a8d, 40742088, 6b268fce, c83b04bf, 75bf7471 | 24,5 | a, b y c salieron casi iguales (alas arriba); d cambia el pecho; e y g buenos; f ≈ a |
| Ediciones desde a: abajo, nivel, 30° | 200a50d8, 35c23a3e, dc3b3e7c | 10,5 | terminadas; de aquí y de las siguientes salen los 7 cuadros finales (`recortes/cuadros.json`) |
| Nubes de día más esponjosas, línea clara (2K) | 5b4ef37f | 5 | usada: `piezas-nubes/` |
| Más ediciones del aleteo (abajo4, abajo5, subida2, plegado2) y una hoja del modelo caro (22:32–22:34Z) | en el registro de la sesión | ~28,5 | las que están en `recortes/` |
| Colita: la perrita con la cola arriba, edición de la calle de día y después de la de noche (2K) | en el registro de la sesión | 10 | `cola/` (`cola_pieza.py`) |
| Carro tipo Tercel genérico, sin marca: a (de lado, sobre verde), b (entero, con ruedas) y c (sin ruedas, editado de b), 2K | en el registro de la sesión | 15 | b y c en `carro/` (`carro_piezas.py`); a no se usa en las piezas |
| Hoja de salpicada de agua en 4 cuadros (2K) | en el registro de la sesión | 5 | `carro/salpica-hoja.png` |
| Hueco con agua al centro de la calle, edición de la calle de día (2K) | en el registro de la sesión | 5 | `carro/hueco-escena-1.png`; desde el 19 oct no se usa (solo con `CHARCO=nuevo`) |

Las filas sin id son mías del 17 oct en la noche; no anoté el id de la corrida al hacerlas (error: va en la fila desde ahora). Los créditos de esas filas son el costo que Weave pidió confirmar, no el saldo medido.

**Error mío:** en las dos hojas de 8 cuadros mandé como «Image 1, la calle de día» la hoja del cable A (`rxddvc46…`), no la calle (`stjockz…`). El estilo salió igual porque la otra referencia era la hoja de vuelo; desde los cuadros sueltos uso la calle correcta.

## El carro que cae en el hueco (Wilmer, 17 oct, 22:19Z: «¿Qué pasó con el carro?… que se iba en el hueco… hay que crear muchos cuadros»)
- **19 oct: más grande y en el charco que ya estaba.** Wilmer, 19:13Z, con una captura de la maqueta: «ese carro es sumamente pequeño, no es tamaño proporcional a las casas, perro, calle, nada. Y pasa encima de un hueco nuevo al que ya estaba. Podemos usar el que ya está o habrá que usar el que pusiste? Para tomarlo en cuenta para la vista de noche por que la luna se refleja en el. Arregla esto.» Medí la escena: la puerta mide unos 428 px de alto y la bici unos 395 de largo, o sea unos 205 a 225 px por metro. El carro pasó de 460 a 720 px (unos 3,3 m de largo y 1,5 m de alto; 30 % del ancho de la escena). Cae en el tercio izquierdo del charco de la escena, en x 1830 (de 1720 a 1940 baja la llanta, 28 px de hondo): el Pro Max muestra hasta x 2016 y los otros tamaños hasta 2182, así que se ve en los cinco. No hay pieza de hueco; el labio es la misma escena. Como el charco está de día y de noche, cambiar el tema ya no hace aparecer ni desaparecer nada. `CHARCO=nuevo LARGO=460` rehace lo de antes. Lo de abajo cuenta cómo era hasta el 19 oct.
- **Por qué un hueco nuevo (hasta el 19 oct):** el charco grande de la escena (x 1683–2247 de 2400) queda casi entero fuera de la pantalla en el iPhone de Wilmer (440 × 956: la Q muestra hasta el 84–87 % del ancho). Weave hizo un hueco con agua al centro de la calle (x ≈ 1356, el 56,5 %), que se ve en los cinco tamaños (`../bienvenida-app/chk_carro.py`).
- **Regla 8:** el carro es arte de Weave (carrocería sin ruedas y ruedas del mismo lienzo). `carro_piezas.py` recorta, separa el relleno oscuro de los arcos (para que las ruedas queden delante de él y detrás de la carrocería) y mide las ruedas con un círculo. Donde la carrocería tapaba la llanta, rellena el anillo de goma copiando la misma llanta girada media vuelta (solo más allá de 0,7 del radio; en la corrida final no hizo falta ningún píxel). Eso es copiar arte, no dibujar; lo anoto porque está en el borde.
- **Movimiento** (`carro_anim.py`): el carro entra por la izquierda a velocidad constante; cada rueda baja al pasar por el hueco (24 px de la escena de 2400, con forma de coseno); la carrocería sigue a las ruedas con un resorte amortiguado (rebota y se asienta) y cabecea; frena un poco al caer y recupera; las ruedas giran según lo que avanzan. Se simula a 240 por segundo y se muestrea a 60 por segundo cerca de cada caída (de 0,1 s antes a 1,4 s después) y a 20 por segundo el resto: son fotogramas de CSS, no JS. Con cada caída, 4 cuadros de salpicada de Weave, de 90 ms cada uno (la de atrás al 75 %). Una franja de la calle (el «labio») va delante de la rueda para que se hunda en el agua y no flote encima.
- Pasa cada 25 s, 4 s después de que entra la escena. Tardaba 6,1 s en cruzar; el grande, en el charco, 6,7 s.
- **Solo de día.** De noche no hay carro, porque Wilmer dijo «de noche se ve precioso así como está». Lectura mía.
- **Abierto:** ¿carro también de noche? (pregunta 8 de `../bienvenida-app/PREGUNTAS-WIL.md`). Lo del hueco que aparecía y desaparecía con el tema ya no pasa desde el 19 oct.
- **El id de la cuenta de Weave:** `prompts-cola-carro.json` lo traía en las URLs de las imágenes. Lo cambié por «…» el 18 oct (5edc58f), pero sigue en la historia de la rama (3f2b2ef), que ya está en GitHub. El repo es privado. No reescribo la historia: es la regla de siempre, y lo decide Wilmer. Para volver a bajar esas imágenes, las URLs enteras están en 3f2b2ef.
