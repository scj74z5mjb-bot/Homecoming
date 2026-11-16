# Sonda de la revisión de la v7.87 construida · solo lectura

Informe: `../v787-construida-revision-2026-11-01.md`.

1. `git archive a52528d2` en `<trabajo>/v787` (y `98d4c3f3` en `<trabajo>/v786b`, para ver que la sonda detecta la diferencia).
2. `N_ESTADOS=300 PRUEBAS=<trabajo>/v787/pruebas CHROME=<chromium> python toggle_v787.py <trabajo>/v787/app salidas/toggle_v787.json`
3. `python compara_v787.py salidas/toggle_v787.json`: «prendido_vs_apagado», «contra_el_modelo», «quincena_no_cuadra» y «sin_S.pro» tienen que salir vacíos.
4. `b0_puerta.py`: la puerta «Repartí lo básico en grupos ›» de la tarjeta sin grupos abre la hoja con los montos guardados (lo que c11 no alcanza a tocar).

`pruebas_log/`: la salida de `v780test.py` (V780_N=50), `v770test.py`, `invariantes.py` y `mathcheck.py` en la v7.87.
