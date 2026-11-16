# Pruebas del revisor · v7.70 PRO construido (8c7d826) · 21 oct 2026

Solo leen la app. El modelo (`modelo70.py`) está escrito desde el spec 6q.2 y 6q.3, no desde el JS. El informe está en `../../v770-revision-pro-construido-2026-10-21.md`.

Chromium: `CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome`. Reloj fijo en hora de Costa Rica. La app se saca con `git archive 8c7d826 app` (y `ab39654` para comparar con la v7.66).

| Archivo | Qué hace | Cómo se corre |
|---|---|---|
| `modelo70.py` | El modelo: R1–R5, R13, N2, N4, N5, N6, N7, N9 y N10. Python puro, enteros | lo usan las demás |
| `r70_cuenta.py` | Estados al azar. Compara proBox, proBars, proQuin, proWeek, lo que se ve en Tu plata y en las hojas «Por semana» y «Por quincena» con el modelo. C6: paga una fila con «Ya pagué» sin tocar y mira que la quincena no se mueva | `APP_HTML=… CHROME=… python3 -I r70_cuenta.py 1500 7070` |
| `r70_fijos.py` | 48 casos fijos con los números del spec (N2, N9, N10, P3, M29 y sus controles, C2, C3, C7) | `APP_HTML=… CHROME=… python3 -I r70_fijos.py` |
| `r70_r6.py` | R6 y R17: con el PRO prendido y apagado, Hoy, Deudas, Progreso, lo que te queda, el plan y la cajita de los días son iguales | `APP_HTML=… CHROME=… python3 -I r70_r6.py 400 7017` |
| `sonda_parse70.py` | R2 y 70-Q16: mi lector de avisos contra `proParse`, 42 fijos y avisos al azar | `APP_HTML=… CHROME=… python3 -I sonda_parse70.py 4000 7016` |
| `sonda_b1.py` | P8 (B1) y 70-Q22: sticker, tira de Progreso y «Siguiente paso» en los bordes de N × lo básico − 0,005 | `APP_HTML=… CHROME=… python3 -I sonda_b1.py` |
| `sonda_p6.py` | P6: «Ya pagué» de una compra a cuotas con un pago mayor que el saldo, en colones y dólares | `APP_HTML=… CHROME=… python3 -I sonda_p6.py` |
| `c6_528.py`, `c6_528_v766.py` | El estado 528: pagar lo que pide la fila deja ₡1 en la deuda y mueve la quincena ₡1. El segundo lo repite en la v7.66 | `APP_HTML=… CHROME=… python3 -I c6_528.py` |
| `hacer_mutantes70.py` | 69 mutantes, cada uno con texto viejo que sale una sola vez | `python3 -I hacer_mutantes70.py APP_DIR SALIDA` |
| `corre_mutantes70.py` | Corre cada mutante con mis pruebas y con la de App que le toca (`SOLO`, `N=40`); si esa no lo agarra, con todas las de App | `MUT=SALIDA PRUEBAS=…/pruebas CHROME=… python3 -I corre_mutantes70.py resultado.json` |
| `r_union.py`, `r_union_dia.py` | De la ronda de la v7.66: la misma comparación entre `ab39654` y `8c7d826`, con el PRO apagado (`_dia` deja la cajita «Por día» adentro) | `VA=…/ab39654/app/index.html VB=…/8c7d826/app/index.html CHROME=… python3 -I r_union.py 300 7666` |

En `salidas/`: las corridas en `8c7d826` (`azar1500.json`, `fijos.json`, `r6.json`, `parse.json`, `b1_8c7d826.json`, `p6_8c7d826.json`), las mismas sondas en `ab39654` (`b1_ab39654.json`, `p6_ab39654.json`), la unión (`u300.json`, `u300dia.json`), las 16 pruebas de App (`app_v770test.txt`), `mathcheck_8c7d826.txt`, y los mutantes (`mutres.json`, `mutres.log`).
