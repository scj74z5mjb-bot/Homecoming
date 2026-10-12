# Deudas en dólares: ¿qué decide Wilmer en las 6 decisiones del motor (céntimos, tasa, moneda del salario, la bolsa del plan, bola de nieve entre monedas y cada cuánto se refresca el tipo)?

Nombre: Dólares: el motor
Type: grilling
Blocked by: 09
Lo lleva: Diseño, con Wilmer. App prueba la matemática (regla 10).
Frena: v7.73 Dólares (flexible).

## Question

Deudas en dólares: ¿qué decide Wilmer en las 6 decisiones del motor (céntimos, tasa, moneda del salario, la bolsa del plan, bola de nieve entre monedas y cada cuánto se refresca el tipo)?

## Contexto

- `docs/propuestas/2026-10-02-colones-dolares.md` §0.3, decisiones 2 a 7. La 1 (formato) va en «Formato de los montos» (09).
- Decisión 3, céntimos: hoy los montos son `Number` (propuesta, l. 132); pasar a céntimos enteros toca el motor, `mathcheck.py`, los pagos y el respaldo. Salidas: ahora o como cambio aparte. Análisis del 2 oct: «no en esta tarea; `cents()` ya redondea en cada paso». Si pasan a céntimos, cambia cómo se guarda cada saldo en dólares.
- Espera a «Formato de los montos» (09): con decimales en colones o sin ellos cambia cómo se muestra cada saldo.
- Flexible: si no está listo cuando lo obligatorio esté listo, sale después (libro BETA-USD).
