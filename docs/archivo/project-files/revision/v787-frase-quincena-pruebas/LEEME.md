# Sonda · la frase de la quincena desde el 16 (6ad.2, v7.87)

Revisión, 1 nov 2026. Informe: `../v787-frase-quincena-16-revision-2026-11-01.md`.

- `modelo_v787b.py`: el modelo, escrito desde el texto de 6ad.2 (no del código).
- `toggle_v787b.py`: arma estados al azar y lee la app con el PRO apagado y prendido. Uso: `N_ESTADOS=560 PRUEBAS=<pruebas> CHROME=<chrome> python toggle_v787b.py <app> <salida.json>`. Los relojes salen de `RELOJES` (si no, los 14 de siempre).
- `compara_v787b.py`: compara la salida contra el modelo, incluida la frase en pantalla. Uso: `python compara_v787b.py <toggle.json>`.
- `versiones.py`: compara la base y el código nuevo caso por caso. Del 1 al 15 no puede cambiar nada. Uso: `python versiones.py <toggle_base.json> <toggle_nuevo.json>`.
- `frases.py`: las reglas A–D desde el 16, y la nota E. Uso: `python frases.py <toggle.json>`.
- `casos_fijos.py`: los 10 casos a mano, una app por corrida. Uso: `PRUEBAS=<pruebas> CHROME=<chrome> python casos_fijos.py <app>`.
- `salidas/`: lo que dio cada corrida (`*_nuevo` = `2883cd89`, `*_base` = `2b880849`, `casos_mut4` = el mutante sin `h===1&&` en `short`).
- `pruebas_log/`: `gratis.py`, `v780test.py` y `v770test.py` en `2883cd89`.

`<trabajo>` reemplaza la carpeta de trabajo de la sesión.
