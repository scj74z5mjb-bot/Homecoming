# Pruebas del revisor · v7.67 «¿Ya pagaste?», borrador v4 (b3b4870) · 20 oct 2026

Informe: `../../v767-revision-yapagaste-v4-2026-10-20.md`. Todo solo lee; ninguna toca el repo ni la app original (las copias van a una carpeta temporal).

| Archivo | Qué hace | Cómo se corre |
|---|---|---|
| `sondas_v4.py` | A1: P1 sin el atajo de `monthEnd` contra el oráculo (anotar octubre con «Ya pagué» y leer el 1 de noviembre), en estados al azar sin pagos en el mes; si «Terminás» cambia al quitar el atajo. A2: febrero sin pagos (el atajo con la 3b E). B1: el orden de «Sí» en febrero. B2: la 1 B con la fila de hoy a medias. C1: E9 y la 3a A con C y D. C2: «F1 sin "o después"» con la 3b E | `APP_HTML=/ruta/app/index.html CHROME=/ruta/chrome python3 sondas_v4.py 60` (unos 4 min) |
| `sondas_v4b.py` | F1: el caso de la Tienda que quedó atrás (día 15) con C, D y E, y lo que pasa después. F2: C con candado por deuda y la 1 B, en E3 | igual, sin el número (1 min) |
| `sondas_v4c.py` | Los 60 estados de A1 otra vez, con el interés que falta redondeado como la hoja (`estInterest`) | `… python3 sondas_v4c.py salidas/sondas_v4.json` |

`salidas/`: lo que dio cada uno contra `proto/v764` @ `f4a47a6` (md5 de `index.html` c9c1d0b9e140d89d579ce63b2492b914). Sin errores de consola en ninguna corrida.
