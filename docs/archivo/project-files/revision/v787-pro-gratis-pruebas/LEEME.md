# Sonda de la revisión v7.87 (spec 6ad) · solo lectura

Informe: `../v787-pro-gratis-invariante-revision-2026-11-01.md`.

1. `git archive a94813a5` en una carpeta `<trabajo>/v786`. Copiala a `<trabajo>/v787min` y corré `python minima_6ad.py <trabajo>/v787min/app/index.html`.
2. `N_ESTADOS=200 PRUEBAS=<trabajo>/v786/pruebas CHROME=<chromium> python toggle.py <trabajo>/v786/app salidas/toggle_v786.json` (y lo mismo con `v787min`).
3. `python compara_6ad.py salidas/toggle_min.json` y `python quincena_reglas.py salidas/toggle_min.json`.

Cuando App construya la v7.87, corré el paso 2 sobre su rama y el paso 3 sobre esa salida: «prendido_vs_apagado» y «contra_el_modelo» tienen que salir vacíos.
