# Pruebas del revisor · v7.67 «¿Ya pagaste?», borrador v5 (6eab8d6) · 21 oct 2026

Informe: `../../v767-revision-yapagaste-v5-2026-10-21.md`. Todo solo lee. Ninguna prueba toca el repo ni la app original: la copia que imita M1 va a una carpeta temporal.


| Archivo | Qué hace | Cómo se corre |
|---|---|---|
| `sondas_v5.py` | A: P1 en seis variantes (c, h, r, hoja, hs, hsr; ver el encabezado) contra el oráculo, en estados al azar con pagos en octubre, en colones y en dólares, en los modos normal, tope y covered. A2: casos fijos (E13 sin pagos, E13 con un pago a medias, el tope, dos casos covered). B: las filas y `rows.done` en el modo covered. C: la 4B sin puerta después de contestar | `APP_HTML=…/app/index.html CHROME=…/chrome python3 -I sondas_v5.py 120` (unos 4 min) |
| `funciones.py` | Saca el cuerpo de cada función por nombre y da su línea y su md5 en cada copia | `python3 -I funciones.py A.html B.html C.html -- monthEnd payInt …` |
| `funciones_lib.py` | La misma función `cuerpo()`, para importar | — |
| `difffun.py` | Diff de una función entre dos copias, cortado en `;` | `python3 -I difffun.py A.html B.html nombre` |
| `marca.js` | Cómo se comparan las marcas de la 3A y la 3B con `<` y `>` en JavaScript (sin marca, rota, de la otra forma) | `node marca.js` |

`salidas/`:
- `sondas_v5.json`: la corrida con las seis variantes (120 estados, semilla 76705). `sondas_v5_sin_hsr.json`: la corrida anterior, sin la variante hsr.
- `lineas.txt`: línea y md5 de 32 funciones en la v7.64, la v7.66 y el PRO. **Los números son de las copias sin la línea del arte: la línea real es uno más.**
- `marca.txt`: la salida de `marca.js`.

Sin errores de consola en ninguna corrida.
