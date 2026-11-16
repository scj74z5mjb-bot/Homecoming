---
name: pendientes-lista-unica
description: Desde el 29 oct 2026 los pedidos de Wil viven en docs/PENDIENTES.md (rama claude/tablero), con su prueba
metadata:
  type: project
  modified: 2026-10-29T21:00:00.000Z
---

Lista única de pedidos de Wil: `git show origin/claude/tablero:docs/PENDIENTES.md`. Prueba: `bash tools/pendientes-check.sh` (en claude/tablero) imprime `OK` y `barrido: OK`; necesita las 4 ramas con fetch. Wil la aprobó el 29 oct (15:33:01Z «Ok, eso está bien»; 15:35:26Z «Ok si dale»). Aviso T092.

Origen: el tour del PRO (pedido 28 oct 02:31:11Z) quedó fuera de la v7.80 por una decisión de quien construye (spec 6u.5b, 80-Q7) y nadie se lo volvió a traer a Wil. El barrido de cajitas del 21 oct se paró por el límite (46b4ab70) y se dio por hecho; Wil encontró hojas sin cajitas (29 oct 15:39:28Z). Wil, 15:41:01Z: «no entiendo por que no revisas cuando algo queda incompleto».

**Why:** los pedidos se perdían dentro de documentos largos y handoffs, sin dueño ni estado.
**How to apply:** cada pedido nuevo de Wil es una fila el mismo turno (la directora la pasa al hilo de Tablero). Ningún hilo pospone o recorta un pedido por su cuenta: vuelve a Wil como pregunta. Lo que se para a medias se marca «INCOMPLETO»/«PARADO» y la prueba exige su fila. Cada handoff cita la lista y corre la prueba. La memoria apunta a la lista; no la copia. Ver [[pro-necesita-recorrido]], [[todo-con-cajitas-poco-texto]].

Limpieza 29 oct 18:45Z (Wil 18:36:36Z: la lista estaba inflada con cosas hechas, en curso o ya habladas; «no tienes que consultar con fable»): lo decidido va a `hecho` con la hora; lo que ya construye un paquete se une a UNA fila «en curso» (P045 = navegación B + plan de App); estado `unida` = «Unida a Pnnn» y esa fila la nombra (la prueba lo exige). El primer dueño es quien da el próximo paso; la página muestra arriba solo las filas que empiezan con «Wil». Commit 215ba14d. Página: https://claude.ai/artifact/3ftq9EjkJWV4zYa65Q4SBX

KANBAN (29 oct 20:58Z, Wil «hacete un kanban decente… liviano»): https://claude.ai/artifact/Y8az84nEW8KmMK6oP5fMga. Se genera con `python3 tools/kanban/armar.py <salida.html>` desde PENDIENTES.md y `tools/kanban/titulos.json` (cada fila nueva necesita su título, si no falla); prueba `KANBAN_OUT=… node tools/kanban/prueba.js`. Republicar con el mismo archivo para que el enlace siga. Las movidas de Wil quedan en la base del artifact, colección `movidas` ({col, desde, at, nota?}): Tablero las lee con ArtifactData list, las pasa a la lista (mover a «Después»/«Ya no lo quiero» cuenta como su palabra, regla 3) y borra el documento. COMPUERTA DE LA BETA (Wil 20:04:53Z «si»): `PUERTA_BETA=1 bash tools/pendientes-check.sh` tiene que decir ABIERTA antes de subir a `beta`; las filas «después» no frenan. Beta: «en la 2da de noviembre».

IDIOMA (31 oct 01:52Z, Wil en el hilo de Tablero): «Estás hablando inglés, entonces pásame español». Las respuestas del hilo de Tablero, aunque vayan a la directora, van siempre en español CR con voseo: Wil las lee. Cuando pregunte «cuántas me tocan», contar solo las filas abiertas cuyo primer dueño es Wil.
ANTES DE PREGUNTARLE A WIL (31 oct 02:06Z): leer los últimos mensajes del hilo de App (read_thread del hilo de App vigente; desde el 31 oct ~19:50Z es «Llevar la App a la beta pulida», cmsg_0133ZathTTJuAGqCPyYETvPG7vsB3yMCrpGUoYHwgUukv2; el viejo era cmsg_0133ZathTTJuAGqCPyYETvPG3v1v69GEL3fCMWVqeEGotv): Wil contesta ahí en tarjetas y Tablero se entera tarde. Le pregunté P061 y P062 ya contestadas y se confundió.
- Tablero (14 nov 16:30Z, beta v8 25–27 nov, mate congelada P142): commit 0236a3fd; kanban v290; puerta CERRADA, 49; libres P150 K107. beta-prueba v7.115 4aacf93d; LECCIONES: antes de «qué falta de Wil» leer la última proto/ y el hilo de App. Un pedido nuevo puede ser fila vieja: buscar antes. Buscar decisiones también en el chat del project, no solo en git. Fila abierta desde una captura no es pedido de Wil (P109). Antes de abrir fila «decide Wil», buscar si ya decidió (K068).
