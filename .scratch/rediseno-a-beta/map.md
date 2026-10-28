# Mapa · del rediseño a la beta

Label: wayfinder:map · Lo lleva: chat «Homecoming · Tablero» (rama `claude/tablero`). Trazado el 12 oct 2026 con Wilmer. Rehecho el 12 oct, tarde, con la primera revisión (`docs/tablero/revisiones/2026-10-12-mapa.md`). Puesto al día el 12 oct, tarde, con la segunda (`docs/tablero/revisiones/2026-10-12-mapa-2.md`) y la tercera revisión, y con lo que App y Diseño subieron hasta App af205b4 y Diseño a25be1d. Puesto al día otra vez el 13 oct, 1:30 p. m. (hora de Costa Rica), contra App 4f3662d, Diseño 8856d2d y el kanban de las 12:30 p. m. 29 pasos. Puesto al día el 26 oct, 7:11 a. m. CR, con la lista del lunes (y el kanban: camino, hilos y la tarjeta `tab-lunes-26oct`) (sección «Al 26 oct»). Puesto al día el 28 oct, 12:00 a. m. CR, con «La beta espera» (sección «Al 28 oct»); los pasos de abajo son la foto del 13 oct.

## Destination

La beta abre con 5 a 8 personas. Todo lo de `docs/tablero/alcance-beta.md` (confirmado por Wilmer el 12 oct) está construido en la app y pulido: cada pantalla vista por Wilmer en su iPhone de día y de noche, ningún texto sin su visto bueno, pruebas y revisores limpios, el ensayo con un Android y el inglés revisado por una persona. Ahí termina el mapa.

Wilmer: «Rediseño y una vez listo, con todos los features que yo quiero, pasar al beta. Un beta tiene que estar debidamente pulido.»

## Al 28 oct: el PRO se rediseña y la beta espera

Puesto al día el 28 oct, 12:00 a. m. CR (06:00Z), con los avisos A102–A105 de App y la tarjeta de App de las 05:56Z.

- **beta-prueba:** v7.70 PRO (28 oct 04:37Z, d30e824, A105), sobre la v7.66.8. No comprobada en iPhone.
- **Wilmer eligió «La beta espera»** (05:56:20Z; T091). El PRO de hoy anota gastos y dice cuánto te queda, pero no trae presupuesto por categorías. Se rediseña: Diseño trae 3 maquetas en cajitas (mirando otras apps de presupuesto), Wilmer elige, el spec cambia antes que el código y App construye. La beta no sale sin ese PRO.
- **Lo que no esté terminado sale de la beta** (05:48:22Z): lo del banco primero. Wilmer quiere saber cuándo se proyectaba meterlo.
- **Sigue igual:** recorrido del PRO («Es vital», 02:31Z), v7.70.1 (atajo de «Ya pagué»), v7.72 Bienvenida, v7.67 «¿Ya pagaste?» (A con «Recordame» a los 3 días, una vez), v7.74 «Lista para la beta», el ensayo de Wilmer y abrir `beta`.

**Fecha (lectura de Tablero, no es una cuenta de App ni una fecha firme):** la primera semana de noviembre ya no alcanza. Lo más pronto que se ve con base es **la segunda semana de noviembre**; si el límite semanal corta otra vez, **la segunda quincena de noviembre**. La base, de git: el PRO anterior tardó 7 días de la maqueta Q (13 oct) a la tanda de Wilmer (20 oct), y 2 a 3 días de trabajo de la spec 6q (20 oct 22:52Z) a beta-prueba (28 oct 04:37Z), con 5 días de pausa en medio. Supuestos: el rediseño es del mismo tamaño que el PRO anterior; Wilmer elige maqueta en 1 o 2 días; la cuenta por categorías es matemática nueva, así que pasa por Revisión y necesita el sí de Wilmer; no hay otra pausa larga. No sé: cuánto queda del límite semanal ni si las 3 maquetas traen preguntas nuevas. App tiene que dar la cuenta contra el código (paso 02).

## Al 26 oct: la lista del lunes

**Al 26 oct, 3:26 p. m. CR: la v7.66.2 está en `beta-prueba`** (21:23Z; unión 15922ec de `proto/v7662` @ 298cb8a; aviso A097 de App; ESTADO en 4bad928). Trae:
- los stickers 10 a 12 con colchón;
- sin la píldora «Más abajo»;
- la dona de 24 a 36 px;
- cajitas en 9 hojas y en 2 pasos de Armá tu plan, con «Anotá un pago extra»;
- los intereses de ejemplo de T089;
- «set.» y «setiembre» (T087);
- el arte nuevo de las tarjetas: carreta en Deudas, repisa en Tu plata y ventana A de noche en Hoy.

No comprobado en iPhone. Queda abierto: cómo sale la carreta en la bienvenida (paso 4) y la repisa en tres hojas; la pregunta ya está en una tarjeta del hilo de App. En el kanban va la tarjeta `tab-v7662-iphone`, en «Para mirar en el iPhone».

Lo que sigue: el PRO (v7.70: `tourtest` y el punto 1 de Choques), «Ya pagué» en el recorrido, el «¿Ya pagaste?» binario. Para la nativa: Liquid Glass. Los stickers 09, 13, 15 y 16 ya están en la app desde el 15 oct (App, 26 oct 16:03Z; `app/stk/` en `beta-prueba` los trae).

**Al 26 oct, 5:48 p. m. CR** (App a las 23:47Z, por la directora; ESTADO de App f74577c; los commits los comprobó Tablero en git):
- **v7.66.3 «Volver al de antes»**: lista en `proto/v7663-arte` @ 8369e03 (spec 6r.8), con el revisor en verde. **No está publicada:** espera la tarjeta de Wilmer.
- **v7.66.2 en la bienvenida**: unida en `proto/v772-sobre-766` (ff27316), con las pruebas en verde.
- **PRO, `tourtest`**: 21 de 24 con el arreglo, unido en `proto/v770` (612ed51). Un agente cierra las 3 caídas que quedan en `proto/v770-tour`. Una prueba que falla 3 de 24 no está en verde.
- **PRO**: App está uniendo la v7.66.2 en `proto/v770`.

Lo de abajo es la lista de la mañana; queda como historia.

La pausa por el límite de la semana (Wilmer, 21 oct, 3:30 a. m. CR: «A perfecto así me quedan créditos para luego», T085) terminó el lunes 26 oct a las 7:00 a. m. CR (13:00Z). Contra App 51bab5f, `beta-prueba` 6156226 y el libro hasta T086.

**Hecho:** v7.60 a v7.66, y la v7.66.1 en `beta-prueba` (21 oct, 8:22 a. m. CR). Wilmer, 26 oct: «la 7.66.1 tiene puntos interesantes pero por ahora es funcional y puede seguir adelante» (T086).

**Orden** (Wilmer, 20 oct, «PRO primero»): v7.66.2 → v7.70 PRO → v7.72 Bienvenida viva → v7.67 «¿Ya pagaste?» (sale de la beta si no da) → v7.74 Lista para la beta → ensayo de Wilmer y `beta`.

**Lo que esperó la pausa** (App, `docs/handoff/2026-10-21-app.md`, «Parado»; la directora, 21 oct):
- **v7.66.2:** cajitas en todas las hojas y «Siguiente paso» (15 lugares en la v7.66.1 y 2 del PRO; prototipo en `proto/v7662-cajitas`). Falta revisor, suite y fotos a Wilmer. Lleva App.
- **v7.70 PRO:** `tourtest` inestable en `proto/v770-tour`, unir la v7.66.1 en `proto/v770` y `proto/v772-sobre-766`, y el punto 1 de Choques (70-Q1) explicado otra vez para su sí o no. El PRO no pasa a `beta-prueba` sin ese sí. Lleva App.
- **«Ya pagué» en el recorrido:** `tourtest`, revisor y 3 preguntas a Wilmer. Lleva App.
- **«¿Ya pagaste?» binario** («Sí» / «Recordame»): la página con opciones, para que Wilmer decida. No se construye antes. Lleva App.
- **Intereses de la deuda de ejemplo** (`sample()`, saldo de hoy en vez del de ese mes): propuesta a Revisión. Lleva App.
- **Stickers 10, 11 y 12 con colchones:** Weave aprobado (15 créditos, 21 oct); Wilmer aprueba los dibujos antes de la app. Lleva Diseño.
- **Todo el arte va con Weave; Astra ya no se usa** (Wilmer, 26 oct, 10:00 a. m. CR, T088). El sello «PRO» (paso 29) no es arte: el 13 oct Wilmer eligió la etiqueta hecha en código (Q5; T090 corrige T088). Los stickers 09, 13, 15 y 16 (paso 20) ya están hechos con Weave y aprobados desde el 15 oct (STK-VB, STK-VB2), y están en la app desde el 15 oct.

**Nuevo del 26 oct** (T086; dónde entra lo decide App con Diseño):
- Sin raya bajo «Más ›».
- Se quita la píldora flotante «Más abajo» de toda la app (de Hoy ya había salido el 19 oct).
- La dona, más gruesa: spec antes que código.
- Weave aprobado para el arte de las tarjetas grandes.
- Liquid Glass en la barra de pestañas de abajo: solo para la versión nativa, fuera de la beta. Va a los pendientes de Wilmer.

**Fecha:** ~~la meta del 30 oct está en riesgo por la pausa; probablemente la primera semana de noviembre.~~ Corrida el 28 oct: ver «Al 28 oct» (Wilmer eligió «La beta espera», T091).

## Notes

- **Qué es:** Homecoming, app de finanzas personales para Costa Rica (PWA). Tres chats: App construye, Diseño hace maquetas y lleva el libro, Tablero lleva este mapa. Quién lleva qué: los hilos del project (`list_thread_sessions`; `docs/tablero/chats.md` se jubiló el 20 oct). Este mapa es parte del tablero (libro TB).
- **Una sola fuente por cosa:** las decisiones viven en el libro (`docs/DECISIONES.md` de `claude/investigacion-finerd`) y el producto en el spec (`docs/HOMECOMING-v7-SPEC.md` de `claude/dreamy-faraday-wt46rh`). Los pasos señalan códigos del libro y no copian la decisión. Lo que Wilmer conteste aquí va a `docs/tablero/para-el-libro.md`.
- **Qué es un paso.** Una decisión o una tarea que frena una versión, y también las tareas de arte de Wilmer que entran cuando lleguen (18, 19, 20) o que no frenan la beta (16). Esas entran porque Wilmer pidió «trackear todo lo que estamos haciendo y confirmar que nada se nos está escapando» (libro TB). La construcción no es un paso: la lleva App por versiones, en el orden aprobado («Orden de versiones», 01; spec «Orden de construcción»). Cada paso dice qué versión frena.
- **Cada paso dice qué chat lo lleva.** Un chat no trabaja el paso de otro. **Un solo chat le pregunta a Wilmer cada cosa:** el que lleva el paso. Antes de empezar uno, mirá `list_sessions` y la memoria del dueño.
- **Estado de cada paso** (vocabulario del tracker): sin línea `Status` = abierto y libre; `Status: claimed` = un chat ya lo trabaja; `Status: resolved` = contestado (la respuesta va en `## Answer`). Un paso con `Blocked by` solo está libre cuando todos los que nombra están `resolved`.
- **Avisos entre chats** (regla de Wilmer, 12 oct: «necesito que se hablen entre sí»): cada chat escribe en `docs/avisos.md` de su rama y lee los de las otras. Lo que un paso dice que un chat le avisa a otro va ahí.
- **Dónde contesta Wilmer.** Hoy: «Tu turno en Homecoming» (App), el resumen del 12 oct y «Lo que me preguntaste» (Diseño), y la ventanita de cada chat. Wilmer pidió un kanban único para todo (12 oct, 1:15 p. m.); cuando exista, las preguntas de los pasos pasan a ser tarjetas ahí y App deja de publicar tandas en «Tu turno» (mensaje de App al Tablero, 12 oct). Lo arma Tablero.
- **Estado de un paso al 13 oct, 1:30 p. m.:** 6 contestados (`resolved`: 01, 03, 10, 12, 14, 28), 2 con un chat encima (`claimed`: 04 y 15), 2 con avance parcial sin dueño (09: Wilmer dijo «los números siempre con comas»; 11: PM6 C18 contestada, C19 abierta) y 19 sin empezar.  El 28 cerró la decisión de publicar la O, no la publicación: sigue pendiente de Diseño.
- **Pasadas de Wilmer:** cada versión se cierra con Wilmer mirándola en su iPhone en `beta-prueba`. Eso es parte de cada versión, no un paso.
- **Skills:** grilling → `grilling` y `domain-modeling`; research → `.claude/skills/research/SKILL.md` (los hallazgos van en `.scratch/rediseno-a-beta/research/`); prototype → lo hace Diseño con maqueta.
- **Con Wilmer:** preguntas en la ventanita, máximo 4, la recomendada primero; nunca contestar por él; prompts en el chat, listos para copiar; antes de cada tanda, revisar lo que hicieron App y Diseño (Wilmer, 12 oct).
- **Flexible:** entra si está listo cuando lo obligatorio esté listo; si no, sale después, sin atrasar la beta.
  - Los dólares (Wilmer en Tablero, 12 oct: «Solo los dólares»). **Salen de la beta** (T059, 14 oct, 6:21 p. m.: «todo lo recomendado»), igual que el ingreso sin día fijo (U5, PM9). La bienvenida viva entra solo con el arte aprobado antes del 23 oct. Lista en `docs/tablero/llegar-al-30.md`.
  - La captura de gastos sin tocar nada (Apple Pay y Google Pay). Wilmer en Diseño, libro PF2: «si es casi que imposible en este momento, lo podemos dejar en metas flexibles». El research ya está verificado: sin servidor ni app nativa no se puede; pegar el aviso del banco sí se puede y entra en el diseño. Con servidor se tendría Apple Pay en iPhone (no Google Pay ni SINPE Móvil), y cambia 6j: es una decisión de Wilmer, que Diseño le pone en la página del PRO («PRO: página de opciones», 14).
- **Fechas:** ~~el 30 oct o antes (Wilmer, 14 oct, 5:44 p. m., por costos; antes, meta blanda 31 oct)~~ corrida el 28 oct: la beta espera al PRO rediseñado (T091; lectura en «Al 28 oct»); la tasa «No la sé» vence el 31 dic 2026.
- **Prueba del mapa:** `python3 .scratch/rediseno-a-beta/cobertura.py` (cada fila abierta del libro y cada pendiente conocido tiene paso; formato; sin ciclos; sin frases viejas). Es un piso mecánico: no dice si el código está en el paso correcto.
- Reglas: `CLAUDE.md` 1–12.

## Decisions so far

Del trazado (12 oct, con Wilmer en Tablero; ya en el libro, ac97a0a):
- Destino y alcance: libro **BETA** (lista en `docs/tablero/alcance-beta.md`).
- Qué es «pulida»: libro **BETA-PULIDO**.
- El rediseño va antes de la beta: libro **PM1 «a»**.
- El PRO entra: libro **BETA-PRO**. «¿Ya pagaste?» entra: **BETA-YAPAGASTE**. Los dólares, flexibles: **BETA-USD**. La bienvenida viva, obligatoria: **BETA-BV**. Cuatro stickers: **BETA-STK**. La letra del iPhone, después: **W12**.

Pasos cerrados (13 oct, 1:30 p. m.: 6 de 29; el cuadro de cada paso está en su archivo, en `Status`):
- [¿Ya pagaste?](issues/03-ya-pagaste-que-dia.md): **A**, el día que te pagan (13 oct, 12:20 p. m., kanban; libro BETA-YAPAGASTE). Falta el spec (App).
- [O10](issues/12-o10-cierre-de-o.md): **A** en las cinco tarjetas (13 oct, kanban; libro O10). F3 pasa a «Textos e ingreso» (11).
- [PRO: página de opciones](issues/14-pro-pagina-de-opciones.md): contestada entera (12 y 13 oct, kanban; libro PF1 a PF6). Sigue la maqueta Q (15).
- [Orden de versiones](issues/01-orden-de-versiones.md): Wilmer «A» (12 oct, chat App); en el spec de App (3caaa1d). v7.61 Tu plan … v7.74 U4.
- [La O en su enlace](issues/28-publicar-la-o-cerrada.md): «solo ok, todavía no la pasés a mi enlace, hazlo cuando estés listo» (12 oct, 4:06 p. m., libro O-PUB). Diseño la pasa después del PRO, avisándole antes.
- [Quién revisa el inglés](issues/10-quien-revisa-el-ingles.md): Marco, primo de Wilmer, después de una pasada con el modelo grande; una vez, al final (v7.74, antes del ensayo).

Cerrado el 26 oct:
- [Stickers 09, 13, 15 y 16](issues/20-stickers-astra.md): hechos con Weave el 15 oct y aprobados ese día (STK-VB, STK-VB2). Están en la app desde el 15 oct.

Contestadas fuera del mapa que destraban pasos:
- Tu plan opción 1 va en la v7.61: libro **PM14 «a»** (Diseño).
- La hoja del ingreso es la A y salen los dos textos: libro **H1** y **PF5** (Diseño, 12 oct, 12:48 p. m.). Las 10 frases de A y la nota en inglés «Paid twice a month…», aprobadas (H1, 12:58 y 2:50 p. m.). Destraba la v7.66 y el PRO.
- Las cajitas de «Ya pagué» se llenan solas: libro **PF6** (Diseño). Contesta la primera parte de PM6 (C18), no la segunda (C19, «Textos e ingreso», 11).

- 28 oct, 11:56 p. m. CR del 27 (05:56:20Z): «La beta espera»; el PRO se rediseña como presupuesto por categorías antes de la beta (T091).

## Not yet specified

- **El spec del PRO después de la maqueta Q:** su matemática (spec 6k, con modelo independiente) y si parte de `app/presupuesto.html` o vive dentro de Tu plata (App, orden de versiones, v7.70). Sale de la niebla cuando se cierre «PRO: maqueta Q» (15).
- **La bienvenida viva por dentro:** cómo se anima el arte (W17: Rive solo mueve arte hecho), cuánto pesa la app con más arte (W46, en «Lo que me preguntaste», 24), «reducir movimiento», y si choca con U5 y U6, que también tocan la bienvenida (App, «Lo que no sé»). Sale de la niebla con «Preguntas de la casa» (17) y «Generar la casa» (18).
- **Las 5 a 8 personas:** quiénes son, cómo se las invita y qué se mide (`docs/investigacion/PLAN-PRUEBAS-BETA.md`). Se puede trazar cuando «La fecha» (02) dé una fecha.
- **Cuánto cuesta llegar:** créditos de Netlify y el límite de uso de Wilmer (se cortó el 8 oct). Sobre los créditos las fuentes se contradicen (App: los deploys de rama no cobran; Diseño, X1 §3: «cada subida de versión cuesta 15»). Va con «La fecha» (02).
- **T4, la foto del estado de cuenta (minicuotas):** está en el libro; App: «cuando llegue se ve si cambia algo y en qué versión».

## Out of scope

Lo que Wilmer dejó fuera el 12 oct (`docs/tablero/alcance-beta.md`, «Fuera»): la letra del iPhone, conectar otro teléfono y el respaldo encendido (W45), la app nativa, los otros 14 stickers y el set en inglés, el pen test, lo que el spec deja para después de la primera tanda (entre eso V56-W11 y W48), y cobrar. Tampoco son de este mapa I1 (instrucciones personales) ni W52 (`docs/respaldo-auto/`): no son de la app.
