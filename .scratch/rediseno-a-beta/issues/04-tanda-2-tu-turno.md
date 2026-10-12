# Lo que dejó abierto el cierre de la v7.60: ¿qué decide Wilmer?

Nombre: Tanda 2 de «Tu turno»
Type: grilling
Blocked by: —
Lo lleva: App, en su página «Tu turno en Homecoming» (https://claude.ai/artifact/Fdiw4S8Bb7A8jd4fkR4bqe).
Frena: v7.61.

## Question

Lo que dejó abierto el cierre de la v7.60: ¿qué decide Wilmer?

## Contexto

- Informes del cierre: `docs/investigacion/2026-10-12/v760-cierre/` (rama de App, f62d5d3).
- `REVISION-ENTREGA.md`, hallazgo 2: dos cambios del constructor que no están en el spec (en el paso 5 con solo cuotas se esconde «{name} queda en cero en {m}.» si hay empate; ¿Y si…? esconde «Esa plata va a {name}» con solo cuotas). Hallazgo 6: pegar «5000» sobre «0» deja «05,000».
- `REVISOR-IPHONE.md`: el arreglo «A» y los 3 puntos «fuera de lo visual». El punto 1 es un error que viene de antes (el paso 5 con un préstamo al 0 % y cuotas dice algo falso; la cita está en el informe): no pide decisión, lo arregla App. Los puntos 2 y 3 son textos.
- App, orden de versiones: «va a la tanda 2 de «Tu turno» y entra en la v7.61».
