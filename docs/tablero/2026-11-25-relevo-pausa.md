# Relevo de la pausa · 25 nov 2026

Lo escribe Tablero a las 15:15Z (9:15 a. m. CR). Las fuentes son `docs/PENDIENTES.md` (rama claude/tablero) y los relevos del constructor y de Revisión. Los commits los comprobé en git.

## La pausa
Wil, 25 nov 15:05:22Z (9:05 a. m. CR): «necesito que detengamos el proyecto, entiendo que se va a ver afectado el progreso, pero es lo que hay tengo que priorizar otro proyecto».

Wil no dijo tres cosas:
- hasta cuándo dura la pausa;
- qué pasa con la beta del 1 dic (límite 4 dic);
- qué pasa con el corte de alcance del vie 27 nov.

Nada de esto se supone.

Al empezar la pausa quedaban abiertas 86 de 375 filas. Las que el constructor dejó a medias pasaron a «abierto», con lo que les falta.

## Qué estaba en curso
- **v8 (rama claude/project-thread-lni42k, punta 902b041c, toda en origin).** No hay nada en beta-prueba.
  - **K123.** El punto 10 está en cc664b20. El botón albaricoque y «al cerrar» están en a99b769b (spec 9d6a3df4). antes-logros da 352 de 352. Falta el informe de Revisión.
  - **Votos del 25 nov, construidos en 902b041c (spec 29ce0e36):** K155 (t8), K152 (t5 B), K148 (logros fuera de la beta), K147 y K151 (t2), K153 y K154 (t3), K150 (t7). votos25.cjs da 148 de 148.
    - No se corrieron estas pruebas: las viejas de logros, las de «toca pagar», la del recorrido de Hoy y la galería entera.
    - La rama no está comprobada entera.
    - Falta el informe de Revisión.
    - Nada está comprobado en iPhone.
- **Revisión (rama claude/project-thread-3j3xwz, punta 5fb1ef85).**
  - K161 quedó hecha: M1-ARREGLO.md.
  - MONTONES.md (K157) dice INCOMPLETO: falta aplicar las correcciones de su revisor, empezando por W11.
  - La revisión de M2 no empezó.
  - Todo está en /mnt/project-files/revision/2026-11-25-k157-bajos/.
- **Kimi.** El prompt de la tanda 11 (K136, los 358 casos «sin causa») está pegado completo en el chat. No se sabe si Wil se lo pasó a Kimi. El archivo es /mnt/project-files/kimi/tanda11-prompt-completo.md.

## Tarjetas sin voto
- **t10 (K160):** cambiar el pago después de tocar un camino.
- **t11 (K162, M2):** el renglón de la hoja de un gasto del año.
- **El inglés de t4 (K149):** la tarjeta es de la directora, de las 14:53Z. Sin ese sí, t4 no se construye.
- **Los 49 bajos (K157):** están en pausa hasta que Revisión termine los tres montones. Después va la pregunta a Wil.
- **El día de la revisión de Fable (K139).**

## Abiertas sin voto ni tarjeta
- **K156:** subir el caché de sw.js antes de publicar.
- **K163:** dos contradicciones del spec.
- **K164:** color.py falla igual con la app de antes y con la de ahora.

## Para retomar
1. Leer `docs/PENDIENTES.md`. La pausa está escrita arriba del todo.
2. Leer /mnt/project-files/constructor/HANDOFF.md.
3. Preguntarle a Wil qué pasa con la fecha de la beta antes de estimar nada.
