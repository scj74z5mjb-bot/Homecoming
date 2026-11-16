---
name: v8-ronda7-hojas-detalle
description: Ronda 7 del rediseño v8 (12 nov 2026): hojas de detalle en «Vidrio» («Lo que debés, deuda por deuda» y un gasto del año); qué se entregó, qué espera voto y qué hojas faltan
metadata:
  type: project
  modified: 2026-11-12T07:54:38.182Z
---

- Paso 2 del orden de [[v8-plan-pantallas]]. Armó el agente de Opus: `vidrio-hojas.css` + `hojas-detalle.js` (solo agrupa nodos que ya existen), `ronda7/capturas/` (24: `antes-` = 7.114 sin v8, `base-` = base de hoy, `despues-`), sección «Ronda 7 · hojas de detalle» de `MEDIDAS.md`, `armar7.js`, `prueba7.js`, `contraste7.py`. Todo en `/mnt/project-files/diseno/v8-piloto/`.
- CORRECCIÓN: «Hasta que te paguen» NO es una hoja en la 7.114; «Hasta tu día de pago» lleva a la pestaña Tu plata (spec 6l T6). Fable lo había listado como hoja por una nota vieja de CLAUDE.md y se lo corrigió a Wil.
- «Lo que debés, deuda por deuda»: total 14 → 28 px dentro del anillo (17 a 320); negritas o color 11 → 5; tamaños 2 → 4; rellenos 0 → 2; acciones 7; (e) 0,82 → 1,65. El tendedero no se ve (la app lo esconde en hojas de pantalla completa desde la v7.86, decisión de Wil del 1 nov). De día el anillo usa colores de día sobre la hoja oscura (se ven mejor los de noche; los colores del anillo se deciden aparte, P126). Cada % sale dos veces. ENTREGADA 12 nov 07:08Z: https://claude.ai/artifact/8RQ9cBPtaaHSS6nBViPyRV. ESPERA VOTO: tarjeta «Aprobar la hoja «Lo que debés, deuda por deuda» en Vidrio» («Sí, así» recomendada; «Total arriba, anillo más chico»; «No me convence»).
- Rondas 8–10 (fondo, encabezado, colores y centro del anillo de esta hoja): [[v8-ronda8-fondo-hoja]], [[v8-ronda9-anillo]], [[v8-ronda10-centro-anillo]]. La tarjeta de la ronda 7 se retiró el 12 nov 19:15Z; la hoja espera voto en la tarjeta de la ronda 10. DEFECTO de esta ronda: el monto de 28 px tocaba el aro de 360 a 402 px (solo se midió 440 y 320).
- Un gasto del año (ejemplo Marchamo): monto 17 → 28 px arriba del bloque; negritas 9 → 5; un botón albaricoque «Ya lo pagué»; el dibujo del recibo vuelve al lado del título (corredor.css lo escondía en todas las hojas). Página LISTA SIN ENTREGAR: `ronda7/gasto-vidrio.html` (armar con `python3 pagina.py gasto.json`); se publica después del voto anterior. Dudas para Wil: título y monto miden 28 los dos; conviven «Apartá al mes ₡17,500» y «₡105,000 al mes durante 2 meses» (tema de texto).
- Constructor de páginas de antes y después: `ronda7/pagina.py <config.json>` (banda con el nombre dentro de cada imagen; usa la plantilla de `ronda4/accesos-vidrio.html`).
- Hojas de solo leer que faltan (lista probable del agente, sin abrir todas): «Gastos del año» (lista), «Los 3 pagos del mes», «Por día», «Tus intereses», «Historial de pagos», «Tus cuotas», historial del ahorro, «¿Qué es?» de bola de nieve y avalancha.
- La base v8 esconde el dibujo en todas las hojas (por ejemplo el calendario de «Ya pagué»); decidir con Wil dónde vuelve.
- No comprobado en iPhone ni Safari (`:has()`).

**Why:** evita rehacer la ronda y repetir el error de «Hasta que te paguen».
**How to apply:** una hoja por decisión. Ver [[v8-ronda5-espacios]].
