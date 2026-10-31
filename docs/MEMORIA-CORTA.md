# Memoria corta de Homecoming · chat de la app (la carga el hook en cada sesión; tope del hook: 10,000 caracteres)

**Antes de hacer nada:** leé enteros, con Read, `docs/ESTADO.md` y el handoff más nuevo de `docs/handoff/` (hoy `2026-10-29-app.md` y `2026-10-29-app-progreso.md`). El spec (`docs/HOMECOMING-v7-SPEC.md`) es la fuente de verdad. El libro de decisiones lo lleva el chat de diseño: `git show origin/claude/investigacion-finerd:docs/DECISIONES.md`. La bitácora (`docs/BITACORA.md`) solo cuando haga falta historia. El resumen de un compactado no reemplaza esos archivos.

## Tres chats, tres ramas (Wilmer, 10 y 12 oct)
- **App** (código, spec, versiones, Netlify): esta rama, `claude/dreamy-faraday-wt46rh`.
- **Diseño e investigación** (maquetas, páginas de decisión, libro): `claude/investigacion-finerd`.
- **Tablero** (coordinación, mapa, kanban, alcance de la beta): `claude/tablero`. Los tres se hablan por `docs/avisos.md` de cada rama.
- Ninguno escribe en la rama del otro. Leer su memoria: `git fetch origin claude/investigacion-finerd` y `git show origin/claude/investigacion-finerd:docs/MEMORIA-CORTA.md`.

## Dónde estamos (31 oct, 19:55Z)
- **beta-prueba = v7.85** (6cbda6bc = proto/v785 @ ecbaa71a; caché homecoming-v7.85). Lo siguiente sale de `proto/v785`. Traspaso: `/mnt/project-files/app/handoff-2026-10-31-app.md`. Lo de abajo (29 oct) es historia.

## Dónde estábamos (29 oct, 15:40Z)
- **beta-prueba = v7.80.1** (unión ce42b63d de `proto/v780-wip`; md5 del index d6ce1998; caché `homecoming-v7.80.1`). Trae el presupuesto del PRO por cajitas de grupos (spec 6u). Antes: v7.80 (f57a8929) y v7.70.4 (abdafe3). Wilmer no la comprobó en su iPhone.
- **Código:** `proto/v780` = `origin/proto/v780-wip`. Lo siguiente sale de ahí. La prueba independiente es `pruebas/v780test.py` (rama `proto/v780-pruebas`).
- **Handoff:** `docs/handoff/2026-10-29-app.md` (v7.80.1) y `docs/handoff/2026-10-29-app-progreso.md` (teclado, hoja que se cierra, «Pegar lo del banco», Progreso).
- **Cambio de rumbo (Wilmer, 29 oct 15:27Z y 15:30Z):** las hojas largas pasan a pantallas completas con Atrás, y hay un tour al prender el PRO. Diseño audita la navegación de toda la app. App no construye nada de eso hasta que llegue su propuesta.
- **Esperan a Wilmer:**
  - la tanda de Progreso (`docs/investigacion/2026-10-29/progreso/tanda.md`, recomendadas 1A 2A 3A 4A);
  - la tarjeta A/B del total sobre el teclado (recomendada A);
  - si tenía algo copiado en el video de «Pegar lo del banco».
- **Abierto (de la v7.80.1):** 6u.7, la quincena con el alquiler el 30; observaciones O2, O3 y H4 del revisor. Del 28 oct siguen: la fila de ₡1 con céntimos, el último mes del plan sin ✓ y el inglés de 6t.4 y 6t.6.
- **Project «Homecoming»:** el hilo de App es «Rediseñar la página de Progreso» (desde el 29 oct, 15:18Z). Los viejos, «Llevar la App a la beta» y «Cerrar la v7.60», quedan solo para leer.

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
