# Encargo · El recorrido de la v8 (14 nov 2026)

Leé primero `../LEEME-REACOMODO.md` completo. Tu carpeta: `tanda5/reacomodo-recorrido/`. Tus puertos: **8181** (v8) y **8182** (7.114). Otros agentes arman Hoy, Progreso y Ajustes a la vez: no toqués sus carpetas.

Wil pidió esto en tarjeta (14 nov 07:30:02Z, «Diseño: Ajustes y el recorrido»).

## Qué es el recorrido hoy
Una ventana que ilumina una parte de la pantalla y una tarjeta con un título y un texto. Hay uno por pestaña y uno del PRO. Los pasos salen de `TIPS` (en `$HC_SCRATCH/idx-v8-leer.html`, cerca de la línea 4191: `today`, `debts`, `savings`, `progress`, `pro`); `startTour(tb)` lo abre; el «?» de la barra de arriba abre el de la pestaña (fila 6 de `../../PASE-V8.md`). La rama de construcción ya lo ajustó una vez (`$HC_SCRATCH/wv8/v8/js/05-recorrido-franja.js`) y lo mide `$HC_SCRATCH/wv8/pruebas/v8/recorrido.cjs`. Averiguá con un script, y poné en `MEDIDAS`: cuándo sale solo, cuántos pasos tiene cada uno en cada caso, qué ilumina cada paso y qué dice (español e inglés).

## Reglas de Wil sobre el recorrido
- 7 nov 01:24Z: cada función nueva que sea parte del gancho del producto cambia el recorrido. Los intereses SÍ llevan paso. El ahorro NO.
- 6 nov: poco texto. «La gente le da pereza leer.» Contá palabras antes y después.
- Texto nuevo nunca se aprueba por silencio: cada frase nueva va listada en español y en inglés, y Wil la vota. Esta tanda permite 3 por propuesta; si el recorrido necesita más, entregá la lista completa aparte, marcada «por votar», y decí cuántas son.

## Por qué hay que rehacerlo
Las pantallas cambiaron o van a cambiar, y el recorrido ilumina cosas que se mueven o se van:
- Fila 25: «Anotar» vive en la barra de abajo, en las cuatro pestañas. Hoy ningún paso lo enseña.
- Fila 31 y 32: Deudas es «El camino a casa» (una línea con paradas, una por deuda; las cuotas en una parada). Capa: `../reacomodo-deudas/reac.css` y `reac.js`, `data-reac="camino"`. Los pasos de `debts` iluminan `#planHead`, `#planOrder` y `#dList`: mirá qué queda de cada uno con el camino puesto.
- Tu plata quedó en «Barritas con porcentaje» (capa `../reacomodo-tu-plata/`, `data-reac="barritas"` con `data-reac-pct="1"`). Los pasos de `savings` iluminan `#mnTop` y `#payOrder`.
- Fila 33: «¿Y si…?» con deslizador («Deslizar y ver», capa `../reacomodo-y-si/`, `data-reac="respuesta-arriba"`).
- Hoy y Progreso se están rediseñando ahora mismo (dos propuestas cada una, sin voto). Para esas dos pestañas trabajá sobre la v8 de hoy y decí qué pasos habría que rehacer cuando Wil vote. En Progreso hay una propuesta de sacar «Tu lista» (`#tuLista`), que hoy tiene paso.
- Defecto conocido: el recorrido del PRO apunta a grupos que con el reacomodo de Tu plata quedan escondidos (los grupos pasan a la pantalla de «Lo básico»).
- OJO con `data-reac`: es UN atributo y cada capa lee su propio valor. Para ver una pestaña con su reacomodo, poné el valor de esa capa al entrar a esa pestaña y cambialo al pasar a otra. Decí en el informe qué capas cargaste.

## Propuesta ordenada: «El mismo recorrido, al día» (`data-reac="recorrido-al-dia"`)
El mismo mecanismo (ventana que ilumina y tarjeta). Solo se actualiza qué ilumina y qué dice cada paso para las pantallas que ya tienen voto:
1. Una tabla paso por paso, por pestaña: antes (qué ilumina, título, texto) y después. Usá las frases que ya existen siempre que sigan siendo ciertas con la pantalla nueva. Si una frase ya no es cierta (por ejemplo habla de una lista y ahora es un camino), decilo y proponé la nueva.
2. Un paso para «Anotar» en la barra (regla del 7 nov: es parte del gancho). Decí en cuál recorrido va y por qué.
3. Los intereses conservan su paso. El ahorro no gana ninguno.
4. El del PRO apunta a donde los grupos queden.

## Propuesta arriesgada: «Un solo recorrido, por paradas» (`data-reac="recorrido-por-paradas"`)
La idea: la primera vez, la persona no hace cuatro recorridos, uno por pestaña. Hace UNO, corto, que la lleva por la app como por un camino: el mismo dibujo de paradas que Wil escogió para Deudas.
1. Cinco paradas como máximo, una por lugar de la barra de abajo, en el orden de la barra: Hoy (tu próximo pago y «Ya pagué»), Deudas (el camino a casa), «Anotar», Tu plata (lo que te queda), Progreso (tus horas a casa y tus intereses). El recorrido cambia de pestaña solo, con la transición de la app.
2. La tarjeta del paso lleva arriba una línea chica con las cinco paradas: las ya vistas llenas, la de ahora resaltada. Reemplaza al «2 de 4» de hoy si existe (mirá cómo dice hoy en qué paso va).
3. La ventana que ilumina se queda: es lo que ya funciona.
4. El «?» de cada pestaña sigue abriendo solo las paradas de esa pestaña (el detalle de hoy), para quien quiere más.
5. Texto: una frase corta por parada. Usá las que ya existen si sirven. Contá palabras del recorrido completo antes (los cuatro de hoy sumados) y después.
6. Movimiento: el viaje de la ventana que ya existe y la transición de pestaña de la app. Con «reducir movimiento», sin viaje.
7. Decí con claridad qué cambia del comportamiento: cuándo sale solo, qué pasa si la persona lo cierra a la mitad, y qué pasa con los recorridos por pestaña que hoy salen solos la primera vez que se entra a cada una.

## Casos que hay que mostrar y medir
Persona nueva recién salida de Armá tu plan; ejemplo «base»; una sola deuda (hoy cambia cuántos pasos salen); ₡0 de más; sin deudas; con compras a cuotas (`loadDemo('cuotas')`); PRO encendido; inglés; 320 × 568 (la tarjeta no puede tapar lo iluminado: hay una regla de la casa sobre eso, buscala en `recorrido.cjs`); de noche; reducir movimiento.

## Datos de ejemplo sin marcas
Si una captura enseña un nombre con marca (el ejemplo «base» trae «Préstamo Popular»), renombralo desde tu script a «Préstamo personal» y decilo en el informe.

## Lecciones de hoy para tus scripts
- Corré `node` con ruta completa desde `/home/user`. Un script largo que hace `cd` a la carpeta de red falló con `uv_cwd` y todas sus corridas salieron 1 sin probar nada. Un código de salida no es un resultado: leé la salida.
- Un navegador a la vez y corridas cortas. La máquina tiene 4 núcleos y hay varios agentes corriendo: si una medida depende del tiempo y falla, repetila antes de darla por mala y decí que la repetiste.
- `../reacomodo-tu-plata/h.js` es un arnés que ya funciona (servir, página nueva, estados, reloj fijo). Copialo a tu carpeta y cambiale los puertos. No usés los puertos 8141 a 8172.

## Qué quiero ver al final
- Cada paso de cada propuesta a 440 y a 320, de día (y de noche a 440), con la ventana y la tarjeta; y los cuadros del viaje entre dos paradas de la propuesta arriesgada cada 100 ms.
- Las tablas: pasos antes y después por pestaña; palabras antes y después; frases que se reusan, frases que cambian y frases nuevas (español e inglés).
- Además de lo que pide el LEEME, `medir.js` comprueba en cada paso: lo iluminado existe y está dentro de la pantalla; la tarjeta no tapa lo iluminado; el botón para seguir mide 44 o más; y se llega al final y la app queda como estaba (mismo `S`).
- Qué decisiones son de Wil (máximo 3, con la que recomendás).
- Tu opinión sin adornos: qué propuesta se ve mejor, qué se ve mal en cada una, qué harías distinto. Si la arriesgada no funciona, decilo y proponé otra idea arriesgada en dos líneas.
