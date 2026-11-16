# Revisión de la cuenta · K003 y K002 · pruebas (30 oct 2026)

Informe: `../k002-k003-revision-2026-10-30.md`.

Son sondas de revisión, no pruebas para subir. Miden la app de `proto/v7811` @ 7e41b9df (v7.81.1) y seis copias con las propuestas puestas a mano.

## Archivos

- `variantes_k.py`: arma las 7 copias desde la carpeta `app/` de 7e41b9df (no van aquí: pesan 8 MB cada una). Cada cambio reemplaza un texto que aparece una sola vez; si no, para.
  - **v0:** la app tal cual.
  - **v1:** K003 estrecha: la parte de deudas es mín(pago al mes, lo que pide «Pagos de este mes») − resto; sin deudas con saldo, el ✓ sale siempre.
  - **v2:** K003 amplia: la parte de deudas es lo que pide «Pagos de este mes» − resto; el mismo ✓.
  - **v3:** K002 en la fuente: el pago que deja menos de `DEUDA_EN_CERO` deja la deuda en 0 y guarda los céntimos en el pago (`cero`); «Deshacer» los devuelve.
  - **v4:** K002 al leer: `liveName`, la fila del mes, `live` de `monthParts` y los dos stickers usan saldo < `DEUDA_EN_CERO`; el saldo guardado no cambia.
  - **v5:** v1 + v3.
  - **v6:** v2 + v3, el paquete que se recomienda.
- `sonda_k.py`:
  - K003: 15 casos (último mes, cuotas, PRO, D1 cubierto, deuda quitada, pago al mes bajo los mínimos y controles). Desde la corrida de v6 trae dos más: D1 cubierto con la cuota pagada y pago al mes en ₡0.
  - K002: 4 casos (₡0,40, ₡0,60, ₡0,60 con otra deuda, dólares). Cada uno se lee el 2 de octubre y el 2 de noviembre, y se prueba «Deshacer».
  - `SOLO=caso1,caso2` corre solo esos casos de K003. `TIEMPO=1` mide 500 llamadas a `monthParts()`.
- `ver_k2.py` y `comparar.py`: imprimen las salidas.
- `salidas/`: un JSON por copia (`v0`…`v6`), los casos extra con el tiempo (`x_v0`, `x_v2`, `x_v5`, `x_v6`) y la salida de `mathcheck.py` contra v0, v5 y v6 (idénticas).

## Cómo correrlas

Con la carpeta `pruebas/` de 7e41b9df (`PRUEBAS=`):

```
python variantes_k.py <app de 7e41b9df> <carpeta de copias>
CHROME=/ruta/chrome PRUEBAS=<pruebas de 7e41b9df> python sonda_k.py <carpeta de copias>/v2 salidas/v2.json
python comparar.py v0 v1 v2        # desde la carpeta que tiene salidas/
python ver_k2.py salidas/v3.json
```

Se apoyan en `pruebas/v765/_v765.py` y `pruebas/v764/_v764.py`: reloj fijo (2 oct 2026, 10:00, Costa Rica) y estado en localStorage desde una página del mismo origen.

Los pagos se anotan como la hoja «Ya pagué»: el monto de la fila (o uno escrito), el interés que propone la hoja (`payInt`) y `payCommit`.

## Revisión de la v7.82.1 (30 oct, después de construir)

Informe: `../v7821-k002-k003-revision-2026-10-30.md`. Se corrió `sonda_k.py` sin cambios contra la v7.82 (`proto/v782-app` @ 6edf12b6) y la v7.82.1 (`proto/v7821` @ eec623f9).

- `cerofix.py`: estados guardados con saldos chicos (₡0,40, ₡0,004, 1e-12, ₡0,40 con solo un pago «extra», $0,60). Mira el saldo, `cero`, `okShared`, `okFile`, el sticker y `S.earned`, «Deshacer» y restaurar un respaldo con ₡0,40.
- `revision-v7821.sh`: cómo se corrió todo (las dos sondas, las pruebas de App, mathcheck y la batería).
- `salidas/v7821_*`: sonda (`sonda_base`, `sonda_new`, `tiempo_new`), `cerofix_base`, `cerofix_new` y `cerofix_fix` (la v7.82.1 con el arreglo F1 del informe), las pruebas de App (`app_k003_new`, `app_k003_base`, `app_k002_new`, `app_k002_base`, `app_k002_fix`) y mathcheck contra las dos. `salidas/v7821f1_*`: lo mismo contra F1 construido (e5df7ae4); `k002_eec` es la prueba nueva contra eec623f9, sin F1.
