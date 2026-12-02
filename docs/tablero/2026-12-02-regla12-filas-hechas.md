# Regla 12: filas «hecho» que se apoyan en un revisor sin esfuerzo escrito

Tablero, 2 dic 2026, 6:35 a. m. (Costa Rica). Pedido de la directora (relay 12:21:07Z). Fuentes:
- la tabla de Revisión 3, `revision/2026-12-02-regla12/LLAMADAS.md`: 53 llamadas, 32 sin esfuerzo escrito, de la #18 (1 dic 07:30:09Z) a la #51;
- las filas de `docs/PENDIENTES.md` que pasaron a «hecho» desde el 1 dic 07:30Z: 41 filas, comparando con el commit f8aa7c54;
- el informe que cita cada fila.

No reabrí nada. La directora se lo lleva a Wil.

## A. Cerradas con un revisor de Revisión 3 sin esfuerzo escrito (18 filas)

| Fila | Informe | Llamada (de LLAMADAS.md) | ¿Frenaba? |
|---|---|---|---|
| K275 | k264-codigo | #25 y #26 (K264) | Sí (con K264) |
| K297 | k261-b010 | #33 (K261 punto 9) | Sí |
| K299 | k261-b010 | #33 | Sí |
| K300 | k261-codigo (cierre 2 dic 03:20Z) | #34 (K298/K301/K300) | Sí (con K261) |
| K305 | k261-cuarta | una de #34 a #38 (el informe no da la hora del revisor) | Sí (con K261) |
| K306 | k261-cuarta | la misma | Sí (con K261) |
| K316 | p194-cuarta | #39 | Sí (antes del día de la subida) |
| K317 | p194-cuarta | #39 | No |
| K318 | p194-cuarta | #39 | No |
| K319 | k321 | #38 (K321 y K306) | No |
| K325 | p194-quinta | #40 | No |
| K326 | p194-quinta | #40 | No |
| K327 | p194-quinta | #40 | No |
| K332 | p194-sexta y séptima | #42 y #43 | Sí (antes del día de la subida) |
| K334 | k334 | #44 (K334 y K335) | Venía de K233, que frena |
| K335 | k335 | #44 | Venía de K233, que frena |
| K336 | p194-octava | #46 | No |
| K265 | k265 | #48 | Sí. Se reabrió a las 6:08 a. m. (Revisión 3) |

Frenaban 11 de las 18: K275, K297, K299, K300, K305, K306, K316, K332, K334, K335 y K265 (ya reabierta).

## B. Revisor de otro hilo: no están en la tabla de Revisión 3 (8 filas)

La Revisión de matemática cerró K272, K273, K292, K310, K329, K315, K338 y K340. Todas frenaban, salvo K338.
- Sus informes dicen que el revisor corrió con xhigh (k287/final: «lo lancé con xhigh»; k315 y k340-k338: «esfuerzo xhigh»).
- k252-arreglo (K272 y K273) nombra a `revisor-entrega`, sin hora.
- No sé si el esfuerzo iba escrito en la llamada. Esa tabla solo la puede sacar la Revisión de matemática, de su registro.

## C. El informe no nombra revisor independiente (4 filas)

K255 (Revisión 3, k255), K269 (Revisión de matemática, k269), K293 (Revisión 2, k293) y K288 (Revisión 2, ejemplos-proto). No es el problema del esfuerzo: en el informe no aparece ningún revisor. K255 y K293 frenaban; K288 no; la fila de K269 no lo dice (es la prueba de la regla 10).

## D. Sin revisor de Revisión (12 filas)

- Voto de Wil o tarjeta: K267, K307 y K313.
- Tablero: K274.
- Espera cerrada: K294.
- Sin aclarar resueltas por cruce: K308, K311 y K312.
- Solo la palabra del Constructor, comprobada en git: K314, K323, K324 y K328.

Estas no dependen de la regla 12.

## B, al día (2 dic 6:35 a. m.; tabla de la Revisión de matemática, `revision/2026-12-02-regla12-matematica/TABLA.md`)

La tabla sale del registro de la sesión de ese hilo. En todas, `revisor-entrega.md` llegó entero como instrucciones del agente.

- **No cumplen.** K272 y K273: el revisor de k252-arreglo (1 dic 14:31:22Z) corrió sin esfuerzo escrito, con high.
- **Cumplen (xhigh escrito).** K287 con K292, K310 y K329 (07:55:37Z), K298, K315, y K340 con K338. Las continuaciones no tienen campo de esfuerzo.
- **Se repiten en xhigh**, de una en una después de K264 (orden de la directora, 12:33:53Z):
  1. K287, con K292, K310 y K329: una pasada sobre lo arreglado después.
  2. K272 y K273, K266, K249, K250, K251, K252, K257 con K267, y K258.
- **No se repiten.** K242 (xhigh a las 01:34:43Z) y K278 con K302 (segunda pasada xhigh).
- **Fuera de la matemática.** K217 (k188-mirada) no es de matemática y queda en esta lista para Wil.
- **K179** (k179-k97) llevó high escrito, no xhigh, y es de matemática.
- Del 29 y 30 nov hay 31 llamadas de ese hilo sin esfuerzo escrito. Nadie las midió fila por fila.

Filas hechas que se tocan: K272, K273, K249, K250, K267, K292, K310, K329 y K179. No reabrí ninguna.
