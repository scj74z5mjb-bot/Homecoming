# Encargo: rediseño del presupuesto (8 oct 2026)

**Estado:** respuestas de Wilmer recibidas (8 oct, en la ventanita de preguntas). Research lanzado.

## Respuestas de Wilmer (8 oct)
1. **Alcance:** «Todo, con el PRO aparte».
2. **Equipo:** «4 del grande + síntesis» (y una revisión).
3. **Entregable:** «Página + maqueta final».
4. **Progreso:** primero preguntó: «Será buena idea de meterlo en este Research el gasto va a ser el mismo no si lo dejo. Aparte». Se le explicó que meterlo cuesta un poco menos que hacerlo aparte y queda coherente con el presupuesto. Eligió «Sí, quinto frente chico».
5. **Guardar elecciones:** «Solo copiar».
6. **Otros chats:** «Creo que todo está en el repo, una barridita no queda mal para que revises y pues a empezar por fuera». El frente 1 barre todas las ramas.

## Lo que pidió Wilmer, con sus palabras
8 oct, 17:53:
> «mandemos a otro [el más grande] y [el grande] a que hagan research con lo que decidí en mis otros chats acerca de los presupuestos y que piense en rediseños y opciones para mi, así puedo decidir que diseño tomar y que lo implementemos, quiero que hagas un /deep-research de esto. recuerda que tenemos ya mucha informacion que hemos recopilado acerca de que dirección queremos tomar.
> Hay también información acerca de decisiones y diseños que escogí para la primera iteración de presupuestos, pero la verdad es mejor utilizar esa base para rediseñar en pro de este lenguaje de diseño que ya estamos tomando. tomar en cuenta lo que ya se ha revisado y buscar otros caminos que hayan utilizado aplicaciones top, interfaces intuitivas, que se está haciendo en el mercado actual del top de aplicaciones y sus implementaciones.
> como siempre, monta el artifact y me gusta que tenga la opcion de lo que yo elija, poder copiar mis decisiones al final, simplifica mi proceso de toma de decisiones.
> algo más que esté olvidando? Ya hiciste el research de simplificacion de progreso?
> hazme preguntas de la fase de planeamiento para poder tener un inicio de research claro y así puedas diseñar de acuerdo a la expectativa que tengo yo»

8 oct, 17:54, a mitad de turno:
> «utilicemos todos los skills que se deban de usar a nivel de diseño y UI-UX»

## La base que ya existe (en el repo, incluida la rama del chat de desarrollo)
- **Spec 6l R:** el presupuesto en la app es la opción A con tres cosas de D (Wilmer, 3 oct: «la a entonces, a ver qué tal nos va»). Tu plata tiene «Tu mes». Está construido en el prototipo (v7.56 en adelante).
- **T6 A:** Hoy deja el número, y «Ver de dónde sale ›» lleva a «Tu mes».
- **Spec 6k:** el presupuesto PRO aparte, `app/presupuesto.html`. Es un borrador **no aprobado**.
- **6l U1** (6 oct): se quitó `presupuesto.html` de la beta.
- **Research previos:**
  - `docs/investigacion/2026-09-30/presupuesto-r2/SINTESIS-R2.md`;
  - `docs/investigacion/2026-10-03/presupuesto-a/para-wilmer.md` (R1–R9).
- **Página «Voces»** (presupuesto, dos rondas): https://claude.ai/artifact/6ppsezodMUVsdcLKcfsiYF
- **El lenguaje de diseño:** `docs/investigacion/2026-10-05/finerd/maquetas/LENGUAJE.md`, puntos 1–31.
- **El Excel privado de Wilmer no se usa** (regla de ESTADO).

## Skills de diseño y UI/UX
- **Se usan:**
  - `deep-research`;
  - `artifact-design`;
  - `dataviz`, antes de cualquier gráfico;
  - `artifact-diagramming`, si un diagrama ayuda;
  - `artifact-capabilities`, si Wilmer quiere que la página guarde sus elecciones;
  - los agentes `revisor-entrega` y `revisor-iphone`.
- **No aplican:**
  - `theme-factory`: ya hay sistema de diseño propio;
  - `brand-guidelines`: es la marca de Anthropic.
- **Búsqueda de skills nuevos de UI/UX:** 0 resultados.

## Preguntas de planeamiento (mandadas en el chat el 8 oct; esperan respuesta)
1. **Alcance:**
   - (a) abanico de simple a completo (recomendada);
   - (b) solo rediseñar Tu plata de hoy;
   - (c) presupuesto completo por categorías o sobres;
   - (d) todo, con el PRO aparte.
2. **Equipo:**
   - (a) cuatro investigadores del grande, más la síntesis del más grande y una revisión (recomendada);
   - (b) los cuatro con el más grande;
   - (c) uno solo del más grande.
3. **Entregable:**
   - (a) página de opciones, más una maqueta navegable de la combinación elegida (recomendada);
   - (b) solo la página;
   - (c) una maqueta navegable por dirección.
4. **Progreso:**
   - (a) maqueta directa de Progreso B en el lenguaje nuevo (recomendada);
   - (b) meterlo en este research;
   - (c) un research aparte, después.
5. **Guardar las elecciones en la página** además de copiarlas:
   - (a) sí (recomendada);
   - (b) solo copiar.
6. **¿Hay decisiones de presupuesto en chats de claude.ai que no estén en el repo?**
