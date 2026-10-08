# Qué hace falta para que la bienvenida se mueva natural y fluida (8 oct 2026)

## Lo que dijo Wilmer
> «6b creo que es el camino a elegir, revisa como con nuestros skills o si hay que buscar me confirmas, todo lo que necesitamos para que se vea natural y fluida la animación.»

6b = loop largo, unas 8 cosas (página de preguntas, https://claude.ai/artifact/9mEC5vMm1nsZdnXz6y2qKR). Las otras siete preguntas siguen abiertas.

**Marcas:**
- [V repo]: está en el repo o en los research del 7 y 8 oct.
- [I]: conocimiento propio o inferencia, sin fuente leída hoy.

Todo lo [I] sale de principios de animación conocidos (por ejemplo, los «12 principios» de la animación clásica); no se buscó ninguna fuente para este documento.

## Skills
- **Ninguno de los skills disponibles es de animación.** Los más cercanos (`artifact-design`, `web-artifacts-builder`) solo dicen «movimiento con propósito» y «respetar reducir movimiento».
- La búsqueda de skills para agregar (animación, motion design, Rive, Lottie, sprites) dio **0 resultados**.
- Lo que sí tenemos es nuestra investigación: F1, F5 y F7 del 7 oct, el informe «Bienvenida viva en loop» y la casa de la v7.40.

## Lo que ya está resuelto [V repo]
- **Solo se mueve con `transform` y `opacity`**, lo que corre en la tarjeta gráfica (F1, informe §5).
- **El ritmo del loop:**
  - cosas al azar, con mínimo y máximo, sin repetir la anterior y sin dos grandes seguidas, con 6 s de calma;
  - la base (mecedora 3,2 s, arbusto 4,6 s, agave 3,8 s) ya va desincronizada.

  Probado en la página de preguntas con 3000 eventos simulados.
- **Pausar:**
  - cuando la app no se ve;
  - con «reducir movimiento», queda un cuadro quieto.
- **El arte en piezas registradas** (mismo lienzo y misma posición) y recortadas por diferencia: aprendido en la v7.40 (`casa_v740.py`).
- **Resolución:** generar a 1448 px y entregar entre 1170 y 1440 px en nativo (F5).
- **Rive:** puede deformar una imagen con malla y huesos; Lottie solo mueve capas enteras. Rive cuesta un plan pago para publicar sin su marca (F5, verificado el 7 oct).

## Lo que falta, en tres partes

### 1. El arte: lo que más pesa para que se vea natural
**El problema principal [I]:** una figura quieta que se desliza se ve de cartón. Un perro que avanza sin mover las patas «patina». Por eso, lo que camina o vuela necesita **varias poses** del mismo dibujo:

| Pieza | Poses que hacen falta | Hoy en los prompts |
|---|---|---|
| Carrito | Carrocería y ruedas aparte, con la sombra pegada al carro. | Sí (prompts 3 y 4) |
| Yigüirro | Parado (alas plegadas), alas arriba y alas abajo, para aletear. Agacharse antes de saltar se puede imitar achicando un poco la pieza de alto, sin redibujar. | Solo 2: parado y alas arriba (prompt 6). Falta alas abajo. |
| Zaguate | Caminar: 2 a 4 poses de patas (un ciclo). Oler: cabeza abajo. | Solo 1: **va a patinar** |
| Nube | Una sola: se mueve lenta y pareja. | Sí |
| Cortina y luz de ventana | Por diferencia con la escena. | Sí (prompts 2 y 11) |
| Mecedora, arbusto, agave | Ya existen. | — |
| Bici del panadero | **Sin ciclista se mueve sola, como un fantasma.** Los prompts piden «sin personas con cara». | **Hay que decidir** (pregunta 1) |

**Que las poses calcen entre sí** (mismo tamaño, misma línea, mismos colores) es lo que más riesgo tiene [I]. No sabemos si ChatGPT lo hace mejor:
- con una pose por mensaje («igual, pero con la pata adelante»), o
- con todas las poses en una sola imagen, que después se recortan.

Eso se averigua probando (ver «Lo que no sabemos»).

### 2. El movimiento: lo que hace el código [I]
- **Arrancar y frenar suave.** Nada a velocidad pareja, salvo la nube. El carrito frena despacio y **la carrocería se mece 1 o 2 px** al detenerse. Es la misma pieza moviéndose distinto que las ruedas.
- **Ruedas al ritmo del avance:** cada vuelta de rueda tiene que corresponder a la distancia recorrida; si no, patinan. Si en vista 3/4 la rueda girada se deforma (riesgo del informe), mejor no girarla y mecer la carrocería.
- **Curvas, no rectas:** el pájaro vuela en arco y se agacha un poco antes de saltar.
- **Rebote al caminar:** el perro sube y baja 1–2 px por paso, al ritmo de sus poses.
- **Causa y efecto:** algo chico responde a otra cosa. Por ejemplo, la cortina se mueve justo después de que pasa el carro. Esto da vida sin agregar arte.
- **Entrar y salir por el borde de la escena**, recortado. Nada aparece de golpe en el medio.
- **Delante y detrás bien puestos:**
  - el carro va sobre la calle;
  - el pájaro aterriza en un punto exacto del cable o de la baranda;
  - el perro camina por la acera, no flota sobre la casa.
- **Pocas cosas a la vez:** máximo 5 capas en movimiento (informe).

### 3. Que no se trabe: fluidez técnica [I]
- **Decodificar cada imagen antes de moverla** (`img.decode()` en web). Si no, el primer cuadro se traba.
- **Preparar la capa** (`will-change`) solo mientras se mueve, no siempre: gasta memoria.
- **Cada imagen, del tamaño en que se ve × 3.** Ni enorme achicada (gasta al decodificar) ni chica agrandada (se ve borrosa).
- **Medirlo, no suponerlo:**
  - cuadros por segundo con el procesador frenado 4 a 6 veces, en Chromium y en WebKit; meta: unos 55–60 cuadros por segundo;
  - después, en tu iPhone y en un Android barato.

  Esto lo podemos hacer nosotros con la página de preguntas y, después, con el arte de verdad.
- **En nativo:**
  - SwiftUI o Compose con las mismas poses;
  - o Rive con malla, que hace caminar al perro con una sola pose pero cuesta el plan pago, y que la regla 8 todavía no decide (pregunta 3).

## Lo que no sabemos, y cómo averiguarlo
1. **Si ChatGPT entrega poses que calcen.**
   - **Lo que recomiendo:** una prueba directa tuya en ChatGPT, con un prompt de prueba del zaguate caminando que escribo yo. Son unos 10 minutos y responde mejor que leer.
   - **Si además querés leer:** un research corto (un agente, unos 30 pasos) sobre cómo se sacan hoy poses consistentes de un modelo de imagen. **No lo lanzo sin tu confirmación.**
2. **Si se traba en un teléfono barato** con 8 cosas. Lo medimos nosotros (parte 3); no hace falta buscar.
3. **Si Rive vale la pena.** F5 ya lo investigó; falta probarlo, y eso cuesta el plan.

## Preguntas para Wilmer
1. **La bici sin ciclista se ve como si anduviera sola.** ¿Qué hacemos?
   - (a) La quitamos (quedan 7 cosas).
   - (b) La cambiamos por algo que se mueve solo, por ejemplo un gato que cruza la tapia.
   - (c) Un panadero de espaldas, sin cara. Rompe el «sin personas» de los prompts.

   Recomiendo (b) [I].
2. **El zaguate y el pájaro:**
   - (a) más poses de ChatGPT (más arte, más natural);
   - (b) una sola pose con rebote (más barato, menos natural).

   Recomiendo (a), si la prueba de ChatGPT sale bien.
3. **Rive con malla** (el perro camina con una sola pose): ¿cuenta como «el código dibuja» (regla 8)? Pregunta abierta desde F5. Hoy no hace falta decidirla; sirve para cuando la app sea nativa.
4. **¿Corrés la prueba de poses del zaguate en ChatGPT?** Si decís que sí, te paso el prompt.
