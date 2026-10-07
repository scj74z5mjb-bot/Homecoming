# Encargo: research de la bienvenida, el arte, el tarrito compañero y las pantallas rediseñadas (7 oct 2026)

## Lo que pidió Wilmer, con sus palabras
- «puedes lanzar un grupo de agentes a tu discreción para hacer el deep research de la pantalla de entrada y también de las páginas que estamos rediseñando?»
- «también podríamos pensar y buscar en como hacer al tarrito que sea como el compañero de la gente»
- «la de pagos de este mes también me gusta, no sé si revisas y me indicas si en otras app añaden una imagen pequeña o simplemente se quita… pero por mientras mantengámosla y vayamos viendo opciones, incluir en research. lo pienso por que hay arte muy lindo que no me gustaría perder»
- «el del hoodie creo que no promete tanto, podríamos pensar en otro prompt de camino tal vez o algo tico no suena mal. dame tus opiniones.»
- «de la pagina de inicio no voy a dar opinión hasta tener las opciones y el research. lo que si me gustó es ver la casa más grande, tengo el sentimiento que le falta mas arte, pensemos en eso también cuando hagas el research.»
- «espero que porfa el research lo estemos haciendo con el mismo orden del pasado que había sido con muchas referencias y todo lo que habías guardado»
- «es para poder usarlo de referencia y si tienes findings nuevos o caminos nuevos que explorar, hazlo, no solo mi vista tiene que ser la que manda. si algun sitio bloquea o necesitas que lo añada, dime, necesito que hagamos esto bien, no detengas el uso de tokens por que estoy viendo que estás haciendo buen uso»

## Cómo se hace (mismo orden que `docs/investigacion/2026-10-05/finerd/`)
- **Tres frentes, cada uno con un investigador del modelo rápido.** Hasta ~30 fuentes y marcas [V]/[I]/[NV], con cada fuente evaluada. Las imágenes de referencia van guardadas en `imagenes/`, con prefijo `f1-`, `f2-` o `f3-`, cada una de 400 KB o menos, en una tabla con su URL.
  - **F1 · Bienvenida y más arte:** la primera pantalla, la identidad tica en la ilustración, la metáfora del camino y el dibujo chico en las hojas.
  - **F2 · El tarrito como compañero:** mascotas y compañeros en apps, la evidencia, los riesgos en un contexto de deuda y una propuesta.
  - **F3 · Las pantallas rediseñadas:** anotar un pago, la frase para «el resto», Ajustes en una página, cajitas, consejos que rotan y el grosor de las barras.
  - **F4 · Caminos nuevos y la posición contraria:**
    - lo nuevo de 2025–2026 y qué puede hacer una PWA;
    - lo que la gente tica ya sabe usar (SINPE Móvil, apps de bancos);
    - argumentos con evidencia contra la dirección actual.
  - **F5 · Dirección de arte tica:**
    - referencias visuales ticas actuales, sin postal de turista;
    - escenas para la bienvenida, el camino y las poses del tarrito;
    - un paquete de prompts.
  - **F6 · Personaje de marca: el tarrito o el chanchito tico** (agregado el 7 oct). Wilmer aclaró: «el tarrito mi idea es poder usarlo en redes sociales en su momento o como una pequeña animación… no que todo gire alrededor de él, pero sí que cuando piensen en el compañero financiero, pueden pensar en él como loguito, o worst case scenario en vez del tarrito podemos también pensar en los chanchitos multicolores ticos». Mandó dos fotos de las alcancías de barro amarillas con rojo y verde.
  - **F7 · App nativa: qué cambia** (agregado el 7 oct). Wilmer: «recuerda que esto se va a volver un app nativo entonces no pensemos solo en web app». Cubre:
    - superficies como widgets, Live Activities, notificaciones con botones y App Intents;
    - qué pasa con lo decidido para la web;
    - animación con Lottie o Rive;
    - las políticas de las tiendas;
    - el stack, sin decidirlo.
  - **F8 · Captura automática en una app nativa:**
    - en iPhone, el disparador «Transacción» hacia un App Intent propio y FinanceKit;
    - en Android, `NotificationListenerService` y las políticas de Play;
    - bancos ticos y SINPE;
    - privacidad (Ley 8968).
- Los tres primeros frentes tienen además una sección «Caminos nuevos», con direcciones que Wilmer no pidió.
- **Un escéptico por frente** intenta refutar los hallazgos clave. Sus correcciones se aplican, con una nota al inicio del informe del frente.
- **Al final:** `SINTESIS.md`, `para-wilmer.md` (lo corto, con imágenes y preguntas) y `LEEME.md`. Después, una revisión independiente (`revisor-entrega`) y una página en claude.ai.
- **Método:** el del skill de investigación (`deep-research`). Las notas de los investigadores quedan además en `docs/investigacion/2026-10-05/finerd/research_notes/Bienvenida arte compañero y hojas/` y se copian acá como F1–F3.
- **Gasto:** sin tope. Wilmer lo levantó el 7 oct: «no detengas el uso de tokens». Igual se cuida que cada agente tenga un encargo exacto.
- **Hosts bloqueados:** cada frente los anota con lo que iba a buscar. Se le pasan a Wilmer para que los habilite (Network access → Allowed domains) y después se verifica, como en la investigación anterior.
