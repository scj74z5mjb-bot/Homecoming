# ¿Cómo es el PRO en la beta? Página de opciones: la entrada (PF1), cómo se anotan los gastos (PF2), «Por quincena» (PF3) y Tu plata más corta (PF4).

Nombre: PRO: página de opciones
Type: prototype
Status: resolved
Blocked by: —
Lo lleva: Diseño, con Wilmer.
Frena: v7.70 PRO.

## Question

¿Cómo es el PRO en la beta? Página de opciones: la entrada (PF1), cómo se anotan los gastos (PF2), «Por quincena» (PF3) y Tu plata más corta (PF4).

## Contexto

- Libro P1 (ni la versión corta ni la de antes: rediseño) y PF1 a PF6. PF5 y PF6 ya están contestadas.
- Diseño ya lo construye: Wilmer dio el «dale» a la 1 p. m. del 12 oct; un constructor arma la página (`pro-opciones/brief.md`, rama de Diseño), sin publicar todavía. Después, `revisor-entrega` y un enlace nuevo.
- PF2 es la pregunta más grande. Research chico: `docs/investigacion/2026-10-12/captura-gastos/` (rama de Diseño). Verificado en la fuente: `VERIFICACION.md` (4 confirmados, 5 con matiz, 0 falsos, 1 sin verificar) y `COPILOT.md` (el que faltaba: 4 confirmados, 2 con matiz, 0 falsos). Dos frases del informe quedan mal (§3.1 y §3.3).
- El research separa tres casos (INFORME §4):
  - (a) hoy, app web sin servidor: «Pegar lo del banco», donde pegar ya cuenta. Sí se puede.
  - (b) con servidor: un buzón al que el Atajo manda el pago. «Es lo más parecido a finerd», pero el servidor ve comercio y monto y rompe la frase de 6j «no la podemos abrir». «Es decisión suya, no del research.» Da Apple Pay en iPhone: «En Android no sirve sin app nativa», y Wallet no ve SINPE Móvil (INFORME §4). W50 (las decisiones del servidor de finerd) toca esto.
  - (c) con app nativa: cero toques. Fuera de la beta.
- **Qué es «flexible» aquí** (libro PF2: «si es casi que imposible en este momento, lo podemos dejar en metas flexibles»): la captura sin tocar nada, que sin servidor ni app nativa no se puede. Lo que (a) sí da entra en el diseño. La ruta (b) da la mitad de lo que pidió (Apple Pay en iPhone; Google Pay sigue pidiendo app nativa) y es una decisión de Wilmer, porque cambia 6j. El encargo de la página no la ofrecía (revisión del mapa, supuesto 8). Wilmer: «dale, avisale a Diseño lo del servidor ya» (12 oct, ~3:10 p. m.). Diseño lo recibió (aviso D001): la página lleva la pregunta 2c «¿Cómo llega el gasto?» (pegar / con servidor / app nativa) con su costo. Recomendación de Diseño: pegar para la beta; el servidor, meta flexible.
- La parte de Atajos depende de «Pruebas de Atajos» (16).
- S2 (lo gastado por semana en el PRO, S2a «con cajitas y menos texto») estaba en la maqueta P: entra en este rediseño.
- Maqueta P, la versión que Wilmer no quiso: https://claude.ai/artifact/HAQonpgCrsLSvKrkt6cg1r.

## Answer

12 y 13 oct (kanban): PF1 **C**, PF2 **A A A**, PF3 **A**, PF4 **B**, textos **A** y **A**, PF6 con la frase a la vista; después pf1b **A** (sello «PRO» dorado de ChatGPT o Astra), pf2c-b **A** (cada gasto guarda de dónde vino) y pf4b **B** (el consejo siempre al final de Hoy). Sus palabras están en el libro, filas PF1 a PF6 y PF-TXT. La parte flexible de PF2 (captura sin tocar nada) sigue en «Pruebas de Atajos» (16).
