---
name: revision-auditoria-pendientes
description: Auditoría semanal de Revisión (P033, salvaguarda 7) de docs/PENDIENTES.md contra git: cómo se hace, qué salió el 29 oct y el 1 nov, qué vigilar
metadata:
  type: project
  modified: 2026-11-01T23:12:48.424Z
---

Revisión audita `docs/PENDIENTES.md` (claude/tablero) una vez por semana. La pide la directora. La prueba `tools/pendientes-check.sh` solo ve que la evidencia exista; la auditoría ve si dice lo que la fila afirma y si las palabras entre «» son de Wil. Ver [[pendientes-lista-unica]].

**Cómo (1 nov, 44 filas «hecho», 1 h):** bajar las 4 ramas y volver a bajar antes de escribir, porque la lista cambia mientras se audita. Scripts en `/mnt/project-files/revision/auditoria-pendientes-2026-11-01-pruebas/`: extrae.py, ramas.py (`merge-base --is-ancestor` contra beta-prueba) y k033.sh. Mensajes con fetch_messages, de 8 en 8. Las tarjetas se comprueban en el hilo con el `decide` y su `chosen_by`. fetch_thread de 100 se guarda en un archivo: leerlo con json raw_decode desde el `{` antes de `"messages"`. Para correr check.sh desde una copia, cambiar su `cd "$(dirname "$0")/.."` por `cd` al repo.

**Semana 0 (29 oct):** 5 filas al azar; `auditoria-pendientes-2026-10-29.md`, aviso T095.
**Semana 1 (1 nov, e36d2e1a):** `auditoria-pendientes-2026-11-01.md`. Nada bloquea: 42 commits, 15 avisos y 34 mensajes cuadran. Conviene arreglar:
- C1 K033: el nombre del modelo siguió en Diseño y App hasta el 31 oct 20:45Z (128 commits). Causa inferida: la línea de atribución del sistema.
- C2 P060: la segunda revisión de la v7.83 corrió después de subir.
- C3 K009 cita T094, que no habla del libro (lo bueno es 24c656de).
- C4 P069 se contradice.
- C5: cinco filas «hecho» esperan el iPhone y ninguna fila abierta lo guarda.

**Why:** la lista es la compuerta de la beta (regla 8). Una fila «hecho» mal puesta saca algo de la compuerta sin que nadie lo vea.
**How to apply:** en la próxima, mirar si C1–C5 se arreglaron. Revisar la cadena de «seguí» de cada subida a beta-prueba (en la del 1 nov, 8 de 9 tenían palabra escrita; la v7.85 se apoyó en una lectura). Revisar también las filas «después» citadas a medias (P012 y P040).
