# Pruebas del revisor, v7.70 PRO, borrador v4 (`38b771e`), 20 oct

Informe: `/mnt/project-files/revision/v770-revision-pro-v4-2026-10-20.md`. Solo lectura: nada de esto va al repo sin que App lo pida. Las de la v3 están en la carpeta de arriba (`../`).

| Archivo | Qué hace | Cómo se corre |
|---|---|---|
| `sondas_v4.py` | En Chromium sobre la app: 1) orden de los pagos tras `bkDownload()`, `#restoreFile` con «Sí» y recargar; 2) pagar la última deuda por la hoja de pago (`shPay` + `payConfirm`), antes y después, con las cajitas de N6 por la regla de la v4 y por las filas; 3) M17 y `Math.ceil` minuto a minuto en octubre con `paydays()` y `daysToPayday()` de la app; 4) `numS` con 10¹² y `mergeList` con un pago de cada teléfono | `APP_HTML=… CHROME=… OUT_DIR=/tmp/x python3 sondas_v4.py` |
| `casos_fijos_v4.py` | Los casos fijos que la v4 copió de las notas 9 a 13, con `../modelo770.py`: M7, M9, M10, M12, M17 (cajita y hoja), M24, M25, M51, M52, M26, M27, M30 | `python3 casos_fijos_v4.py ..` |
| `salidas/` | `sondas_v4.out`, `casos_fijos_v4.out` (0 fallas), y el `m29.py` de App: `m29-bien.out` (pasa) y las tres copias mutadas | |

Las copias mutadas de `m29.py` (no se guardan aquí; se hacen con `sed` sobre el de 38b771e):
- M29: `return min(r['debt'], r['sumLe15'])` → `return r["sumLe15"]`. Para con `AssertionError: (-200000, 750000)`.
- M29 solo en la cubierta: lo mismo, solo si `r["mode"] == "covered"`. Para con `(40000, 510000)`.
- M50: `if mut != 'M50' and not r['live']:` → `if False:`. Para con `(-200000, 500000)`.

Se corrió contra `proto/v764` @ `f4a47a6` (`app/index.html`, md5 c9c1d0b9e140d89d579ce63b2492b914), con reloj fijo y hora de Costa Rica.
