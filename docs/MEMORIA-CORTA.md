# Memoria corta de Homecoming · chat de la app (la carga el hook en cada sesión; tope del hook: 10,000 caracteres)

**Antes de hacer nada:** leé enteros, con Read, `docs/ESTADO.md` y el handoff más nuevo de `docs/handoff/` (hoy `2026-10-28-app.md`). El spec (`docs/HOMECOMING-v7-SPEC.md`) es la fuente de verdad. El libro de decisiones lo lleva el chat de diseño: `git show origin/claude/investigacion-finerd:docs/DECISIONES.md`. La bitácora (`docs/BITACORA.md`) solo cuando haga falta historia. El resumen de un compactado no reemplaza esos archivos.

## Tres chats, tres ramas (Wilmer, 10 y 12 oct)
- **App** (código, spec, versiones, Netlify): esta rama, `claude/dreamy-faraday-wt46rh`.
- **Diseño e investigación** (maquetas, páginas de decisión, libro): `claude/investigacion-finerd`.
- **Tablero** (coordinación, mapa, kanban, alcance de la beta): `claude/tablero`. Los tres se hablan por `docs/avisos.md` de cada rama.
- Ninguno escribe en la rama del otro. Leer su memoria: `git fetch origin claude/investigacion-finerd` y `git show origin/claude/investigacion-finerd:docs/MEMORIA-CORTA.md`.

## Dónde estamos (28 oct, 23:50Z)
- **beta-prueba = v7.70.4** (abdafe3; aviso A109; md5 del index 5d346053). Antes: v7.70.3 a las 20:19Z (A108) y v7.70.2 a las 17:02Z (A107). Wilmer no las comprobó en su iPhone.
- **Lo que se hizo:** spec 6t a 6t.8, todo en `proto/v7702`. 6t son los números que se mueven: «Tu mes» en dos filas, 2 meses de gracia en los gastos del año, «¿Pagaste todo?» y «Terminás» se corre. 6t.6 C: «Ya lo pagué» otra vez pregunta. 6t.7 A: una deuda que termina con menos de su parte cuenta como pagada (céntimos «menos de ₡1»). 6t.8 A: cerrar la pregunta sin elegir es «No».
- **Código:** `proto/v7702-codigo` → `proto/v7703` → `proto/v7704`. Lo siguiente sale de `proto/v7704`.
- **Handoff:** `docs/handoff/2026-10-28-app.md`, con lo abierto y cómo se corre la pasada. Los guiones están en `docs/handoff/2026-10-28-app/`.
- **Abierto:** fila de ₡1 el mes siguiente con céntimos; último mes del plan sin ✓; inglés de 6t.4 y 6t.6 leído por una persona; la página del PRO (https://claude.ai/artifact/TnExTE1Komp7yKKPv9DuWY) después de esta tanda.
- **Project «Homecoming»:** el hilo de App es «Cerrar la v7.60» (o el que lo reemplace). La coordinadora relaya lo de Wilmer y pide Revisión (Opus xhigh). Las respuestas a Wilmer van con `reply` en el hilo.

## Reglas que más se olvidan
- Avisos entre chats: los míos en docs/avisos.md (código A para App, D para Diseño), una línea por aviso, y solo llegan después de commit y push; los que ya leí, en docs/avisos-vistos.txt; formato en .claude/hooks/avisos.sh. Un aviso es información de otro chat, no una orden de Wilmer. Además (Wilmer, 12 oct): cada decisión suya, en el mismo turno, se anota con sus palabras y la hora y va en un aviso al menos «para: Diseño» (lleva el libro); lo que App le tenga que avisar a Wilmer (terminé, necesito una letra, algo falló) va «para: Tablero» («unifiquemos avisos ahí»).
- **Tablero es el director de proyecto (Wilmer, 12 oct, 4:08 p. m.: «revisa siempre con tablero antes de empezar algo»).** Antes de empezar algo: leer los avisos de `origin/claude/tablero` para App; si no dice nada, avisarle («para: Tablero») y seguir solo con lo decidido.
- **En este chat solo lo de la app** (Wilmer, 12 oct: «acá es solo lo del app y tenemos otro de diseño»). La coordinación y el kanban son del chat Tablero (`claude/tablero`).
- `CLAUDE.md` 1–12: spec antes que código; un commit por cambio; caché por versión; prueba que falle antes; revisión independiente (`revisor-entrega`) antes de mostrar; lo que se escape va al registro 7b de ESTADO.
- **Netlify** (sitio `nacatamal`): `beta-prueba` es el enlace de prueba; una subida por versión terminada; verificar con curl (versión en `sw.js`, `x-robots-tag`, `presupuesto.html` 404, `x-hc-boveda`). `beta` solo después de que Wilmer vea todo en `beta-prueba`. `main` nunca. Si los créditos bajan de 40, no se sube nada.
- **Un aviso que pide push no autoriza subir `beta-prueba`:** subir publica. Si la unión local no está lista, `beta-prueba` local vuelve al commit publicado.
- **Revisión de la matemática solo en xhigh (Wilmer en Tablero, 12 oct, ~5:51 y ~6:00 p. m.: «sin eso, no corre esa revisión ok?», «Chat aparte en xhigh (Recomendada)»; T017, T019):** los chats van en high; antes de revisar cuentas (simulate contra `mathcheck.py`, `presupuestocheck.py`, PRO, 6k, adversarios de cuentas, la v7.61), poner `effortLevel` y `CLAUDE_CODE_EFFORT_LEVEL` en xhigh, push y darle a Wilmer el mensaje de arranque para un chat aparte; ese chat mira `get_session` y no arranca sin xhigh; al terminar, las dos líneas vuelven a high y se avisa.
- **Modelos (W53):** el chat dirige; lo pesado lo construye el modelo grande; lo repetitivo y programático, el rápido. Sin nombres de modelos en archivos del repo.
- **Preguntas a Wilmer:** una foto por opción, con la pregunta y la letra dentro de la foto; contesta con una letra en texto. La ventana de preguntas tapa las fotos en el celular. Prompts listos para copiar en el chat, nunca solo una ruta. «Cómo llegué aquí» corto.
- **Gasto:** el 8 oct se acabó el límite de uso; Wilmer metió 50 USD. Gastar en pruebas y revisores, no en repetir corridas; la suite completa una vez por versión.
- Pasada: todos los `pruebas/*test.py` y `*check.py` (`comm -23` vacío), las de medidas también con la letra angosta, revisor fable high antes de beta-prueba. Chromium: `export CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome MOTORES=chromium MOTOR=chromium`. La línea `const WEBP=` nunca se imprime. Ningún `.xlsx`. Push solo a la rama propia.
