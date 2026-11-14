# Beta v8: qué falta, por área (14 nov, 07:45Z)

**Vieja (07:45Z).** La versión al día es `docs/tablero/2026-11-14-mapa-alcance.md` (16:30Z): desde esta hoja se construyeron las filas 33 (prueba ysi.cjs), 35, los íconos, términos y privacidad, la encuesta, y los arreglos H1, H2, S1 a S3.

Sacado de la fuente: `PASE-V8.md` (filas 1 a 33, 07:27Z), el git de las ramas `claude/project-thread-lni42k` (constructor 1), `claude/v8-paralelo` (constructor 2), `proto/v7116` y `beta-prueba`, las tarjetas del hilo v8 y `docs/PENDIENTES.md`. No tiene fecha.

«Probada» = la prueba propia del área pasó en verde, según el mensaje del commit. No encontré una corrida completa «X de Y» de la v8 entera, ni revisión de la matemática en xhigh de la v8, ni nada comprobado en iPhone o Safari (PASE §8).

## La v8 por área

| Área | Votada | Construida | Probada | Espera de Wil |
|---|---|---|---|---|
| Vidrio en toda la app (PASE 1–14, 19–21, 23, 26) | sí | sí (constructor 1, 12–13 nov) | pruebas por fila | ver la v8 armada |
| Bienvenida: preguntas, sin reloj, «Objetos flotando», «Tus horas» en dos páginas (15, 16, 28, 29) | sí | sí (992b5a2e, e2b25965) | flotando.cjs; tushoras.cjs 28 de 28 | verla junto con P132; P133: cómo se abre |
| Logo con pellizco (30, P137) | sí | sí (3a2c677b) | logo.cjs 18 de 18 | verlo en la v8; la fila ICONO-B no está en la rama de Diseño |
| Armá tu plan (17) | sí | sí (6aadc6db) | sí | la frase «Podés cambiar todo esto en Deudas.» (texto nuevo, va en la tanda) |
| «Anotar» en la barra (24, 25) | sí | sí (aecfd9a3) | anotar.cjs | nada |
| Íconos planos (27) | sí, lugar por lugar (08:36–08:38Z) | solo en la bienvenida; el resto lo construye el constructor 1 | — | nada |
| Deudas «El camino a casa» (31) | sí | sí (f0d59549, ed24f82d) | camino.cjs | «Falta medir casos raros» del orden |
| Cuotas en el camino (32) | sí | sí (ea158543) | cuotaspagado.cjs 228 de 228 | nada |
| «¿Y si…?» «Deslizar y ver» + tope (33) | sí (07:05Z y 07:25Z) | sí, constructor 2 (76d35dd0, antes del voto del tope) | no encontré prueba propia todavía | nada; la escala del salto no la votó |
| Tu plata «Barritas con porcentaje» | sí, con sus reglas (07:01–07:42Z) | no | prueba de la maqueta en verde; se repite con los votos | el inglés de «<1 %» y «36 %» |
| Revisar mi plan paso a paso | sí, «El plan primero» (07:39Z) | no (fila 34 cuando pase la 2.ª revisión) | maqueta: 32 reglas en verde | nada |
| Hoy (reacomodo) | no | solo Vidrio | — | tanda con dos propuestas (agente corriendo) |
| Progreso (reacomodo) | no | solo Vidrio | — | misma tanda |
| Ajustes | en grupos sí (22); reacomodo no | grupos sí | sí | misma tanda |
| Recorrido de la v8 | no | no (es el de la 7.114) | — | misma tanda; regla: intereses sí, ahorro no |
| Lo básico «Te quedan ₡X de ₡Y» | sí (07:25Z) | no encontré commit | — | nada |

Además, sin voto (PASE §7): «Ya pagué» y la hoja de una deuda sin medir en 9 anchos; unas 50 hojas, respaldo, logros, álbum, confirmaciones; dos arreglos de Tu plata a 320 px que Wil no ha visto.

Dos constructores tocan el mismo `index.html` en dos ramas: falta decidir quién une y cuándo.

La v8 está armada sobre la v7.114: no trae los arreglos de la v7.115 ni de la v7.116, (Revisión, 07:35Z). Los pasa App: empieza cuando suba la v7.116, en la rama `claude/v8-port-v7116`, con un plan antes (directora, 07:38Z). Con `proto/v7116` choca en 9 archivos (comprobado con git merge-tree).

## v7.116 (`proto/v7116`, 53 commits sobre beta-prueba; no subida)

Tiene commits de K040, K096, K098, K099, P038 (11), P130, K102/N4 (6by) y K064/K100 (6bv). No encontré commits que nombren K097 ni K101. Falta la corrida completa «X de Y», la revisión y subir.

## Lo que espera de Wil (sin contar la tanda que viene)

1. Probar en el teléfono K086, K087, K090 y K095 (v7.115 en beta-prueba).
2. El «toca pagar» de cuotas ya pagadas: votado «Arreglar los dos lugares» (K103, v7.116).
3. Ver P132 (letra del logo), P134 y P137 en la v8.
4. P119: la encuesta ya está aprobada (08:03–08:05Z); falta construirla en la v8.
5. P139: si los términos van antes de la beta.
6. Cierre: P010 (su ensayo), P059 (ronda adversarial, «cuando todo esté»), P124 (K082).
