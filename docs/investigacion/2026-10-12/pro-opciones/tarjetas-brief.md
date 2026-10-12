# Encargo · las preguntas del PRO como tarjetas del kanban (12 oct)

Escrito por la coordinación del chat de diseño. Wilmer, 4:05 p. m. (chat Tablero): «Todo en el kanban (Recomendado)»; Tablero lo confirmó para el PRO (aviso T009) y avisó que el kanban está listo (T014). El rápido construye y el grande revisa (libro MOD).

## 0. Reglas
- Repo `/home/user/Homecoming`, rama `claude/investigacion-finerd`. Scratchpad `SP=/tmp/claude-0/-home-user-Homecoming/21817c03-12c2-5ba5-803a-2edb769f21bb/scratchpad`; trabajá en `SP/tarjetas/`.
- Leé enteros: `git show origin/claude/tablero:docs/tablero/kanban/FORMATO.md` (después de `git fetch origin claude/tablero`), `docs/investigacion/2026-10-12/pro-opciones/NOTAS.md`, `brief.md` de esa carpeta (§2 manda: qué opciones hay y cuál es la recomendada) y las filas P1, PF1 a PF6 de `docs/DECISIONES.md`.
- **Fase 1 (ahora): solo preparar.** No subas fotos, no escribas en la base, no publiques nada. La coordinación revisa y te dice cuándo seguir.
- Ningún `.xlsx`. La línea `const WEBP=` nunca se imprime. Sin nombres de modelos en archivos. Sin commits.

## 1. Qué preparar
Un archivo `docs/investigacion/2026-10-12/pro-opciones/tarjetas.json` con una lista de tarjetas en el formato de `FORMATO.md`:
- `id` y `doc_id` con prefijo `dis-pro-` (por ejemplo `dis-pro-pf1`), `chat: "Diseño"`, `columna: "te-toca"`, `orden` de 20 en adelante (App va primero con 1 y 2).
- Siete tarjetas, en este orden: PF1, PF2c, PF2a, PF2b, PF3, PF4 y PF6. PF6 sin opciones: es «así quedaría», con una nota para comentar (lo decidió Wilmer: «Se llenan solas»).
- Cada una: `titulo` corto; contexto con las palabras de Wilmer de la fila del libro; la pregunta; `opciones` con su letra, una sola `recomendada: true` con su `porque` (la de `brief.md` §2; en PF4 la B, con los altos medidos de NOTAS: P 3,767 · A 2,916 · B 2,725 · C 1,909 px); y lo que es decisión del constructor dicho como suyo (NOTAS §5: los cuatro grupos, «Sin grupo» resta de lo que te queda, «esta semana» de lunes a hoy, la 2b·2 cambiada y no recomendada).
- `fotos`: elegí de `pro-opciones/imagenes/` la captura de día de cada opción (como mucho una por opción) con su `pie`. Dejá `src` como `"PENDIENTE:<nombre-de-archivo>"`: la subida es de la fase 2.
- Los textos nuevos que Wilmer tiene que aprobar (32 claves `pf_`, NOTAS §2) van en una tarjeta aparte al final, `dis-pro-textos`: «¿Aprobás estos textos?» con A (todos), B (todos menos los que anotes) y la lista en el contexto, español e inglés.
- Español de Costa Rica con voseo, frases cortas, sin «Wilmer» (la página le habla de vos).

## 2. Comprobar antes de entregar
- Un guion `SP/tarjetas/validar.py` que lea `tarjetas.json` y falle si: falta `id`, `chat`, `columna` o `titulo`; un `id` no empieza con `dis-`; hay letras repetidas o más de una recomendada; una recomendada no tiene `porque`; un `src` de foto no existe en `imagenes/`; una tarjeta trae una pregunta que no está en `brief.md` §2. Velo fallar con una tarjeta rota a propósito y pasar con la buena.

## 3. Entrega
En tu respuesta, 10 líneas como máximo: cuántas tarjetas, qué fotos eligió cada una, la salida de `validar.py` (y su falla vista) y dudas. **No comprobado en: iPhone, visor de claude.ai.**
