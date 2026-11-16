---
name: revision-v782-fecha-quieta
description: Revisión de la fecha quieta de «Tu lista» y «Se va primero» (v7.82, spec 6w.12.1/6w.12.2): veredicto, hallazgos C1/C2 y dónde está la sonda
metadata:
  type: project
  modified: 2026-10-30T16:07:08.586Z
---

Revisado 30 oct 2026 16:06Z (xhigh, solo lectura): cf5da032 contra fca724d8. Nada bloquea. La fecha sale de planEndQ (q), no salta al pagar, y la última fila = «Terminás».
- C1 (conviene arreglar): con q, un empate de mes y un pago que da vuelta el orden de hoy. tlData desempata con los saldos de hoy; el paso 5 con Z (base del mes, 8e.9). Hoy y el paso 5 nombran deudas distintas. Arreglo: rank sobre Q.E de las vivas.
- C2 (conviene arreglar): sin q (D1 asignado), el paso 5 elige con R.payoff sin corrimiento y muestra con corrimiento. Arreglo: elegir con el mes que muestra.
- N1: la fecha quieta se adelanta 1–2 meses cuando la fila no cubre interés+póliza (monthEnd sube el saldo, payCommit no). Viene de la v7.61; va para después de la beta.
- Con C1+C2 en una copia: v761rev 214/214, la prueba de App 100/100, y pasan wiztest, cuotastest, v7602test, v761fecha, t11 y k12. v760d x1-01 ya fallaba en la v7.82 (no es de esto). v761rev tarda más de 900 s si corre junto con otras.

**Why:** App necesita la revisión antes de subir la v7.82; la v7.82.1 (K002) sigue en otra rama.
**How to apply:** informe en /mnt/project-files/revision/v782-fecha-quieta-revision-2026-10-30.md (md5 dce9721a). Sonda en v782-fecha-quieta-pruebas/fecha_quieta.py: correrla de nuevo después de unir con proto/v7821. Ver [[revision-k002-k003-cuenta]].
