# Encargo: las hojas «de leer» en Vidrio (familia a), 13 nov 2026

Tu carpeta: `/mnt/project-files/diseno/v8-piloto/tanda3/hojas-de-leer/`. Tu puerto: 8129 (solo tuyo).

PRIMERO leé completo `/mnt/project-files/diseno/v8-piloto/tanda1/LEEME-AGENTES.md` (reglas comunes: qué es una maqueta, qué leer, cómo correr con tu puerto, no tocar archivos fuera de tu carpeta, no leer la línea `const WEBP=`, reglas de la carpeta de red, no hay git, nombres sin marca). Donde dice `tanda1/<tu carpeta>` usá `tanda3/hojas-de-leer`. Anotá `date -u` al empezar y al terminar. Como ejemplo de una familia ya terminada y aprobada mirá `tanda1/hojas-con-campos/` (ENCARGO, `comun.js`, `recorrido.js`, `medir.js`, `falla.css`, `MEDIDAS-hojas-con-campos.md`, incluida su última sección «Después del voto de Wil»): copiá la forma, no los archivos.

CARGA DE LA MÁQUINA: hay otros dos agentes con pruebas corriendo. Corré UN solo proceso de Playwright a la vez (sin `N=` mayor que 2) y no dejés procesos de fondo al terminar. Guardá capturas intermedias en `$HC_SCRATCH/leer-tmp/` (la carpeta de red es lenta) y copiá a tu carpeta solo las finales.

## Qué es esta familia
Hojas que suben desde abajo (o pantallas completas) donde el usuario LEE: una cifra que manda, una lista o una tabla, sin campos que llenar. Dos de esta familia ya están aprobadas por Wil (el dueño) y son el modelo: «Lo que debés, deuda por deuda» (PASE-V8.md fila 11) y la hoja de un gasto del año (filas 12 y 13). Tu trabajo: llevar las DEMÁS a la misma regla, medirlas todas y entregar el antes y el después de cada una.

Hojas de la familia (títulos de la 7.114; buscá cada una en `$HC_SCRATCH/idx-nowebp.html` y decí cómo se abre): «Historial de pagos», «Tus intereses», «Tus cuotas», «Por día», «Por quincena», «Pagos de este mes», «Pagos hasta el {date}», «Entradas y salidas», «Cuánto del camino llevás», el recibo de «Hasta que te paguen», «Gastos del año» (la lista), y la hoja de una deuda (sus datos, «Cambiar», historial). Si encontrás otra hoja que solo se lee y no está en la lista, agregala y decilo. Si una de la lista tiene campos, sacala y decilo (la familia de campos ya tiene su regla). Empezá por un inventario: título, cómo se abre (toques desde qué pestaña), en qué estados existe (sin deudas, sin gastos, con el PRO, etc.), y si es hoja o pantalla completa.

## Lo ya decidido que tenés que respetar (PASE-V8.md, sección 4)
- Toda hoja y pantalla completa va oscura, de día y de noche (filas 7 y 8); título 22/600 desde 390 px y 17/600 más angosto, en una línea (filas 9 y 13).
- Dentro de la hoja oscura los colores de las deudas usan su tono de noche (fila 10).
- Un dato manda por hoja; el resto va en filas con línea fina, no en cajas. Cajita solo para el dato que importa.
- SIN dibujo en ninguna hoja que sube desde abajo (fila 14). La base ya los esconde.
- Margen de hoja 24 px (20 bajo 360), sección 6.
- Una sola hoja abierta a la vez (fila 18): no abrás una hoja encima de otra en tus capturas; si una de estas hojas hoy se abre desde otra hoja, anotalo.
- Una caja clara dentro de una hoja oscura es un defecto. Otro agente las está barriendo en `tanda2/cajas-claras/`: si ves una en tus hojas, arreglala en tu CSS y anotala.
- Sistema (`SISTEMA.md`): 7 tamaños de letra (68, 28, 20, 17, 15, 13, 12; más el 22 del título), 3 radios, 4 pesos, espacios 4·8·12·16·20·24·32, un solo botón albaricoque por hoja.
- Ningún texto se agrega, cambia ni quita. Ninguna cifra cambia. Nada cambia de lugar entre pestañas ni hojas. Si para ordenar una hoja querés mover algo DENTRO de la hoja (por ejemplo subir la cifra que manda), hacelo en una variante aparte, decilo y mostrá las dos.

## Base
La maqueta «final» de Vidrio (orden de carga en PASE-V8.md sección 4; `tanda2/hojas-sobre-hojas/motor.js` y `tanda1/hojas-con-campos/comun.js` la cargan, con `vidrio-titulo-hojas.css` y `vidrio-hoja-cajas.css`). Esa base ya le da a todas las hojas el fondo y el título: en varias de tu lista puede que el «después» ya esté casi bien. Tu CSS (`leer.css`, y un `leer.js` solo si hace falta mover un nodo) va encima.

## Qué entregar
1. `leer.css` (y `leer.js` si hizo falta), con un comentario por regla.
2. `MEDIDAS-hojas-de-leer.md`: el inventario; «La regla de la familia» en 6 líneas o menos, en palabras que el dueño entienda (él la va a aprobar); y por hoja: qué cambió contra la 7.114 (tabla corta), qué dato manda, y si alguna NO calza en la regla y por qué.
3. `armar.js`: capturas de CADA hoja, `antes-<hoja>-<estado>-<ancho>-<dia|noche>.png` (la 7.114) y `despues-…` (Vidrio con tu CSS), en los 9 anchos (320, 360, 375, 390, 393, 402, 414, 430, 440), día y noche, con el ejemplo «base» y, donde aplique, con muchos renglones (lista larga que hay que deslizar: también la captura deslizada hasta abajo), con nombre de deuda largo (sin marca), y vacía (sin pagos, sin movimientos).
4. `medir.js` (sale con 1 si falla), mismos casos: nada fuera de pantalla, cortado ni encimado; zonas de toque de 44 × 44 en lo que se toca; título en una línea; un solo botón albaricoque (o ninguno); el dato que manda es el texto más grande de la hoja; contraste de texto 4,5:1 en el peor píxel (`contraste8.py`) y 3:1 lo que no es texto; cifras de tabla alineadas a la derecha con números tabulares; «no se pierde nada» con `textos-lib.js` (hoja 7.114 contra hoja Vidrio en el mismo estado; lista de permitidos vacía, salvo el dibujo donde la 7.114 lo traía: contalo aparte como «dibujo que Wil aprobó quitar»). Vela fallar con un `falla.css` y decí qué imprimió.
5. Lista de lo que habría que cambiar en la app de verdad si algo no es solo CSS, sin arreglarlo.
6. Informe final corto: qué hiciste, «X de Y» por prueba, cuántas hojas de cuántas, cuáles no calzan, qué no comprobaste («no comprobado en iPhone ni en Safari»), dudas, tu opinión honesta de qué hoja quedó peor resuelta, hora de inicio y fin. No inventés números.

No se toca el código de la app. No armés páginas ni imágenes compuestas: eso lo hace el hilo de diseño.
Tiempo guía: 90 minutos. Si a los 90 no terminaste, entregá lo que tengás con lo que falta dicho, empezando por las hojas que más se usan (hoja de una deuda, «Pagos de este mes», «Historial de pagos», el recibo de «Hasta que te paguen»).
