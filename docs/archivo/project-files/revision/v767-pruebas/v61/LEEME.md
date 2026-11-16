# Pruebas del revisor · borrador v7.67 versión 6.1 · 21 oct 2026

Solo leen la app. Corren sobre el PRO (`proto/v770` @ `8c7d826`). El informe está en `../../v767-revision-yapagaste-v61-2026-10-21.md`.

Chromium: `CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome`. Reloj fijo a las 10:00, hora de Costa Rica. La app sale de `git archive 8c7d826 app`. Las copias que imitan M1 van a una carpeta temporal y se borran.

| Archivo | Qué hace | Cómo se corre |
|---|---|---|
| `e19b_rev.py` | Los tres mutantes nuevos de K4 contra la copia buena (las cuatro llamadas de `shPay` con el mes de la fila y `payConfirm` con el pago de noviembre guardado el 1 de noviembre). Tres casos en cada copia: ₡20,000 en la hoja de noviembre (la línea que elige `upd`); ₡55,500 con la fecha cambiada al 15 de octubre (`sync`); y la hoja anotada, con las filas del 30 de octubre y del 1 de noviembre y «Terminás» | `APP_HTML=… CHROME=… python3 -I e19b_rev.py` |

`mut_sync_fecha` es la copia que el borrador dice «no corrida»: `sync` usa el mes de la fila cuando cambia el monto y el de la fecha cuando cambia la fecha.

Las pruebas de la versión 6 (`sondas_v6.py`, `e19_rev.py`, `e20_rev.py`, `e20_sinpro.py`) están en `../v6/`.

En `salidas/`: `e19b_rev.json` y `ejemplos767_v61.json`, la salida del `ejemplos767.py` de App (versión 6.1, `c061143`) corrido por el revisor sobre el PRO.
