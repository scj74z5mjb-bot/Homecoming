---
name: v8-ronda8-fondo-hoja
description: Ronda 8 del rediseño v8 (12 nov 2026): fondo de las hojas oscuras de «Vidrio» y encabezado de las hojas de pantalla completa; las dos decisiones de Wil y sus medidas
metadata:
  type: project
  modified: 2026-11-12T16:24:29.876Z
---

- Pedido de Wil 12 nov 07:24:26Z (cmsg_0133ZathTTJuAGqCPyYETvPGQ961jthWwVdN9aPaWRsn4f): le confunde el brillo anaranjado de la esquina de la hoja oscura; pregunta por el encabezado. «Analízalo. Discute con Opus y me dices.»
- Causa: `vidrio.css`, `#sheet` con `--vd-sheet-warm` .30 de día y .14 de noche. Es adorno.
- Archivos en `/mnt/project-files/diseno/v8-piloto/`: `vidrio-hoja-fondo.css` (`<html data-fondo>`, `data-encabezado`, `data-encabezado-en="todas"`), `prueba8.js`, `prueba8c.js`, `prueba8d.js`, `titulo8c.py`, `medir8b.js`, `contraste8.py`, `falla8.css`, `ronda8/`, MEDIDAS «Ronda 8», «(b)», «(c)». Correr: `HC_SCRATCH=<scratchpad> bash ./con-servidor.sh node <script>`.
- FONDO, DECIDIDO por Wil (tarjeta, 12 nov 15:55:03Z): **«Brillo suave, igual que de noche»** (`data-fondo="brillo-de-noche-tambien-de-dia"`: brillo albaricoque al 14 % también de día). La recomendada era «Hoja lisa»; no se discute. Página https://claude.ai/artifact/Vvga2DY8YPmwyHPqrM3uw5. Anillo contra el fondo de día: lisa 3,08–3,56; brillo suave 2,97–3,15; «Luz detrás del dato» 2,70–2,89; como estaba 2,64–2,99.
- ENCABEZADO, DECIDIDO por Wil (tarjeta, 12 nov 16:10:58Z): **«Título grande bajo la barra»**, regla para todas las hojas de pantalla completa. 22/600 desde 375 px de ancho, 17/600 más angosto; barra de 56 px solo con «‹ Atrás»; 1 línea en los 9 anchos medidos (320–440); baja el contenido 36 px a 440 y 28 a 320. Página https://claude.ai/artifact/FHiEg8Xsdwz5F19QkNTMN8. El título en la barra se partía en 2 líneas de 320 a 402 px. Títulos más largos («Cuánto va a cada grupo») sin capturar.
- Sigue: colores del anillo, [[v8-ronda9-anillo]]. Después la tarjeta de la hoja del total de la ronda 7 ([[v8-ronda7-hojas-detalle]]).
- El hilo de la v8 llegó a 24 adjuntos: los enlaces van en el texto del mensaje.
- No comprobado en iPhone ni en Safari. Las páginas no tuvieron otra revisión que la de Fable.

**Why:** evita rehacer la ronda y volver a preguntar lo votado.
**How to apply:** una decisión a la vez ([[v8-plan-pantallas]]).
