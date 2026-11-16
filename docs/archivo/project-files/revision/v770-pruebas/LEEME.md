# Pruebas del revisor, v7.70 PRO (borrador v3, `f3cc49b`), 20 oct

Informe: `/mnt/project-files/revision/v770-revision-pro-2026-10-20.md`. Solo lectura: nada de esto va al repo sin que App lo pida.

| Archivo | Qué hace | Cómo se corre |
|---|---|---|
| `modelo770.py` | Mi modelo de pro-reglas §3 y de la sección 2 del borrador: lector del monto (R2), período y d, lo gastado, «Por semana», la semana, las barras, las quincenas (R10) y las frases (12 A y las lecturas de P3). Enteros. Copia de la app solo `numS` | lo usan los otros |
| `mut770.py` | 1) los números del borrador; 2) M1–M30 con los casos de C1–C6 (cuáles atrapan cada mutación); 3) M17 y `Math.ceil` minuto a minuto en octubre; 4) invariantes en 200,000 casos al azar (semilla 770) | `python3 mut770.py` |
| `numS_cruce.js` | El `numS` de la app contra la copia de `modelo770.py` (24 cadenas) | `node numS_cruce.js /ruta/app/index.html > x.json` y comparar (ver el informe) |
| `sonda_k5.py` | Corre `monthPayments()`, `monthParts()` y `d1State()` de la app en Chromium, con reloj fijo el 10 oct, en 8 estados de deudas (cubierta, reparto, pago de más, sin saldo, a medias, quitada con dos pagos, quitada el 18) | `APP_HTML=… CHROME=… python3 sonda_k5.py` |
| `t10_vivas.py` | `dA`/`dB` con R10 contra «primero las vivas» con las filas de `sonda_k5.py` y `m29.py` | `python3 t10_vivas.py` |
| `salidas/` | `mut770.out`, `sonda_k5.out`, `m29-app.out` (el `m29.py` de App corrido aquí) y `t10_vivas.out` | |

Se corrió contra `proto/v764` @ `f4a47a6` (`app/index.html`, md5 c9c1d0b9e140d89d579ce63b2492b914). `mut770.py` termina con «FALLAS: 1» a propósito: M27 no falla con los casos fijos de C6 (nota 9 del informe).
