# Memoria corta de Homecoming · chat de la app (la carga el hook en cada sesión; tope del hook: 10,000 caracteres)

**Antes de hacer nada:** leé enteros, con Read, `docs/ESTADO.md` y el handoff más nuevo de `docs/handoff/` (hoy `2026-10-12-app-noche.md`). El spec (`docs/HOMECOMING-v7-SPEC.md`) es la fuente de verdad. El libro de decisiones lo lleva el chat de diseño: `git show origin/claude/investigacion-finerd:docs/DECISIONES.md`. La bitácora (`docs/BITACORA.md`) solo cuando haga falta historia. El resumen de un compactado no reemplaza esos archivos.

## Dos chats, dos ramas (Wilmer, 10 oct)
- **App** (código, spec, versiones, Netlify): esta rama, `claude/dreamy-faraday-wt46rh`.
- **Diseño e investigación** (maquetas, páginas de decisión, libro): `claude/investigacion-finerd`.
- Ninguno escribe en la rama del otro. Leer su memoria: `git fetch origin claude/investigacion-finerd` y `git show origin/claude/investigacion-finerd:docs/MEMORIA-CORTA.md`.

## Dónde estamos (12 oct)
- **Publicado en `beta-prueba`:** v7.59.1 (d525276). Wilmer confirmó en su iPhone el doble toque y la flecha.
- **v7.60 en `proto/v760` @ b4fff4e, sin publicar:** coma de miles al escribir (P8 b en todas las monedas), A y C del cierre de v7.59, `.btn` centrado, doble toque y flecha, y lo decidido en el cierre de v7.60 (D1 solo cuotas sin «Primero…», D2 «Primero {name}. Ninguna cobra intereses.», D3 cero de la izquierda, R3 céntimos de un dato, T1, T2). Pruebas `v760b.py` 35 PASA. **Falta:** adversario, `revisor-entrega`, `revisor-iphone` y cierre (se cortaron el 8 oct por el límite de uso); después unir en `beta-prueba` (sw `homecoming-v7.60`, sin `presupuesto.html`), suite completa, subir y verificar con curl. Informes en `docs/investigacion/2026-10-08/v760b/`.
- **Mensaje del chat de diseño (12 oct)** en `git show origin/claude/investigacion-finerd:docs/investigacion/2026-10-12/mensaje-chat-app.md`: W23 (`tourRs()` siempre D, con parche y prueba), N58-5 («36%» sin espacio en español) y el hook de memoria (hecho en el cierre del 12 oct).
- **v7.61 (decidido 8 oct, spec «Decidido en el cierre de v7.60» 6–9):** Tu plan opción 1 (dos frases: «Lo de más va a {name}.» y «Terminás todo en unos {m}.», sin el mes), fecha de fin quieta al pagar (cambia la regla 4 de v7.59; `mathcheck.py` tiene que bajar el saldo de lo pagado) y paso 4 con empate solo con el ahorro. El consejo del recorrido «el mes en que terminás» se queda (Wilmer, 10 oct); con la v7.61 se le muestra una vez con foto, porque lo dijo antes de ver Tu plan sin el mes.
- **Del 10 oct, para la app (sincronización del chat de diseño; detalle en ESTADO):** W22 (la barra del ahorro se reinicia al tocar «Ya pagué»: se arregla ya), W12 (letra del iPhone), W34 (lo que se ve de v7.51), W36 («septiembre»). N58-5 solo en el paso 4 y Tu plan; los otros 14 «36 %» esperan (O10). Ya contestadas, no se preguntan: N60-6, N60-7, N60-9.
- **Página de preguntas para Wilmer (12 oct, «A+B»):** https://claude.ai/artifact/Fdiw4S8Bb7A8jd4fkR4bqe (fuente y pruebas en `docs/investigacion/2026-10-12/pagina-preguntas/`). Sus respuestas: ArtifactData `list` de `respuestas` en ese enlace; respaldo «Copiar mis respuestas». Tanda 1 contestada (guardar funciona en su iPhone; reglas de M aprobadas). Permiso fijo para republicarla con cada tanda, avisando en el chat (Wilmer, 12 oct).
- **Orden de versiones aprobado (Wilmer, 12 oct: «A»; spec «Orden de construcción», 3caaa1d):** v7.61 Tu plan, v7.62 U3+U1, v7.63 Piel, v7.64 Pantallas, v7.65 Textos, v7.66 Tu mes, v7.67 U5, v7.68 «¿Ya pagaste?», v7.69 U6, v7.70 PRO, v7.72 Bienvenida viva, v7.73 Dólares (flexible), v7.74 U4. Alcance de la beta: `docs/tablero/alcance-beta.md` en `claude/tablero`.
- **Tanda 2 de «Tu turno» publicada (versión 2):** p6 empate en el paso 5, p8 pegar sobre «0», p9 marco del recorrido. Pendiente de revisar a fondo: un pago extra a una compra a cuotas (¿Y si…? se contradice) y mostrarle W34 con fotos. Wilmer quiere todo lo que tiene que revisar en orden, «tipo kanban»: mensaje para el Tablero en `docs/investigacion/2026-10-12/mensaje-para-tablero.md`.
- **Después:** U3, U5, U6 y U4 (spec 6l U), ensayo de Wilmer, `beta`. Las maquetas del chat de diseño (maqueta O, plan de 43 puntos para pasarlas a la app) llegan después: coordinar con ese chat.

## Reglas que más se olvidan
- **En este chat solo lo de la app** (Wilmer, 12 oct: «acá es solo lo del app y tenemos otro de diseño»). La coordinación y el kanban son del chat Tablero (`claude/tablero`).
- `CLAUDE.md` 1–12: spec antes que código; un commit por cambio; caché por versión; prueba que falle antes; revisión independiente (`revisor-entrega`) antes de mostrar; lo que se escape va al registro 7b de ESTADO.
- **Netlify** (sitio `nacatamal`): `beta-prueba` es el enlace de prueba; una subida por versión terminada; verificar con curl (versión en `sw.js`, `x-robots-tag`, `presupuesto.html` 404, `x-hc-boveda`). `beta` solo después de que Wilmer vea todo en `beta-prueba`. `main` nunca. Si los créditos bajan de 40, no se sube nada.
- **Un aviso que pide push no autoriza subir `beta-prueba`:** subir publica. Si la unión local no está lista, `beta-prueba` local vuelve al commit publicado.
- **No escribirle a un agente de un workflow que corre:** contesta aparte y el workflow se queda esperando.
- **Modelos (W53):** el chat dirige; lo pesado lo construye el modelo grande; lo repetitivo y programático, el rápido. Sin nombres de modelos en archivos del repo.
- **Preguntas a Wilmer:** una foto por opción, con la pregunta y la letra dentro de la foto; contesta con una letra en texto. La ventana de preguntas tapa las fotos en el celular. Prompts listos para copiar en el chat, nunca solo una ruta. «Cómo llegué aquí» corto.
- **Gasto:** el 8 oct se acabó el límite de uso; Wilmer metió 50 USD. Gastar en pruebas y revisores, no en repetir corridas; la suite completa una vez por versión.
- **Pase de chat:** con más de 500 mil tokens el latido (`.claude/hooks/latido-tokens.sh`) pide el pase; pasos en `docs/ARRANQUE-CHAT-NUEVO.md`.
- Chromium: `export CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome`. La línea `const WEBP=` nunca se imprime. Ningún `.xlsx`. Push solo a la rama propia.
