# ¿Cómo se escriben los montos en la app: el formato (decisión 1 de la idea de colones y dólares)?

Nombre: Formato de los montos
Type: grilling
Blocked by: —
Lo lleva: Diseño, con Wilmer. Si cambia la matemática, App la prueba con `mathcheck.py` (regla 10).
Frena: v7.63 Piel. App, orden de versiones: «Tiene que decidirse antes de la v7.63 (Piel), aunque los dólares se construyan al final»; la piel mide anchos de montos.

## Question

¿Cómo se escriben los montos en la app: el formato (decisión 1 de la idea de colones y dólares)?

## Contexto

- `docs/propuestas/2026-10-02-colones-dolares.md` §0.3, decisión 1. El spec (3caaa1d, «Orden de construcción», fila v7.63) pone antes de la Piel solo el formato. Los céntimos (decisión 3) frenan los dólares (v7.73) y están en «Dólares: el motor» (21); separados el 12 oct, noche, por la tercera revisión del mapa (aviso T003).
  - **Decisión 1, formato.** Hoy: `₡1,234,568` (coma, sin decimales). Lo pedido el 2 oct: `₡1.234.567,89`. Salidas: toda la app; solo donde hay dólares; y, aparte, con o sin decimales en colones.
- Lo que ya se recomendó, sin decidir:
  - Análisis del 2 oct (misma propuesta, «Análisis del Paso 0»): «no cambiar toda la app en la misma tarea; colones como hoy y dólares con céntimos. El formato de toda la app, aparte y probado con personas».
  - `propuesta-spec-X1-tipo-de-cambio.md` §7 (Diseño, 12 oct): el formato se queda «₡ con coma de miles y sin decimales, en toda la app» hasta que Wilmer decida.
- Lo que cambia con cada salida: «toda la app» cambia cada pantalla y cada texto con montos; con «solo donde hay dólares» y colones sin decimales, los montos en colones que mide la Piel no cambian; con decimales en colones, sí (lectura mía, no de App). Por eso frena la v7.63.
- Ojo: Wilmer aprobó el 12 oct las reglas de los montos al escribir de la v7.60 («A: Sí, todas»). Algunas salidas las tocan.
