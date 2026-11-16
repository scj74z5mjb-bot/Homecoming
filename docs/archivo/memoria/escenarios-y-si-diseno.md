---
name: escenarios-y-si-diseno
description: Diseño de escenarios propios en «¿Y si…?» (P138, después de la beta, 14 nov 2026): dos propuestas, regla «Primero tus deudas», archivos, cifras verificadas y votos pendientes
metadata:
  type: project
  modified: 2026-11-14T09:01:25.221Z
---

Hilo «Diseñar escenarios propios en ¿Y si…?» (abierto por la directora 14 nov 07:50Z). Wil 02:15:37Z: «y si voy a Italia, y si voy a España, y si me compro un carro… que la gente pueda meter sus números». Solo DISEÑO, sin commits; se construye después de la beta, no en la v8.

- Carpeta: /mnt/project-files/diseno/escenarios/ (esc.js capa de maqueta sobre la v8 de `claude/v8-paralelo`; escenarios.json + armar.sh → escenarios-y-si.html; herramientas/probar.js con sabotajes 1–6; parejo.json).
- Propuestas: «Una pregunta más» (ordenada, 5 frases nuevas) y «La parada en el camino» (arriesgada, camino Hoy → parada → casa, se arrastra la parada, horas de trabajo arriba, «¿De dónde sale?»: «De tu pago a deudas» / «De lo que te queda»; 11 frases nuevas). Recomiendo la arriesgada.
- Regla propuesta «Primero tus deudas»: c = ⌈costo/n⌉ de lo de más (nunca de mínimos ni ahorro); si la fecha cae después de terminar (libre = n − (N0+1) > 0 y libre × pago ≥ costo) el plan no se mueve y se aparta costo/libre después. Alternativa «Parejo siempre».
- Cifras y casos fijos (modelo Python independiente): en FILA-SPEC-escenarios.md (18 meses → ₡83,334, 5 más, ₡923,867).
- Página publicada 14 nov: https://claude.ai/artifact/QceziL4Nt8kRki2V6j1Css. Prueba 287/287, sabotajes 1–8 atrapados.
- Frases y convenciones completas: en FILA-SPEC-escenarios.md.
- VOTOS Wil 14 nov 16:03Z (tarjetas): «La parada en el camino»; «Nada se guarda» se queda sin escenarios guardados y con escenarios va un texto híbrido («nada se guarda, pero lo tuyo sí», 16:02:53Z, cmsg_0133ZathTTJuAGqCPyYETvPG35ZSBvSf2oryhx63tddCZZ). Tarjeta del texto: recomendé «Las pruebas no se guardan. Tus escenarios, sí.»
- LÍMITE (pedido de Wil, mismo mensaje): gratis 2 escenarios guardados; más con PRO. Le avisé que choca con «los números son gratis» ([[pro-que-se-cobra]]); propuse que el límite cuente cuántos se guardan, no lo que se ve. Frase del candado PRO: por votar.
- REGLA votada en palabras (Wil 16:04:37Z, cmsg_0133ZathTTJuAGqCPyYETvPGKaueHHwADWf6fpAf8tESA4): «Primero tus deudas», como en el video; «dinámico a gusto del usuario» = decide arrastrando la parada (leí eso; si quería un botón, lo dice).
- CUÁNDO: después de la beta. Wil dijo «Metámoslo en la B8» (16:05:41Z) y luego «ok hagamoslo así» (16:09:11Z, chat del project, tras el mapa de alcance de la directora). Ahora solo votar textos, regla y convenciones. Propuesta de fila: /mnt/project-files/diseno/escenarios/FILA-SPEC-escenarios.md (no subir a ninguna rama). Constructor futuro: v8-paralelo.
- Meses como Tu plan, apartar desde este mes: votado 16:10:44Z.
- TEXTO HÍBRIDO votado (tarjeta 16:10:20Z): «Soñá con números de verdad. Probar no cambia tu plan, y lo tuyo se guarda.»
- «De lo que te queda»: votado LO QUE QUEDA DE ESTE MES (16:11:39Z): mes 1 = leftNow(), los demás freeCash(); Wil quiere números exactos. Si este mes no alcanza: votado empezar el mes que viene (16:12:57Z; ₡38,462 × 39 en el ejemplo).
- Pendiente en tarjeta: carro con préstamo. esc.js/probar.js NO tienen los 3 últimos votos ni el texto híbrido; manda FILA-SPEC. Se actualizan al construir (directora, 16:13Z: no tocar hoy, uso limitado).
- Pólizas: votado juntarlas (16:10:56Z): «Más intereses y pólizas ₡1,013,867» en el ejemplo de 18 meses.
- Hallazgo para la v8 actual: «Más intereses» confundió a 3 lectores (¿de más o total?).

**Why:** Wil pidió escenarios propios para después de la beta; nada se aprueba sin imagen.
**How to apply:** al construir, la regla y los textos son los que Wil vote; la prueba de la construcción usa los casos fijos de arriba. Ver [[v8-reacomodo-por-area]], [[wil-riesgo-e-innovacion]].
