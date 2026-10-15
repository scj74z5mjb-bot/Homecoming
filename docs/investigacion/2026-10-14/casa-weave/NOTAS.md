# Casa de lado con Weave (14 oct, hilo de Diseño)

**Nota de nombres:** en este archivo «modelo A» es el modelo de imagen de edición que conserva mejor lo que no se toca y «modelo B» el otro que se probó (nombres de modelos fuera del repo).

**Qué es:** una escena de prueba de la casa vista de lado (calle, casas pegadas), hecha con Weave dentro de Figma. **No está integrada a la app**: el código no dibuja (regla 8), todo cambio visual pasa por el spec y por Wilmer (regla 1), y el arte final saldría por ChatGPT/Astra a resolución de producción. No comprobado en iPhone.

**Imagen elegida:** `casa-lado-final.png` (2400 × 1792), la de el modelo A de la ronda 4 (Wilmer, 14 oct, 07:59Z: «démosle a el modelo A»). La de el modelo B de la ronda 4 y las anteriores quedan fuera de git. Todas las rondas están en `/mnt/project-files/diseno/weave-prueba/` (fuera de git por peso).

## Cómo se llegó (de la prueba 1 a la ronda 3 final)
- Prueba 1 (P0+P1): el modelo A conserva la casa aprobada y gana; el modelo B la redibuja.
- Rondas 2 a 9: una lista de cambios de Wilmer por ronda (fotos de casas ticas, transformador redondo, bici de montaña clásica, canoas con bajantes, rejas de las fotos, reja abierta, zaguate echado en las gradas, casas pegadas, ventanas, alambre navaja, árbol pequeño).
- Lección: las ediciones encadenadas degradan (carita del perro, malla de la reja). Wilmer pidió recrear. Se recreó **desde cero** con el modelo B, variante lenta de control fino, con referencias limpias: dos corridas (`ronda1` y `ronda2`, 8 créditos cada una).
- Ronda 3: una sola edición sobre la `ronda2`: sin árbol de cas, vegetación derecha en verde, lengua de suegra en el patio de la casa celeste. Wilmer: «se ve reprocesada, pero todo así perfecto excepto que dejaste eso último azul» (un arbusto azul a la derecha del portón).
- Ronda 4: la misma edición, otra vez desde la `ronda2`, con el arbusto azul también en verde, en el modelo A (5 créditos, 2400 × 1792) y en el modelo B (8 créditos). Elige el modelo A (más nítida; redibujó un poco el porche y puso al perro más cerca de la columna).

## Decisiones de Wilmer que quedan en la escena
- Bici: de montaña clásica, sin marca. Transformador: redondo. Postes lisos, sin grafitis ni letras.
- Zaguate arlequín flaquito y patilargo, echado en las gradas, con una sola manchita blanca en el pecho (patas más oscuras: pedido hecho, no logrado).
- Rejas de la casa de dos pisos como las fotos (barrotes rectos, sin malla); ventanas de la casa de dos pisos como la foto; techito naranja a la izquierda; casa celeste a la derecha con alambre navaja y portón en arco.
- Casas pegadas, con patio atrás o adelante.
- Lengua de suegra en el patio interno de la casa celeste (14 oct, 07:42Z). Sin árbol; vegetación derecha verde (07:41Z: «bello bello»).

## Lo que cambia respecto a la casa aprobada (decide Wilmer)
- El porche lleva dos columnas iguales a los lados de la puerta y la mecedora no está.
- Verde en la escena (lengua de suegra, arbustos): rompe «sin verde» del arte, que hoy no tiene excepción.
- El perro echado en las gradas choca con las piezas animadas del zaguate: la escena vacía (P4) tendría que dejarlo fuera.

## Lo que falta (no revisado a fondo en la versión de el modelo A)
- Comparar con la lista de Wilmer pieza por pieza en la versión de el modelo A: perro (patas, manchita del pecho), reja de la casa de dos pisos, porche, perspectiva de la casa de dos pisos.

## Créditos
Plan de Weavy pagado por Wilmer (14 oct, 06:33Z). Después de la ronda 4 quedan 1386. Cada corrida la aprobó Wilmer (tarjeta o pedido directo).

## Prompt del zaguate solo (guardado el 15 oct, a pedido de Wilmer)
Adjuntos copiados en `/mnt/project-files/diseno/zaguate-referencias/` (1 = `weave-prueba/casa-ronda5-gpt-image-2.5.png`). Corrida del 14 oct, 07:14Z (1:14 a. m. CR), GPT Image 2.5 en Weave, calidad alta, 4:3 horizontal, 8 créditos; salida `/mnt/project-files/diseno/weave-prueba/zaguate-solo-ronda1-gpt-image-2.5.png`. Adjuntos: 1 la escena de la calle de esa ronda; 2–4 las fotos del perro de Wilmer. Copiado del registro de la sesión:

```
Image 1 is our flat illustrated street scene: draw in exactly its style (one uniform clean ink outline #252B3A with rounded ends, flat fills, no gradients, no shading, no cast shadows). Images 2, 3 and 4 are photographs of one real dog, a Costa Rican zaguate. Draw THAT dog, large, as a character sheet with TWO poses side by side, well apart, same size, same dog:
Pose 1: lying relaxed on its side, head down resting on the ground, long thin legs stretched out, long thin tail lying out.
Pose 2: lying on its belly with front legs stretched forward and the head up and turned toward us, alert, one ear up.

The dog, exactly as in the photos: a DARK BRINDLE coat. Warm tan-brown base with dense black-brown tiger stripes over the whole body, the legs, the tail and the face; a dark, nearly black muzzle and nose; amber-brown eyes. It has ONE small white spot on the chest and NO other white anywhere: no white paws, no white belly, no white face. One ear pointed up and one ear folded over. Skinny, lean body with a narrow waist, a hint of ribs and very long thin legs. Use these real brindle colours (not the palette of the scene), flat fills with the stripes drawn as flat dark shapes, and the same ink outline as the scene.

Background: one flat solid green #00FF00, edge to edge, only for cutting out. No ground line, no shadow. No collar, no leash. No text, letters, numbers or logos. No people. FORMAT: landscape.
```
