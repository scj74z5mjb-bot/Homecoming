# Suite de la v7.60 con los arreglos por la letra (13 oct)

Solo Chromium; **no comprobado en WebKit ni en iPhone (SF Pro).**

- `../suite760b/`: fase 1 (26 pruebas) sobre `beta-prueba` local @ 6312076. Limpia. La fase 2 se cortó (señal externa) y quedó vieja: no cuenta.
- `suite760c/` (letra del contenedor, Inter) sobre @ ae7a121 (con la fila del total, u14 y `letratest`): las de Tu plata de la fase 1 (`v734test`, `v710`, `botonestest`, `margenestest`), la fase 2 entera, la fase 3 entera y `letratest`. Todas con código 0 salvo `flechatest` (abre WebKit siempre); su parte de Chromium: `flechatest-chromium.txt`, `TODO_OK`. `v758test` p20 pasa (spec D9 arreglado).
- `suite760c-angosta/` (Liberation Sans, `FONTCONFIG_FILE=pruebas/letra-angosta.conf`): `achtest`, `etiquetadtest`, `rtest`, `botonestest`, `margenestest`, `v710`, `tuitest`, `letratest`. Todas limpias.
- Entre 6312076 y ae7a121 solo cambió CSS de Tu plata a ≤340 px (la fila del total) y pruebas; por eso de la fase 1 se repitieron solo las de Tu plata y medidas.
- Valores leídos (no solo el código): sin `ok_` en falso salvo `okShared`/`okFile` (datos rechazados a propósito), sin errores de consola.
