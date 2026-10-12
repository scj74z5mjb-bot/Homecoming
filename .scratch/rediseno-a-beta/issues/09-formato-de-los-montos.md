# ¿Los montos de toda la app pasan de «₡1,234,568» a «₡1.234.567,89», y se guardan en céntimos?

Nombre: Formato de los montos
Type: grilling
Blocked by: —
Lo lleva: Diseño, con Wilmer. Si cambia la matemática, App la prueba con `mathcheck.py` (regla 10).
Frena: v7.65 Textos. App: «tiene que decidirse antes de la v7.65 (Textos), aunque los dólares se construyan al final».

## Question

¿Los montos de toda la app pasan de «₡1,234,568» a «₡1.234.567,89», y se guardan en céntimos?

## Contexto

- `docs/propuestas/2026-10-02-colones-dolares.md` §0.3: decisión 1 (formato: ¿toda la app o solo donde hay dólares?, ¿con o sin decimales en colones?) y decisión 3 (montos en céntimos: toca el motor, `mathcheck.py`, los pagos y el respaldo).
- Cambia cada pantalla y cada texto con montos.
- Ojo: Wilmer acaba de aprobar las reglas de los montos al escribir de la v7.60 («A: Sí, todas»). Esta decisión puede tocarlas.
