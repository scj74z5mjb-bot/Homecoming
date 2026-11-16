# Pruebas del revisor · v7.66 «Tu mes» · 20 oct 2026

Solo leen la app. Comparan la v7.66 (`e7b0af2`) con modelos escritos desde el spec 6o y las convenciones v7.66 v5, y con la v7.65.1 (`3c8adde`). El informe está en `../v766-revision-2026-10-20.md`.

Chromium: `CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome`. Pantalla de 440 × 956. Cada prueba fija el reloj en hora de Costa Rica.

Las rutas a `app/index.html` se sacan con `git archive e7b0af2 app` (y `3c8adde`, `015aad1` para las comparaciones).

| Archivo | Qué hace | Cómo se corre |
|---|---|---|
| `r66_dia.py` | «Por día» (6o.1): la cuenta, la cajita, su hoja y las igualdades con «Tu mes» y Hoy | `V766=… CHROME=… python3 r66_dia.py 400 766` |
| `r66_ing.py` | La hoja «Lo que te llega al mes»: C15 en filas, C32, C33, C8, C12 y C13 | `V766=… CHROME=… python3 r66_ing.py 400 7662` |
| `r66_horas.py` | Las horas (U6): la bienvenida tocando, Ajustes y Hoy | `V766=… CHROME=… python3 r66_horas.py 60 7663` |
| `r66_pantalla.py` | 11 bordes armados tocando: fila «Te llega al mes» → «Cambiar» → escribir → «Guardar» → «Atrás», y la hoja «Por día». Guarda fotos | `V766=… CHROME=… python3 r66_pantalla.py CARPETA_DE_FOTOS` |
| `r66_aviso.py` | El borde del aviso «por hora»: ₡500 y $1 justos, y uno menos | `V766=… CHROME=… python3 r66_aviso.py` |
| `r_union.py` | La unión: cada estado al azar en dos versiones; compara funciones y las cifras de las cuatro pestañas | `VA=…/3c8adde/app/index.html VB=…/e7b0af2/app/index.html CHROME=… python3 r_union.py 200 7666` |
| `hacer_mutantes66.py` | Arma los mutantes k01 a k14 en copias de `app/` | `python3 hacer_mutantes66.py …/e7b0af2/app CARPETA` |
| `evaluar_mutantes.py` | Lee lo que dieron los mutantes | `python3 evaluar_mutantes.py CARPETA` |

R2 a R4, R1 y R5 se corrieron con las pruebas de rondas anteriores: `../v7651-pruebas/r234.py` (con `V765` = 3c8adde y `V7651` = e7b0af2) y `../v765-pruebas/r1_hoja.py` y `r5_wi.py` (con `V764` = la v7.64 y `V765` = e7b0af2).

Los mutantes se corren así, uno por uno:

- Las pruebas de App, desde `pruebas/` de `e7b0af2`: `APP=CARPETA/kNN SOLO=t66-… N=40 CHROME=… python3 v766test.py > app_kNN.txt`.
- Las mías: `V766=CARPETA/kNN/index.html CHROME=… python3 r66_….py … > mia_kNN.json`.

En `salidas/`:

- `d400.json`, `i400.json`, `h60.json`, `p66.json` y `a66.json`: las corridas de las pruebas de arriba en `e7b0af2`.
- `u200.json`: la unión, 200 estados. `control_015_3c8.json`: el control de la misma prueba con dos versiones que sí cambian.
- `r234_3c8adde_e7b0af2.json`, `r1_v764_e7b0af2.json` y `r5_v764_e7b0af2.json`: R2 a R4, R1 y R5.
- `mathcheck_e7b.txt` e `invariantes_e7b.txt`: las dos pruebas de App, corridas aquí en `e7b0af2`.
- `mutantes/`: `lista.json`; por mutante, `app_kNN.txt` (App) y `mia_kNN.json` (la mía, primera corrida); `mia2_kNN.json` (la segunda corrida, con más casos o con `r66_pantalla.py` y `r66_aviso.py`); `borde_k03_*.json` (el caso fijo del borde ,50); `resumen.json`.
- `fotos66/`: las fotos de `r66_pantalla.py` y `recorte_hoja_por_dia.png` (nota N4).
