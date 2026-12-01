# Encargo: Ajustes agrupado (reacomodo), 12 nov 2026

Tu carpeta: `/mnt/project-files/diseno/v8-piloto/tanda2/ajustes/`. Tu puerto: 8127 (solo tuyo).

PRIMERO leé completo `/mnt/project-files/diseno/v8-piloto/tanda1/LEEME-AGENTES.md` (reglas comunes: qué es una maqueta, qué leer, cómo correr con tu puerto, no tocar archivos fuera de tu carpeta, no leer la línea `const WEBP=`, reglas de la carpeta de red, no hay git). Donde dice `tanda1/<tu carpeta>` usá `tanda2/ajustes`. Anotá `date -u` al empezar y al terminar.

## Por qué existe este encargo
Wil (el dueño) vio Ajustes con el estilo nuevo (imagen `/mnt/project-files/v8-construir/lado-ajustes-440.png`, mirala) y dijo el 12 nov 22:45:04Z: «El estilo bien pero no hubo redistribución, rediseño o categorización, entonces?». Quiere ver Ajustes ordenado por grupos. Esta maqueta SÍ mueve cosas de lugar. Es la única diferencia con las reglas comunes; lo demás vale igual.

## Cómo es hoy (medido en la 7.114)
- Ajustes se pinta en `#view` con `body.set-mode` (no es `#sheet`). Se abre con `button.icon[data-action=settings]`. Es una lista plana de 11 filas (`button.door[data-action=set-f]` y otras): Cómo te llamo · Lo que te llega al mes · Horas que trabajás a la semana · Lo básico al mes · Día de pago · Ahorro al mes · Idioma · Tema · Moneda · Más («Ejemplos, archivos y recorrido») · Contanos («¿Algo no se entiende? Escribinos.»). Arriba a la derecha lleva el dibujo de las llaves.
- «Más» (`[data-action=more]`) abre otra pantalla (`#sheet.set-sh.full`) con: «Datos de ejemplo» (un párrafo y 7 botones `demo-load`), «Tus datos» (la frase «Se guardan solo en este celular. Descargá un respaldo de vez en cuando.», «Descargar respaldo», «Exportar pagos (CSV)», «Restaurar un respaldo»), «Ver el recorrido otra vez», «Atrás» y «Borrar todo y empezar de cero».
- Ejemplos de cómo abrir y fotografiar: `$HC_SCRATCH/ajustes/ver.js` y `$HC_SCRATCH/ajustes/mas.js` (leelos; no los editás).

## Las tres versiones que hay que mostrar (mismo estado, mismos datos)
1. `app`: la 7.114 sin nada.
2. `estilo`: «Vidrio, solo estilo». Lo que Wil ya vio: fondo oscuro de pantalla completa también de día, nombre de cada fila en `#B5C6FF`, valor en crema, misma lista plana, mismo dibujo. La base de las maquetas NO trae Ajustes: escribí vos el CSS (archivo tuyo) para que se vea como esa imagen, con los tokens que ya existen (`vidrio-hojas.css`, `vidrio-hoja-fondo.css`, `SISTEMA.md`).
3. `agrupado`: la propuesta. Cuatro grupos, cada uno con su rótulo (12/600, mayúscula por CSS, tinta suave) y sus filas:
   - **Tus números**: Lo que te llega al mes · Día de pago · Horas que trabajás a la semana · Lo básico al mes · Ahorro al mes.
   - **La app**: Cómo te llamo · Idioma · Tema · Moneda.
   - **Tus datos**: la frase «Se guardan solo en este celular. Descargá un respaldo de vez en cuando.» · Descargar respaldo · Exportar pagos (CSV) · Restaurar un respaldo · Borrar todo y empezar de cero (al final del grupo, en el rojo de la hoja oscura, separada de las otras).
   - **Ayuda**: Ver el recorrido otra vez · Datos de ejemplo (una fila que abre una pantalla con el párrafo y los 7 ejemplos que hoy están en «Más») · Contanos, con su frase.
   «Más» desaparece: todo su contenido sube a Ajustes. Sin el dibujo de las llaves (Wil pidió menos dibujos; va como parte de otra tarjeta).

## Textos
- NUEVOS, solo estos tres, exactos: «Tus números», «La app», «Ayuda». Wil los vota uno por uno.
- «Tus datos» y «Datos de ejemplo» ya existen como títulos en «Más»: se reusan tal cual.
- SALEN: la fila «Más», su frase «Ejemplos, archivos y recorrido», el título «Más» de la pantalla y su botón «Atrás».
- Ningún otro texto se agrega, se cambia ni se quita. Ninguna cifra cambia.

## Cómo armarla
CSS y un JS que reacomoda NODOS REALES de la app: las filas de «Más» se toman de lo que la app pinta (podés abrir «Más» fuera de la vista, tomar sus nodos y devolverlos, o clonarlos conservando su `data-action`). Decí en tus MEDIDAS qué toques funcionan de verdad en la maqueta y cuáles no. No se toca el código de la app.
Diseño: sistema de siempre (7 tamaños, 3 radios, 4 pesos, espacios 4·8·12·16·20·24·32; filas de 52 px o más; nada de cajas nuevas: grupos separados por espacio y rótulo, filas con línea fina). Un grupo no es una tarjeta flotante.

## Qué entregar
1. La maqueta (`ajustes-estilo.css`, `ajustes-agrupado.css`, `ajustes-agrupado.js`).
2. `armar.js`: `app`, `estilo` y `agrupado` de la pantalla ENTERA (foto del alto completo) en los 9 anchos, de día y de noche; y la pantalla «Datos de ejemplo» nueva contra «Más» de hoy. Estados: normal; con nombre largo (30 letras sin espacio) y monto largo (₡1,116,220,000 en «Lo que te llega al mes»); sin datos de ejemplo cargados si cambia algo (decí si «Datos de ejemplo» sale igual).
3. `medir.js` (sale con 1 si falla), 9 anchos, día y noche:
   - «No se pierde nada» con `textos-lib.js`: la bolsa de (Ajustes + «Más») de la 7.114 contra la bolsa de (Ajustes agrupado + pantalla «Datos de ejemplo»). Las ÚNICAS diferencias permitidas son las de la sección «Textos» y el dibujo de las llaves; escribí la lista exacta de permitidos con su porqué. `estilo` contra la 7.114: igual, con la lista vacía.
   - Nada fuera de pantalla, cortado ni encimado; zonas de toque de 44 × 44; contraste de texto 4,5:1 (peor píxel, `contraste8.py`) y 3:1 lo que no es texto; el rojo de «Borrar todo» incluido.
   Vela fallar con `falla.css` y decí qué imprimió.
4. Tabla «cuántos toques»: para CADA función (las 11 filas de hoy más las de «Más»), cuántos toques hacen falta desde Hoy para llegar, en la 7.114 y en `agrupado`.
5. Competencia (a) a (e) de las tres versiones a 440 y 320.
6. `lado.js`: recortes para armar «Antes | Vidrio, solo estilo | Vidrio, agrupado» a 440 y 320, de día y de noche (cada lado con su propia caja, sin barras de iPhone).
7. Lista «qué se mueve» (de dónde a dónde, una fila por cosa) y lista de lo que habría que cambiar en la app de verdad (spec, botón Atrás, recorrido si algún paso apunta a «Más», pruebas que buscan «Más»): buscalo en `$HC_SCRATCH/idx-nowebp.html` y decí qué hallaste, sin arreglarlo.
8. `MEDIDAS-ajustes.md` e informe final corto: qué hiciste, «X de Y», qué no comprobaste («no comprobado en iPhone ni en Safari»), dudas, hora de inicio y fin. No inventés números.

No armés páginas ni imágenes compuestas: eso lo hace el hilo de diseño.
