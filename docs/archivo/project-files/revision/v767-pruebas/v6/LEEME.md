# Pruebas del revisor · borrador v7.67 versión 6 · 21 oct 2026

Solo leen la app. Corren sobre el PRO (`proto/v770` @ `8c7d826`), donde se construye la v7.67. El informe está en `../../v767-revision-yapagaste-v6-2026-10-21.md`.

Chromium: `CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome`. Reloj fijo a las 10:00, hora de Costa Rica. La app sale de `git archive 8c7d826 app`. Las copias que imitan M1 van a una carpeta temporal y se borran.

| Archivo | Qué hace | Cómo se corre |
|---|---|---|
| `sondas_v6.py` | P1 contra el oráculo (cada fila sin pagar de octubre anotada con «Ya pagué», hoja sin tocar; filas del 1 de noviembre). Las 6 variantes de la v5, más `app6`: el `P1PAR_V6` de App leído con `ast` de su `ejemplos767.py`, sin correrlo. A: los 120 estados de la v5 (semilla 76705). A2: los 5 casos fijos. A3: estados nuevos (semilla 76706) con compras a cuotas, pólizas con céntimos, pago al mes con céntimos y hoy del 29 al 31 | `APP_HTML=… CHROME=… APP6=…/ejemplos767.py python3 -I sondas_v6.py 120 60`. El `ejemplos767.py` sale de `git show 3ceb1c75:docs/investigacion/2026-10-20/v767/ejemplos767.py` |
| `e19_rev.py` | Conflicto 12. La hoja «Ya pagué» de noviembre abierta el 30 de octubre (E1) en cuatro copias: como hoy, el mes de la fila solo al abrir, al abrir más `upd`, y las cuatro llamadas. Sin tocar y escribiendo el monto. Anota el pago y lee «Terminás» el 30 de octubre, el 1 y el 2 de noviembre. Un pago de ₡20,000 (menos que el interés) para ver la línea que elige `upd`. Oráculo: lo de noviembre anotado el 1 de noviembre en el PRO tal cual | `APP_HTML=… CHROME=… python3 -I e19_rev.py` |
| `e20_rev.py` | Pregunta 6 (Y25). La cajita del PRO (`proBox`) y los días cada día de octubre, con el 30 guardado y con el 15 de verdad (la persona de E20) | `APP_HTML=… CHROME=… python3 -I e20_rev.py` |
| `e20_sinpro.py` | Lo mismo sin el PRO: «Por día» (`dayAmount`) | `APP_HTML=… CHROME=… python3 -I e20_sinpro.py` |

`sondas_v5.py` está en `../v5/`. Lo corrí sin cambios sobre el PRO.

En `salidas/`: `sondas_v5_pro.json` (el de la v5 sobre el PRO), `sondas_v6_pro.json`, `e19_rev.json`, `e20_rev.json` y `e20_sinpro.json`.
