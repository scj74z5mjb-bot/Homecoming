# Ajustes aj-2 sobre la v7.63 (17 oct)

Pedido: la directora, por App, para la tanda de la v7.64 (plan C26 y P24). Dice: «lo de la hoja «Más» repartido en filas («Archivos >», «Datos de ejemplo >», «Ver el recorrido otra vez >»), el orden de las filas y dónde va la moneda», a 440 × 956.

## Qué es
- `aj2.py` cambia una copia de `origin/proto/v763:app/index.html` (md5 97bba657). No toca la matemática ni el respaldo.
- `capturas.py` toma las capturas de la v7.63 de hoy y de la maqueta, a 440 × 956 (iPhone 17 Pro Max), de día y de noche.
- Capturas en `/mnt/project-files/diseno/aj2-17oct/`:
  - `hoy-ajustes-*` y `hoy-mas-*`: la v7.63.
  - `aj2-ajustes-*`, `aj2-moneda-*`, `aj2-ejemplos-*` y `aj2-archivos-*`: la maqueta.
- Para verla en el navegador: `git archive origin/proto/v763 app | tar -x -C carpeta`, después `python3 -I aj2.py carpeta/app/index.html`, y abrir Ajustes.

## Lo que cambia
1. **«Más ›» desaparece.** Sus cosas pasan a ser filas de Ajustes, en este orden, debajo de Idioma y Tema:
   - Moneda › (con el símbolo a la derecha)
   - Datos de ejemplo ›
   - Archivos ›
   - Ver el recorrido otra vez ›
   - Contanos › (con su bajada)
2. **«Borrar todo y empezar de cero»** queda aparte, al final de la página, en rojo, como estaba al final de «Más».
3. **Moneda, Datos de ejemplo y Archivos abren una hoja** con «‹ Atrás» arriba y «Atrás» abajo, igual que «Tu respaldo» en la v7.63 (spec 6m.13). Por dentro tienen lo mismo que tenían en «Más».
4. **«Ver el recorrido otra vez»** arranca el recorrido, como el botón que tenía «Más».
5. **«Contanos ›»** usa los textos de U4 (spec, Wilmer 6 oct). En la maqueta no abre nada.
6. **«Tu respaldo ›»** sigue escondida en la beta (U1, `SW_RESPALDO=false`).

## Por qué la moneda va ahí (recomendación)
- Es un ajuste de cómo se ve, como Idioma y Tema: va con ellos.
- En la v7.63, Idioma y Tema ya son filas que abren una hoja con la elección. La moneda hace lo mismo, así que no aparece ningún mecanismo nuevo.
- LENGUAJE 20 dice que a una hoja sale solo lo que pide interacción directa. Elegir entre cinco símbolos es lo mismo que elegir el tema.
- La otra opción era dejar los cinco botones a la vista en la página, como en la maqueta N. Eso alarga Ajustes, y Wilmer pidió acortarlo (LENGUAJE 26).

## Textos
- **Nuevo:** «Archivos» / «Files» (`px_set_files`). Viene de la maqueta N, que no lo tenía aprobado. Espera a Wilmer.
- **Aprobados en U4:** «Contanos», «¿Algo no se entiende? Escribinos.» y su inglés.
- **Queda mal y hay que cambiarlo:** `set_demo_hint_own` dice «antes tocá «Descargar respaldo», más abajo». En aj-2 ese botón ya no está más abajo, sino dentro de «Archivos». Propuesta, que también espera a Wilmer: «…antes tocá «Descargar respaldo» en «Archivos», y con «Restaurar un respaldo» volvés a lo tuyo.» En la maqueta el texto quedó como está.
- **Sin uso en aj-2:** `set_more` y `set_more_sub`.

## Lo que no está
- **U5** (el `.seg` del día de pago) salió de la beta el 15 oct (T059–T061, «todo lo recomendado»: sale el ingreso sin día fijo). Por eso la fila «Día de pago» sigue igual. C26 se escribió antes de esa decisión.
- **«Datos de ejemplo»** es una hoja alta, no una pantalla aparte: LENGUAJE 26 dice «abre su propia pantalla». Uso la hoja con «‹ Atrás» porque es el patrón que la v7.63 ya tiene para «Tu respaldo». Si se quiere pantalla, es cosa de App.

## Medido
- `capturas.py` mide 12 vistas: Ajustes y sus hojas, de día y de noche. En todas, el ancho de la página es igual a la ventana (440), ningún botón queda fuera y la consola no da errores.
- La prueba falla si algo de eso no se cumple (sale con 1). La vi fallar con un sabotaje: `ROMPER=1` ensancha las filas y los botones a 470 px, y da 6 fallas.
- Alto de Ajustes a 440: la v7.63 mide 956 (cabe en una pantalla); aj-2 mide 971, es decir, baja 15 px.
- No comprobado en iPhone.
