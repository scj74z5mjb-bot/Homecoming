# Pruebas del revisor, v7.70 PRO, borrador v5 (`370930f`), 20 oct

Informe: `/mnt/project-files/revision/v770-revision-pro-v5-2026-10-20.md`. Solo lectura: nada de esto va al repo sin que App lo pida. Las de la v4 y la v3 están en `../v4/` y `../`.

| Archivo | Qué hace | Cómo se corre |
|---|---|---|
| `sondas_v5.py` | En Chromium sobre la app: S4 (la última deuda liquidada con más de su parte) y S5 (una deuda liquidada de más el 5 y la última pagada con lo que pide). Paga por la hoja de pago (`shPay` + `payConfirm`) y da las cajitas de N6 con tres lecturas de las filas pagadas: la parte del plan (F), lo pagado sin deudas con saldo (P) y la excepción de la v4 (E) | `APP_HTML=… CHROME=… python3 sondas_v5.py` |
| `salidas/sondas_v5.out` | Lo que dio | |
| `salidas/m29-bien.out` | El `m29.py` de App de 370930f, sin cambios: pasa | `APP_HTML=… CHROME=… python3 m29.py` |
| `salidas/mut_*.out` | Las copias mutadas de ese `m29.py` | ver abajo |

Copias mutadas de `m29.py` (no se guardan aquí; se hacen sobre el de 370930f):
- M50: `if mut == 'M50' and not r['live']:` → `if not r['live']:`. Para en el control con `(100000, 200000)`.
- M50 sin el control: lo mismo y sin los tres `assert` del caso `sin_tarjeta` (`q_bien`, `q_M29`, `q_M50`). Para en S1 con `('S1', (50000, 500000), (100000, 450000))`.
- M50 sin el control ni S1: lo mismo y el `for` de pagar la última solo con S3. Para en S3 con `('S3', (70000, 480000), (100000, 450000))`.
- M29: `return min(r['debt'], r['sumLe15'])` → `return r['sumLe15']`. Para con `(-200000, 750000)`.
- M29 solo en la cubierta: lo mismo solo si `r['mode'] == 'covered'`. Para con `(40000, 510000)`.

Se corrió contra `proto/v764` @ `f4a47a6` (`app/index.html`, md5 c9c1d0b9e140d89d579ce63b2492b914), con reloj fijo y hora de Costa Rica.
