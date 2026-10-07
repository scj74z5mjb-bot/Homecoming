
**Palabras que se quitan sin reemplazo en la bienvenida** (las tres opciones): «Tu compañero financiero», «Entendé tu deuda, planeá según tu vida y mirá tu progreso. Sin juicios, sean como sean tus números.» y «Un plan puede cambiar. Tu valor no.». La idea de «tu valor no» vuelve en la pantalla de las horas («tu saldo es información, no tu valor»). Ver preguntas 2 y 3.

**Lo que no se acortó a propósito:** que Homecoming no mueve plata (no sale en estas pantallas), la tasa supuesta de 20 % (queda en «Tus horas»), el texto de «No la sé» y la tasa tope de la ley (paso 1; el encargo lo dejó como está), y las advertencias del paso 2 y del paso 3 cuando no alcanza (`wz2_need`, `wz3_gap*`, `wizNeedHtml`).

## 5. Lo que no se pudo

- **Paso 4:** solo 8 de las unas 35 frases de «por qué esa deuda» se acortaron (las que salen con los datos de ejemplo y las más comunes). Quedan como hoy las de «Después de {prev}…», «Con los meses otra queda más pequeña…» y las de compras a cuotas. Si el tono te gusta, se sigue con el resto.
- **Paso 5 y «¿Cuál me conviene?»** casi no bajan (70 → 68 y 31 → 29): es lo que hace falta para decidir. «¿Cuál me conviene?» no lleva cajitas: no tiene números.
- **«Cambiar» del paso 5** mide 26 px de alto (ya en v7.57): no se tocó porque «los botones no cambian».
- **Revisión independiente (regla 12):** no pasó por el agente `revisor-entrega`; este agente no puede lanzar otros. Hay que pasarlo antes de mostrar.
- **Los textos en inglés** no los revisó nadie con inglés nativo.
- **Cajitas con `subgrid`** (Safari 16 en adelante, Chrome 117): en un navegador más viejo se apilarían con alturas distintas; no comprobado en ninguno.
- **`text-wrap: balance`** (la línea de privacidad): Safari lo ignora antes de 17.5; solo cambia dónde se corta el renglón.
- **Noche:** una sola captura (la opción 2). A 320 solo de día.
- **Arte en las hojas (`hoja-franja`)** no es de L: va en J y K. En la bienvenida no se usó arte nuevo: es la casa animada aprobada, solo cambia dónde va y de qué tamaño (opción 1: 390 de ancho; opción 2: franja; opción 3: abajo, 320).
- **Skills:** ninguno cargué; esto son maquetas HTML en copias del scratchpad, no una página, informe ni gráfico publicados. Los de artefactos, dataviz y documentos no aplican. No usé Artifact.
- Sin WebKit (el encargo lo pidió así) y sin nombres de modelos en archivos.

## 6. Preguntas para Wilmer

1. **¿Cuál bienvenida?** Si hay que probar solo una con 5 personas, yo probaría la 2 contra la de hoy: tiene el lenguaje de Hoy (cajitas) y dice qué viene. La 3 es la única que cambia el mensaje y la que pone «Empezar» más arriba; la 1 es la más limpia. Es criterio mío, no dato.
2. **El lema y la promesa.** La 3 quita el lema «Tu ritmo. Tu plan.»; las tres quitan «Un plan puede cambiar. Tu valor no.» y «Sin juicios». ¿Alcanza con que «tu valor no» vuelva en la pantalla de las horas, o querés esa frase en la primera pantalla?
3. **Horas en la primera pantalla (opción 3).** En la ronda F rechazaste las horas como cifra gigante. Acá la palabra «horas» va en una pregunta, sin cifra. ¿Va?
4. **«2 minutos» (opción 2).** Es una estimación mía; no la medí con personas. ¿La cronometramos con 3 personas o dejamos solo «3 preguntas»?
5. **La línea de privacidad.** Pasa de «No necesitás cuenta. Tus datos financieros se quedan con vos.» a «Sin cuenta. Tus datos se quedan en tu teléfono.» («en tu teléfono» es más concreto que «con vos»). ¿Está bien?
6. **Cajitas que no se tocan.** Las de la bienvenida, el paso 2, el paso 3, «Tus horas» y «¿Y si…?» se ven como las de Hoy pero sin «›», porque no hacen nada. ¿Te parece bien, o preferís que se vean distintas para que nadie las toque esperando algo?
7. **Siempre o solo con menos texto.** Las cajitas de «Tus horas», paso 2 y paso 3 van siempre (reemplazan frases con las mismas palabras de hoy); las de «¿Y si…?» solo con `menos-texto`, porque necesitan frases nuevas. ¿Esa línea te sirve?
8. **«Tu saldo es información, no tu valor.»** Acorté tu frase de «Tu saldo es información. No dice nada de tu valor.». ¿Preferís la larga?
9. **Paso 1: «Redondeado sirve» y «Tarjeta: pago mínimo. Préstamo: cuota fija. Compra a cuotas: sin intereses.»** ¿Se entiende para quien no sabe qué es un «mínimo»?
10. **Paso 4:** ¿seguimos con las otras unas 27 frases?
11. **La tasa supuesta** («Usamos 36,48 %…»): no se tocó. ¿Se puede acortar, o queda tal cual?
12. **«Cambiar» del paso 5** (26 px): ¿lo subimos a 44 px de alto de toque, aunque se vea más grande la pastilla?
13. **Pasos del paso 2 y 3 con la cajita arriba de la pregunta:** el orden de los pasos no cambia, pero dentro del paso 2 la cajita queda donde antes iba la frase. ¿Bien?

## 7. No comprobado en iPhone ni en Safari real

Todo salió de Chromium (Playwright de Python, 390 × 844 y 320, reloj fijo `2026-10-05T15:00:00`, `loadDemo('base')`; el paso 4 con `loadDemo('cards')` porque con «base» no hay que elegir camino). No se probó el teclado, el gesto de atrás, el modo reducir movimiento, la letra grande del iPhone ni la casa animada en movimiento (las capturas son fijas). La estimación «2 minutos» no está medida con personas. Las 71 frases nuevas no las vio ninguna persona.
