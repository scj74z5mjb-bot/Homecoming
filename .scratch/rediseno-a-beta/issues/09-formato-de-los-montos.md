# ¿Cómo se escriben y se guardan los montos: el formato (decisión 1) y los céntimos (decisión 3) de la idea de colones y dólares?

Nombre: Formato de los montos
Type: grilling
Blocked by: —
Lo lleva: Diseño, con Wilmer. Si cambia la matemática, App la prueba con `mathcheck.py` (regla 10).
Frena: v7.63 Piel. App, orden de versiones: «Tiene que decidirse antes de la v7.63 (Piel), aunque los dólares se construyan al final»; la piel mide anchos de montos.

## Question

¿Cómo se escriben y se guardan los montos: el formato (decisión 1) y los céntimos (decisión 3) de la idea de colones y dólares?

## Contexto

- `docs/propuestas/2026-10-02-colones-dolares.md` §0.3, dos decisiones separadas, cada una con varias salidas:
  - **Decisión 1, formato.** Hoy: `₡1,234,568` (coma, sin decimales). Lo pedido el 2 oct: `₡1.234.567,89`. Salidas: toda la app; solo donde hay dólares; y, aparte, con o sin decimales en colones.
  - **Decisión 3, céntimos.** Hoy los montos son `Number` (propuesta, l. 132). Pasar a céntimos enteros toca el motor, `mathcheck.py`, los pagos y el respaldo. Salidas: ahora, o como cambio aparte.
- Lo que ya se recomendó, sin decidir:
  - Análisis del 2 oct (misma propuesta, «Análisis del Paso 0»): formato, «no cambiar toda la app en la misma tarea; colones como hoy y dólares con céntimos. El formato de toda la app, aparte y probado con personas»; céntimos, «no en esta tarea; `cents()` ya redondea en cada paso».
  - `propuesta-spec-X1-tipo-de-cambio.md` §7 (Diseño, 12 oct): el formato se queda «₡ con coma de miles y sin decimales, en toda la app» hasta que Wilmer decida.
- Lo que cambia con cada salida: «toda la app» cambia cada pantalla y cada texto con montos; con «solo donde hay dólares», los montos en colones que mide la Piel no cambian (lectura mía, no de App). Por eso frena la v7.63.
- Ojo: Wilmer aprobó el 12 oct las reglas de los montos al escribir de la v7.60 («A: Sí, todas»). Algunas salidas las tocan.
