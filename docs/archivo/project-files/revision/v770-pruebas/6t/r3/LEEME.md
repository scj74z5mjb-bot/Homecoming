# Revisión de la cuenta · 6t.7 · pruebas (28 oct 2026)

Informe: `../../../v770-revision-6t7-2026-10-28.md`.

Son sondas de revisión, no pruebas para subir. Miden la app de `proto/v7702-codigo` @ f296a9af (v7.70.2) y tres copias con la regla de 6t.7 puesta a mano.

## Archivos

- `variantes.py`: arma las 4 copias desde la carpeta `app/` de f296a9af.
  - **v0:** la app tal cual.
  - **v1:** la regla solo en la suma de `monthParts`.
  - **v2:** la regla en la fila (`all:true` y `rest`, como la marca), con saldo ≤ 0,005.
  - **v3:** como v2, con saldo < ₡1, el umbral de `liveName`.
  Cada cambio reemplaza un texto que aparece una sola vez; si no aparece una vez, para.
- `sonda_6t7.py`: 16 casos. Son X29, X29 con el PRO, el Préstamo sin pagar, la quincena con Visa el 10 y el Préstamo el 20, la plata extra, quitar la deuda, céntimos, «Sí, era todo» y después ₡0, el último mes del plan, «Deshacer» y el mes siguiente.
- `sonda_6t7_b.py`: 6 casos de céntimos. Son la pregunta «¿Pagaste todo?» con ₡30,000.40 y con ₡30,000, y el mes siguiente con ₡0,40 y ₡0,60.
- `salidas/`: un JSON por copia (`v0`…`v3`, y `b_v0`, `b_v2`, `b_v3` de la segunda tanda).

## Cómo correrlas

Con la carpeta `pruebas/` de f296a9af al lado (`../pruebas`, o `PRUEBAS=`):

```
python variantes.py <app de f296a9af> <carpeta de copias>
CHROME=/ruta/chrome python sonda_6t7.py <carpeta de copias>/v2 salidas/v2.json
CHROME=/ruta/chrome python sonda_6t7_b.py <carpeta de copias>/v3 salidas/b_v3.json
```

Se apoyan en `pruebas/v765/_v765.py` y `pruebas/v764/_v764.py`. Esos archivos ponen el reloj fijo (2 oct 2026, 10:00, Costa Rica) y escriben el estado en localStorage desde una página del mismo origen.

## Qué lee cada caso

- `monthPayments()`: id, monto, pagada, lo pagado, la parte, `all` y `rest`.
- `monthParts()` y `freeCash()`.
- Las filas «Tus deudas» de «Tu mes» y el total.
- «Terminás» (`planEndQ`), los saldos de `monthEnd` y `moreTo`.
- La quincena (`proQuin`) y `liveName`.
- Los errores de consola.

En los casos de la pregunta, `extra` es lo que devuelve `payAsk`.
