---
name: v8-ronda9-anillo
description: Ronda 9 del rediseño v8 (12 nov 2026): colores del anillo sobre las hojas oscuras de «Vidrio» de día, y el arreglo del monto del centro que se montaba sobre el aro de 360 a 402 px
metadata:
  type: project
  modified: 2026-11-12T16:24:39.967Z
---

- Viene de [[v8-ronda8-fondo-hoja]]: de día la hoja oscura usa los `--ring-N` de día (oscuros) y los puntos de las filas no pasan 3:1.
- Armó Fable (no el agente de Opus), en `/mnt/project-files/diseno/v8-piloto/`: `vidrio-anillo.css` (`<html data-anillo="colores-de-noche">`: dentro de `#sheet`, de día, los 12 `--ring-N` con su valor de noche de la 7.114; sin colores nuevos), `prueba9.js` (hecha desde `prueba8.js`), `falla9.css`, `medir9.js`, `tmp9/`, `ronda9/capturas/anillo-*`, `ronda9/datos/`. Contraste con `python3 contraste8.py tmp9`.
- Medido, de día, 12 colores contra el fondo más claro: puntos de fila 2,15–2,56 como están (0 de 12 pasan), 3,73–4,22 con los claros (12 de 12); pedazos del anillo 2,73–3,25 (8 no pasan) y 4,74–5,37 (pasan los 12). En pantalla, 3 deudas: puntos 2,18–2,81 y 3,77–4,72. De noche igual en las dos.
- Costo: de día la pestaña Deudas (papel crema) sigue con el tono oscuro y la hoja oscura muestra el tono claro de la misma deuda.
- Nombres de las opciones: «Colores como están» y «Colores claros, los de noche». Página lista: `ronda9/anillo-hoja-vidrio.html` (`anillo.json`, `ronda7/pagina.py`).
- DEFECTO DE LA RONDA 7 hallado al medir: el monto del centro (28 px) se montaba 5 px sobre el aro a 360 px de ancho, 2 px libres a 375, 10 a 390 (la ronda 7 solo midió 440 y 320). Arreglo en `vidrio-anillo-monto.css`: `clamp(17px, (100vw − 246px) / 5,6, 28px)` desde 360; quedan 14–18 px libres de 360 a 414 y 28 a 440. Vale para 11 caracteres; AL CONSTRUIR el tamaño debe salir del ancho real del texto.
- Sin comprobar: otras hojas oscuras que pintan `--ring-N` («Color de {deuda}», barra de una deuda). Toca P126 (colores del anillo, hilo de App): la regla es qué tono de cada color va sobre fondo oscuro, no cuáles colores.
- DECIDIDO por Wil (tarjeta, 12 nov 18:14:08Z): **«Colores claros, los de noche»** en las hojas oscuras. Página https://claude.ai/artifact/E4zPrDiazRUnDCeFfzVssr. Avisado a la directora.
- Revisó revisor-entrega con otro modelo: números iguales. PARA CONSTRUIR: al pasar de la hoja a una deuda, la copia de la hoja de abajo (`scrCopy('under')`, shadow root) vuelve al tono oscuro porque el selector no entra ahí; hay que poner los tokens también en la copia.
- El arreglo del monto de Fable (`vidrio-anillo-monto.css`) no alcanzó y se reemplazó: ver [[v8-ronda10-centro-anillo]].
- No comprobado en iPhone ni en Safari.

**Why:** evita rehacer la ronda y repetir el defecto del monto.
**How to apply:** una decisión a la vez ([[v8-plan-pantallas]]); después de esta va la hoja del total ([[v8-ronda10-centro-anillo]]).
