# Pruebas del revisor · v7.67 «¿Ya pagaste?», borrador v3 (506a829) · 20 oct 2026

Informe: `../v767-revision-yapagaste-2026-10-20.md`. Todo solo lee; ninguna toca el repo.

| Archivo | Qué hace | Cómo se corre |
|---|---|---|
| `modelo_b.py` | Modelo propio en Python (sin el JS): E5c otra vez; una persona que abre la app todos los días o cada 5 días y cambia el día de pago una vez (regla B con la marca de Y5; regla A con «no es» y con «es posterior»); casos fijos y mutaciones de K1 y K2 | `python3 modelo_b.py` (unos 20 s) |
| `k3_dia_b.py` | Con la regla B, ¿qué filas tienen un día distinto del que daría `dueThisMonth`? | `python3 k3_dia_b.py` |
| `sondas_v767.py` | Copias temporales de la v7.64 con M1 emulado (el pago adelantado con fecha del día 1 de su mes; F1′ y F1′ b como están escritos; y copias sin uno de los dos). Casos C1 a C5 | `APP_HTML=/ruta/app/index.html CHROME=/ruta/chrome python3 sondas_v767.py` |

`salidas/`: lo que dio cada uno contra `proto/v764` @ f4a47a6 (md5 de `index.html` c9c1d0b9e140d89d579ce63b2492b914), más `ejemplos767_v764.json` (el script de App, sin cambios). Sin errores de consola en ninguna corrida.

En `modelo_b.json`, `4_fallas` lista dos casos: son el hallazgo 5 (la condición «no es» de la regla A repite el mes), no errores del modelo.
