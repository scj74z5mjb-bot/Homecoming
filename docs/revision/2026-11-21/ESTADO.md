# Revisión · cierre del 21 nov 2026

Lo que hizo el hilo de Revisión hoy. Cada carpeta trae su informe, sus guiones y sus salidas. La primera línea de cada salida dice con qué app se corrió (md5).

## Hecho
- **Tanda 4 de Kimi y su unión en la v8** (`kimi-tanda4-cierre/INFORME.md`). La tanda se puede quedar unida. En lo que medí, la app de la unión (cfb8a11e) hace lo mismo que antes. Tres pruebas quedaron más débiles; el constructor ya las arregló (9d5c6ff8, edcdb9a0, 6e2abe9d en lni42k).
- **Las 11 filas «después de la beta»** (`once-filas/TABLA.md`). 10 esperan. K123, «el saldo baja dos veces», no es rara: 25 de 56. Wil eligió «Antes de la beta» (16:33:58Z).
- **Referencia de K123**: `pruebas/k6/q54/` en esta rama. Vigente: **16acfb99**. Sigue el spec 6v8.54 hasta 9e565781 (P2, P3 de Wil, P15–P17). Da 127 de 127 y los 17 mutantes la hacen fallar.
- **Duda de H9 en dólares** (`h9-dolar/TARJETA.md`). Wil eligió «Antes de la beta» (17:48:44Z) y también «Terminás después» (18:30:48Z, tarjeta del constructor).
- **Referencia de H9 en dólares**: `pruebas/k6/h9dolar/` en esta rama. Vigente: **c1ac0e1a**. Sigue el spec 6bu.22 hasta 806fc426. Da 643 de 643 y los 13 mutantes la hacen fallar.
  - Cruce contra una copia de la unión con la línea del anexo: la pantalla da igual en 112 de 112 casos y los meses en 118 de 118.
  - El cruce puede fallar: la copia sin wi_later falla en 4 casos y la unión sin el cambio, en 12.
  - Detalle en `h9-dolar/referencia/`.

Las dos referencias las escribió un agente en un contexto nuevo, solo desde el spec, sin leer el código de la app. Ya están en el hilo de Kimi para copiarlas a jubilant, y el constructor las tiene.

## Pendiente
- Revisar, en un contexto nuevo y con el esfuerzo más alto, lo que construya Kimi de K123 y de H9 en dólares en la tanda 6, antes de que el constructor lo una. Con la regla de cada anexo: la prueba de Kimi contra la referencia, sus mutantes y el «X de Y» antes y después.
- No comprobado en iPhone ni en Safari/WebKit (ni en Netlify).
