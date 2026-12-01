# Encargo: barrer todas las hojas por cajas claras dentro de una hoja oscura (13 nov 2026)

Tu carpeta: `/mnt/project-files/diseno/v8-piloto/tanda2/cajas-claras/`. Tu puerto: 8128 (solo tuyo).

PRIMERO leé completo `/mnt/project-files/diseno/v8-piloto/tanda1/LEEME-AGENTES.md` (reglas comunes: qué es una maqueta, cómo correr con tu puerto, no tocar archivos fuera de tu carpeta, no leer la línea `const WEBP=`, reglas de la carpeta de red, no hay git, nombres sin marca). Donde dice `tanda1/<tu carpeta>` usá `tanda2/cajas-claras`. Anotá `date -u` al empezar y al terminar.

CARGA DE LA MÁQUINA: hay otro agente con pruebas corriendo. Corré UN solo proceso de Playwright a la vez y no dejés procesos de fondo al terminar.

## Por qué existe este encargo
En «Vidrio» (la v8) toda hoja que sube desde abajo y toda pantalla completa (también Ajustes) va OSCURA de día y de noche. Wil (el dueño) preguntó el 12 nov en la noche: «en la parte sobre oscuro hay tarjetas claras. Eso no está pasando, ¿verdad?». Se le contestó: la única pieza clara encima de lo oscuro que es a propósito es la confirmación crema «¿Quitar…?» (`#confirm`). Una caja clara DENTRO de una hoja oscura es un defecto, y se le prometió revisar las hojas una por una. Ya se halló y arregló una: en «¿Querés ahorrar? Acá te ayudo» la caja «Vas bien: ya apartás…» (`.cah-why`, usaba `--accent-soft` con letra clara; arreglo en `vidrio-hoja-cajas.css`). Tu trabajo es encontrar TODAS las demás, medirlas y proponer el arreglo.

## Base
La maqueta «final» de Vidrio: el orden de carga está en `PASE-V8.md` sección 4 (debajo de la tabla) y lo cargan `tanda2/hojas-sobre-hojas/motor.js` (que ya suma `vidrio-hoja-cajas.css`) y `tanda2/ajustes/comun.js`. Usá `motor.js` como modelo: copiá la forma, no cambiés ese archivo.
Lista de hojas y de cómo se abre cada una: `tanda2/hojas-sobre-hojas/inventario.js` y `datos/inventario-base.json` (373 sondas), `inventario-pro*.json`, `estado-pro.js`, y el inventario de dibujos `tanda2/arte/INVENTARIO-arte.md`. La 7.114 tiene unas 50 hojas: tu lista tiene que decir cuántas abriste y cuáles NO pudiste abrir y por qué.

## Qué medir (script `barrer.js`, sale con 1 si encuentra algo)
Para cada hoja y pantalla completa que se pueda abrir (ejemplo «base»; y donde haga falta otros estados: sin deudas, con el PRO encendido como en `estado-pro.js`, con error en un campo, con un menú abierto), a 440 y 320 px, de día y de noche:
1. Todo elemento dentro de `#sheet.open` (y de la pantalla de Ajustes) que pinte un fondo: color de fondo calculado (resolviendo transparencias contra lo que tiene detrás, o midiendo píxeles de la captura), su tamaño y su texto. Es «caja clara» si su fondo tiene luminancia relativa mayor que 0,35 y mide más de 24 × 24 px. Excepciones a propósito (listalas igual, aparte): `#confirm`; el botón albaricoque; la ficha de 40 × 40 con el color de la deuda en «Ya pagué»; los pedazos del anillo y las barras de color; el aviso de abajo (`.toast`); las fotos y stickers.
2. Texto con contraste menor que 4,5:1 (peor píxel, `contraste8.py`) dentro de esas mismas hojas: el mismo defecto visto del otro lado (letra clara sobre caja clara, o letra oscura sobre la hoja oscura).
3. Bordes y rayas que se ven «de día» (color calculado con el token de día) dentro de la hoja oscura.
También el caso contrario que preguntó Wil: piezas OSCURAS sobre las pestañas claras de día (Hoy, Deudas, Tu plata, Progreso) que no sean una hoja ni el aviso. Listalas.

Vela fallar: corré `barrer.js` SIN `vidrio-hoja-cajas.css` y comprobá que encuentra la caja `.cah-why` de «¿Querés ahorrar?»; decí qué imprimió.

## Qué entregar
1. `barrer.js` y su salida en `datos/` (`barrido.json` con una fila por hallazgo: hoja, cómo se abre, selector, texto, fondo, luminancia, tamaño, tema, ancho).
2. `HALLAZGOS.md`: tabla corta de hallazgos reales (sin las excepciones), agrupados por causa (por ejemplo: el mismo token `--accent-soft` en N lugares), con una captura recortada de cada uno en `capturas/` (nombre `<hoja>-<selector corto>-<ancho>-<dia|noche>.png`).
3. `cajas-claras.css`: el arreglo propuesto, siguiendo el de `vidrio-hoja-cajas.css` (la caja pasa al bloque de la hoja: relleno `--cr-block`, borde `--cr-field` o sin caja, letra `--cr-ink`), sin texto nuevo, sin mover nada. Después de cargarlo, `barrer.js` tiene que dar 0 hallazgos (las excepciones aparte) y la prueba de «no se pierde nada» con `textos-lib.js` (hoja con el arreglo contra hoja sin el arreglo) tiene que dar igual.
4. Para cada hallazgo arreglado, la captura de antes y la de después con el MISMO nombre en `capturas/antes/` y `capturas/despues/` (a 440 de día como mínimo), para que el hilo de diseño arme las imágenes lado a lado.
5. Informe final corto: cuántas hojas abriste de cuántas, «X hallazgos en Y hojas», qué causas, qué arregla tu CSS y qué no, qué no comprobaste («no comprobado en iPhone ni en Safari»), dudas, hora de inicio y fin. No inventés números.

No se toca el código de la app. No se cambia ningún texto ni ninguna cifra. Diseño: `SISTEMA.md`. No armés páginas ni imágenes compuestas: eso lo hace el hilo de diseño.
Tiempo guía: 60 minutos. Si a los 60 no terminaste, entregá lo que tengás con lo que falta dicho.
