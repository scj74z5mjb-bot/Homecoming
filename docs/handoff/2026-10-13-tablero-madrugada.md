# Handoff · chat «Homecoming · Tablero» · 13 oct 2026, ~1:20 a. m.

Del quinto chat del tablero (`session_011HtXDiowveeXpeaEVYMmgU`, cadena 8 de 8: no pudo abrir el siguiente; lo abre Wilmer) al que siga. Leé antes `docs/MEMORIA-CORTA.md`, `docs/tablero/ENCARGO.md`, `docs/tablero/chats.md`, `.scratch/rediseno-a-beta/map.md`, `docs/tablero/NOCHE.md`, el diario más nuevo y `docs/tablero/para-el-libro.md` desde «12 oct, ~5:51 p. m.». Aquí va solo lo que no está ahí.

## Foco de la próxima sesión, en orden
1. **Al empezar:** archivar la noche del 12 oct (`list_triggers` → «Homecoming · Tablero · noche» → `last_run.session_id`; la del 12 oct es `session_01UEJdniw4jg4ocbrTXoEw2L`, rápido, $0.27) cuando corra la del 13; leer su diario.
2. **El latido a 300 mil** (7008bb6, Wilmer: «ok bajémoslo a 300mil, SI ME DICES QUE TODO SIGUE FUNCIONANDO»). Probado: `probar-latido.sh` 55 de 55; con 500 mil fallan los 2 bordes. Aviso T027 pide a App y Diseño copiar `latido-tokens.sh` y `probar-latido.sh` y ajustar su ARRANQUE. Comprobá que lo hicieron (hook idéntico). Ojo: App iba en ~440 mil y pasa apenas lo copie.
3. **Variable de esfuerzo:** Wilmer en Diseño (~1:03 a. m.): «quitemos el effort level». Diseño la quitó; D013 mostró que el `effortLevel: high` del proyecto cuenta. En Tablero quitarla fue **bloqueado por el sistema** (un chat no puede cambiar su propia configuración sin permiso). Wilmer: «ya todo lo pasé a high». Si Wilmer quiere quitarla aquí, pedirle permiso explícito.
4. **App:** construye los arreglos por la letra en la v7.60 (A019) y sube si la suite sale limpia; avisa con «Para Wilmer:». Recordale mover sus 4 tarjetas viejas p10–p13 y la tarjeta nueva de p13 (T024).
5. **Diseño:** empieza la maqueta Q (paso 15) y pone O10 y «¿Ya pagaste?» en el kanban (D012).
6. **Stickers:** Wilmer tiene el prompt (dado de nuevo ~11:37 p. m.); cuando los tenga, van a App.

## En curso
Nada corriendo. Todo en git.

## Probado y descartado
- Quitar connectors no saca ni da las herramientas de chats: la rutina no las trae igual. El chat de día archiva la noche.
- Un chat en cadena 8 de 8 no puede `update_trigger` ni `create_session`.
- T025 (quitar la variable deja al grande en medium) fue un error mío: D013 lo desmintió con la documentación cruda.

## Espera a Wilmer
- Abrir este chat nuevo con el mensaje de arranque (dado en el chat).
- Stickers 09, 13, 15, 16.
- Tarjetas nuevas de Diseño en el kanban cuando aparezcan.

## Auditoría de decisiones
Releí los mensajes de Wilmer de este chat (no se compactó). Están en `para-el-libro.md`: xhigh para la matemática (5:51 y 6:00 p. m.), la v7.60 (7:41 p. m., reemplazada por su «B» en App a las 9:12 p. m.), PF6 y comas (11:35 p. m.), 300 mil y high (~1:15 a. m.). El borrado de la rutina vieja está en `chats.md`. «quitá connectors», «ya lo corrí», «qué falta» y «estoy perdido» son pedidos, no decisiones.

## Skills sugeridos
`revisor-entrega` antes de dar algo a Wilmer; `artifact-capabilities` si se toca el kanban.

## Sin datos privados
Sin claves, sin `.xlsx`, sin la línea `const WEBP=`, sin nombres de modelos.
