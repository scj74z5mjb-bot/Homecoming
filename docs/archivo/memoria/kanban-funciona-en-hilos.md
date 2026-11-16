---
name: kanban-funciona-en-hilos
description: Un hilo del project SÍ puede leer y escribir el kanban (ArtifactData) y subir fotos; comprobado el 13 oct 2026 desde el hilo de Diseño
metadata:
  type: reference
  modified: 2026-10-13T11:36:09.564Z
---

Comprobado el 13 oct 2026 en el hilo de Diseño del project: `ArtifactData` (query/list/batch con `file_path` por tarjeta) funciona sobre el kanban `https://claude.ai/artifact/66DCi7Eqmaq4UVhErgvzX7`, y `Artifact publish` con `asset: true` y `file_paths` sube fotos (devuelve `/_blob/<id>`). No hizo falta leer el kanban sin `path` antes de subir. Las tarjetas `dis-q-*` se escribieron así.

**Why:** las instrucciones del project decían «no comprobado que un hilo tenga las herramientas del kanban».
**How to apply:** poner las dudas de Wilmer como tarjetas (máx. 4 por tanda, recomendada primero) en vez de pegarlas en el chat. Nunca publicar sin `asset: true` en ese enlace (reemplaza el tablero).

Ojo: `pkill -f <nombre>` dentro de Bash mata la propia shell si el comando contiene ese nombre; usar `ps aux | grep "[n]ombre" | awk '{print $2}' | xargs -r kill`.
