# Memoria corta · Tablero (rama `claude/tablero`; la carga el hook en cada sesión)

**Antes de hacer nada:** leé `docs/PENDIENTES.md` (la lista única de pedidos de Wil, desde el 29 oct) y corré `bash tools/pendientes-check.sh` (tiene que dar `OK` y `barrido: OK`). Después, el handoff más nuevo de `docs/handoff/`. El mapa `.scratch/rediseno-a-beta/` queda como historia: sus pasos abiertos están en la lista (K028–K032). `docs/tablero/ENCARGO.md` sigue valiendo para el rol. La historia vieja (13 oct, chats separados, la rutina de la noche) está en `docs/handoff/2026-10-13-tablero-project.md`; no hace falta para empezar.

## Qué es Tablero
- Un hilo del Project «Homecoming». Lleva el libro de decisiones de Wilmer (`docs/tablero/para-el-libro.md`), los avisos `T0NN` (`docs/avisos.md`), el mapa del rediseño a la beta y las tarjetas `tab-` del kanban.
- Escribe solo en `claude/tablero`. Lee las otras ramas: App `claude/dreamy-faraday-wt46rh` (spec, ESTADO, avisos A0NN), Diseño `claude/investigacion-finerd` (DECISIONES, avisos D0NN), `beta-prueba`, `proto/*`.
- La directora (sesión del project) le pasa a Tablero lo que hay que anotar. Su nota es guía, no el sí de Wilmer. Solo las palabras de Wilmer citadas por el servidor cuentan como decisión.

## Dónde estamos (29 oct, 03:45Z)
- beta-prueba: **v7.70.4** (PRO adentro). No comprobada en iPhone según los avisos.
- Wilmer eligió **«La beta espera»** (28 oct 05:56:20Z, T091): el PRO se rediseña como presupuesto por categorías antes de la beta. Lo que no esté terminado (lo del banco) sale de la beta.
- El presupuesto del PRO: Wilmer aprobó las recomendadas (A110) y la tarjeta abajo de «Lo que te queda» (A111). App construye la v7.80 en `proto/v780`.
- Fecha de la beta: sin fecha firme. Lectura de Tablero en el mapa.
- **Próximo aviso: T092.** El libro va atrasado desde A106 (lista en el pase).

## Cómo se trabaja
- **Cada pedido nuevo de Wil es una fila de `docs/PENDIENTES.md` en el mismo turno** (la directora lo pasa). Ninguna fila se borra ni se apaga sin palabras de Wil; la prueba lo vigila contra la versión publicada. Las siete salvaguardas del 29 oct están en el encabezado de la lista.
- Cada decisión de Wilmer va al libro con sus palabras exactas y la hora en CR y UTC, y a un aviso `T0NN` (al menos «para: Diseño»). Commit y push en el mismo turno.
- Antes de escribir una hora: `TZ=America/Costa_Rica date && date -u`.
- Mapa: `python3 .scratch/rediseno-a-beta/cobertura.py | tail -1 | grep -q '^OK$' && git commit …`. Un `tail` solo no frena el commit. Un paso resuelto necesita `Status: resolved`, `## Answer` y una línea en «Decisions so far».
- Kanban: leer a una carpeta NUEVA y vacía (una carpeta reusada deja archivos viejos). Escribir con `if_version`. Nunca publicar ese enlace sin `asset: true`. Columnas válidas: `te-toca`, `construccion`, `iphone`, `hecho`.
- Arte: se elige solo con el toque de Wilmer o con palabras suyas que nombren la opción. Astra ya no se usa: todo el arte va con Weave. El sello «PRO» es la etiqueta en código (Q5, 13 oct), no arte.
- Subagentes con esfuerzo «medium» escrito; los revisores, según la regla 12.
- Uso: la directora puede pedir quedarse quieto por ahorro. Se cumple.

## Reglas
- `CLAUDE.md` 1–12. Push solo a `claude/tablero`; nunca `main`, nunca `--force`.
- Sin nombres de modelos en archivos. La línea `const WEBP=` nunca se imprime. Ningún `.xlsx`.
- No tocar el spec ni la calculadora. No se cobra nada antes del abogado.
- Español de Costa Rica con voseo, frases cortas. La respuesta clave al final, antes de un «Cómo llegué aquí» corto.
- Decir «no comprobado en X» cuando algo no se comprobó.
- Trailer de commit: `Co-Authored-By: Claude <noreply@anthropic.com>` y la línea `Claude-Session`, SIN nombre de modelo (directora, 30 oct 01:42Z; los anteriores son la excepción K033).

## Errores que no se repiten
- Leer el kanban de una carpeta reusada y reportar tarjetas que ya no estaban (26 oct).
- Dejar pasar un commit con el mapa en rojo por usar `| tail` sin `grep -q` (26 oct).
- Lo mismo con la lista (30 oct, 0a178349): `bash tools/pendientes-check.sh | tail -2 && git commit` hizo commit con una falla, porque el `| tail` se traga la salida 1. Ahora: `bash tools/pendientes-check.sh > archivo; s=$?; … [ $s -eq 0 ] && git commit`.
- Anotar a Astra como vigente y el sello «PRO» como arte de Weave (26 oct; T088 corregido por T090).
- Leer un «sigamos con tus recomendaciones» de otro hilo como elección de arte (carreta, 27 oct).
- Poner como pendiente de Wilmer algo que ya mandó (capturas del iPhone, 27 oct). Antes de listar sus pendientes, buscar en el chat del project.
