# Consulta: ideas para Progreso · 29 oct 2026

Pedido de Wil (hilo de App, 00:46:34Z): algo más de las deudas en Progreso. Ideas suyas: iconitos de cada deuda, algo dinámico o la dona. Quiere opiniones sin sesgo.

Lecturas:
- Un agente Fable sin contexto, esfuerzo high (tool_use toolu_015MJjuS5TBfGdnSrSL1WAxP, 00:48Z). Vio fotos de Hoy, Deudas y Progreso y no leyó código. Usó el skill `design:design-critique`.
- App, por aparte.

## Lo que dice Fable
- **Qué le falta a Progreso.** Hoy contesta «¿estoy avanzando?» con el tarrito, la meta cercana y el historial. No contesta «¿cuál deuda se va después, y cuándo?». «Terminás en unos 41 meses» vive en Deudas, y no dice cuándo cae cada deuda. Fable cree que eso es lo que querés decir con «tenerlas en cuadro».
- **Iconitos de cada deuda.** Necesitan arte nuevo, porque el código no dibuja. Con 2 a 4 deudas, el nombre ya hace ese trabajo. Repiten las tarjetas de Deudas.
- **Algo dinámico.**
  - Como animación, ya existe: el tarrito se llena y los números ruedan.
  - Como dato nuevo sí sirve, por ejemplo «este mes bajaste 35 h». Es solo código y va en una línea.
- **La dona en Progreso.** Contesta «¿cuánto pesa cada deuda?», que es una pregunta de Deudas, y ya está allá. En Progreso habría dos dibujos de colores con significados distintos. Fable cita de memoria y sin verificar a Cleveland y McGill (1984): la gente compara peor ángulos que largos.
- **Sus tres conceptos, en orden:**
  - **A. No tocar nada antes de la beta (recomendado).** En la prueba con 5 personas, preguntar: «Cuando abrís Progreso, ¿qué venís a ver?».
  - **B. «En qué orden se van», después de la beta.** Debajo del tarrito, una fila por deuda en el orden del plan. Cada fila trae el nombre, una barra de lo pagado y el mes en que se va («se va en marzo 2027»). La primera dice «la próxima», y al final va «Todas pagadas: {mes}». Es solo código. Las fechas salen del motor y hay que cuadrarlas con mathcheck.
  - **C. «Cuadro de deudas» con sello.** Una cajita por deuda, con un sello «Pagada» y su fecha cuando se termina. Necesita arte nuevo, y queda vacío hasta la primera deuda pagada.
- Repite los dos errores de texto: «56 h / horas a casa» y «Un mes» con mayúscula.

## Lo que pienso yo (App)
- Estoy de acuerdo con A antes de la beta y con B después.
- B calza con lo que más sirve para salir de deudas. Gal y McShane (2012) encontraron que cerrar cuentas, aunque sean chicas, predice salir de la deuda. Lo cito de memoria y no lo verifiqué.
- B usa el color de cada deuda, que ya pediste para las barritas («Las dos», 28 oct). Las dos cosas se pueden hacer juntas.
- No comprobé que el motor dé el mes de pago de cada deuda en una forma lista para mostrar. Lo reviso antes de proponer el spec.
