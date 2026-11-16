# Estado del mapa hacia la beta · 13 oct 2026, 1:30 p. m. (hora de Costa Rica)

Lo armó el hilo de Tablero. Fuentes: `.scratch/rediseno-a-beta/` y `docs/tablero/alcance-beta.md` (rama `claude/tablero`, commit `3404f27`), App `4f3662d` y Diseño `8856d2d` (memoria corta, ESTADO, handoff, avisos, spec «Orden de construcción», libro de decisiones) y el kanban leído a las 12:30 p. m. No leí el código de la app: lo «hecho» sale de lo que dicen los chats.

## Los 29 pasos

**Hechos (6):** 01 orden de versiones · 03 «¿Ya pagaste?» (A, el día que te pagan) · 10 quién revisa el inglés (Marco) · 12 O10 (A en las cinco; F3 pasó al 11) · 14 PRO, página de opciones (todo contestado) · 28 la O en su enlace (la decisión; publicarla sigue pendiente de Diseño).

**En curso (4):**
- 04 lo que dejaron abierto los cierres: App. La v7.60 subió hoy a `beta-prueba` y la viste. Falta la tarjeta nueva de p13 («Faltan de anotar») y tu nota de p10.
- 15 PRO, maqueta Q: Diseño. Armada y revisada; tanda 1 contestada. Faltan la tanda 2 y publicarla.
- 09 formato de los montos: solo hay tu «los números siempre con comas». Falta cerrarlo.
- 11 textos e ingreso: PM6 C18 contestada; C19 (F3), PM9, PM10, PM12 y PM13 abiertas.

**Sin empezar (19):**
- Esperan algo tuyo: 05 textos del rediseño al spec · 06 X2 y X4 (dos pruebas en tu iPhone) · 13 el barbero · 16 pruebas de Atajos · 17 las 6 preguntas de la casa · 18 generar la casa (depende de 17) · 19 ventana y balanza · 20 los 4 stickers · 23 términos del BCCR · 24 «Lo que me preguntaste» · 25 aprobar los textos · 29 el sello «PRO» (si «lo de gpt» que dijiste hoy es el sello, es este).
- Son de Diseño: 07 maquetas de Hoy y Ajustes · 08 avisos de Hoy y ahorro en ₡0 (depende de 07) · 27 pantallas sin maqueta · 21 y 22 dólares (flexibles).
- Sin dueño: 02 la fecha (la cuenta que debe hacer App) · 26 el ensayo (depende de 02 y 25).

## Qué frena cada versión

Según la columna «Necesita» del orden de versiones de App (spec, «Orden de construcción»), con lo que ya se contestó:

| Versión | Qué entra | Espera |
|---|---|---|
| v7.61 | Tu plan opción 1, fecha quieta, empate (matemática) | Nada tuyo. Subir el esfuerzo a xhigh para su revisión. |
| v7.62 | No perder datos (U3, U1) | X2 y X4, tuyos |
| v7.63 | Piel | Textos del rediseño (05) y formato de montos (09) |
| v7.64 | Pantallas | Maquetas de Hoy y Ajustes (07, 08, sin empezar), pantallas sin maqueta (27), W41, W10 y W11 |
| v7.65 | Textos | PM6 C19, PM10, PM12, PM13 y T10 |
| v7.66 | Tu mes, «Por día» | Nada pendiente de preguntas (H1 y O10 contestadas). Falta el texto de «Por día» y el ₡1,376 de la tanda 2 de la Q |
| v7.67 | Ingreso sin día fijo (U5) | El barbero (13) y PM9 |
| v7.68 | «¿Ya pagaste?» | Spec (App). Contestada. |
| v7.69 | Horas (U6) | Nada |
| v7.70 | PRO (matemática) | Q terminada. El sello no frena (hay caja punteada). Xhigh. |
| v7.72 | Bienvenida viva | Las 6 preguntas de la casa (17), después generar la casa (18) |
| v7.73 | Dólares (flexible) | 21, 22, 23 y el formato de montos |
| v7.74 | Lista para la beta (U4) | Todo lo anterior, el inglés con Marco y el ensayo |

## Ritmo, con lo que hay en git

- v7.57 salió el 6 oct, v7.58 el 7 y v7.59 el 8; la v7.60 se construyó el 8 y se subió el 13, con cuatro días parados por el límite de uso (paso 02, citando git).
- Quedan 13 versiones (v7.61 a v7.74, sin la v7.71, que existe solo si el PRO se parte). Hasta el 31 hay 18 días; el ensayo, el inglés y los arreglos de última piden unos días al final.
- Anotado el 13 oct: tu límite semanal sigue en aviso hasta el lunes 19 oct, 7:00 a. m. No lo comprobé hoy.
- Créditos de Netlify: las fuentes se contradicen (paso 02). No los comprobé.
- Nadie midió el tamaño de cada versión contra el código. App lo dijo en su orden de versiones: «Con eso, la meta blanda del 31 oct es difícil. Esto no es una estimación».

## Kanban

- Diseño tiene 10 tarjetas con tu respuesta que siguen en «Te toca». El libro ya las tiene contestadas. App tiene `app-p12-subir-v760` en «construcción» con la v7.60 ya subida. Cada chat toca solo sus tarjetas: el aviso T038 se lo pide a cada uno. Tablero no las tocó.
