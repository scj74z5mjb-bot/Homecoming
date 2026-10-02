## Veredicto

**Bloquea, por una sola cosa: B1.** Lo demás de la unión está bien hecho y lo comprobé por mi cuenta: los 38 arreglos de v7.51 y los 8 de la revisión de código siguen haciendo lo que hacen, ninguna prueba se debilitó (y las adaptadas siguen agarrando el defecto: 8 de 8 mutaciones), el diccionario es la fusión exacta de tres vías (856 = 856) y la matemática da los mismos números que el prototipo, carácter por carácter.

## Bloqueante

### B1 · R2-09 pisa la fecha de los pagos de Progreso B que el spec 6l F4 decidió

- **Qué dice el spec.** 6l F4, en «A. Decidido: se construye»: Progreso B muestra «los tres últimos pagos con la fecha en palabras («12 de setiembre»)». El prototipo (`2d409ae`) lo hacía así: `dateWords` usa `date_dm` («19 de septiembre») en el año en curso y `date_dmy` («… de 2025») en otro año.
- **Qué hizo la unión.** `a062ba8` cambió `dateWords` para usar siempre `date_dmy`. Ahora Progreso B y «Ver los N pagos» dicen «19 de septiembre de 2026», y `achtest` (`date_html_escaped_ok`) pasó a esperar eso. Es un cambio del prototipo pisado: el criterio de bloqueo.
- **Por qué no hace falta.** R2-09 arreglaba que el historial de v7.51 decía «2026-09-15» (ISO). En Progreso B eso nunca pasó: `dateWords` ya escribía la fecha en palabras. F1 (el «NaN de undefined») tampoco aplica: `dateWords` devuelve la fecha tal cual si no es año-mes-día, y la unión le agregó bien el control del día (1–31). Lo único que trae `a062ba8` es el año, que es justo lo que 6l F4 no pide.
- **Además choca con la regla 1.** R2-09 está en la lista «Se ve, espera el visto bueno de Wilmer» (nota v7.51 del spec y CIERRE). 6l F4 está decidido. La unión puso lo que espera aprobación encima de lo aprobado, y el spec no dice nada de ese cambio.
- **La tarea lo pidió** («la fecha larga del historial en Progreso B») y el integrador lo marcó como decisión de Wilmer (su punto 4.4). Lo bloqueo igual: la misma tarea pide que cada cambio del prototipo siga igual, y el spec manda sobre la tarea.
- **Cómo se arregla (una línea y una prueba):**
  1. En `dateWords`, volver a `t(+m[1]===today().getFullYear()?'date_dm':'date_dmy',…)` y dejar el control del día que agregó la unión (`!(+m[3]>=1&&+m[3]<=31)` → `esc(iso)`, F1).
  2. En `pruebas/achtest.py`, `date_html_escaped_ok` vuelve a esperar `'cola':'19 de septiembre'` (el mismo caso y el mismo assert).
  3. Agregar un caso que hoy no existe: un pago de otro año sale con el año («… de 2025»).
  4. La prueba F1 adaptada (`adv1/F/F1/prueba.py`) espera «15 de septiembre de 2026» para un pago del año en curso: con el arreglo pasa a «15 de septiembre». Eso es lo que esperaba R2-09, no F1. Lo que cuida F1 (sin «NaN» ni «undefined», la fecha rara tal cual) no cambia.
  5. Anotar en el spec, junto a la nota de R2-09: «En el prototipo (6l F4), los pagos de Progreso B dicen el día y el mes, con el año solo si es de otro año; la hoja de la deuda sigue con `fmtLong`».
  - Si Wilmer prefiere el año siempre, primero se cambia 6l F4 en el spec y después el código (regla 1).
