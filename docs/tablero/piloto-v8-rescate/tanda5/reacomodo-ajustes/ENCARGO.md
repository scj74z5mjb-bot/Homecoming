# Encargo · Reacomodo de «Ajustes» (14 nov 2026)

Leé primero `../LEEME-REACOMODO.md` completo. Tu carpeta: `tanda5/reacomodo-ajustes/`. Tus puertos: **8171** (v8) y **8172** (7.114). Otros agentes arman Hoy, Progreso y el recorrido a la vez: no toqués sus carpetas.

Wil pidió esto en tarjeta (14 nov 07:30:02Z, «Diseño: Ajustes y el recorrido»).

## Lo que ya decidió Wil y tenés que respetar (leé las filas en `../../PASE-V8.md`)
- **Fila 22**: Ajustes va agrupado, sin el dibujo de la llave, con cuatro grupos que se abren y se cierran («Tus números», «Preferencias», «Tus datos», «Ayuda»); al entrar, solo «Tus números» abierto. La maqueta y sus medidas están en `../../tanda2/ajustes/` (`plegable.css`, `plegable.js`, `MEDIDAS-ajustes.md`, `ENCARGO-plegable.md`). Mirá si la v8 de `$HC_SCRATCH/wv8/` ya lo trae construido (`v8/js/12-ajustes-grupos.js`, `v8/css/29-ajustes-grupos.css`).
- Fila 21: la frase de «Datos de ejemplo». Fila 6: el «?» de la barra de arriba. Fila 25: «Anotar» en la barra de abajo.
- Cualquier cosa que cambie la fila 22 es voto de Wil: anotala con esas palabras.
- 14 nov 07:07Z, Wil: «todas me gustaron, tomando riesgos… innovando, es el design language perfecto». Lo que escogió hasta ahora: Deudas como camino con paradas (fila 31), Tu plata con barritas y porcentaje, «¿Y si…?» con deslizador (fila 33).

## Primero: el inventario (va en `MEDIDAS`)
Antes de proponer, hacé con un script la tabla de TODAS las filas de Ajustes en la v8: grupo, texto, qué valor enseña (si enseña alguno), qué abre, y si esa misma cosa se puede ver o cambiar desde otro lugar de la app (cuál y a cuántos toques). Con ejemplo «base», con PRO encendido, con el respaldo encendido y en inglés.

## Lo que sospecho que está mal (comprobalo con el inventario; si no es cierto, decilo)
1. «Tus números» es una lista de filas que hay que abrir para ver el dato. La persona entra a Ajustes para ver o cambiar un número y tiene que tocar para verlo.
2. Con los cuatro grupos, Ajustes sigue siendo una lista larga cuando se abren. Es largo, no hondo.
3. Hay cosas que viven en Ajustes y también en otra pantalla (por ejemplo «Ver el recorrido otra vez» y el «?» de arriba; lo básico y Tu plata). Dos caminos para lo mismo.

## Propuesta ordenada: «Cada cosa una vez» (`data-reac="ajustes-una-vez"`)
1. Se quedan los cuatro grupos de la fila 22 y su manera de abrir y cerrar.
2. Cada fila que guarda un dato lo enseña a la derecha, con el formato que la app ya usa para ese dato en otra pantalla (decí de qué función sale). Ninguna cifra nueva.
3. Las filas cuya función ya está a un toque en otra pantalla salen de Ajustes. Lista exacta, con los toques antes y después. Es voto de Wil.
4. Todas las filas con la misma forma y el mismo alto.

## Propuesta arriesgada: «Tus números a la vista» (`data-reac="numeros-a-la-vista"`)
La idea: Ajustes da hondo, no largo. Entrar es ver tus números; lo demás queda a un toque.
1. Arriba, UN bloque con «Tus números» ya puestos: cada dato con su nombre y su valor (lo que te llega al mes, tus horas, tu día de pago, tu nombre y los que salgan del inventario). Tocar un dato abre su «Cambiar» de hoy, en el campo exacto.
2. Debajo, tres filas, una por grupo: «Preferencias», «Tus datos» y «Ayuda». Cada una abre una pantalla con lo de ese grupo (usá el patrón de pantalla que la v8 ya tiene, fila 18: una sola hoja a la vez, con «‹ Atrás»). Si la capa no puede abrir una pantalla nueva sin reescribir funciones de la app, armalo con los nodos ya pintados y decilo con esas palabras.
3. Meta: a 440 × 956 Ajustes entra en una pantalla sin deslizar. Medilo también a 320 × 568 y decí cuánto se desliza.
4. Esto cambia la fila 22 (los grupos ya no se abren en su lugar): es voto de Wil.
5. Movimiento: el de la v8 al abrir una pantalla. Nada nuevo.

## Casos que hay que mostrar y medir
Ejemplo «base»; persona nueva sin nombre y sin día de pago; PRO encendido; respaldo encendido (mirá cómo lo encienden las pruebas en `$HC_SCRATCH/wv8/pruebas/`); con datos de ejemplo cargados y con datos propios (la fila 21 cambia la frase); inglés; nombres y montos largos; 320 px; de noche.

## Datos de ejemplo sin marcas
Si una captura enseña un nombre con marca (el ejemplo «base» trae «Préstamo Popular»), renombralo desde tu script a «Préstamo personal» y decilo en el informe.

## Lecciones de hoy para tus scripts
- Corré `node` con ruta completa desde `/home/user`. Un script largo que hace `cd` a la carpeta de red falló con `uv_cwd` y todas sus corridas salieron 1 sin probar nada. Un código de salida no es un resultado: leé la salida.
- Un navegador a la vez y corridas cortas. La máquina tiene 4 núcleos y hay varios agentes corriendo: si una medida depende del tiempo y falla, repetila antes de darla por mala y decí que la repetiste.
- `../reacomodo-tu-plata/h.js` es un arnés que ya funciona (servir, página nueva, estados, reloj fijo). Copialo a tu carpeta y cambiale los puertos. No usés los puertos 8141 a 8162.

## Qué quiero ver al final
- Ajustes entera a 440, 390 y 320, de día y de noche, para la v8 de hoy y para cada propuesta, en cada caso; y cada pantalla que se abre desde ahí en la propuesta arriesgada.
- Las tablas de `MEDIDAS` del LEEME, más el inventario. En especial: toques para VER cada dato y para CAMBIARLO, antes y después; alto total a 440 y a 320.
- Qué decisiones son de Wil (máximo 3, con la que recomendás).
- Tu opinión sin adornos: qué propuesta se ve mejor, qué se ve mal en cada una, qué harías distinto. Si la arriesgada no funciona, decilo y proponé otra idea arriesgada en dos líneas.
