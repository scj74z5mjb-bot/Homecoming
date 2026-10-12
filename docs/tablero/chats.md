# Quién lleva qué · chats de Homecoming

Lo lleva el chat «Homecoming · Tablero». Fuente: `list_sessions` (`mine: true`), `get_session` y la memoria de cada rama, 12 oct 2026, mediodía (hora de Costa Rica). Lo va a poner al día la noche (Routine por crear, paso 4 del encargo).

**Wilmer ve los títulos, no las etiquetas** (12 oct: «siempre veo lo que dicen los chats»). El orden lo dan los títulos y archivar. Las etiquetas quedan para los chats de Claude.

## Abiertos: estos son los que se usan

| Chat | Rama donde escribe | Para qué es | No toca |
|---|---|---|---|
| **Homecoming · Tablero (empezá aquí)** · `session_012gbMEwutP3KeQWGbiZwxsi` | `claude/tablero` | El mapa hacia la beta (wayfinder), este registro, la página liviana y la noche. | La app, las maquetas, el libro, el spec. No decide ni construye. |
| **Homecoming · Diseño** · `session_018s9qsLi3RdSA7qL2qUr8qq` | `claude/investigacion-finerd` | Maquetas, páginas de decisión, investigación, el libro `docs/DECISIONES.md`, los prompts del arte. | `app/`, el spec, `proto/*`, `beta-prueba`. Lee `proto/l-cambiar` como base de la maqueta O; no escribe ahí. |
| **Homecoming · App** · `session_01LhMkepjuwvJXwMSKtTcKAN` | `claude/dreamy-faraday-wt46rh`, `proto/*`, `beta-prueba` y `beta` (Netlify) | Código, spec, versiones, subir a Netlify, su propia página de preguntas. | Las maquetas, el libro, las páginas de decisión de Diseño. |
| **Dudas de Claude Code (Wilmer)** · `session_014y3JaA7i1seqDi6nAXTXJW` | ninguna (sin repositorio) | Las dudas de Wilmer sobre Claude Code y la app de Claude. Lo pidió el 12 oct. | Homecoming. |

- Qué está haciendo cada uno hoy: su memoria corta (`git show origin/<rama>:docs/MEMORIA-CORTA.md`). Este registro no la copia.
- **`main`:** ningún chat escribe ahí.
- **`beta`:** la sube solo App, después de que Wilmer vea todo en `beta-prueba`.
- Lo que Wilmer conteste en un chat que no es el dueño del tema va a la memoria de ese chat con sus palabras. Aquí va a `docs/tablero/para-el-libro.md`; Diseño lo pasa al libro.

## Enlaces que Wilmer usa y qué chat publica en ellos
Comprobado el 12 oct: archivar un chat no apaga sus enlaces, y otro chat puede volver a publicar en ellos. Prueba: un chat publicó https://claude.ai/artifact/6P79KYo88suU77FHuuSx7S, se archivó, el enlace se leyó igual y Tablero publicó la versión 2. Los enlaces son de Wilmer, no del chat.

| Enlace | Qué es | Publica |
|---|---|---|
| https://claude.ai/artifact/7XPmSz1Tq3Vy8ocBWuza6k | Maqueta O, el enlace de siempre (con candado) | Diseño |
| https://claude.ai/artifact/GqTeETmvDhNEdukXnhDh9P | Maqueta O cerrada, de prueba | Diseño |
| https://claude.ai/artifact/HAQonpgCrsLSvKrkt6cg1r | Maqueta P (PRO) | Diseño |
| https://claude.ai/artifact/DGgTLSGg5uEvy3WKP7nE63 | Resumen del 12 oct | Diseño |
| https://claude.ai/artifact/NGpVkqW1bHEVoT2J7hNrXm | Hoja del ingreso | Diseño |
| https://claude.ai/artifact/McmPZ79WuTFnis4w4YTZ6X | «Lo que me preguntaste»; se contesta en el chat de Diseño | Diseño |
| https://claude.ai/artifact/CK7ei7Vd3XkQqp75rb82nx | Prototipo, el de Wilmer (con candado) | App |
| https://claude.ai/artifact/Fdiw4S8Bb7A8jd4fkR4bqe | «Tu turno en Homecoming», preguntas de la app | App |
| `beta-prueba` en Netlify | La app de prueba | App |

Lista completa de enlaces: la memoria de cada rama. No comprobado: si un comentario «para Claude» en una página de un chat archivado le llega a algún chat. Ninguna página de esta lista depende de eso.

## Esperan a Wilmer antes de archivar

| Chat | Qué espera |
|---|---|
| «PRUEBA 500k · nieto (borrable)» · `session_01Xf6dnFjqnDzKCG18uAGw8H` | Su último mensaje: «En el chat «Prueba de esfuerzo xhigh 2», escribe solo /effort y dime qué nivel muestra». Es la prueba de si los chats nuevos corren en xhigh. |
| «Prueba de esfuerzo xhigh 2 · variable · 12 oct» · `session_01SVQvnjqbRCqLeoTDTsFCVQ` | Es donde se escribe ese `/effort`. |
| «Análisis de stocks WDAY» · `session_01WavBqnKfpjFNJYJx2uXqci` | Wilmer dijo «archivarlos». El sistema de permisos frenó el archivo; no lo reintento sin que Wilmer lo diga. Lo puede archivar él desde la app. |

## Archivados el 12 oct por Tablero (con el sí de Wilmer)
- «Homecoming · viejo · app 26 set–12 oct (cerrado)» (se llamaba «Homecoming»). Pase: `docs/handoff/2026-10-12-app.md` de la rama de la app. Los informes a medias de v7.60b ya se habían perdido en su contenedor antes de archivar (lo dice su pase).
- «Homecoming · viejo · diseño 5–10 oct (cerrado)» (se llamaba «Investigación pagos que se anotan solos, idiomas e interfaz»).
- «Homecoming · viejo · diseño 10–12 oct (cerrado)». Subió la maqueta P (a8a9dfc); Diseño la publicó (ec4fcc2).
- «Arreglar la descarga del CSV en presupuestocheck». Su cambio está en la app (792bd49 = 9ffc3a4 de `claude/keen-newton-oi0v5e`).
- «Monitor de tokens con handoff automático». Armó el pase automático (hook `Stop`, desde 23effde en la rama de diseño). El latido de tokens es de antes (11 oct).
- «Prueba de esfuerzo xhigh · 12 oct» y «Prueba del pase · … xhigh · 12 oct» (rama de la prueba del pase; no se une).
- «Cloud vs local usage y procesadores» (no era de Homecoming).
- «PRUEBA tablero · enlace y archivar (borrable)»: la prueba de los enlaces de arriba.

Archivar se puede deshacer (`unarchive_session`). La conversación queda para leer. La herramienta dice que libera el contenedor: lo que no esté en git se puede perder. Todos estos ya estaban desconectados, salvo la prueba de enlaces.

Ya archivados antes: «PRUEBA 500k · pase real», «PRUEBA latido · nieto» y «PRUEBA latido · pase automático» (rama `claude/latido-pase-prueba`), «Investigación finerd.ai…» (5 oct), «Deudas en colones y dólares» (idea en `docs/propuestas/2026-10-02-colones-dolares.md`), «Múltiples conversaciones por proyecto».

## Orden (decidido por Wilmer el 12 oct)
- **Títulos:**
  - Abiertos: «Homecoming · App», «Homecoming · Diseño», «Homecoming · Tablero (empezá aquí)».
  - Cada noche: «Homecoming · Tablero · noche DD mmm». La noche nueva archiva la de la noche anterior. Wilmer: «que se cierre cuando el otro se genere, así me da chance de verlo».
  - Al cerrar un chat: «Homecoming · viejo · <carril> <fechas> (cerrado)», y se archiva.
- **Etiquetas** (solo para Claude): `homecoming`; `hc-activo` o `hc-viejo`; la noche, `tablero-noche`; pruebas, `prueba`.

## Choques (12 oct)
- **La v7.61 tiene cuatro definiciones distintas:**
  - Spec de la app, «Orden de construcción»: «v7.61 · No perder datos» (U3 y U1).
  - Memoria y pase de la app: Tu plan opción 1, fecha quieta y empate.
  - Plan de Diseño (`docs/investigacion/2026-10-12/plan-maquetas-a-app.md`): U3, U1, P5 y P6.
  - Libro, PM14: Tu plan opción 1 en la v7.61.

  La sincronización del 12 oct le pidió a Diseño corregir su plan, y el plan no cambió todavía. La numeración la manda App.
- **Dos páginas de preguntas** («Tu turno» de App y las de Diseño). Hoy no se pisan: la tanda 1 de «Tu turno» es la prueba de guardado y las reglas de los montos de v7.60, que no están en el libro. El riesgo es que una pregunta salga en las dos. El carril «Espera a Wilmer» del tablero señala las dos.
