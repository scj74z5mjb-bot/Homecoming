# Encargo: bienvenida viva (8 oct 2026)

## Lo que pidió Wilmer, con sus palabras
Primero (8 oct):
> «hay que revisar con [el más grande, «5.5»] un solo agente siendo conscientes del uso puede durar lo que necesite y que no gaste cantidades absurdas de tokens, me quedan 87%, haz un cálculo de cuanto podría gastar para hacer un research del cambio de pantalla de bienvenida, podríamos generar una ciudad y animarla o que se te ocurre? yo pensaba que llegar un tercel 1990 y se parqueara en frente de la casa o algo así.»

Claude propuso cinco ideas (A a E, abajo). Wilmer contestó:
> «si pongamos [el más grande] y [el grande] que revise.
> La B no me mata, pensemos en algo similar y dinamico. sería bueno que sea siempre un loop de cosas que pasen, como para que siempre esté corriendo. recordá que es para renovar.
> lo del tercel podés hacerlo más genérico, todo bien así no hay issues, inspirarse en algo no es delito.
> investiga a - e con lo que te dije.»

Ese número no existe: se usa la versión más nueva del más grande. Wilmer aceptó lo propuesto (los modelos van por nivel, sin nombres en el repo; ESTADO §7):
- un solo agente;
- esfuerzo `high`;
- tope de unos 100 pasos;
- un revisor al final (lo hace el grande, con el agente `revisor-entrega`).

Después, mientras corría el research:
> «podemos ignorarlo por ahora, lo de la wcag.»
> «lo del limite de [el más grande], decile que todo bien, yo voy a irlo monitoreando tambien espero no se pase»

WCAG 2.2.2 queda fuera; «reducir movimiento» se mantiene. Se le avisó al agente.

## Las ideas, ajustadas a lo que dijo
- **A. El carrito llega y se parquea.**
  - Un carro pequeño de los 90, genérico, inspirado en el Tercel de 1990: sin marca, sin logo y sin el nombre del modelo en los prompts.
  - Llega frente a la casa tica y se parquea.
- **B, en otra versión: la casa viva.**
  - «La B no me mata»: que la casa se encienda (de tarde a noche) no le basta.
  - Quiere algo parecido pero dinámico: **un loop de cosas que pasan, que siempre esté corriendo**.
- **C. El barrio o la ciudad.** Una calle con más vida alrededor de la casa.
- **D. Cierre con la puerta del logo.** La escena se acerca a la puerta y queda el logo 01 (la «h» con la puerta).
- **E. El carrito como hilo de toda la app:**
  - en la bienvenida, llega;
  - en el camino, va por la carretera mientras baja la deuda;
  - cuando la deuda queda pagada, se parquea en casa.

**Para qué es:** «recordá que es para renovar». La bienvenida tiene que sentirse nueva, no un retoque.

## Reglas que pesan aquí
- **Regla 8:** el código no dibuja. El arte lo genera ChatGPT con prompt y referencias. El código solo integra, mueve piezas (como la mecedora de la v7.40) y pasa a noche.
- **Paleta del arte:** ver `CLAUDE.md`. Todo funciona de día y de noche.
- **Accesibilidad:** «reducir movimiento» del teléfono.
- **App nativa:** la app va a pasar a nativa (research F7 del 7 oct).

## Qué no se toca
- `app/`, `pruebas/`, `servidor/`, `arte/` ni el spec.
- No se genera arte.
- No se abre ningún `.xlsx`.
