# Revisión de la cuenta · v7.80 construida · pruebas (29 oct 2026)

Informe: `../../v780-revision-cuenta-construida-2026-10-29.md`.

Son sondas de revisión, no pruebas para subir. Miden la app de `proto/v780-wip` @ 83a5c65c. Se apoyan en la prueba independiente de `origin/proto/v780-pruebas` @ 80ae809e (`pruebas/v780/` y `pruebas/v764/`).

## Archivos

- `sonda_cuadra780.py`: que todas las pantallas digan el mismo «Lo que te queda» con todo junto (deudas y ahorro a medias, gasto del año, X < 0, «Otros», la quincena). También B8 en dólares y lo básico con céntimos.
- `parche_80q.py`: arma una copia de `pruebas/` con las lecturas de pantalla de 80-Q1, 80-Q6, 80-Q8, 80-Q9, 80-Q10 y el contrato de las barritas del 29 oct. No toca el modelo de la cuenta. Cada cambio reemplaza un texto que aparece las veces dichas; si no, para.
- `mutantes_app.py`: 4 copias de la app con un error cada una (`queda_sin_G`, `total_sin_signo`, `cajita_con_de`, `barrita_a0_llena`). Cada cambio reemplaza un texto que aparece una sola vez.
- `sonda_quitar.py`: a dónde vuelve la persona después de «Quitar» un gasto abierto desde «Ver los 4 gastos».
- `parche_2b3b.py`: va encima de la copia de `parche_80q.py` y agrega las lecturas de 2B (barrita rayada) y 3B (nombre de la fila #bgMore). Es para 52f06863.
- `sonda_3b.py`: el nombre de la fila #bgMore en sus 3 casos y con Sg = M justo, en ES y EN. Usa el estado de `sonda_cuadra780.py`.
- `salidas/` de 52f06863:
  - `prueba_al_dia_52f0.json`: los 13 casos con las dos copias encima (pasan 12; en c11 queda 1 de 104 claves).
  - `control_2b3b_sobre_83a5.json`: la misma copia sobre 83a5c65c, que no tiene 2B ni 3B (tiene que fallar, y falla).
  - `cuadra_52f0.json` y `fila_3b_52f0.json`.
- `salidas/` de 83a5c65c:
  - `cuadra_83a5.json`: la sonda de arriba.
  - `quitar_83a5.json`: «Quitar».
  - `prueba_original_83a5.json`: los 13 casos de la prueba tal cual (pasan 5, fallan 8).
  - `prueba_al_dia_83a5.json`: los 8 casos que fallaban, con la copia al día (pasan 7; en c11 queda 1 de 104 claves).
  - `mutantes.json`: lo que dijo la copia al día con cada error (c03 y c13).

## Cómo correrlas

Con la carpeta `pruebas/` de `origin/proto/v780-pruebas` (`PRUEBAS=`, o `../t/pruebas` al lado):

```
python parche_80q.py <pruebas original> <pruebas al día>
cd <pruebas al día> && CHROME=/ruta/chrome SOLO=c02,c03,c05,c06,c07,c08,c11,c13 python v780test.py <app de 83a5c65c>
python mutantes_app.py <app de 83a5c65c> <carpeta de copias>
cd <pruebas al día> && CHROME=/ruta/chrome SOLO=c03,c13 python v780test.py <carpeta de copias>/queda_sin_G
CHROME=/ruta/chrome PRUEBAS=<pruebas original> python sonda_cuadra780.py <app de 83a5c65c> salidas/cuadra_83a5.json
CHROME=/ruta/chrome python sonda_quitar.py <pruebas al día> <app de 83a5c65c> salidas/quitar_83a5.json
```

El reloj queda fijo el 28 oct 2026, 10:00, Costa Rica. El estado se escribe en localStorage desde una página del mismo origen. Los service workers están bloqueados.
