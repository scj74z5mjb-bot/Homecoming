# Pruebas del revisor · v7.65.1 (R2, R3 y R4) · 20 oct 2026

Solo leen la app. Comparan la v7.65.1 (`3c8adde`) con la v7.65 (`015aad1`) y con modelos escritos desde el spec 6n.4, 6n.5 y 6n.6. El informe está en `../v7651-revision-2026-10-20.md`.

Chromium: `CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome`. Reloj fijo: 20 oct 2026, 10:00, Costa Rica.

`V765` y `V7651` son rutas a `app/index.html` de cada versión. Se sacan con `git archive 015aad1 app` y `git archive 3c8adde app`.

| Archivo | Qué hace | Cómo se corre |
|---|---|---|
| `r234.py` | Estados al azar. R2 «Tu mes», R3 «Siguiente paso» y R4 Progreso contra modelos propios; lo que no debía cambiar, contra la v7.65 | `V765=… V7651=… CHROME=… python3 r234.py 300 7651` |
| `r_bordes.py` | 14 bordes (B1 a B8) y la tabla de `plural()`, en las dos versiones | `V765=… V7651=… CHROME=… python3 r_bordes.py` |
| `r_bordes2.py` | 7 bordes más: «Pagadas 2 de 2» sin ✓, modo «covered», deuda de ₡0.30 y B1 con ₡0.01 más | `V765=… V7651=… CHROME=… python3 r_bordes2.py` |
| `r_pantalla.py` | B1 armado en pantalla: la hoja de lo básico y tres veces «Agregué», a 440 px; guarda fotos | `V765=… V7651=… CHROME=… python3 r_pantalla.py salidas/fotos` |
| `frecuencia_b1.py` | Con qué frecuencia el ahorro igual a N × lo básico no gana el sticker (misma aritmética que la app) | `python3 frecuencia_b1.py 7651` |
| `hacer_mutantes.py` | Arma los mutantes n1 a n8 | `python3 hacer_mutantes.py …/3c8adde/app/index.html mut/` |
| `salidas/` | Lo que dieron las corridas de este informe | — |

Los mutantes se corren así: `V765=… V7651=mut/nX.html CHROME=… python3 r234.py 60 17`.

En `salidas/`:

- `s300.json`: la corrida de 300 estados.
- `s_n1.json` a `s_n8.json`: los mutantes.
- `bordes.json`, `bordes2.json` y `pantalla.json`: los bordes.
- `constructor.txt`: el resumen de las pruebas del constructor, de `mathcheck.py` y de `invariantes.py`, en las dos versiones.
- `fotos/`: la tira y la cajita de B1, en las dos versiones.
