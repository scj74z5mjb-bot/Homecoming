# Qué hace falta para que la bienvenida se mueva natural y fluida (8 oct 2026)

## Lo que dijo Wilmer
> «6b creo que es el camino a elegir, revisa como con nuestros skills o si hay que buscar me confirmas, todo lo que necesitamos para que se vea natural y fluida la animación.»

- **6b** = loop largo, unas 8 cosas (página de preguntas, https://claude.ai/artifact/9mEC5vMm1nsZdnXz6y2qKR).
- Las otras siete preguntas siguen abiertas.

**Marcas:**
- [V repo]: está en el repo o en los research del 7 y 8 oct.
- [I]: conocimiento propio o inferencia, sin fuente leída hoy. Sale de principios de animación conocidos, como los «12 principios» de la animación clásica.

**Revisión:** la revisó un revisor independiente (el rápido, 11 pasos). Sus arreglos están aplicados en este texto.

## Skills (regla 11)
- **Los skills que tenemos:** revisé la lista. **Ninguno es de animación.**
  - `artifact-design` solo dice «movimiento con propósito» y «respetar reducir movimiento». Aplica a medias, a la maqueta.
  - `web-artifacts-builder`, `dataviz`, los de documentos y los demás no aplican.
- **Skills para agregar:** busqué con la herramienta de sugerir skills, con estos términos: *animation, motion design, Rive, Lottie, sprite animation, game animation, illustration*. **0 resultados.** Esa búsqueda solo mira skills de la cuenta y de Anthropic; no sale a internet.
- **Lo que sí tenemos es nuestra investigación:**
  - F1, F5 y F7, del 7 oct;
  - el informe «Bienvenida viva en loop», del 8 oct;
  - la casa de la v7.40.

## Lo que ya existe y lo que solo está propuesto

### Construido [V repo]
- La casa de la v7.40:
  - se mueve solo con `transform` (girar), con tres piezas recortadas por diferencia (`casa_v740.py`);
  - la mecedora (3,2 s), el arbusto (4,6 s) y el agave (3,8 s) van desincronizados;
  - con «reducir movimiento», no se mueve nada.

### Propuesto, sin construir en la app
Viene del informe del 8 oct, y lo marcado [I] es de ese informe.
- **El ritmo del loop:**
  - cosas al azar, con mínimo y máximo;
  - sin repetir la anterior;
  - sin dos grandes seguidas;
  - 6 s de calma entre una y otra.

  Se probó solo en la página de preguntas, con cajas punteadas (3000 eventos simulados), no en una pantalla real.
- **Pausar** cuando la app no se ve.
- **Máximo 5 capas** en movimiento a la vez.
- **Resolución:** generar a 1448 px y entregar entre 1170 y 1440 px en nativo [I, F5].
- **Rive puede mover y deformar imágenes** con huesos y malla; Lottie solo mueve capas enteras. Rive pide un plan pago para publicar sin su marca (F5, verificado el 7 oct).

## Lo que falta, en tres partes

### 1. El arte: lo que más pesa para que se vea natural
**El problema principal [I]:** una figura quieta que se desliza se ve de cartón. Un perro que avanza sin mover las patas «patina». Lo que camina, pedalea o vuela necesita **varias poses** del mismo dibujo. Con solo 2 poses de patas probablemente se vea de juguete; lo normal son 4 [I].

| Pieza | Poses que hacen falta | Hoy en los prompts [V repo] |
|---|---|---|
| Carrito | Carrocería y ruedas aparte, con la sombra pegada al carro. | Sí (prompts 3 y 4). |
| Yigüirro | Parado con las alas plegadas, alas arriba y alas abajo, para aletear. Agacharse antes de saltar se puede imitar achicando un poco la pieza de alto, sin redibujar. | Solo 2: parado y alas arriba (prompt 6). Falta alas abajo. |
| Zaguate | Caminar: unas 4 poses de patas (un ciclo). Oler: cabeza abajo. | Solo 1 (prompt 8): **va a patinar**. |
| Nube | Una sola: se mueve lenta y pareja. | Sí (prompt 9). |
| Cortina y luz de ventana | Por diferencia con la escena. | Sí (prompts 2 y 11). |
| Mecedora, arbusto, agave | Existen para la casa de hoy. **Con la escena nueva hay que rehacerlas:** 4 piezas × día y noche (informe §5). | Por diferencia (prompts 1 y 2). |
| Bici del panadero | **Sin ciclista parece que anduviera sola.** El prompt 7 pide «no rider». Un ciclista también necesita poses (pedalear). | **Hay que decidir** (pregunta 1). |

**Que las poses calcen entre sí** (mismo tamaño, misma línea, mismos colores) es lo de más riesgo [I]. No sabemos si ChatGPT lo hace mejor:
- con una pose por mensaje («igual, pero con la pata adelante»), o
- con todas las poses en una sola imagen, recortadas después.

Se averigua probando (ver «Lo que no sabemos»).

### 2. El movimiento: lo que hace el código [I]
- **Lo que cruza va a velocidad pareja.** El perro, la bici o un ciclista que entra caminando o pedaleando tiene que ir parejo para que el paso calce con el avance (la maqueta ya lo hace así).
- **Arrancar y frenar suave solo en lo que se detiene:**
  - el carrito, al parquearse;
  - el pájaro, al aterrizar.
  
  Al frenar, **la carrocería se mece 1 o 2 px**: es la misma pieza, moviéndose distinto que las ruedas.
- **Ruedas al ritmo del avance:** cada vuelta de rueda corresponde a la distancia recorrida; si no, patinan. Si en vista 3/4 la rueda girada se deforma (riesgo del informe), mejor no girarla y mecer la carrocería.
- **Curvas, no rectas:** el pájaro vuela en arco y se agacha un poco antes de saltar.
- **Rebote al caminar:** el perro sube y baja 1–2 px por paso, al ritmo de sus poses.
- **Causa y efecto:** algo chico responde a otra cosa. Por ejemplo, la cortina se mueve justo después de que pasa el carro. Da vida sin agregar arte.
- **Entrar y salir sin aparecer de golpe.**
  - Ojo: si la escena es transparente (pregunta 5), su borde no se ve. A 390 queda unos 25 px adentro de la pantalla, y lo que entra por ahí aparecería de la nada.
  - Hay dos salidas:
    - que la calle llegue de borde a borde de la pantalla;
    - o que lo que entra aparezca con un fundido corto en el borde.
  - Se decide junto con las preguntas 1 y 5.
- **Delante y detrás bien puestos:**
  - el carro va sobre la calle;
  - el pájaro aterriza en un punto exacto del cable o de la baranda;
  - el perro camina por la acera.
- **Pocas cosas a la vez:** máximo 5 capas en movimiento (informe).

### 3. Que no se trabe: fluidez técnica [I]
- **Decodificar cada imagen antes de moverla** (`img.decode()` en web). Baja el riesgo de que el primer cuadro se trabe. No garantiza que Safari la mantenga lista: hay que medirlo.
- **`will-change`:** se pone un momento antes de que algo se mueva y se quita después. En las animaciones que corren siempre (la base) casi no hace falta.
- **Cada imagen, del tamaño en que se ve × 3.** Ni enorme achicada (gasta al decodificar) ni chica agrandada (se ve borrosa).
- **Medirlo, no suponerlo:**
  - En Chromium podemos frenar el procesador 4 a 6 veces y contar los cuadros por segundo. WebKit no tiene ese freno, hasta donde sé; habría que comprobarlo.
  - Contar cuadros no mide bien el costo de decodificar el arte ni la tarjeta gráfica. Por eso la medida que vale es **con el arte de verdad, en tu iPhone y en un Android barato**.
  - La página de preguntas tiene cajas punteadas, así que no sirve para medir esto.
- **En nativo:**
  - SwiftUI o Compose, con las mismas poses;
  - o Rive, que mueve patas separadas con huesos y puede deformar con malla. Igual hace falta que ChatGPT entregue las patas aparte, y cuesta el plan pago (pregunta 3).

## Lo que no sabemos, y cómo averiguarlo
1. **Si ChatGPT entrega poses que calcen.**
   - **Lo que recomiendo:** una prueba directa tuya en ChatGPT, con un prompt de prueba del zaguate caminando que escribo yo. Son unos 10 minutos y responde mejor que leer.
   - **Si además querés leer:** un research corto (un agente, unos 30 pasos) sobre cómo se sacan hoy poses consistentes de un modelo de imagen. **No lo lanzo sin tu confirmación.**
2. **Si se traba en un teléfono:** lo medimos con el arte de verdad (parte 3). No hace falta buscar.
3. **Si Rive vale la pena:** F5 ya lo investigó; falta probarlo, y eso cuesta el plan.

## Preguntas para Wilmer
1. **La bici sin ciclista parece que anduviera sola.** ¿Qué hacemos?
   - (a) **La quitamos.** Quedan 7 cosas, y sigue siendo un loop largo.
   - (b) **Un panadero de espaldas, sin cara, pedaleando.** No rompe la regla de los prompts, que excluye personas *con cara*; solo cambia el «no rider» del prompt 7. Pide poses de pedaleo, como el zaguate pide poses de patas.
   - (c) **Algo rígido que cruza sin patas ni pedales.** Por ejemplo, otro carro que pasa de largo. No pide poses, pero puede confundir cuál es «tu» carrito.

   Recomiendo **(a) por ahora**, porque es lo único que no pide arte nuevo [I]. Si la prueba de poses del zaguate sale bien, la (b) se vuelve barata.
2. **El zaguate y el pájaro:**
   - (a) más poses de ChatGPT (más arte, más natural);
   - (b) una sola pose con rebote (más barato, se ve de juguete).

   Recomiendo (a), si la prueba sale bien.
3. **Rive** (patas en capas movidas con huesos, o deformadas con malla): ¿mover y deformar el arte de ChatGPT cuenta como «el código dibuja» (regla 8)? Pregunta abierta desde F5. Hoy no hace falta decidirla; sirve para cuando la app sea nativa.
4. **¿Corrés la prueba de poses del zaguate en ChatGPT?** Si decís que sí, te paso el prompt.

## Cómo llegué aquí
- **Qué supuse:**
  - que con «revisa con nuestros skills» querías revisar las herramientas que tenemos y lo ya investigado antes de buscar afuera;
  - que tu «creo» ya elige la 6b, y lo anoté así, con tu palabra exacta.
- **Qué pesé más:** que lo que camina o vuela tenga poses. Es lo que más separa lo natural de lo «de cartón», y es trabajo de arte, no de código. Por eso la prueba de ChatGPT va primero.
- **Dónde tengo dudas:**
  - Los principios de animación y de rendimiento los escribí de lo que sé, sin fuente leída hoy. Van marcados [I], y el revisor me corrigió tres: velocidad pareja al cruzar, `will-change` y el freno de WebKit.
  - Si 4 poses alcanzan para el perro no lo sé sin verlo.
- **Sesgos:**
  - Lo que sé de animación viene sobre todo de la animación de EE. UU. y Japón, y de la web en inglés.
  - Tiendo a recomendar lo barato (quitar la bici). Si te importa más que el loop se sienta lleno, la (b) de la pregunta 1 es mejor.
