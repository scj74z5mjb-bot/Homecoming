# Prueba del revisor · Revisión 4 · presupuesto del PRO (v7.80, borrador f91a8b6) · 28 oct 2026

Solo lee. El informe es `../../../v780-revision-presupuesto-pro-r4-2026-10-28.md`.

| Archivo | Qué hace | Cómo se corre |
|---|---|---|
| `r4_combinaciones.py` | Las 8 combinaciones de P1, P2 y P4, escritas desde el texto del borrador. Para el pago el 15, el 24 y el 30, recorre un período de pago día por día. Mira que «Lo que te queda» (P4 B) y «Por semana» (P1 B) no suban sin que entre plata, y que el día de pago no traiga lo gastado en el período anterior. | `python3 -I r4_combinaciones.py` |

`salidas/r4_combinaciones.json`: el resultado. Hay huecos en P1A·P2A·P4B, P1B·P2A·P4A y P1B·P2A·P4B, con los tres días de pago. Las combinaciones con P2 B no tienen huecos.
