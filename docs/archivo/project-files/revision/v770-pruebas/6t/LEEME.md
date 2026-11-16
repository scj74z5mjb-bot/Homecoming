# Pruebas del revisor · spec 6t (v7.70.2) · 28 oct 2026

Estas pruebas solo leen la app. El informe es `../../v770-revision-6t-2026-10-28.md`.

## Cómo las corrí

- **App:** sale de `git archive 2ff39a4 app pruebas servidor`. La app de 2ff39a4 es la misma de 275803e, la v7.70.1.
- **Navegador:** el Chromium de Playwright (`CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome`), en la zona America/Costa_Rica, con el reloj fijo.
- **Copias:** las arma `hacer_copias6t.py`. Cada una cambia solo la línea de `yearlyMonthly` y no es la construcción de App.

## Archivos

| Archivo | Qué hace | Cómo se corre |
|---|---|---|
| `r6t_regla.py` | Mi prueba de 6t. Los números esperados salen del texto de 6t (2ff39a4), con un modelo del ciclo que no copia `yrDone`. Usa 600 estados al azar y 9 casos fijos por la pantalla. Sale 1 si falla un grupo `regla_*`. Los grupos `borde_*` y `dato_*` miden hallazgos y no deciden la salida. El encabezado del archivo dice qué mide cada grupo. | `APP_HTML=…/app/index.html CHROME=… python3 -I r6t_regla.py [ESTADOS [SEMILLA]]`. Para las deudas, `REGLA_DEUDAS=spec` (lo que dice 6t.1) o `REGLA_DEUDAS=mes` (la propuesta F2). |
| `hacer_copias6t.py` | Arma la copia «escrita» (6t.2 tal como está) y 5 mutantes de esa línea, cada uno con los demás archivos de `app/` al lado. | `python3 -I hacer_copias6t.py <carpeta app> <salida>` |
| `sonda_pantallas6t.py` | Con los datos de ejemplo, el PRO y la quincena, toca «Ya lo pagué» en Regalos. Lee Hoy, Tu plata, la fila de la lista y la hoja (frase y cajitas), en ES y EN. Después marca todos los gastos como pagados. Solo anota lo que ve. | `APP_HTML=… CHROME=… python3 -I sonda_pantallas6t.py` |
| `sonda_dia15.py` | Caso de F2: día de pago 15, un pago de ₡10,000 el 10 oct. Muestra `P` (el de 6t.1) y las filas de «Pagos de este mes» el 14, el 15 y el 31 oct, y el 3 nov. | `APP_HTML=… CHROME=… python3 -I sonda_dia15.py` |

## En `salidas/`

**`mia/`: mi prueba, 600 estados, semilla 628.**
- `mio_v7701.json`: la v7.70.1.
- `mio_escrita.json` y `mio_escrita_mes.json`: la copia de 6t.2, con la regla escrita y con la del mes.
- `mio_m1.json` a `mio_m5.json`: los mutantes.

**`app/`: la prueba de App (`pruebas/v7702test.py` de 60afa00).**
- Entera contra la v7.70.1 y contra la copia.
- `SOLO=t03,t04,t05` contra cada mutante.
- Para leerlas: un mutante «se agarra» si falla una clave `ok_` que pasa con `escrita.json`.

**`sondas/`: lo que vieron las dos sondas.**

**`viejas/`: v725test, v729test, presupuestotest y seguridadtest.**
- Corrí cada una contra la v7.70.1 y contra la copia de 6t.2.
- Dan las mismas claves y los mismos valores.

## Mutantes (de la línea de `yearlyMonthly`)

| Copia | Qué hace mal | Mi prueba | Prueba de App |
|---|---|---|---|
| m1_cualquier_pagado | pagado una vez, deja de restar para siempre | la agarra | la agarra (t04 c, e, f) |
| m2_anio_calendario | vuelve el 1 ene, sea cual sea su mes | la agarra | la agarra (t04 e) |
| m3_floor | `Math.floor` en vez de `Math.round` | la agarra | no la agarra |
| m4_ultimo_dia_incluido | el pago del último día del mes de cobro cuenta para el ciclo siguiente | la agarra | no la agarra |
| m5_mes_de_cobro_resta | en su mes de cobro vuelve a restar | la agarra | la agarra (t04 b, d) |

No hubo errores de consola en ninguna corrida. Una copia sin los demás archivos de `app/` al lado da «Failed to load resource». Por eso `hacer_copias6t.py` copia toda la carpeta.
