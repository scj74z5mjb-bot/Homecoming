# Revisión de la v7.90, montos pegados (6ah.2 D1–D3), 2 nov 2026

- `corre.sh` → `corre.out` y `log_<app>.txt`: `pruebas/v790/arreglos.py` (de 303d89e8) con `SOLO=d1,d2,d3` sobre 303d89e8, a41a34d5, 55402a25, 45206e4f y dos mutantes míos (`mSinD12`: `amtOne` devuelve el texto tal cual; `mSinD3`: sin U+2009 en `PRO_SP`, `PRO_NUM`/`PRO_CH` y el `replace` de `proParse`).
- `log_mFix.txt`: la misma prueba con el arreglo propuesto para C1 (`amtOne(x,k)`; `amtNorm(raw,k)`; `split(amtNorm(raw,!paste))` en `amtEdit`).
- `sonda.py` → `sonda.log`: 86 textos leídos con a41a34d5 y 303d89e8 (`numS`, pegar en un campo vacío y `proParse`).
- `teclado.py` → `teclado.log` y `teclado_mFix.log` (con `VERS=mFix`): un teclado que entrega «1250.» de una vez en «Lo básico».
- `corre2.*`, `log2_*_campostest.txt`, `log3_303d89e8.txt`: `campostest.py` y 7 casos de `v751test.py`.
Para volver a correr: `git archive <commit> app pruebas servidor netlify package.json` en `<trabajo>/k31/<commit>`, y la v7.89 (7e6aba4d) en `<trabajo>/k31/v789/app`. `<trabajo>` es la carpeta temporal de la sesión.
