# Ajustes aj-2 sobre la v7.63 (17 oct)

Pedido: la directora, por App, para la tanda de la v7.64 (plan C26 y P24). Dice: «lo de la hoja «Más» repartido en filas («Archivos >», «Datos de ejemplo >», «Ver el recorrido otra vez >»), el orden de las filas y dónde va la moneda», a 440 × 956.

## Qué es
- `aj2.py` cambia una copia de `origin/proto/v763:app/index.html` (md5 97bba657). No toca la matemática ni el respaldo.
- `MONEDA=pagina python3 -I aj2.py …` arma la otra variante: los cinco símbolos a la vista en la página, como en la aj-2 de la maqueta N.
- `capturas.py` toma las capturas de la v7.63 de hoy y de las dos variantes, a 440 × 956 (iPhone 17 Pro Max), de día y de noche. Las hojas nuevas se abren tocando su fila.
- Capturas en `/mnt/project-files/diseno/aj2-17oct/`:
  - `hoy-ajustes-*` y `hoy-mas-*`: la v7.63.
  - `aj2-ajustes-*`, `aj2-moneda-*`, `aj2-ejemplos-*` y `aj2-archivos-*`: la maqueta con «Moneda ›» como fila.
  - `aj2pag-ajustes-*`: la variante con la moneda en la página.
- Para verla en el navegador: `git archive origin/proto/v763 app | tar -x -C carpeta`, después `python3 -I aj2.py carpeta/app/index.html`, y abrir Ajustes.

## Lo que cambia
1. **«Más ›» desaparece.** Sus cosas pasan a ser filas de Ajustes, en este orden, debajo de Idioma y Tema:
   - Moneda › (con el símbolo a la derecha)
   - Datos de ejemplo ›
   - Archivos ›
   - Ver el recorrido otra vez ›
   - Contanos › (con su bajada), de última, como pide U4.
2. **«Borrar todo y empezar de cero»** va al final de la hoja «Archivos», en rojo, como estaba al final de «Más». Así «Contanos» queda de última en Ajustes (U4). Queda debajo del «Atrás» de abajo, igual que en «Más» de la v7.63; si se prefiere «Atrás» al final (6m.13), es mover una línea.
3. **Moneda, Datos de ejemplo y Archivos abren una hoja** con «‹ Atrás» arriba y «Atrás» abajo, igual que «Tu respaldo» en la v7.63 (spec 6m.13). Por dentro tienen lo mismo que tenían en «Más».
4. **«Ver el recorrido otra vez»** arranca el recorrido, como el botón que tenía «Más».
5. **«Contanos ›»** usa los textos de U4 (spec, Wilmer 6 oct). En la maqueta sale siempre y no abre nada; en la app va detrás de `BETA=true` (U4).
6. **«Tu respaldo ›»** sigue escondida en la beta (U1, `SW_RESPALDO=false`).
7. **Las tres hojas nuevas llevan los colores de Ajustes** (spec 6l T4a): sus claves empiezan con `more-`, así `openSheet` les pone `set-sh` como a «Más».

## Dónde va la moneda: dos variantes
- **Lo que eligió Wilmer en N (LENGUAJE 20 y 29):** todo lo de «Más» adentro de Ajustes, y a una hoja solo lo que pide interacción directa (escribir un valor, la clave del respaldo, confirmar un borrado). En la aj-2 de N, idioma, tema y moneda estaban en la página (N/NOTAS l.71). La variante `aj2pag` respeta eso para la moneda.
- **Mi recomendación, que se aparta de eso: «Moneda ›» como fila** (`aj2`). En la v7.63, Idioma y Tema ya no están en la página: son filas que abren una hoja (6l A F4, «una puerta como las demás»). Con la moneda en la página, Ajustes mezcla dos formas de elegir lo mismo, y la página es más larga (Wilmer pidió acortarla, LENGUAJE 26). Si Wilmer prefiere lo de N, la variante `aj2pag` ya está hecha.
- Sea cual sea, «Datos de ejemplo ›» es fila por LENGUAJE 26, y «Archivos ›» es fila por la aj-2 de N (N/NOTAS l.42) y por el pedido.

## Textos
- **Nuevo:** «Archivos» / «Files» (`px_set_files`). Viene de la maqueta N, que no lo tenía aprobado. Espera a Wilmer.
- **Aprobados en U4:** «Contanos», «¿Algo no se entiende? Escribinos.» y su inglés.
- **Queda mal y hay que cambiarlo:** `set_demo_hint_own` dice «antes tocá «Descargar respaldo», más abajo». En aj-2 ese botón ya no está más abajo, sino dentro de «Archivos». Propuesta, que también espera a Wilmer: «…antes tocá «Descargar respaldo» en «Archivos», y con «Restaurar un respaldo» volvés a lo tuyo.» En la maqueta el texto quedó como está.
- **Sin uso en aj-2:** `set_more` y `set_more_sub`.

## Lo que no está
- **U5** (el `.seg` del día de pago): según la memoria del project, Wilmer sacó de la beta el ingreso sin día fijo el 15 oct, a las 00:21Z («todo lo recomendado», avisos T059–T061 de la rama Tablero, no los T de ESTADO). No lo verifiqué en esos avisos; App lo puede confirmar. Por eso la fila «Día de pago» sigue igual. C26 se escribió antes.
- **«Datos de ejemplo»** es una hoja alta, no una pantalla aparte: LENGUAJE 26 dice «abre su propia pantalla». Uso la hoja con «‹ Atrás» porque es el patrón que la v7.63 ya tiene para «Tu respaldo». Si se quiere pantalla, es cosa de App.

## Para App: pruebas
- `shMore` y la acción `more` quedan en el código, pero sin uso. Unas 20 pruebas de la v7.63 los usan (tuitest u01/u03/u05, botonestest, margenestest, journey, synctest, v751…). Seguirían pasando aunque prueben una hoja que ya no se ve. Al construir la aj-2, esas pruebas tienen que pasar a las hojas nuevas.

## Medido
- `capturas.py` mide 14 vistas: Ajustes de hoy y de las dos variantes, y las hojas, de día y de noche. En todas, el ancho de la página es igual a la ventana (440), ningún botón queda fuera, la consola no da errores y las hojas nuevas llevan `set-sh`.
- La prueba sale con 1 si algo de eso falla. La vi fallar de dos maneras:
  - con la versión anterior, la de claves `cur`, `demo` y `files`: 6 fallas, por las hojas sin `set-sh`;
  - con `ROMPER=1`, que ensancha filas y botones a 470 px: 12 fallas, en Ajustes (hoy y las dos variantes), en «Más» de hoy, en «Datos de ejemplo» y en «Archivos». En «Archivos» falla solo por «Borrar todo»: los botones anchos de esa hoja no se salen.
- «Moneda» no la hace fallar el sabotaje, porque los cinco botones no se salen. Esa hoja solo la cubre la medida de `set-sh`.
- Alto de Ajustes a 440 × 956: la v7.63 y `aj2` caben en una pantalla (la captura de página entera mide 956); `aj2pag` mide 1024, así que baja 68 px.
- No comprobado en iPhone.
