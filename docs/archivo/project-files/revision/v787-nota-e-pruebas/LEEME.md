# Sonda · nota E: desde el 16, G se reparte por fecha (6ad.2, v7.87)

Revisión, 1 nov 2026. Informe: `../v787-nota-e-revision-2026-11-01.md`.

- `modelo_v787c.py`: el modelo, escrito desde el texto de 6ad.2 en `ef0178af` (no del código). Calcula `G1`, `G2`, `O1`, las cajitas, la frase y el nombre de la fila de cada caja de la hoja.
- `toggle_v787c.py`: estados al azar, leídos con el PRO apagado y prendido (lee también `G1`, `G2` y `O1`). Uso: `N_ESTADOS=840 PRUEBAS=<pruebas> CHROME=<chrome> python toggle_v787c.py <app> <salida.json>`.
- `compara_v787c.py`: contra el modelo, con las dos cajas de la hoja; `G2 ≥ 0`; `L` después del 15 → `G1 = 0`; la suma. Uso: `python compara_v787c.py <toggle.json>`.
- `versiones_c.py`: `2883cd89` contra `ce596867`, separado en del 1 al 15, desde el 16 con `G1 = 0` y desde el 16 con `G1 > 0`. Uso: `python versiones_c.py <toggle_base.json> <toggle_nuevo.json>`.
- `frases_c.py`: reglas A–D, la suma en pantalla y la dirección (E2). Uso: `python frases_c.py <toggle.json>`.
- `casos_fijos_c.py`: 15 casos a mano, con la hoja. Una app por corrida. Uso: `PRUEBAS=<pruebas> CHROME=<chrome> python casos_fijos_c.py <app>`.
- `salidas/`: `*_nuevo` = `ce596867`, `*_base` = `2883cd89`; `casos_mE1`, `casos_mE2` y `casos_mE3` son los tres mutantes del informe (sección 4).
- `pruebas_log/`: `gratis.py`, `v780test.py` y `v770test.py` en `ce596867`.

`<trabajo>` reemplaza la carpeta de trabajo de la sesión.
