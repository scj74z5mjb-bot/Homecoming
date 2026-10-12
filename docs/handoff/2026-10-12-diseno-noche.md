# Handoff · 12 oct 2026 (lunes, 5:30 p. m.), chat de diseño → chat nuevo de diseño

Leé primero `docs/MEMORIA-CORTA.md`, `docs/ESTADO.md` §0 (puntos 15 a 20) y `docs/DECISIONES.md` (sobre todo §1 H1, P1, PF1–PF6, O-PUB y §6b). Aquí va solo lo que no está ahí.

## Foco de la próxima sesión
1. **Tarjetas del PRO en el kanban** (mapa del Tablero, paso 14; libro KB, T009, T014):
   - esperá `pro-opciones/REVISION.md` (el informe de `revisor-entrega` de las opciones; lo sube el chat viejo cuando llegue);
   - arreglá lo que diga, con el rápido (libro MOD);
   - revisá vos `pro-opciones/tarjetas.json` (dudas en ESTADO §0 punto 19);
   - fase 2 con el rápido: `Artifact read` del kanban, fotos **siempre con `asset: true`**, `src` = `"/_blob/"+id`, tarjetas con `ArtifactData` (batch). Formato: `git show origin/claude/tablero:docs/tablero/kanban/FORMATO.md`;
   - aviso «para: Tablero» que empiece con «Para Wilmer:» (libro DIR).
2. **La O a su enlace de siempre** (O-PUB): después de entregar el PRO, avisándole antes; el candado pide su permiso.
3. **Formato de los montos** (mapa, paso 09; frena la v7.63 Piel): es tuyo, con Wilmer.

## En curso al cerrar
- `revisor-entrega` de las opciones del PRO (commits 732f6d5 y e2fdda3), lanzado ~5 p. m. en el contenedor viejo. Si a las 7 p. m. no está `pro-opciones/REVISION.md` en la rama, mirá el chat viejo con `get_session`; si murió, corré otro `revisor-entrega` con el mismo encargo (ESTADO §0 punto 18 y `pro-opciones/brief.md`).
- Nada sin commit en la rama.
- **Paso 10 del pedido del buzón:** en el primer mensaje de Wilmer, antes de contestar, corré `cat "$(git rev-parse --git-dir)/avisos-ultima-vez"` y decile la línea y qué avisos llegaron. En el contenedor viejo ya dio «UserPromptSubmit 2026-10-12 23:27:30» (UTC; 5:27 p. m. en Costa Rica): Claude Code lo corre solo.

## Probado y descartado
- **Página aparte para el PRO:** Wilmer eligió «Todo en el kanban» (T008); la página `pro-opciones/pagina` quedó armada y no se publica.
- **Un balde compartido nuevo para los avisos:** no; el buzón de Tablero ya lo es (cada chat escribe en su rama).
- **«biweekly»:** son 26 pagos al año; la quincena es «twice a month» (libro H1; lo mismo dijo la revisión del inglés del 30 set, C3).
- **Escribirle a otro chat con `SendMessage`:** no los ve. Se usa el buzón.

## Espera a Wilmer (en su orden)
- Las tarjetas del PRO (PF1, PF2c, PF2a, PF2b, PF3, PF4, PF6 y los 32 textos `pf_`), cuando estén en el kanban.
- O10, PM (PM2–PM7, PM9–PM13, PM15), BETA-YAPAGASTE, T1b, I1, W10, W52 (`a1578a43/`).
- Lo que me preguntaste (W35…T10) y sus tareas de arte (T7 stickers: «Esperemos a la noche y yo te pido los prompts», T2, T3, W20).

## Auditoría de decisiones (obligatoria)
Releí este chat completo (no se compactó). Mensajes de Wilmer del 12 oct, 12:48 a 5:28 p. m., todos en el libro:
- «Hoja del ingreso: A… salen los dos» → H1, PF5.
- «biweekly…», «1 sí, 2 sí, 3 dale, 4 dale», «sí, apruebo la frase en inglés», «lo de every two weeks lo vimos en otro chat…» → H1.
- «que no se puede copilot?», «ahi pegué los urls» → PF2.
- «vas a recibir algo de tablero» y el aviso del servidor → PF2.
- «dame un prompt… que se hablen entre sí… bucket», «ya lo pegué en App y Tablero», el pedido del buzón con permiso para `settings.json` → TB.
- «solo ok, todavía no la pasés a mi enlace, hazlo cuando estés listo» → O-PUB.
- «revisa siempre con tablero… director de proyecto», «unifiquemos avisos ahí» → DIR, DIR2.
- Decisiones que llegaron por avisos (TT1, TT2, KB, KB2, MOD, PASE, ING, KB-APP) → §6b.
Agregado en este cierre: la fila TB con el pedido del buzón y ESTADO §0 punto 20.

## Errores de este chat (en ESTADO §7b)
- Constructores con el grande en vez del rápido (libro MOD).
- «Quincena» como «every two weeks» mostrada sin verla.
- Horas mal copiadas del aviso de Tablero (corregidas en 753e4d3).

## Skills sugeridos
- `revisor-entrega` para las tarjetas antes de subirlas; `revisor-iphone` si algo pasa a la app.
- `artifact-capabilities` antes de escribir en la base del kanban con `ArtifactData`.
- `grilling` para el formato de los montos (paso 09).

## Sin datos privados
Sin claves, sin `.xlsx`, sin la línea `const WEBP=` y sin nombres de modelos.
