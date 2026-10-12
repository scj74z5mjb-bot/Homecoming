# Mapa · del rediseño a la beta

Label: wayfinder:map · Lo lleva: chat «Homecoming · Tablero» (rama `claude/tablero`). Trazado el 12 oct 2026 con Wilmer.

## Destination

La beta abre con 5 a 8 personas. Todo lo de `docs/tablero/alcance-beta.md` (confirmado por Wilmer el 12 oct) está construido en la app y pulido: cada pantalla vista por Wilmer en su iPhone de día y de noche, ningún texto sin su visto bueno, pruebas y revisores limpios, el ensayo con un Android y el inglés revisado por una persona. Ahí termina el mapa.

Wilmer: «Rediseño y una vez listo, con todos los features que yo quiero, pasar al beta. Un beta tiene que estar debidamente pulido.»

## Notes

- **Qué es:** Homecoming, app de finanzas personales para Costa Rica (PWA). Tres chats: App construye, Diseño hace maquetas y lleva el libro, Tablero lleva este mapa. Quién lleva qué: `docs/tablero/chats.md`.
- **Una sola fuente por cosa:** las decisiones viven en el libro (`docs/DECISIONES.md` de `claude/investigacion-finerd`), el producto en el spec (`docs/HOMECOMING-v7-SPEC.md` de `claude/dreamy-faraday-wt46rh`). Los tickets señalan códigos del libro; no copian la decisión. Lo que Wilmer conteste aquí va a `docs/tablero/para-el-libro.md`.
- **Este mapa sigue hasta que abre la beta** (Wilmer, 12 oct: el destino es abrirla, no solo decidir). Los tickets son decisiones, o tareas que frenan una decisión. La construcción no es un ticket: la lleva App por versiones, y la página del tablero la sigue.
- **Cada ticket dice qué chat lo lleva.** Un chat no trabaja el ticket de otro. Antes de empezar uno, mirá `list_sessions` y la memoria del dueño.
- **Skills:** grilling → `grilling` y `domain-modeling`; research → `.claude/skills/research/SKILL.md` (los hallazgos van en `.scratch/rediseno-a-beta/research/`, en esta rama: el encargo no deja abrir otras ramas); prototype → lo hace Diseño con maqueta.
- **Con Wilmer:** preguntas en la ventanita, máximo 4, la recomendada primero; nunca contestar por él; prompts en el chat, listos para copiar; antes de cada tanda, revisar lo que hicieron App y Diseño (Wilmer, 12 oct).
- **Flexible** (12 oct): entra si está listo cuando lo obligatorio esté listo; si no, sale después, sin atrasar la beta. Hoy solo los dólares.
- **Fechas:** meta blanda 31 oct («si hay que moverla, todo bien»); la tasa «No la sé» vence el 31 dic 2026.
- Reglas: `CLAUDE.md` 1–12.

## Decisions so far

- Destino, alcance, pulido y fecha: los fijó Wilmer en el trazado del 12 oct. Ver `docs/tablero/alcance-beta.md` y `docs/tablero/para-el-libro.md`. PM1 «a»: el rediseño va antes de la beta.

## Not yet specified

- **El PRO después de PF1 a PF6:** qué maqueta sale, su matemática (spec 6k), y si `presupuesto.html` vuelve a la beta o el PRO vive dentro de Tu plata.
- **Los dólares por dentro:** casi todas sus decisiones dependen de las 10 abiertas (ticket «Dólares»).
- **La bienvenida viva por dentro:** cómo se anima el arte (W17: Rive solo mueve arte hecho), cuánto pesa la app con más arte, «reducir movimiento».
- **El ensayo y las personas:** quiénes son las 5 a 8, cómo se las invita, qué se mide (`docs/investigacion/PLAN-PRUEBAS-BETA.md`).
- **Cuánto cuesta llegar:** créditos de Netlify por subida (regla de App: con menos de 40, no se sube) y el límite de uso de Wilmer (se cortó el 8 oct). Va con el ticket de la fecha.
- **El candado de enlaces:** la maqueta O de siempre y la página de pendientes no lo tienen (`docs/tablero/chats.md`). No frena la beta; lo arregla Diseño o App.

## Out of scope

Lo que Wilmer dejó fuera el 12 oct (`docs/tablero/alcance-beta.md`, «Fuera»): la letra del iPhone, conectar otro teléfono y el respaldo encendido, la app nativa y la captura automática de compras, los otros 14 stickers y el set en inglés, el pen test, lo que el spec deja para después de la primera tanda, y cobrar.
