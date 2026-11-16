# v7.107: probá esto en el iPhone

Enlace: https://beta-prueba--nacatamal.netlify.app (caché `homecoming-v7.107`). Si ves la versión vieja, cerrá la app del todo y abrila otra vez.

La v7.107 trae todo lo de la v7.105 (lista en `v7105-proba-esto.md`) y dos cosas nuevas. Otra prueba comparó 312 estados con la v7.105: no cambia nada más.

## 1. «¿Querés ahorrar? Acá te ayudo» (6bz, elegiste la A)
- En Progreso, al final de la tarjeta «Ahorro de emergencia», hay una fila nueva: «¿Querés ahorrar? Acá te ayudo ›».
- Abre una hoja con el chanchito y cinco pasos.
  - El paso 1 muestra lo que apartás al mes, el mismo número de Ajustes y de «Tu mes».
  - Si el ahorro al mes está en 0, el paso 1 es una puerta azul que te lleva a Ajustes, al campo del ahorro.
- Abajo está «Agregué». Al guardar o cerrar, volvés a la hoja.

## 2. tip37, el consejo nuevo (lo aprobaste a las 06:05)
- «El día de pago, después de lo básico y tus deudas, apartá el ahorro antes de gastar en lo demás. Aunque sea poco.» Sale entre los consejos que rotan.

## Lo que NO trae (espera tu sí)
- **Intereses del año y «tu plan frente al mínimo» (P111 y P113).** El código está listo y revisado, pero la fila está escondida. Mirá primero la muestra hecha con el código real: `intereses-muestra/v7107/LEEME.md`. Con tu sí, quito una línea y sube.
- **K038** sigue como en la v7.103. La medición y la revisión están en `k038-medicion.md`.

## Revisado
- **Pruebas de otros agentes:**
  - la hoja de ahorro (`v6bz/ahorrar.py`, 288 comprobaciones);
  - `v7107igual` (312 estados iguales a la v7.105 salvo lo de arriba). Falla con la v7.107 sin la llave y con un cambio de ₡1 en «Lo que te queda».
- **`mathcheck`:** 0 diferencias.
- **Fable (`revision/v7107-revisor-2026-11-06.md`):** encontró un comentario del código que salía como texto en la hoja de intereses. Ya lo arreglé. Esa hoja está escondida, así que nunca se vio en la beta.
- **Cambios hechos después de la revisión de Fable:**
  - la llave de intereses y el arreglo del comentario: los revisó la prueba `v7107igual`, que escribió otro agente;
  - los 15 px bajo la frase de «lo mismo»: no los revisó nadie más, y solo se ven con la llave.
- **Pruebas viejas que actualicé:** `v7101test` y `v7102test` ahora aceptan tip37 y las claves nuevas. Cada una está nombrada en el spec. También actualicé el número de caché de `v7100`.

## No comprobado en el iPhone
Todo lo probé en Chromium. Tampoco con la letra de Apple.
