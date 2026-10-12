# Mapa · del rediseño a la beta

Label: wayfinder:map · Lo lleva: chat «Homecoming · Tablero» (rama `claude/tablero`). Trazado el 12 oct 2026 con Wilmer. Rehecho el 12 oct, tarde, con la revisión (`docs/tablero/revisiones/2026-10-12-mapa.md`) y con lo que App y Diseño avanzaron hasta App f1944c6 y Diseño 8d19f24.

## Destination

La beta abre con 5 a 8 personas. Todo lo de `docs/tablero/alcance-beta.md` (confirmado por Wilmer el 12 oct) está construido en la app y pulido: cada pantalla vista por Wilmer en su iPhone de día y de noche, ningún texto sin su visto bueno, pruebas y revisores limpios, el ensayo con un Android y el inglés revisado por una persona. Ahí termina el mapa.

Wilmer: «Rediseño y una vez listo, con todos los features que yo quiero, pasar al beta. Un beta tiene que estar debidamente pulido.»

## Notes

- **Qué es:** Homecoming, app de finanzas personales para Costa Rica (PWA). Tres chats: App construye, Diseño hace maquetas y lleva el libro, Tablero lleva este mapa. Quién lleva qué: `docs/tablero/chats.md`. Este mapa es parte del tablero (libro TB).
- **Una sola fuente por cosa:** las decisiones viven en el libro (`docs/DECISIONES.md` de `claude/investigacion-finerd`) y el producto en el spec (`docs/HOMECOMING-v7-SPEC.md` de `claude/dreamy-faraday-wt46rh`). Los pasos señalan códigos del libro y no copian la decisión. Lo que Wilmer conteste aquí va a `docs/tablero/para-el-libro.md`.
- **Este mapa sigue hasta que abre la beta.** Los pasos son decisiones o tareas que frenan una versión. La construcción no es un paso: la lleva App por versiones (orden propuesto en `docs/investigacion/2026-10-12/orden-de-versiones.md` de App: «Orden de versiones», 01). Cada paso dice qué versión frena.
- **Cada paso dice qué chat lo lleva.** Un chat no trabaja el paso de otro. **Un solo chat le pregunta a Wilmer cada cosa:** el que lleva el paso. Antes de empezar uno, mirá `list_sessions` y la memoria del dueño.
- **Estado de cada paso** (vocabulario del tracker): sin línea `Status` = abierto y libre; `Status: claimed` = un chat ya lo trabaja; `Status: resolved` = contestado (la respuesta va en `## Answer`).
- **Pasadas de Wilmer:** cada versión se cierra con Wilmer mirándola en su iPhone en `beta-prueba`. Eso es parte de cada versión, no un paso.
- **Skills:** grilling → `grilling` y `domain-modeling`; research → `.claude/skills/research/SKILL.md` (los hallazgos van en `.scratch/rediseno-a-beta/research/`); prototype → lo hace Diseño con maqueta.
- **Con Wilmer:** preguntas en la ventanita, máximo 4, la recomendada primero; nunca contestar por él; prompts en el chat, listos para copiar; antes de cada tanda, revisar lo que hicieron App y Diseño (Wilmer, 12 oct).
- **Flexible:** entra si está listo cuando lo obligatorio esté listo; si no, sale después, sin atrasar la beta. Los dólares (Wilmer en Tablero, 12 oct: «Solo los dólares»). La captura total de Apple Pay y Google Pay, si el research confirma que hoy no se puede (Wilmer en Diseño, libro PF2: «si es casi que imposible en este momento, lo podemos dejar en metas flexibles»).
- **Fechas:** meta blanda 31 oct («si hay que moverla, todo bien»); la tasa «No la sé» vence el 31 dic 2026.
- Reglas: `CLAUDE.md` 1–12.

## Decisions so far

Del trazado (12 oct, con Wilmer en Tablero; ya en el libro, ac97a0a):
- Destino y alcance: libro **BETA** (lista en `docs/tablero/alcance-beta.md`).
- Qué es «pulida»: libro **BETA-PULIDO**.
- El rediseño va antes de la beta: libro **PM1 «a»**.
- El PRO entra: libro **BETA-PRO**. «¿Ya pagaste?» entra: **BETA-YAPAGASTE**. Los dólares, flexibles: **BETA-USD**. La bienvenida viva, obligatoria: **BETA-BV**. Cuatro stickers: **BETA-STK**. La letra del iPhone, después: **W12**.

Pasos cerrados:
- [Quién revisa el inglés](issues/10-quien-revisa-el-ingles.md): una persona que Wilmer conoce, después de una pasada con el modelo grande; una vez, al final (v7.74, antes del ensayo).

Contestadas fuera del mapa que destraban pasos:
- Tu plan opción 1 va en la v7.61: libro **PM14 «a»** (Diseño).
- La hoja del ingreso es la A y salen los dos textos: libro **H1** y **PF5** (Diseño, 12 oct, 12:48 p. m.). Destraba la v7.66 y el PRO.
- Las cajitas de «Ya pagué» se llenan solas: libro **PF6** (Diseño). Puede contestar en parte PM6 («Textos e ingreso», 11).

## Not yet specified

- **El spec del PRO después de la maqueta Q:** su matemática (spec 6k, con modelo independiente) y si parte de `app/presupuesto.html` o vive dentro de Tu plata (App, orden de versiones, v7.70). Sale de la niebla cuando se cierre «PRO: maqueta Q» (15).
- **La bienvenida viva por dentro:** cómo se anima el arte (W17: Rive solo mueve arte hecho), cuánto pesa la app con más arte (W46, en «Lo que me preguntaste», 24), «reducir movimiento», y si choca con U5 y U6, que también tocan la bienvenida (App, «Lo que no sé»). Sale de la niebla con «Preguntas de la casa» (17) y «Generar la casa» (18).
- **Las 5 a 8 personas:** quiénes son, cómo se las invita y qué se mide (`docs/investigacion/PLAN-PRUEBAS-BETA.md`). Se puede trazar cuando «La fecha» (02) dé una fecha.
- **Cuánto cuesta llegar:** créditos de Netlify (App calcula unos 210 de 300 por período para 14 subidas; con menos de 40 no se sube) y el límite de uso de Wilmer (se cortó el 8 oct). Va con «La fecha» (02).
- **T4, la foto del estado de cuenta (minicuotas):** está en el libro, pero no sé qué versión frena.

## Out of scope

Lo que Wilmer dejó fuera el 12 oct (`docs/tablero/alcance-beta.md`, «Fuera»): la letra del iPhone, conectar otro teléfono y el respaldo encendido (W45), la app nativa, los otros 14 stickers y el set en inglés, el pen test, lo que el spec deja para después de la primera tanda, y cobrar. Tampoco son de este mapa I1 (instrucciones personales) ni W52 (`docs/respaldo-auto/`): no son de la app.
