# Pruebas del revisor · presupuesto del PRO (v7.80, borrador) · 28 oct 2026

Estas pruebas solo leen. El informe es `../../v780-revision-presupuesto-pro-2026-10-28.md`.

| Archivo | Qué hace | Cómo se corre |
|---|---|---|
| `r3_presupuesto.py` | Mi modelo de B4–B7 del borrador (fbfd895) con la quincena de 6q N6–N10, escrito desde el texto y no desde el JS. Mide `X = Σ r_i − O`, `G = máx(0, −X)` y las barras en estados al azar. También corre los casos fijos (maqueta, arranca limpio, «Otros» grande, alquiler el 1 y el 30, P1 B, P2 con pago el 15 y el 30). Cuenta los «no alcanza» de la quincena cuando la tarjeta dice que queda, con la regla del borrador y con la propuesta. | `python3 -I r3_presupuesto.py [ESTADOS [SEMILLA]]` |
| `sonda_pasado7702.py` | La v7.70.2 (`proto/v7702-codigo`): con los datos de ejemplo «base» y el PRO, anota gastos que se pasan de lo básico y lee Tu plata y Hoy. Solo anota lo que ve. | `APP_HTML=…/app/index.html CHROME=… python3 -I sonda_pasado7702.py` |

En `salidas/`:
- `r3_presupuesto_500_s728.json`: 500 estados, semilla 728, con los casos fijos.
- `r3_presupuesto_3000_s4.json`: 3,000 estados, semilla 4.
- `sonda_pasado7702.json`: los 3 casos de la sonda.

El navegador es el Chromium de Playwright, en la zona America/Costa_Rica, con el reloj fijo el 28 oct 2026 a las 12:00.
