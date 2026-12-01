# Encargo: una sola acción «Anotar» en Hoy (reacomodo W8), 13 nov 2026

Tu carpeta: `/mnt/project-files/diseno/v8-piloto/tanda2/anotar/`. Tu puerto: 8124 (solo tuyo).

PRIMERO leé completo `/mnt/project-files/diseno/v8-piloto/tanda1/LEEME-AGENTES.md` (reglas comunes: qué es una maqueta, qué leer, cómo correr con tu puerto, no tocar archivos fuera de tu carpeta, no leer la línea `const WEBP=`, reglas de la carpeta de red, no hay git). Donde dice `tanda1/<tu carpeta>` usá `tanda2/anotar`. Anotá `date -u` al empezar y al terminar. Como ejemplo de un encargo de reacomodo ya terminado, mirá `tanda2/ajustes/` (ENCARGO.md, comun.js, medir.js, toques.js, MEDIDAS-ajustes.md): copiá la forma, no los archivos.

CARGA DE LA MÁQUINA: hay otras pruebas corriendo. Corré UN solo proceso de Playwright a la vez, nunca en paralelo, y nunca dejés procesos de fondo al terminar.

## Por qué existe este encargo
Una revisión externa propuso «una sola acción "Anotar" (pago, gasto, ahorro)». Hoy cada cosa se anota en su pestaña. Wil (el dueño) pidió ver el reacomodo de funciones dibujado antes de decidir: «no tomo decisiones gráficas sin ver». Esta maqueta le muestra las dos formas, lado a lado. Puede ganar «como está aprobado»: no la armés para vender la nueva.

## Paso 0: inventario (antes de dibujar nada)
En `$HC_SCRATCH/idx-nowebp.html` (la 7.114 sin la línea de imágenes) y corriendo la app, hacé la lista de TODO lo que el usuario puede anotar hoy: pago del mes («Ya pagué»), plata extra a una deuda, entrada y salida del ahorro, gasto del año pagado, lo básico, y cualquier otra que encontrés. Para cada una: en qué pestaña está, el texto exacto del botón (clave I18N, español e inglés), su `data-action`, qué abre, y cuántos toques hacen falta desde Hoy. Escribilo en `MEDIDAS-anotar.md` como tabla. Si son más de 6 acciones o alguna depende de un estado (sin deudas, sin plan, PRO), anotalo.

## Las dos versiones que hay que mostrar (mismo estado, mismos datos)
Base de las dos: Hoy en «Vidrio» como está aprobado (la maqueta final con los accesos redondos: `vidrio-accesos.css`, MEDIDAS.md «Ronda 4», y cómo la cargan `tanda2/ajustes/comun.js` o `tanda2/hojas-sobre-hojas/motor.js`).
1. `aprobado`: «Como está aprobado». Hoy con sus dos accesos redondos: «Ver los 3 pagos del mes» y «Anotar un pago extra». No se toca nada.
2. `anotar`: «Un solo «Anotar» en Hoy». El segundo acceso redondo pasa a decir «Anotar» y abre una hoja con el título «¿Qué querés anotar?» y una fila por cada acción del inventario. Cada fila usa el texto EXACTO que hoy tiene su botón (no inventés rótulos) y, al tocarla, cierra esa hoja y abre lo mismo que abre hoy su botón (nunca una hoja encima de otra: una reemplaza a la otra). El primer acceso («Ver los 3 pagos del mes») no cambia. Los botones de cada pestaña siguen donde están: «Anotar» es un atajo, no quita nada.
   - Si una acción necesita elegir antes una deuda o un gasto (por ejemplo «Ya pagué»), la fila lleva a lo que hoy lleva ese botón desde Hoy; si hoy no hay forma de llegar desde Hoy sin pasar por la pestaña, la fila cambia de pestaña y abre lo mismo que se abriría ahí. Decí en MEDIDAS qué hace cada fila.
   - Si una fila no aplica en un estado (sin deudas, sin ahorro, sin gastos del año), decí qué pasa y mostrá ese estado.

## Textos
- NUEVOS, solo estos dos, exactos: «Anotar» (el acceso) y «¿Qué querés anotar?» (el título de la hoja). Wil los vota. En inglés propuestos: «Log» y «What do you want to log?» (no los pintés: la maqueta va en español).
- Las filas reusan textos que ya existen. Ningún otro texto se agrega, cambia ni quita. Ninguna cifra cambia.
- SALE de Hoy, solo en la versión `anotar`: el rótulo «Anotar un pago extra» del acceso (la acción sigue, como fila de la hoja).

## Cómo armarla
CSS y un JS propios en tu carpeta, sobre la base de las maquetas. Las filas llaman a las acciones reales de la app (clic en el botón real o su `data-action`). Decí en MEDIDAS qué toques funcionan de verdad en la maqueta y cuáles no. No se toca el código de la app.
Diseño: el sistema de siempre (`SISTEMA.md`): 7 tamaños, 3 radios, 4 pesos, espacios 4·8·12·16·20·24·32. La hoja nueva es una hoja oscura como las demás de «Vidrio» (`vidrio-hojas.css`, `vidrio-hoja-fondo.css`, título 22/17): filas de 52 px o más con línea fina, sin cajas, sin iconos nuevos, sin dibujos. El acceso «Anotar» es el mismo acceso redondo aprobado con otro rótulo.

## Qué entregar
1. La maqueta (`anotar.css`, `anotar.js`).
2. `armar.js`: fotos de `aprobado` y `anotar` de Hoy y de la hoja abierta, en los 9 anchos (320, 360, 375, 390, 393, 402, 414, 430, 440), de día y de noche. Estados: normal (ejemplo «base»); nombre de deuda largo; y el estado en que alguna fila no aplica.
3. `medir.js` (sale con 1 si falla), 9 anchos, día y noche: nada fuera de pantalla, cortado ni encimado; zonas de toque de 44 × 44; contraste de texto 4,5:1 (peor píxel, `contraste8.py`) y 3:1 lo que no es texto; «no se pierde nada» con `textos-lib.js` (Hoy `anotar` contra Hoy `aprobado`: las únicas diferencias permitidas son las de «Textos», con la lista exacta y su porqué). Vela fallar y decí qué imprimió.
4. `toques.js`: para CADA acción del inventario, cuántos toques desde Hoy en `aprobado` y en `anotar`, con clics reales, y que cada fila abra lo mismo que su botón de hoy. Tabla en MEDIDAS: qué sube, qué baja, qué queda igual.
5. Lista de lo que habría que cambiar en la app de verdad (spec, recorrido si algún paso apunta al acceso, botón Atrás, pruebas que buscan «Anotar un pago extra» en Hoy): buscalo y decí qué hallaste, sin arreglarlo.
6. `MEDIDAS-anotar.md` e informe final corto: qué hiciste, «X de Y», qué no comprobaste («no comprobado en iPhone ni en Safari»), dudas, tu opinión honesta de cuál de las dos versiones sirve más y por qué, hora de inicio y fin. No inventés números.

Tiempo guía: 60 minutos. Si a los 60 no terminaste, entregá lo que tengás con lo que falta dicho.
No armés páginas ni imágenes compuestas: eso lo hace el hilo de diseño.
