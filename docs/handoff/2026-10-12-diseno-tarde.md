# Handoff · 12 oct 2026 (lunes, 12:40 p. m.), chat de diseño → chat nuevo de diseño

Leé primero `docs/MEMORIA-CORTA.md`, `docs/ESTADO.md` §0 (puntos 11 a 14) y `docs/DECISIONES.md`. Aquí va solo lo que no está ahí.

## Foco de la próxima sesión
1. **Página de opciones del PRO** (Wilmer eligió «Página de opciones», libro P1). Cinco temas, cada uno con 2 o 3 opciones lado a lado y una caja para comentar (W37):
   - PF1, la entrada al PRO;
   - PF2, la captura de gastos con «Por confirmar»;
   - PF3, «Por quincena»;
   - PF4, Tu plata más corta y sin «¿Sabías que…?»;
   - PF6, las cajitas de «Ya pagué» que se llenan solas.

   **No arranques hasta tener dos cosas:**
   - **la respuesta de Wilmer a H1.** Él: «voy a revisar esa hoja del ingreso y ya regreso, no corras sin tener esto que estoy viendo»;
   - **el research chico de la captura,** ya verificado (ver «En curso»).

   Después, la maqueta Q con lo que elija. El PRO entra en la beta (libro BETA-PRO).
2. **El research de la captura:**
   - cuando llegue `docs/investigacion/2026-10-12/captura-gastos/INFORME.md`, un agente del grande verifica en la fuente los 5 datos que el autor marcó como los que más pesan;
   - después le contás a Wilmer qué encontró y qué queda como meta flexible (PF2: «si es casi que imposible en este momento, lo podemos dejar en metas flexibles»).
3. **Con su «dale»**, publicar la O cerrada en su enlace de siempre (7XPmSz…). Ahora sí pide permiso: el candado se arregló hoy (cfca0b0).

## En curso al cerrar
- **Research chico de la captura de gastos:**
  - un agente del rápido, lanzado desde el chat viejo a las 12:10 p. m. aprox.;
  - escribe `docs/investigacion/2026-10-12/captura-gastos/INFORME.md` **en el contenedor del chat viejo**;
  - el chat viejo lo commitea y lo sube cuando termine. Es la única tarea que hace después del pase;
  - si a las 2:30 p. m. no está en la rama, mirá con `get_session` el chat viejo («Homecoming · viejo · diseño 12 oct, tarde (cerrado)»). Si murió, volvé a correrlo con el encargo de abajo.
- Nada sin commit en la rama: todo subido hasta cfca0b0, más este handoff.

**Encargo del research, por si hay que repetirlo** (un agente del rápido, tope de unas 40 búsquedas):
- **Pregunta:** cómo muestran y confirman lo gastado capturado 4 o 5 apps. Candidatas: finerd, y además Copilot Money, YNAB, Monarch, una de Brasil con PIX (Mobills u Organizze) o una tica.
- **Qué mirar en cada una:**
  - cómo llega el gasto;
  - cuántos toques cuesta ponerlo en su grupo;
  - si recuerda el comercio;
  - qué pasa si nunca confirmás;
  - qué hacen con las transferencias tipo SINPE y con el efectivo;
  - si hay algún dato de cuánta gente sigue usándolo.
- **Antes de buscar:** leer `finerd/SINTESIS.md`, `A-pagos-solos.md`, `A1-finerd-hechos.md` y `B-funciones.md` §3, y no repetirlos.
- **Marcas de cada dato:** [V], [V*], [R], [I] o [NV].
- **Entrega:** INFORME de 150 líneas como máximo, con tres casos (hoy app web sin servidor / con servidor / app nativa) y qué es meta flexible en cada uno, más 2 o 3 opciones de cómo se ve «lo gastado» en Tu plata.

## Probado y descartado
- **Rehacer P desde cero:** se lanzó un constructor y se detuvo a los 9 minutos sin commits. La P del chat anterior seguía en marcha (error en 7b). `P-brief.md` queda como respaldo.
- **La P «versión corta»** (a8a9dfc, publicada en HAQonp…): Wilmer no la quiere así («demasiado largo», «no veo ni siquiera una opción que diga que esto activa el pro»). No se publica de nuevo ni se arregla por partes: va por la página de opciones.
- **Escribirles a los otros chats con `SendMessage`:** no los ve. Los mensajes los copia Wilmer, o el otro chat los lee en git (`docs/investigacion/2026-10-12/sincronizacion-chats.md`).
- **Dos Sonnet en paralelo para un research:** no hace falta. Uno busca y el grande verifica en la fuente (regla 12).

## Espera a Wilmer (en el orden en que él va)
- H1 (lo está viendo).
- La página de opciones del PRO: después de H1.
- Explicar el research de PF2: ya se le explicó «Por confirmar» en el chat.
- O10.
- PM: PM2–PM7, PM9–PM13 y PM15 frenan el rediseño. PM1 «a» y PM14 «a» ya están.
- BETA-YAPAGASTE: ¿el día que le pagan o el día que vence cada deuda?
- El «dale» para la O de siempre.
- T1b.
- Lo que me preguntaste (W35…T10).
- I1, W52, W10.
- Sus tareas de arte: 4 stickers (T7), la ventana con luna (T2), la balanza (T3) y la casa de noche (W20).

## Auditoría de decisiones (obligatoria)
Mensajes de Wilmer en este chat (12 oct, de 10:11 a. m. a 12:38 p. m.), todos en el libro:
- «dale, armá P ya con la marca de O10» → S2, O10.
- «revisa lo que haya en ese chat y sincronizá…» → `sincronizacion-chats.md`.
- «Has lo que tengas que hacer… abras otro chat… wayfinder… artifacto liviano… reminder… Sonnet» y la ventanita (destino, rama propia, noche con chat nuevo y Sonnet y etiquetas, PM14 «a») → TB y PM.
- Las 4 capturas sobre P → P1 y PF1–PF6.
- Ventanita («explicame el por confirmar…», página de opciones, «Se llenan solas», H1 «no corras…») → PF2, P1, PF6, H1.
- «dale con el research chico… metas flexibles» → PF2.
- El mensaje del chat Tablero → PM1 «a», TB, BETA, BETA-PULIDO, BETA-PRO, BETA-YAPAGASTE, BETA-USD, BETA-BV, BETA-STK, W12 y el candado de enlaces.

Agregado en este cierre: ESTADO §0 punto 14 y la memoria corta al día. El chat se puede releer completo (no se compactó).

## Skills sugeridos
- `artifact-design` antes de la página de opciones, y `artifact-capabilities` si guarda comentarios.
- `dataviz` si dibuja barras: la quincena o la barra de Tu mes.
- `revisor-entrega` para todo lo que llegue a Wilmer, y `revisor-iphone` si se toca algo que va a la app.
- Para el research, el agente de investigación con las marcas de fuente. No `deep-research`: Wilmer lo quiere chico.

## Sin datos privados
Sin claves, sin `.xlsx`, sin la línea `const WEBP=` y sin nombres de modelos.
