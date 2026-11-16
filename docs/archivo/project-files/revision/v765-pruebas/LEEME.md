# Pruebas del revisor · v7.65 «Textos» (R1 y R5) · 20 oct 2026

Solo leen la app. Comparan la v7.65 (`015aad1`) con la v7.64 (`f4a47a6`) y con modelos escritos desde el spec 6n.10 y 6n.11. El informe está en `../v765-revision-2026-10-20.md`.

Chromium: `CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome`. Reloj fijo: 20 oct 2026, 10:00, Costa Rica.

| Archivo | Qué hace | Cómo se corre |
|---|---|---|
| `r1_hoja.py` | «Ya pagué»: lo guardado = v7.64; las cajitas = modelo propio; las horas = lo que sube al guardar; una sola línea en #pOver y nada de F3 en #pHint | `V764=… V765=… CHROME=… python3 r1_hoja.py 300 765` |
| `r1_bordes.py` | Tres bordes en las dos versiones: cuotas por encima del saldo, tarjeta por encima del saldo y total en 0 | `V764=… V765=… CHROME=… python3 r1_bordes.py` |
| `r5_wi.py` | ¿Y si…?: los mismos números que la v7.64 por rama, lo que 6n.11 deja de mostrar, y aritmética propia para «Me entra más», el gasto sorpresa y «sin trabajo» | `V764=… V765=… CHROME=… python3 r5_wi.py 150 765` |
| `hacer_mutantes.py` | Arma los 11 mutantes (m1 a m11) | `python3 hacer_mutantes.py …/v765/app/index.html salida/` |
| `salidas/` | Lo que dieron las corridas de este informe | — |

Los mutantes y quién los ve (el informe tiene los números):

- m1, m2 y m3: `r1_hoja.py`.
- m4 a m9: `r5_wi.py` (con `V765=salida/mN.html`).
- m10 y m11: `modelo_ind_u2.py` (con `APP_HTML=salida/mN/index.html`) y `v759test.py` (con `MOTORES=chromium python3 v759test.py salida/mN`).

`V764` y `V765` son rutas a `app/index.html` de cada versión (por ejemplo, con `git archive f4a47a6 app` y `git archive 015aad1 app`).
