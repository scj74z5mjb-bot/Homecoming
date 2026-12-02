# N5 y N1 de la novena vuelta de P194: cómo se sube la v8 a beta-prueba, y el caché

Tablero, 2 dic 2026, 7:45 a. m. (Costa Rica). Lo que sigue lo leí y lo medí yo, salvo donde digo otra cosa.
- Lo que leí en git: un `git fetch` de `beta-prueba` (863400c2) y de `claude/project-thread-lni42k` (punta ebed12b5), y el spec de esa punta.
- Lo que leí aparte: el informe de Revisión 3, `revision/2026-12-02-p194-novena/INFORME.md`.

## N5: lo que dice git

- **`beta-prueba` no es ancestro de la rama de la v8.**
  - Base común: `b7c29897`.
  - `beta-prueba` tiene 288 commits que la rama no tiene, y la rama tiene 922 que `beta-prueba` no tiene.
  - Ni c903c555 (la v7.116 publicada) ni 863400c2 (la función del respaldo, 20 nov) están en la historia de la rama. La v7.116 entró a la v8 por la unión de `proto/v7116`, con otros commits.
- **Juntar las dos ramas choca en 67 archivos.** Lo medí con `git merge-tree --write-tree` contra ebed12b5, y entre ellos están `app/index.html` y `app/sw.js`. Revisión 3 midió 67 contra 65dbf4de.
- **No se puede subir con un push normal.** Subir la v8 a `beta-prueba` es una de dos cosas:
  - (a) Un merge con 67 choques. Alguien resuelve cada uno, y lo publicado sería un commit nuevo que el guion del día de la subida no midió.
  - (b) Reemplazar la rama `beta-prueba` por el commit medido. Es un push que reescribe la rama (forzado). Se pierden de la rama los 288 commits que solo están ahí. Su contenido ya entró a la v8 por otros commits, pero eso no lo medí archivo por archivo.
- El guion del día (`fecha_legal.py` / la lista de P194) termina en «Si no sale 0, no se publica». No tiene el paso de publicar (H10) y no mide nada de esto.

## N5: lo que dicen el spec y los votos

- **6v8.9.** Wil eligió subir la v8 a `beta-prueba` «sabiendo que reemplaza la v7.114» (13 nov 21:30:26Z, tarjeta cmsg_0133ZathTTJuAGqCPyYETvPGRdw6SVPaVXPKosnUW2fXt9).
  - Lo canceló a las 23:54Z (cmsg_0133ZathTTJuAGqCPyYETvPGFu2HvAyoEMFFzxfLa1VKb3): «esperemos a que esté lista».
  - Quedó así: «La v8 sube cuando esté completa … con todas las pruebas y la revisión de entrega».
- **6v8.9, el nombre.** «Wil decidió que la v8 se llame `homecoming-v8.0` al unirse con la v7.116».
- **6cd.3.** «beta-prueba queda en la v7.116 de c903c555 … hasta la v8».
- **CLAUDE.md, regla 12.** Lo arriesgado va primero a un enlace de prueba aparte. `beta-prueba` es ese enlace.

**Lectura de Tablero.** El voto cubre qué se sube: la v8 reemplaza lo que hay. No cubre cómo se sube en git.
- Ningún voto ni ninguna sección dice si va por merge o reemplazando la rama.
- Reemplazar la rama es un push forzado. En este project nadie lo hace sin las palabras de Wil.
- Por eso K355 tiene dueño Wil. Frena la subida a `beta-prueba`.

**Qué tendría que decir el paso de publicar** (lo pide Revisión 3; la forma la escribe el Constructor):
- subir exactamente el HEAD que midió el guion;
- antes, comparar `app/` del commit que sube con ese HEAD (`git diff --stat`) y que dé vacío.

## N1: sin subir el caché, el guion da 6 de 6 (cruce con K156)

- **Lo medido.** Revisión 3 midió que el caché de hoy (`homecoming-v8.0-vista7`) ya es distinto del publicado (`v7.116`). Por eso el guion pasa sin que nadie lo suba.
- **Lo votado.** Regla 3 de CLAUDE.md: cada versión sube el caché. 6v8.9 dice que la v8 se llama `homecoming-v8.0` al unirse con la v7.116.
- **Cruce.** K156 ya pide subir el caché con el commit de justo antes de publicar. Con N1, K156 suma una cosa: que el guion falle si el caché no es el de la versión que se sube. Por ejemplo, que pida `homecoming-v8.0` o un número mayor que el de la punta de antes del día, y que `v8.0-vista7` no pase.
- **Sin tarjeta.** Lo cubre la regla 3, y el nombre lo votó Wil.
- Va en K156, que ya frena (sección 5 de `2026-11-30-bloquean-beta-prueba.md`).
