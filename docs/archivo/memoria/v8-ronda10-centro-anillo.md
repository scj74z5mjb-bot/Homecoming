---
name: v8-ronda10-centro-anillo
description: Ronda 10 del rediseño v8 (12 nov 2026): la hoja «Lo que debés, deuda por deuda» con todo lo elegido, APROBADA por Wil; arreglo del centro del anillo que tocaba el aro en iPhone de 360–402 px; lección de mostrar antes y después lado a lado
metadata:
  type: project
  modified: 2026-11-12T19:15:12.798Z
---

- Al juntar fondo, encabezado y colores ([[v8-ronda8-fondo-hoja]], [[v8-ronda9-anillo]]) se midió con `medir10.js` (esquinas de cada renglón del centro contra el radio del hueco, también con cada pedazo tocado): el monto de 28 px de la ronda 7 tocaba el aro de 360 a 402 px (−3 a +3 px) y a 320 (1–4). La ronda 7 solo midió 440 y 320. El `clamp` de Fable (`vidrio-anillo-monto.css`) no alcanzó y se borró.
- Arregló un agente de Opus nuevo, en `/mnt/project-files/diseno/v8-piloto/`: `vidrio-anillo-centro.css` + `anillo-centro.js` (rótulo arriba, monto en la línea del medio, horas abajo; el tamaño sale de la tinta real con `measureText`; la parte tocada no pasa del tamaño del total), `vidrio-encabezado-390.css` (título 22/600 desde 390 y 17/600 hasta 389; Wil había aprobado 375), `vidrio-fila-resaltada.css` (`.row-btn.dh-on` blanco al 12 %; antes celeste con letra crema, 1,13:1 de día; ahora ≥ 4,81:1), `resalte10.js` + `resalte10.py`, `armar10.js`, MEDIDAS «Ronda 10», `ronda10/capturas/final-total-*`, `ronda10/datos/`.
- Resultado por ancho (título / monto / razón / px libres mínimos): 320: 17/17/1,00/8,1 · 360 y 375: 17/20/1,18/15–23 · 390: 22/28/1,27/8,9 · 393–440: 22/28/1,27/10–27. «₡116,220,000» y «₡1,116,220,000» caben en todos. Mínimo exigido 8 px. A 375 no entra un 28.
- Competencia a 440 (7.114 → ahora): total 14 → 28 px; (e) 0,82 → 1,27 (en la ronda 7 era 1,65, bajó por el título de 22); negritas o color 11 → 5; tamaños 2 → 5 (28, 22, 20, 17, 13); rellenos 0 → 2; acciones 7.
- No se tocó: grosor del aro (36, spec 6r.3) ni los % afuera (6m.5 b), decisiones previas de Wil. Dato: para 28 px con 8 libres a 375 el aro tendría que medir 28.
- Páginas: https://claude.ai/artifact/W7xEY7KTxCY8eDYGs4hHgV (hoja completa, antes y después) y https://claude.ai/artifact/71MrmoKJTtmwKnqqNBuP6a (cada cambio lado a lado; `lado10.js`, `ronda10/lado/`).
- APROBADA por Wil 12 nov 19:58:22Z (cmsg_0133ZathTTJuAGqCPyYETvPGAj4hCnDEnSD9U1XfN7B3hL): «si apruebo todos los después». Queda: monto en el medio con «Debés en total» encima; título grande desde 390 px (no 375); fila resaltada en gris claro. Tarjeta cerrada con «Sí, así». La directora ya avisó a Tablero.
- LECCIÓN (Wil 19:33:14Z: «No entiendo, puedes ponerlos side by side? estoy perdido»): una lista de ajustes en texto lo pierde. Cada cambio visual va con «Antes» a la izquierda y «Después» a la derecha en UNA imagen, recortada a la zona que cambia; en la página las fotos sueltas quedan una debajo de otra en el cel.
- Pendiente de contenido, sin tocar: «lo que debés» sale 5 veces; cada % sale dos veces.
- PARA CONSTRUIR: tamaño del monto por ajuste real al hueco (no por ancho de pantalla); tokens claros también en la copia de la hoja (`scrCopy`, shadow root).
- Sigue (en marcha desde 20:00Z): hoja de un gasto del año (página lista de la ronda 7, hay que rehacer capturas con fondo, encabezado y colores elegidos), los dos arreglos de Tu plata de la ronda 5, las otras hojas de solo leer ([[v8-ronda7-hojas-detalle]]).
- No comprobado en iPhone ni en Safari.

**Why:** evita repetir el defecto y volver a preguntar lo votado.
**How to apply:** medir toda hoja en los 9 anchos (320–440) y con sus estados tocados antes de mostrarla. Ver [[v8-plan-pantallas]].
