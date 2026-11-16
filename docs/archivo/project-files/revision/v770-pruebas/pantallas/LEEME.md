# Pruebas del revisor · PRO v7.70 · arreglos de pantalla (b8f651e y 8cf3252) · 21 oct 2026

Estas pruebas solo leen la app. El informe es `../../v770-revision-pro-pantallas-2026-10-21.md`.

Los árboles salen de `git archive <commit> app pruebas servidor`, cada uno en su carpeta. Las corrí con el Chromium de Playwright (`CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome`) y en la zona America/Costa_Rica. La letra angosta es `FONTCONFIG_FILE=<pruebas>/letra-angosta.conf`.

| Archivo | Qué hace | Cómo se corre |
|---|---|---|
| `c05_corre.py` | Corre t70-c05 de App en 0a2f2ed y en b8f651e, con las dos letras. Después corre la línea base (t70-r07, r09, r10 y r10b) y mis 6 mutantes C1 (los textos de `../construido/hacer_mutantes70.py`) sobre b8f651e. Cada mutante va con la prueba de App que lo tiene que agarrar. | `VIEJA=…/0a2f2ed/app NUEVA=…/b8f651e/app PRUEBAS=…/b8f651e/pruebas CHROME=… python3 -I c05_corre.py SALIDA.json`, con `hacer_mutantes70.py` en la misma carpeta |
| `wi_compara.py` | Abre ¿Y si…? en dos versiones a la vez. Usa 300 estados al azar (los de `../construido/r70_cuenta.py`, semilla 6511), las 4 opciones y 19 entradas por estado. Compara el texto entero del resultado y cuenta las filas de cajitas con los números a distinta altura. | `VIEJA_HTML=…/b8f651e/app/index.html NUEVA_HTML=…/8cf3252/app/index.html CHROME=… python3 -I wi_compara.py 300`, con `r70_cuenta.py` y `modelo70.py` en la misma carpeta |
| `sonda_unapalabra.py` | Usa el arranque de t70-c05: los datos de ejemplo, el PRO prendido y la quincena. Mide las parejas de cajitas de Tu plata, Hoy y 8 hojas (¿Y si…? incluida) a 360, 375, 390 y 440 px, en español y en inglés. Anota los renglones de cada rótulo, la distancia del texto al número y la altura de los números. Marca como mala una pareja con un rótulo de una sola palabra en menos renglones que el otro, o con los números a más de 1 px. | `PRUEBAS=…/<commit>/pruebas APP=…/<commit>/app CHROME=… python3 sonda_unapalabra.py` |

En `salidas/`:

- `c05_corre.json`: A3 y A4 del informe.
- `c04_b8f651e.json`: t70-c04 sobre b8f651e. Pasa. Lo uso para la nota N2.
- `c06_<commit>_<letra>.json`: t70-c06 de 8cf3252 contra la app de cada commit (B3).
- `sonda_<commit>_<letra>.json`: B4. En 8cf3252 la sonda sigue marcando «Spent» porque está en 1 renglón al lado de uno de 2. Ese es su criterio. Ahora la distancia es 10 px y los números están a la misma altura. Lo que pide el spec nuevo es eso.
- `wi_compara.json`: B2.
- `b8f651e/` y `8cf3252/`: mis pruebas de `../construido/` sobre cada commit (`r70_cuenta.py 1500`, `r70_fijos.py`, `r70_r6.py 400` y el `mathcheck.py` del árbol con `APP_HTML` apuntando a su app).

t70-c06 y `wi_compara.py` no dieron errores de consola ni de página. La sonda no junta esos errores.
