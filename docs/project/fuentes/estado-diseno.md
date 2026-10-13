# Estado de la rama de Diseño (corte: 13 oct 2026, 1:34 a. m. hora de Costa Rica)

Fuente: `origin/claude/investigacion-finerd` en 5d9073c (13 oct, 1:21 a. m.). Citas como `archivo:línea` o `§`. Lo que no encontré dice «no encontrado».

## 1. Qué es esta rama y qué toca
- Es el chat de diseño e investigación; la app (código, spec, versiones) es otra rama, `claude/dreamy-faraday-wt46rh`; la más nueva es `origin/proto/v760` (MEMORIA-CORTA.md «Dos chats, dos ramas»; ESTADO.md §0 punto 1). Ninguno escribe en la rama del otro; cada uno lee la memoria del otro.
- Un tercer chat, Tablero (rama `claude/tablero`), es el director de proyecto: lleva el mapa de pasos, el kanban y los avisos (DECISIONES.md:172 fila DIR; :45 fila TB).
- Diseño hace: maquetas navegables (M, N, O, P, Q), opciones y tarjetas de decisión, research (finerd, bienvenida viva, captura de gastos), prompts de arte para ChatGPT/Astra, plan maquetas→app, propuesta X1 (dólares), el libro de decisiones y el buzón de avisos (ESTADO.md §0 puntos 2, 6, 18-26).
- Diseño no hace: código de `app/` ni el spec. El spec es del chat de la app y los cambios le van como aviso o mensaje (avisos.md D003, D012; libro H1).
- Meta de Wilmer: «Rediseño y una vez listo, con todos los features que yo quiero, pasar al beta. Un beta tiene que estar debidamente pulido.» (DECISIONES.md:45 fila TB). Beta meta blanda 31 oct (fila BETA, :46).
- Chat activo: `session_014AcDKKQMWpKcqXFL4Hof4R`, «Homecoming · diseño · desde el 13 oct», cadena 6 de 8 (ESTADO.md §0 punto 26). Pase a chat nuevo con más de 300 mil tokens; este chat iba en ~335 mil (avisos.md D015).

## 2. Libro de decisiones (`docs/DECISIONES.md`)
- El encabezado dice «112 filas» (:10), pero está viejo. Conté las filas de tablas de las secciones 1 a 7 (líneas 12-196): **138**.
- Por la columna Estado: **23 abiertas** («abierta: me pidió explicación o acción»), **81 contestadas** (cuenta las que traen paréntesis), 16 construidas en maqueta, 14 construidas en la app, 2 en construcción (TB, S2), 1 reemplazada (V760-SUBE), 1 hecha (T5). **En pausa: 0** como estado. O2 (:66) y «O2c» dicen «en pausa por la matemática» pero su estado es «contestada».
- ESTADO.md §0 punto 5 y MEMORIA-CORTA hablan de «24 abiertas el 12 oct»: es la cuenta de antes de contestar H1, PF y ESF. Manda la de arriba.
- Las 23 abiertas (todas con respuesta «b» o pregunta de Wilmer del 10 oct, salvo las nuevas del 12 oct):
  - W10: qué avisos vuelven a Hoy (tasa supuesta, compras a cuotas, valor de tu hora); Wilmer dijo «a» pero falta cuáles (PM4).
  - T1b: 6 preguntas de los prompts de la casa (carro del hueco, vecinos, vista de frente o de lado, noche generada o convertida, luz de ventana, transformador/rollo/rejilla/agua).
  - PM: plan maquetas→app, PM1–PM7, PM9–PM15, textos de «Por día», N58-5 en 19 textos, X1-a/b/c. PM1 y PM14 ya contestadas «a».
  - I1: bloque de 23 instrucciones personales; C.1 (xhigh de base) y C.2 (leer enteros ESTADO y DECISIONES) le llevan la contraria.
  - O10: «por día» ₡1,300 contra el recibo ₡1,376; 30 contra 19 días; inglés de `px_day_*`; F3 pólizas y comisiones; «36 %»; 10 px del cuarto sticker. Ya en cinco tarjetas del kanban.
  - W35: F7 (volver a donde estabas) y F9 (IBAN pegado sin aviso, pide texto nuevo).
  - W38: lista b de campos, textos de error nuevos de la revisión de v7.50.
  - W42: «Me cayó plata extra» para lo que sobra del pago y «mínimos y cuotas».
  - W44: que «Me cayó plata extra» reparta sola, el ₡ de las monedas y la semana.
  - W45: respaldo (6j), decisiones antes de ofrecer «Conectar otro teléfono»; no urge.
  - W46: peso de la app, 5,3 MB; imágenes a 480×360 o no.
  - W47: contraste del botón rojo de noche, 2,4:1; Wilmer preguntó «¿cuál botón?».
  - W49: cinco preguntas al final de 6e9 B (Tu plata); quedan la 1, 3, 4 y 5.
  - W50: servidor (finerd), decisiones 1, 2 y 12, dominio propio, gratis o PRO.
  - N-T8: E14, el aviso de logro espera a que cierre la hoja.
  - N-T6: Tu plan, «Atrás» vuelve a Hoy arriba o a la tarjeta.
  - X2: prueba del enlace por WhatsApp (¿abre Safari?). Tarea de Wilmer.
  - X3: respuestas del barbero sobre el local y la Caja (ingreso sin día fijo, U5); bloquea v7.62. Wilmer: «no me lo diste ni nada, se específico».
  - X4: nombres de los botones de iOS al agregar a inicio, con captura. Tarea de Wilmer.
  - T4: foto del estado de cuenta de la hija, para las minicuotas. «Recordame en la próxima».
  - T6: pruebas 1, 2 y 4 de finerd en su iPhone y capturas de su automatización.
  - T7: generar los stickers con Astra (los 4 de BETA-STK: 09, 13, 15, 16; los prompts los lleva Tablero).
  - T10: actualizar la tasa «No la sé» en enero 2027; Wilmer quiere pensar cómo explicarla.
- Contestadas con cola abierta: W52 (¿también se saca `docs/respaldo-auto/a1578a43/`?), W17 (¿conectar Figma o Adobe para probar?), BETA-YAPAGASTE (¿día de pago o día que vence?, tarjeta nueva), PF-TXT («Anotá lo que gastás» choca con pegar), MOD («el modelo pequeño» leído como el rápido, a confirmar), S2 (rehacer la hoja con cajitas), TB (en construcción).
- Contestadas el 12-13 oct (resumen): H1 A; PF1 C y pf1b A; PF2a/b/c A y pf2c-b A; PF3 A; PF4 B y pf4b B; PF5; PF6; PF-TXT A y A; P1; O-PUB; ESF; MOD; KB; DIR; DIR2; ING; BETA, BETA-PULIDO, BETA-PRO, BETA-USD, BETA-BV, BETA-STK (DECISIONES.md:39-60, 168-178).

## 3. Maquetas
- **En curso: Q (PRO)**, paso 15 del mapa. Una sola maqueta con lo que eligió Wilmer (PF1 C, pf1b A, PF2 A A A, PF3 A, PF4 B, pf4b B, PF6 con la frase a la vista, PF-TXT, H1). Encargo en `docs/investigacion/2026-10-13/Q/Q-brief.md` (47e737d). Lo construye un agente rápido en el scratchpad (`SP/q/`), sin commits ni publicar; luego `revisor-entrega` y enlace de prueba nuevo. **Enlace de la Q: no existe todavía.** Avisos.md D015 dice que sigue corriendo.
- **O, cerrada** (12 oct, NOTAS §10 y §11; W2, W4, W6-W8, W11, W19, W23, N58-5, O3c, O4c, O6c, S1b «Por día» con «Redondeado», hoja del ingreso A). Prueba v2: https://claude.ai/artifact/GqTeETmvDhNEdukXnhDh9P. Enlace de siempre, con candado y aún en la versión del 9 oct: https://claude.ai/artifact/7XPmSz1Tq3Vy8ocBWuza6k. O-PUB: «todavía no la pasés a mi enlace, hazlo cuando estés listo» (DECISIONES.md:43).
- **P (PRO, versión corta)**: https://claude.ai/artifact/HAQonpgCrsLSvKrkt6cg1r. Wilmer no la quiso así (P1, :53); la reemplazan PF1-PF6 y la Q. Respaldo del encargo: `docs/investigacion/2026-10-12/P-brief.md`.
- **Opciones del PRO** (`docs/investigacion/2026-10-12/pro-opciones/`, REVISION.md): ya fueron tarjetas del kanban (12 tarjetas, todas contestadas y en «Hecho»). Kanban: https://claude.ai/artifact/66DCi7Eqmaq4UVhErgvzX7.
- **Hoja «Lo que te llega al mes»** (opciones A/B/C): https://claude.ai/artifact/NGpVkqW1bHEVoT2J7hNrXm. H1 = A, ya dentro de la O v2.
- **N** (8 oct): https://claude.ai/artifact/PhHGET3o7pqX7aPtCAaEBB. **M** (7 oct) quedó como «Opciones de interfaz, ronda M»: https://claude.ai/artifact/5o5xrqbCRB8MvHZPcpJV5u (ESTADO.md §4). Ambas absorbidas por la O.
- **Pase maquetas→app**: `docs/investigacion/2026-10-12/plan-maquetas-a-app.md`, 43 puntos P1-P43 en 5 fases y la numeración de versiones del spec de la app (v7.61 a v7.74, §2). Ojo: P42 dice que el PRO está «fuera de la beta»; BETA-PRO (:48) lo cambió a «Entra».
- Aún sin construir o sin arte: bienvenida viva (espera arte de Wilmer y T1b), sello «PRO» dorado (prompt en `docs/investigacion/2026-10-13/sello-pro/prompt.md`, 74c5ab3), casa de noche, ventana con luna (P40).

## 4. Lo que espera a Wilmer (kanban y páginas)
- Kanban, «Te toca», desde el 13 oct 1:16 a. m. (c041bb3; `docs/investigacion/2026-10-13/tarjetas-o10/tarjetas.json`):
  - `dis-o10-pordia-numero` (O10): «Por día», ₡1,300 en la cajita y ₡1,376 en la cuenta. Frena v7.66.
  - `dis-o10-30-19` (O10): «30 días» en la hoja y «19 días» en la cajita de al lado.
  - `dis-o10-ingles-dia` (O10): textos nuevos de «Por día» en inglés y dos consejos que cambian.
  - `dis-o10-36` (O10, N58-5): «36%» sin espacio en los textos que quedan (13 en la v7.60, según el aviso A002).
  - `dis-o10-sticker` (O10, PM15): el cuarto sticker de Progreso asoma 10 px. Frena v7.64.
  - `dis-yapagaste-dia` (BETA-YAPAGASTE): ¿el día que te pagan o el día que vence cada deuda? Recomendada: el día que te pagan. Frena v7.68.
- Última respuesta suya leída: 13 oct 07:01:52Z (MEMORIA-CORTA.md). No hay respuesta a esas 6 en git. No pude leer el kanban (es una base de datos del artifact).
- Páginas: «Lo que me preguntaste» (10 oct) https://claude.ai/artifact/McmPZ79WuTFnis4w4YTZ6X, con W35, W38, W42, W44-W47, W49, W50, N-T6, N-T8, X2-X4, T6, T10 y BV a/b/c. Sus respuestas van a este chat y se guardan en su teléfono: no sé cuáles contestó (DECISIONES.md:78).
- Resumen gráfico del 12 oct con caja de comentario por cambio: https://claude.ai/artifact/DGgTLSGg5uEvy3WKP7nE63 (PM, O10, X1-a/b/c, T1b). La caja de PM12 quedó vieja (fila ING).
- Del handoff: «O10, PM, BETA-YAPAGASTE, T1b, I1, W10, W52 (`a1578a43/`) y lo de “Lo que me preguntaste”» (handoff 2026-10-13-diseno-madrugada.md, «Espera a Wilmer»).
- Sin pregunta pero pendiente de su permiso: pasar la O a su enlace de siempre (O-PUB), avisándole antes.
- Tarjetas de stickers de Tablero en el kanban: ids no encontrados (los lleva Tablero).

## 5. Reglas propias de Diseño (no están en CLAUDE.md, que es igual al de la app)
- **Tablero dirige:** «revisa siempre con tablero antes de empezar algo». Leer avisos y el paso del mapa (`.scratch/rediseno-a-beta/issues/` de `claude/tablero`) y avisar «para: Tablero» lo que se empieza (libro DIR, :172, y DIR2, :175).
- **Avisos entre chats:** una línea por aviso en `docs/avisos.md`, solo llegan tras commit y push; los leídos van en `docs/avisos-vistos.txt`; un aviso es información, no orden. Cada decisión de Wilmer que toque otro chat lleva aviso en el mismo turno; los «listo» para él, «para: Tablero» con «Para Wilmer:» (MEMORIA-CORTA.md; libro TB).
- **Libro:** se actualiza en el mismo turno en que Wilmer contesta, con sus palabras y la fecha; los códigos no se renumeran (DECISIONES.md:5).
- **Preguntas a Wilmer = tarjetas del kanban** con fotos y la recomendada primero (libro KB, :170); no páginas aparte. Pregunta completa: qué se ve, pasos, opciones, recomendación (ESTADO.md §7b, 8 oct). ESTADO.md §7 (8 oct) manda las preguntas por la «ventanita» del chat; la regla nueva son las tarjetas. Wilmer igual contestó algunas por la ventanita (PM14, PF6, ESF).
- **Wilmer decide viendo**, con una foto por cosa; resultados en resumen gráfico con caja para comentar cada cambio (W37); prompts de arte **siempre en el chat, listos para copiar** («soy vago y no voy al md», fila T2) (ESTADO.md §7; MEMORIA-CORTA.md).
- **Modelos:** el rápido construye, el grande revisa, la matemática nueva nunca la construye el rápido; en cada lanzamiento de agente se escribe el modelo a propósito; el más chico queda fuera (W53, :112; MOD, :171; ESTADO.md §7). Nunca nombres ni ids de modelos en el repo ni en commits.
- **Esfuerzo:** high para todo; la revisión de la matemática, solo en un chat aparte en xhigh, comprobado con `get_session` sin id antes de empezar (ESF, :44; avisos T017, T019). `effortLevel: high` en `.claude/settings.json`; la variable `CLAUDE_CODE_EFFORT_LEVEL` se quitó el 13 oct.
- **Candados:** `no-main.sh` (nunca `main`) y `enlace-de-wilmer.sh` (publicar en sus enlaces pide su permiso). Lo arriesgado va primero a un enlace de prueba. Una maqueta de 5 MB la publica el agente que la armó; una página con capturas lleva las imágenes como `files` aparte (`asset: true` al subir) y el HTML bajo 200 KB (MEMORIA-CORTA.md; ESTADO.md §0 punto 19).
- **Avisarle antes de volver a publicar** una página que él pueda estar usando; si no, enlace nuevo (ESTADO.md §7b, 9 oct).
- **Nada que Wilmer no pidió** en páginas de opciones; lo mío va como «propuesta mía» (§7b, 7 y 12 oct). Cuando escoge piezas, se construye con esas piezas.
- **Pase de chat** a más de 300 mil tokens (antes 500 mil, Wilmer 13 oct: «bajémoslo a 300mil»): handoff con foco, en curso, descartado, espera a Wilmer y auditoría contra el libro; el hook `latido-tokens.sh` frena el cierre una vez (ARRANQUE-CHAT-NUEVO.md; libro PASE, :173).
- **Antes de rehacer trabajo de otro chat:** `list_sessions` o `get_session` del anterior (§7b, 12 oct).
- **Inglés de plata y fechas** se compara con lo que pasa en Costa Rica: la quincena es «twice a month», nunca «every two weeks» ni «biweekly» (§7b, 12 oct; libro H1). El inglés lo revisa una persona (Marco) una vez, al final (libro ING).
- **Medidas de pantalla:** áreas seguras de iPhone instalado, 47 px arriba y 34 abajo (§7b, 7 oct). Montos siempre con coma de miles (PF6, :59). Fechas con `TZ=America/Costa_Rica date -d …` (§7b, 9 oct).
- **Maquetas:** prueba de humo que abre todas las hojas y pantallas, falla con error de página o «undefined» visible (§7b, 9 oct). Lo que Wilmer reporta se vuelve una medida que falla antes del arreglo.
- **Privacidad:** no abrir ningún `.xlsx`; no imprimir la línea de arte en base64 de las maquetas; montos que Wilmer pasa en mensajes no son privados (ESTADO.md §7).
- **Investigar:** sin `robots.txt`, páginas públicas con pausa de 1 s, sin cuentas inventadas ni captchas; los bloqueos de red se piden a Wilmer en un solo bloque (ESTADO.md §7, 7 oct). Menos palabras siempre (3 oct). Lo que ve Wilmer va en español, también los avisos de avance.

## 6. Enlaces (artifacts) y candado
- Candado = `.claude/enlaces-de-wilmer.txt` de esta rama, **10 enlaces** (publicar en ellos pide su permiso):
  - `CK7ei7Vd3XkQqp75rb82nx`: prototipo de Wilmer (ESTADO.md §4).
  - `BZButdaEDYUjUm6kB3gnjf`: resultados de la prueba del prototipo.
  - `6bbHrxc6VnHYDEmVcHSuRe`: abanico de simplificar.
  - `6ppsezodMUVsdcLKcfsiYF`: voces del presupuesto.
  - `HnxC8zC8eRqSoAMxddMeC8`: **no lo encontré nombrado** en las fuentes leídas.
  - `7XPmSz1Tq3Vy8ocBWuza6k`: maqueta O de siempre.
  - `1RhHXg8HNn2xSGNs8Tb6AW`: página de pendientes (ESTADO.md §7b, 12 oct).
  - `NGpVkqW1bHEVoT2J7hNrXm`: hoja del ingreso.
  - `McmPZ79WuTFnis4w4YTZ6X`: «Lo que me preguntaste».
  - `DGgTLSGg5uEvy3WKP7nE63`: resumen gráfico del 12 oct.
- Sin candado (no están en esa lista): O de prueba `GqTeETmvDhNEdukXnhDh9P`; P `HAQonpgCrsLSvKrkt6cg1r`; N `PhHGET3o7pqX7aPtCAaEBB`; kanban `66DCi7Eqmaq4UVhErgvzX7` (lo lleva Tablero); prueba del prototipo `Pq23PKGVgP7S62pxtwghxU`; finerd `Kw4cUxcE3Uzg1FNuaQTcmX`; ronda M `5o5xrqbCRB8MvHZPcpJV5u`; decisiones de presupuesto `NXcC4Q7Tum8U1AKPwxK2kp`; preguntas de O `9BvTK4AHMHyUr5kZ4MwQMJ`; bienvenida viva `9mEC5vMm1nsZdnXz6y2qKR`; research 7 oct `5me4ZTSMYboPnDzepoYLob`; «Por semana» `VptQwM7QvPCK7JunKUuxWV`.
- El candado está probado con un enlace de prueba (pasa) y con los de la lista (piden permiso) (ESTADO.md §7b, 12 oct). Cada enlace nuevo de Wilmer entra a la lista en el mismo commit que lo anota.
- Todos los enlaces de ESTADO.md §4 son «privados de Wilmer»; los de arriba son los que el candado cuida de verdad.

## 7. Trabajo a medias y lo que se perdería si el chat se cierra hoy
- Git está al día: 5d9073c es el último commit y no hay trabajo sin subir del chat (el handoff de la madrugada dice «Nada sin commit»; después hubo 10 commits más, todos subidos).
- **Corriendo:** el constructor de la maqueta Q (paso 15) en el scratchpad de ese contenedor, sin commits (avisos.md D015). Si el chat se cierra o el contenedor se corta, se pierde lo armado en `SP/q/`; se relanza con `Q-brief.md`. Es lo más caro de perder. Nada de la Q está en git.
- **Se pierde también (locales):** marcas del hook de pase en `~/.claude/latido-tokens/`, el archivo `avisos-ultima-vez`, y WebKit de Playwright instalado a mano (ESTADO.md §0 puntos 9 y 21).
- **Después de la Q (sin empezar):** `revisor-entrega` (y `revisor-iphone` si algo pasa a la app), enlace de prueba nuevo, aviso «Para Wilmer:» a Tablero; luego pasar la O a su enlace (avisarle antes); luego el formato de los montos (paso 09, frena la v7.63 Piel; con el skill `grilling`) (handoff, «Foco»).
- **Prompt del sello «PRO»:** revisado y corregido en git (74c5ab3); D012 dice que va en el chat. **No confirmé que Wilmer ya lo tenga** ni que ChatGPT/Astra haya devuelto arte.
- **Para el chat de la app (por aviso o mensaje, spec primero):** H1 (spec l.513 y l.554), pf4b B (consejo siempre al final de Hoy), pf2c-b A (cada gasto guarda de dónde vino), PF6 (frase a la vista). `docs/investigacion/2026-10-12/mensaje-chat-app.md` y avisos D003/D012.
- El plan maquetas→app (PM, X1-a/b/c) y las instrucciones personales (I1) siguen sin su respuesta.
- Memoria: la bitácora de esta rama no tiene entradas del 3 al 12 oct, y la sección 1 de ESTADO.md es del 2 oct (§0 punto 10). Cadena: 8 de tope según T012, aunque Wilmer pidió quitarlo («por que hay tope de cadena? quitalo», fila PASE); no encontré si se quitó.

## 8. Errores registrados vigentes (ESTADO.md §7b) y su regla
1. 12 oct, «quincena» como «every two weeks» (26 pagos, no 24): comparar todo inglés de plata o fechas con Costa Rica; «twice a month».
2. 12 oct, constructores lanzados con el modelo grande: el rápido construye y el grande revisa (W53, MOD); escribir el modelo en cada lanzamiento.
3. 12 oct, dar por perdida la maqueta P que seguía viva en otro chat: `list_sessions`/`get_session` antes de rehacer.
4. 7 y 12 oct, agregar a lo que Wilmer escogió o pidió (decisión vieja, pregunta extra): construir solo con sus piezas; lo mío va aparte como propuesta.
5. 12 oct, candado sin el enlace de la O de siempre: cada enlace nuevo entra a la lista en el mismo commit y se prueba el hook con él.
6. 9 oct, maqueta O publicada con «¿Y si…?» roto: prueba de humo que abre todas las hojas y pantallas; buscar funciones duplicadas al juntar copias.
7. 9 oct, página de pendientes republicada mientras Wilmer contestaba: avisar y esperar su «dale», o enlace nuevo.
8. 7 oct, medidas «sin bajar» sin áreas seguras: copiar 47 px + 34 px en todo encargo que mida pantallas.
9. 9 oct, «domingo 12» para un lunes: toda fecha con `TZ=America/Costa_Rica date`.
10. 13 oct, validador de encargo que prohibía palabras y llevó a recortar una cita de Wilmer; y `avisos-ultima-vez` tapado al correr el hook a mano: se prohíbe la atribución, no la cita; no correr hooks a mano sin avisar (handoff, «Errores de este chat»).

## No pude confirmar
- Estado actual del kanban (respuestas posteriores a 07:01:52Z) y los ids de las tarjetas de stickers de Tablero.
- Si el agente de la Q sigue vivo, y en qué punto; si Wilmer recibió el prompt del sello «PRO».
- Quién es el enlace `HnxC8zC8eRqSoAMxddMeC8`; si el tope de 8 chats en cadena sigue.
- Qué contestó Wilmer en «Lo que me preguntaste» (queda en su teléfono).
- La cuenta de filas es mía; si el libro cuenta distinto, mandan las tablas. No leí BITACORA.md ni el spec.
