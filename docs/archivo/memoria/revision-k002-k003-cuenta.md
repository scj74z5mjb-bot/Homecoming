---
name: revision-k002-k003-cuenta
description: Revisión xhigh de K003 (Tus deudas vs Pagos de este mes) y K002 (deuda con céntimos) del 30 oct 2026; propuestas A y preguntas para Wil
metadata:
  type: project
  modified: 2026-10-30T08:47:36.054Z
---

Informe 30 oct 08:40Z: `revision/k002-k003-revision-2026-10-30.md` (md5 34c5ee80); sondas en `revision/k002-k003-pruebas/`. Medido en proto/v7811 (7e41b9df); las funciones de la cuenta son iguales en beta-prueba v7.81 y proto/v782-app.

- **K003 (conviene arreglar):** `monthParts().debt` = pago al mes (R6 a) aunque «Pagos de este mes» pida menos. Pasa el último mes y TODOS los meses con solo compras a cuotas (P2 b): «Por pagar −₡100,000» con la lista en ₡20,000. Al revés en D1 cubierto, deuda quitada y pago bajo mínimos. Propuesta A: debt = Σ x.plan − Σ rest de monthPayments(); sin deudas con saldo, ✓ siempre. Costo ~0,06 ms por llamada.
- **K002 (bloquea beta):** saldo < ₡1 tras un pago: sin stickers debt1/debtall (usan `<=0`), «Terminás» +1 mes, sigue en el .ics, y el mes siguiente vuelve (fila ₡1 o «Al mes, en total −₡100,000» sin fila). Mi Revisión 3 recomendó el umbral solo en 2 lugares: error mío. Propuesta A: en la fuente (payCommit y extraConfirm dejan 0 y guardan `cero` en el pago; Deshacer lo suma; validar `cero` en okShared). B (al leer) deja mal Terminás y el .ics.
- mathcheck idéntico en v0, v5 y v6 (0 diferencias): simulate no cambia.
- K014 (medio céntimo): nota, separarlo de K002, después de la beta.

**DECIDIDO:** Wil 30 oct 08:46:30Z (chat, cmsg_0133ZathTTJuAGqCPyYETvPG1BGb4jZjttsPrEdEmDhNY6): «P1A P2A si» = K003 A, K002 A (dólares también < $1) y K014 a «después de la beta». App construye después de la v7.81.1; Revisión revisa lo construido.

**REVISADO lo construido (30 oct 10:31Z):** `revision/v7821-k002-k003-revision-2026-10-30.md` (md5 984ea9e3). proto/v7821 @ eec623f9 contra proto/v782-app @ 6edf12b6. Bien construido; no bloquea beta-prueba. Conviene arreglar en ceroFix (F1, una línea): con saldo guardado < ₡0,005 escribía `cero:0` (okShared lo rechaza: respaldo y sync rotos), y no miraba deudas con solo pagos «extra» (error mío del punto 4). F1 probado: k002 7/7. Pruebas de App con la v7.82: k003 14/16 fallan, k002 7/7 fallan (detectan). Mandado a la directora para App. F1 construido en proto/v7821 @ e5df7ae4 y revisado 10:45Z: bien, nada frena (k002 7/7; sin F1 falla k2_guardado). Notas de texto: spec l. 985 (✓ sin deudas) e Invariante 1 «puede ser menos» → «distinta».

**Why:** son reglas de la cuenta; necesitaban el sí de Wil.
**How to apply:** si Wil dice A, App escribe spec y código; Revisión revisa lo construido con la misma sonda (v0 debe fallar, lo nuevo pasar). Ver [[revision-matematica-presupuesto-v780]].
