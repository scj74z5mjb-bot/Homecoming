# Suite de la v7.60 (13 oct, chat de la app)

Unión local `beta-prueba` @ 3a2a69b (proto/v760 @ de7990f sobre d525276; sw `homecoming-v7.60`; sin `presupuesto.html`). **No subida**: Wilmer, 9:12 p. m. del 12 oct, «B» (arreglar primero; ESTADO y aviso A017).

Solo Chromium (`MOTORES=chromium MOTOR=chromium`; no hay WebKit en este contenedor): **no comprobado en WebKit ni en iPhone.** Guion: `correr-suite.sh` (una prueba tras otra, tope 45 min por prueba). La letra de `sans-serif` en este contenedor es Inter. Las 51 de CLAUDE.md, en `resumen.tsv` (prueba, código, segundos).

- 46 limpias (valores leídos: sin `ok_` en falso salvo `okShared`/`okFile`, que son datos rechazados a propósito; sin errores de consola).
- 5 en rojo, todas iguales en la v7.59.1 publicada (d525276): `achtest`, `etiquetadtest`, `rtest` r05 y `tuitest` u14 (la letra; con Liberation Sans pasan) y `v758test` p20 (lee el spec de la rama de trabajo). Detalle y arreglo propuesto: `../tres-fallas-fuente/LEEME.md`.
- `flechatest` sale con código 1 porque siempre abre WebKit; su parte de Chromium, corrida aparte, da `TODO_OK`.
- `paso3test-webkit-falta.txt`: la primera corrida sin `MOTOR=chromium` (intentó WebKit); la buena es `paso3test.txt` («CASOS 10 MALOS 0»).
- `iniciotest-mezclada.txt` y `ntest-mezclada.txt`: corrieron a la vez con una copia de la suite que lancé por error (registro 7b, 13 oct); repetidas solas: `iniciotest.txt` y `ntest.txt`, «TODO PASA».
