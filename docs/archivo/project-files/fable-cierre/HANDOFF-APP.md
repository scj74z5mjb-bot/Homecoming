# Handoff para App · cierre de la beta (v7.113)

Lunes 9 nov 2026, 8:25 p. m. en Costa Rica (02:25Z del 10 nov). Wil paró este hilo a las 8:23 p. m. («ok dele entonces mate ese fable que corre», cmsg_0133ZathTTJuAGqCPyYETvPGVc1BwXPkXAKoNyUC6RJCoD). La v7.113 la construye App con Opus. Este hilo no escribió nada en el repo y no dejó nada corriendo.

Fuente de todo: `/mnt/project-files/fable-cierre/decisiones.md` (sexta versión; una decisión y una razón por fila). Informes por tema en `analisis/` y `verificacion/`; donde difieren vale `verificacion/`.

Base: `beta-prueba` 86723f82 (v7.112). Tablero 67109d66, 24 filas abiertas. Volvé a correr `git ls-remote` antes de empezar.

## 1. Lo que Wil decidió (tarjetas, lunes 8:20 p. m.)

| Tema | Respuesta | Qué pide |
|---|---|---|
| «¿Ya pagaste?» (P006) y color de cada deuda (P007) | Las dos después de la beta | No entran. Tablero las pasa a «después». |
| Cajita «Esta quincena» (P118) | **L**: del 16 al fin de mes muestra «Lo que te queda». Del 1 al 15 no cambia. Sin texto nuevo. | Spec primero: 6an.3, 6an.4 puntos 1 y 3, 6an.5 punto 2. Wil aceptó que la cajita ya no calza con su hoja. |
| «Cuánto del camino llevás» (K063) | Hacia abajo, como cada deuda. «100%» solo con todo pagado. | Un solo `wayPct()` para Progreso, su hoja y la cajita de Hoy (hoy hay tres redondeos: `hoyFirst`, Progreso, `shWay`). |
| Meses que faltan | Meses de calendario en todo (21, no 22) | Cambia la regla F2 del 14 oct (spec l.1276 y l.1294). Inventario de todas las pantallas que cuentan meses, incluidos `wz4_why_*` y ¿Y si…?. |

Las tres con cifras llevan la garantía: referencia escrita por otro modelo, prueba que puede fallar y Revisión en xhigh. Casos mínimos de cada una en `decisiones.md` (filas P118, «K063 · Cuánto del camino llevás» y la sección 2).

## 2. Lo que este hilo decidió sin Wil (falta hacerlo todo)

- K001, K017, K025: ya las decidió Wil; cerrar con prueba. K017 ya tiene pruebas (`pruebas/v766/t66-sug.py`, `pruebas/v770/t70-c04.py`).
- P045: la hoja de un gasto anotado («Súper», PRO) vuelve a monto grande y fecha, sin cajita. Spec 6ba.3 fila 7, 6ba.8 y 6ba.9 c primero; `v7101test.py` l.779–786 cambia con el spec. Wil fue avisado.
- K069: borrar código muerto en dos commits, con prueba de «todo igual».
- K070: buscar la causa del marco corrido 2,98 px. No cambiar la prueba.
- K040: la cuenta queda y recibe una prueba. El rótulo es de Wil (tanda 3).
- Sitio: sacar `presupuesto.html` de lo publicado; `noindex` y dos cabeceras en `beta-prueba`.
- **Función `sync.mjs`: NO construir antes del miércoles 11.** Sacarla de lo publicado cambia una línea de U1 (Wilmer, 6 oct, spec l.1519). Wil fue avisado y puede decir que no.
- P112 (frases de Wil a la narrativa), P047 (cierra de última), P124 y P059 (revisiones del jueves y viernes).

## 3. Tandas pendientes para Wil (máx. 4 por tanda, con fotos, letra dentro de la foto)

Nadie las armó todavía. Antes de preguntar, buscar en el spec y en el tablero si Wil ya decidió.

- **Tanda 2 (martes 10):** «Este mes bajaste {n} h» (P005: lugar, regla e inglés; NO está aprobada por Wil ni construida) · límite de monto (K067) · semana de lunes a domingo · frase del último mes (con calendario saldría «unos 0 meses» en Deudas y «en 0 meses» en el paso 5: es texto nuevo).
- **Tanda 3 (martes 10):** frase corta de `yv_paid_grace` (K023) · «¿Es otro pago?» solo si faltan 2 meses o más (K004) · montos raros y «No entendí ese monto.» (P038) · rótulo «Pagadas este mes» (K040).
- **Tanda 4 (miércoles 11, temprano):** textos legales · las cuatro hojas (P104) · VIVA-17, releída contra la v7.112 · la encuesta (P119).
- **Tanda 5 (miércoles 11):** enlace de las personas y `BETA=false` (K062) · fecha de la beta · aviso si no se pudo guardar.

Lo que pida código y llegue después de construir la v7.113 va en una v7.114 y el cierre pasa a la otra semana.

## 4. Qué falta y en qué orden

1. Spec de la v7.113 (sección 1 y 2 de este archivo). 2. Pruebas nuevas, escritas por otro modelo. 3. Código. 4. Revisión de la matemática, lista completa «X de Y», revisión de entrega. 5. Subir a `beta-prueba`. 6. Jueves 12: commit congelado y revisión adversarial grande, en una pasada. 7. Viernes 13: «beta lista» y el otro modelo de Wil. 8. Sábado 14: ensayo de Wil. 9. Domingo 15: «listo» de Wil y PR a `main`.

## 5. Avisos

- Uso (captura de Wil, lunes 8:21 p. m.): 47 % usado de Fable y 27 % de todos los modelos, a 13 horas del reinicio. Fable solo para la revisión antes de subir.
- Wil ya probó la v7.112 en su iPhone, el teclado (P107, cerrada) y «Contanos» por WhatsApp. No pedirle nada de eso.
- No comprobado por este hilo: Safari, modo noche, inglés leído por una persona, Netlify real. Los números de L salen de una cuenta, no de la app construida.
- Los borradores de reglas por tema no se llegaron a escribir: la corrida se paró al minuto. `v7113/` está vacía.
