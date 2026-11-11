# Preguntas para Wil: las 9 filas «con la pregunta lista» (11 nov, 02:35Z)

Revisé cada fila en su fuente: el spec y la app de beta-prueba (eb7fd82d) y los archivos de App. Un revisor independiente revisó este archivo.

En corto:
- K017 y K025 ya las decidió Wil y están construidas. Se cierran.
- K023a y K004 tienen el texto listo. Les falta una foto nueva de la v7.113, que saca App.
- K062 es la que más bloquea la beta. Tiene el texto, pero antes App comprueba dos cosas.
- P005, K023b, K001, K040 y P038 no están listas.

Todas se contestan con sí o no, sin letras, para no repetir las que ya se usaron hoy.

## Para Wil (cada una con su foto, cuando App la tenga)

**1 · ¿Cómo sale la beta? (K062)**
«Cuando digás "listo", lo que probaste en beta-prueba pasa a nacatamal.netlify.app, que hoy tiene una versión vieja (la 7.16). Al pasar, se quita la marca de "versión de prueba" y la app empieza a salir en Google. ¿Así? Sí / No.»

**2 · Un texto que ya sale en la app (K023a)**
«El 28 oct elegiste que, si pagás un gasto del año en los 2 meses de gracia, la app te pregunte de cuál es el pago. Después de contestar "El que pasó", la hoja dice:
"Pagado ✓ el {fecha}. Contó para el de {mes} que pasó: seguís apartando para {mes} de {año}."
Esa frase era la opción B, que no elegiste, pero quedó en la app. La frase normal ("Volvés a apartar desde {mes}") ahí sería falsa. ¿La aprobás? Sí / No.»
Recomendada: sí.

**3 · La pregunta «¿Es otro pago?» (K004)**
«Si pagás a tiempo el Riteve del año siguiente, la app te pregunta una vez "¿Es otro pago?" y tocás "Sí, es otro". La pregunta está para que un doble toque por error no te deje 10 meses sin apartar. ¿La dejamos así? Sí / No.»
Recomendada: sí. Con «no», la pregunta sale solo justo después de la gracia, y en los demás meses un doble toque pasa sin aviso.

## Para la directora y App

**Se cierran (ya decididas y construidas):**
- **K017.** Es la 24 A de la tanda de cajitas: «Cajitas: todo lo recomendado, salvo 2 B · 6 B · 8 B» (Wil, 20 oct, 18:57:34Z, hilo de App; spec 6q.8). En el código, la fila «A {deuda}» sale solo con `p.toDebt>0`.
- **K025.** Es la 1 A de la misma tanda: «Por día» va sin «unos» (spec 6q.8). El código la cumple, y 66-Q10 ofrecía justo esa opción.

**Antes de preguntar:**
- **K062.** Comprobé con curl lo siguiente:
  - `nacatamal.netlify.app` sirve la v7.16, la misma que tiene `origin/main`.
  - `beta--nacatamal` da 404. No hay rama `beta`.
  - `beta-prueba--nacatamal` sirve la v7.113.
  - El paso a `main` lleva `BETA=false` (spec, «Antes de pasar cualquier cosa a main»; la v7.113 tiene `BETA=true`) y sin `noindex`.

  Falta que App compruebe en la configuración de Netlify qué rama es la de producción y qué trae el PR #1, y que ajuste el texto según eso. Que `main` sea la de producción lo deduje por la versión que sirve; no lo vi en la configuración.
- **K023a y K004.** Les falta una foto nueva de la v7.113, con los pasos para verlo. La foto vieja de K023a está en `/mnt/project-files/app/v7702/fotos/2c-riteve-guardado-dia.png`. Fuentes: spec 6t.2 b (Wil: «y A para la otra», 28 oct 07:01:33Z; «Ok 2 meses») y 6t.6 (Wil eligió C el 28 oct, 15:03:51Z; la regla más angosta «no se hace sin su sí»).

**No están listas:**
- **P005 · «Este mes bajaste {n} h».** La pregunta del 29 oct era ponerla «debajo del tarrito». Pero Wil sacó el tarrito fijo de Progreso el 6 nov (Y2, spec 6cb, v7.111). El spec 6w.1 dice además que esa frase «es solo ilustración, no entra». Y Wil pidió menos cosas en Progreso (P117). App la redacta otra vez sobre la pantalla de hoy, con foto, o propone cerrarla. Tampoco está comprobado si Wil la contestó el 30 oct («ya respondí el resto revisa bien», página 5NHRMh9g6qfqKkiurt6MnR).
- **K023b · «Pagado ✓ −₡20,000» en verde y con el «−».** Se lee como algo que falta. App comprueba si sigue así en la v7.113 y saca la foto. La foto vieja está en `/mnt/project-files/app/v7702/fotos/5-tu-mes-tras-si-era-todo-dia.png`.
- **K001 · La quincena con el alquiler entero el 30.** Da un «no alcanza» falso (spec 6u.7). Es matemática nueva, del PRO. App la redacta con un ejemplo en colones y la pasa por Revisión.
- **K040 · Con día de pago 30, un pago del 31 oct cae en noviembre.** App lo confirma o lo descarta, y revisa si la F1 de hoy ya lo cubre.
- **P038 · La lista b de la v7.50** (`docs/investigacion/2026-09-30/campos/PLAN.md`, sección 4). Son 10 textos de error nuevos y 7 cambios visibles, y ninguno está en la v7.113. Es mucho para una tanda. Propuesta: para la beta, solo que un monto que no se entiende no se guarde; el resto, después, con el sí de Wil.

## Cómo llegué aquí

- **Fuentes:** el spec y `app/index.html` de beta-prueba eb7fd82d, los archivos de App en `/mnt/project-files/app/` y la tanda de Progreso (33836d62).
- **Revisión:** el revisor de entrega encontró que P005 preguntaba por el tarrito, que ya no existe. También vio que a K023a le faltaba que Wil ya había visto esa frase como opción B. Lo corregí.
- **Lo que no pude ver:** la configuración de Netlify, el PR #1 y las respuestas de la página del 30 oct.
- **iPhone:** nada comprobado.
