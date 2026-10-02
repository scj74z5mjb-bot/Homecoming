**Ítem 19: cohesión. Tenés razón, y la mayor parte ya está aprobada y a medio construir.**

Wilmer, el borrador anterior revisaba la v7.28 y no tomaba en cuenta lo que ya existe. El commit `171749d` (spec 6e8 A, del 2026-09-28) ya aprobó tres cosas: una sola hoja para cada deuda, «Cambiar» al campo exacto y volver a donde estabas. Además, en `app/index.html` hay cambios de v7.29 sin commit que ya lo hacen. Revisé esa versión en progreso. No toqué el repositorio. El caché sigue en `homecoming-v7.28`.

## Qué medí (Chromium a 390 px, versión sin commit, sin errores de consola)

| Recorrido | Resultado |
|---|---|
| Debés en total › deuda › «Cambiar» › Guardar › cerrar | Vuelve a la deuda y después al anillo ✓ |
| Recibo › «Te llega al mes» › Cambiar | Abre Ajustes con el cursor en el salario. Al guardar vuelve al recibo ✓ |
| Tus deudas, Tu plan, Pagos de este mes, Debés en total, historial de Progreso | Todas abren la misma hoja de la deuda, con «Sus datos», «Cambiar» e historial ✓ |

No lo probé en iPhone.

## Lo que todavía falta (no está en 6e8 A)

1. **Próximo paso «Revisá una tasa».** Abre el formulario directo, sin pasar por la hoja de la deuda, y el cursor queda en «Nombre», no en «Tasa». Lo medí.
2. **«Ver sus pagos» dentro del formulario.** Ahora da vueltas: deuda › Cambiar › Ver sus pagos › la misma deuda otra vez. Al cerrar, caés en la misma deuda repetida. Lo medí. Desde que la hoja de la deuda trae el historial, ese botón sobra. Propuesta: quitarlo.
3. **Recibo › «Gastos del año».** Te manda a la pestaña Ahorro, arriba de todo, y el recibo se pierde.
4. **Cajita de sticker vacía.** No se puede tocar: el código la marca como oculta para el lector de pantalla. La ganada sí abre la hoja de cerca.
5. **Hoy › Pagos de este mes.** El nombre de la deuda se puede tocar, pero no tiene «›». En todos los otros lugares, las filas que se tocan sí la tienen.

## Qué dicen las fuentes

- **Apple (Sheets):** «Mostrá una sola hoja a la vez». También advierte que si cerrar una hoja te lleva a otra hoja, la persona puede perder la noción de dónde está. Pero lo permite: «si hace falta, podés volver a mostrar la primera hoja cuando cierren la segunda». O sea: lo que aprobaste en 6e8 A está permitido, pero Apple lo trata como excepción, no como regla general.
- **Apple (Modality):** una tarea en una hoja tiene que ser simple y corta. Evitá que se sienta como «una app dentro de tu app». Si hay que entrar a otra pantalla, que haya un solo camino. El ciclo del punto 2 va justo en contra de esto.
- **NN/g (hojas desde abajo):** apilar hojas confunde. La gente no distingue entre cerrar la última hoja y cerrarlas todas. El gesto de atrás tiene que cerrar la hoja; la app ya lo hace.
- **NN/g (heurística 4) y la ley de Jakob:** lo que se ve igual tiene que portarse igual adentro de la app. Además, la gente trae costumbres de otras apps.
- **Android (Principles of navigation):** entrar directo a una pantalla tiene que comportarse como si hubieras llegado navegando. Eso es «Cambiar» al campo exacto, con el camino de vuelta ya armado.
- **Grudin (1989):** la consistencia no puede ser la meta principal. A veces choca con qué tan fácil es de aprender y de usar.

## Dónde tenés razón y dónde te pasás

**Tenés razón** en que una deuda es una sola hoja, que «Cambiar» lleva al campo y que al guardar volvés a donde estabas. Todo eso ya está aprobado. También tenés razón con las cajitas vacías: se ven como las llenas, así que deberían portarse igual.

**Te pasás en dos cosas:**
1. **«Todo abre un detalle».** Un gasto del año solo tiene nombre, monto y mes. Una hoja de detalle repetiría el formulario y costaría un toque más. El detalle solo vale cuando hay algo más que ver, como un historial o una tabla. Si aprobás el sobre con lo apartado (pendiente 6e6/B), ahí sí.
2. **Volver a donde estabas, sin límite.** Apple y NN/g advierten que las cadenas largas desorientan. El camino más largo que ya está aprobado tiene tres hojas: anillo › deuda › formulario. Ese debería ser el tope, y sin ciclos.

**Cajitas vacías:** la hoja no necesita textos nuevos. Muestra la cajita grande, el nombre, la pista y cuánto falta, que ya existen. En las sorpresas sigue diciendo «Sorpresa / Se revela cuando pasa.», que ya existe. Solo falta el texto que lee el lector de pantalla: «Ver cómo se gana «{name}»» / «See how to earn “{name}”».

## Reglas de cohesión para el spec (para que las apruebes)

1. **Una cosa, una hoja.** Cada deuda y cada sticker, ganado o vacío, abre siempre su misma hoja, la toqués donde la toqués. Excepción: Armá tu plan, que es un proceso guiado y edita dentro del paso.
2. **Detalle solo si hay algo más que ver.** Si no hay historial ni tabla, la fila abre directo el formulario. Por ejemplo, los gastos del año hoy.
3. **«Cambiar» va al campo exacto.** Con el cursor en ese dato, nunca arriba de todo. «Revisá una tasa» abre la hoja de la deuda y su «Cambiar» abre el formulario con el cursor en la tasa.
4. **Guardar, cerrar o atrás te devuelven a la hoja anterior.** Máximo tres hojas en cadena y nunca un ciclo. Cambiar de pestaña cierra todas, como ya está en 6e8 A.
5. **Si se ve igual, se porta igual.** Toda fila que se toca lleva «›». Una fila sin «›» no se toca. Un botón con el mismo nombre hace lo mismo en todas partes.
6. **El texto promete lo que pasa.** Si dice «ver todo de ella», se ve todo.

**Cambios concretos que se desprenden** (van al spec antes que al código):
- quitar «Ver sus pagos» del formulario;
- «Revisá una tasa» con el cursor en la tasa;
- ponerle «›» al nombre en Pagos de este mes;
- las cajitas vacías se pueden tocar;
- en el recibo, «Gastos del año» lleva a Ahorro con la tarjeta de gastos del año a la vista. Esto sería una excepción a la regla 4, porque la lista vive en una pestaña. La otra opción es una hoja con la lista. Decidís vos.

## Fuentes

1. **«Sheets»**, Apple Human Interface Guidelines, última actualización el 24 de marzo de 2026. https://developer.apple.com/design/human-interface-guidelines/sheets
   - Leí el texto completo de la sección, desde los datos JSON de la página.
   - Es normativa, no un estudio. Es el sistema del iPhone donde probás, así que pesa mucho.
2. **«Modality»**, Apple Human Interface Guidelines, última actualización el 5 de diciembre de 2023. https://developer.apple.com/design/human-interface-guidelines/modality
   - Leí el texto. Mismo tipo de fuente que la anterior.
3. **«Principles of navigation»**, Android Developers (Google), actualizada el 26 de febrero de 2026. https://developer.android.com/guide/navigation/principles
   - Leí el texto. Es de Android, así que es solo apoyo.
4. **«Bottom Sheets: Definition and UX Guidelines»**, Nielsen Norman Group, 2023. https://www.nngroup.com/articles/bottom-sheet/
   - **No lo leí.** El sitio está bloqueado desde aquí; solo vi el resumen del buscador. No confirmé el autor.
   - NN/g vende cursos sobre estos temas.
5. **«Consistency and Standards» (heurística 4)**, NN/g. https://www.nngroup.com/articles/consistency-and-standards/
   - **No lo leí.** Bloqueado; solo vi el resumen del buscador. No confirmé ni el autor ni el año que decía el borrador (Rachel Krause, 2021).
   - Es opinión de expertos.
6. **«10 Usability Heuristics»**, NN/g. https://www.nngroup.com/articles/ten-usability-heuristics/
   - **No lo leí.** Quité los nombres de quienes lo actualizaron porque no pude confirmarlos.
7. **Material Design, «Bottom sheets»**, Google. https://m3.material.io/components/bottom-sheets
   - **No lo leí.** Bloqueado. No lo usé para ninguna conclusión.
8. **Grudin, «The case against user interface consistency»**, Communications of the ACM 32(10), 1989, págs. 1164–1173. https://dl.acm.org/doi/10.1145/67933.67934
   - Solo leí el resumen, a través del buscador.
   - Es un ensayo con ejemplos de teclados y comandos, no de teléfonos. Es viejo, pero es el contrapeso clásico.
9. **Polson, Muncher y Engelbeck, «A test of a common elements theory of transfer»**, CHI '86, págs. 78–83.
   - Solo confirmé la cita y la idea central: consistente es lo que comparte reglas entre tareas.
   - Es un experimento de laboratorio con usuarios de computadora en inglés. Queda lejos de tu caso.

Todas las fuentes son en inglés y de Estados Unidos. Ninguna estudia a personas sin educación financiera ni a usuarios de Costa Rica.

## Cómo llegué aquí

- **Qué supuse:**
  - que el ítem 19 se revisa contra lo que ya aprobaste en 6e8 A;
  - que los cambios sin commit son la tanda 1 de v7.29 en construcción, hecha por otro autor. Por eso los medí, pero no los doy por terminados.
- **Qué pesé más:**
  - lo que medí en Chromium;
  - la frase textual de Apple, que advierte contra volver de una hoja a otra y a la vez lo permite. Eso me llevó a poner un tope y a prohibir ciclos, en vez de «un solo nivel» como decía el borrador. Esa regla contradecía lo que ya aprobaste.
- **Qué corregí del borrador:**
  - auditaba la v7.28;
  - decía «leí» en fuentes de NN/g que no se pueden abrir desde aquí;
  - proponía un texto nuevo que ya existe («Se revela cuando pasa.»);
  - proponía una hoja de detalle para los gastos del año que solo repetiría el formulario.
- **Dónde tengo dudas:**
  - En iPhone, Safari suele no abrir el teclado cuando el cursor se pone con un pequeño retraso después del toque. Puede que el cursor quede en la tasa o el salario sin que aparezca el teclado. Hay que verlo en tu iPhone.
  - Si una cadena de tres hojas ya confunde a gente sin experiencia. Eso se ve en la prueba con las 5 personas.
- **Posibles sesgos:** fuentes solo en inglés; que la guía de Apple coincida con lo que ya aprobaste pudo hacerme menos crítico con la pila; y usé resúmenes del buscador donde no pude leer.