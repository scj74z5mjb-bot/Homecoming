# Libro de decisiones de Homecoming

- Sirve para que ninguna decisión ni pregunta se pierda entre chats: una fila por cosa, con su estado, la respuesta de Wilmer con sus palabras y de dónde sale.
- Es la **fuente única de lo que espera a Wilmer**. La página de pendientes (`docs/investigacion/2026-10-09/pendientes-wilmer/`) sale de aquí y de `datos.py`; si chocan, manda este libro.
- **Cada chat lo actualiza en el mismo turno en que Wilmer contesta**, con sus palabras y la fecha. Los códigos no se renumeran.
- La otra rama (`claude/dreamy-faraday-wt46rh`) tiene su propia memoria (ESTADO, BITÁCORA, spec). Último commit suyo que leí: `5990c5b 2026-10-08`. Lo de ella va marcado `[otra]`.

Estados: abierta · contestada · construida en maqueta · construida en la app · en pausa. «Construida en la app» quiere decir en el prototipo o en `beta-prueba` de la otra rama; en `main` solo está la v7.16. Estado de construcción: según el plan de 6l S y los cierres de la otra rama (prototipo y `beta-prueba`, no `main`); no lo verifiqué en el código.

104 filas. Lo que no pude confirmar: si Wilmer contestó algo en el otro chat que no quedó escrito en esa rama; si lo «construido» está de verdad en el código; y qué contestó en la página de pendientes (guarda en su teléfono, no en el repo).

## 1. Preguntas de hoy (maqueta O y demás), abiertas
| Código | Pregunta | Estado | Respuesta de Wilmer | Fuente | Qué sigue |
|---|---|---|---|---|---|
| W1 | Los meses dentro de las frases: ¿mayúscula o minúscula? | abierta | — | `docs/investigacion/2026-10-08/presupuesto-rediseno/revision-O-3.md` «hay que preguntárselo a Wilmer con esas palabras» | Elegir en la página de pendientes. |
| W2 | «Esta deuda ya está en cero.» en dos renglones: ¿se deja así? | abierta | — | `docs/investigacion/2026-10-08/presupuesto-rediseno/revision-O-3.md` ««Esta deuda ya está en cero.» de Microcrédito pasa de una línea a dos» | Elegir en la página de pendientes. |
| W3 | Texto nuevo «Cualquier monto cuenta.»: ¿lo aprobás? | abierta | — | `docs/investigacion/2026-10-08/presupuesto-rediseno/revision-O-3.md` «pero Wilmer tiene que aprobar el texto» | Elegir en la página de pendientes. |
| W4 | La frase de «Ya pagué» que reemplaza «Solo el resto baja la deuda» | abierta | — | `docs/investigacion/2026-10-05/finerd/maquetas/LENGUAJE.md` ««solo el resto no es muy claro ni para mí»» | Elegir en la página de pendientes. |
| W5 | «Ya pagué»: ¿«—» en las cajitas hasta que toques intereses? | abierta | — | `docs/investigacion/2026-10-05/finerd/maquetas/N/NOTAS.md` «se resolvió con «—» en las dos cajitas hasta que toques intereses o pólizas» | Elegir en la página de pendientes. |
| W6 | ¿Dejamos en la maqueta una variante «como hoy» de la hoja «Ya pagué»? | abierta | — | `docs/investigacion/2026-10-05/finerd/maquetas/N/NOTAS.md` «¿Se deja una variante «como hoy» en el panel?» | Elegir en la página de pendientes. |
| W7 | Monedas de Ajustes de 35,5 px: ¿se ensanchan a 44? | abierta | — | `docs/investigacion/2026-10-05/finerd/maquetas/N/NOTAS.md` «¿se ensanchan a 44?» | Elegir en la página de pendientes. |
| W8 | «Cuánto va a cada deuda este mes»: ¿le quitamos el borde a la caja? | abierta | — | `docs/investigacion/2026-10-05/finerd/maquetas/N/NOTAS.md` «¿le quitamos el borde y el relleno de la caja?» | Elegir en la página de pendientes. |
| W9 | «¿Cómo funciona esta pantalla?» al final de Deudas: ¿sí? | abierta | — | `docs/investigacion/2026-10-08/presupuesto-rediseno/auditoria-feedback.md` «Falta confirmar Deudas.» | Elegir en la página de pendientes. |
| W10 | Avisos que salieron de Hoy: la tasa supuesta, las compras a cuotas y lo que vale tu hora | abierta | — | `docs/investigacion/2026-10-05/finerd/maquetas/LENGUAJE.md` «Hoy solo están en la hoja de cada deuda o en ninguna parte.» | Elegir en la página de pendientes. |
| W11 | Cajita de ahorro con ₡0: ¿qué muestra y qué abre? | abierta | — | `docs/investigacion/2026-10-05/finerd/maquetas/LENGUAJE.md` «hoy abre una lista vacía» | Elegir en la página de pendientes. |
| W12 | La letra del iPhone: ¿la app debe seguir el tamaño de texto del teléfono? | abierta | — | `docs/investigacion/2026-10-05/finerd/maquetas/LENGUAJE.md` «hoy la app no lo sigue. ¿Debería?» | Elegir en la página de pendientes. |
| W13 | Textos nuevos bajo los stickers de Progreso (13b): «falta 1 mes» y «faltan {n} meses» | abierta | — | `docs/investigacion/2026-10-05/finerd/maquetas/O/NOTAS.md` «tres textos que hay que aprobar» | Elegir en la página de pendientes. |
| W14 | La bici sin ciclista parece que anduviera sola: ¿qué hacemos? | abierta | — | `docs/investigacion/2026-10-08/bienvenida-viva/animacion-natural.md` «La bici sin ciclista parece que anduviera sola.» | Elegir en la página de pendientes. |
| W15 | El zaguate y el pájaro: ¿más poses o una sola pose con rebote? | abierta | — | `docs/investigacion/2026-10-08/bienvenida-viva/animacion-natural.md` «El zaguate y el pájaro» | Elegir en la página de pendientes. |
| W16 | ¿Corrés la prueba de poses del zaguate en ChatGPT? | abierta | — | `docs/investigacion/2026-10-08/bienvenida-viva/animacion-natural.md` «¿Corrés la prueba de poses del zaguate en ChatGPT?» | Elegir en la página de pendientes. |
| W17 | Rive: ¿mover y deformar el arte de ChatGPT cuenta como «el código dibuja»? | abierta | — | `docs/investigacion/2026-10-08/bienvenida-viva/animacion-natural.md` «¿mover y deformar el arte de ChatGPT cuenta como «el código dibuja» (regla 8)?» | Elegir en la página de pendientes. |
| W18 | Ajustes: ¿la fila «Tu respaldo» muestra el estado? | abierta | — | `docs/investigacion/2026-10-05/finerd/maquetas/N/NOTAS.md` «¿querés ver el estado del respaldo en la fila («Respaldado hoy…»)?» | Elegir en la página de pendientes. |
| W19 | Al terminar de activar el respaldo: ¿dónde te deja? | abierta | — | `docs/investigacion/2026-10-05/finerd/maquetas/N/NOTAS.md` «que al terminar de activar el respaldo te deje en la pantalla «Tu respaldo» en vez de en Hoy» | Elegir en la página de pendientes. |
| W20 | La casa de noche es la casa de día: ¿la subida del 26 de setiembre estuvo mal? | abierta | — | `docs/ESTADO.md` «Preguntarle a Wilmer si la subida estuvo mal» | Elegir en la página de pendientes. |
| W21 | ¿El lenguaje nuevo reemplaza la regla del spec «el lenguaje visual de v6.15 se conserva tal cual»? | abierta | — | `docs/ESTADO.md` ««el lenguaje visual de v6.15 se conserva tal cual»» | Elegir en la página de pendientes. |
| W22 | La barra del ahorro de emergencia se reinicia al tocar «Ya pagué»: ¿se arregla en la app? | abierta | — | `docs/investigacion/2026-10-08/presupuesto-rediseno/comentarios-wilmer-maqueta-O.md` «cuando toco ya pagué, como que se reinicia la barra de ahorro de emergencia y vuelve donde estaba» | Elegir en la página de pendientes. |
| W23 | La raya bajo el monto de «Tu plan» en el recorrido: ¿se arregla en la app? | abierta | — | `docs/investigacion/2026-10-08/presupuesto-rediseno/comentarios-wilmer-maqueta-O.md` «sigues mostrando el monto en tu plan subrayado cuando hago el tour, wtf» | Elegir en la página de pendientes. |

## 2. Respuestas de hoy (9 oct, LENGUAJE 33 y 32) y «Por semana»
| Código | Pregunta | Estado | Respuesta de Wilmer | Fuente | Qué sigue |
|---|---|---|---|---|---|
| O1 | «faltan ₡600,000» y la fecha debajo: ¿cómo? | construida en maqueta | 9 oct, opción a: «faltan ₡600,000» y debajo «ago 2027», sin punto («O1a: «faltan ₡600,000» y debajo «ago 2027», sin punto (como quedó)). | `docs/investigacion/2026-10-05/finerd/maquetas/LENGUAJE.md` «O1a: «faltan ₡600,000» y debajo «ago 2027»» | Pasar al spec. |
| O2 | «Por semana»: ¿con cuántos días se divide? | en pausa | 9 oct, eligió 2c, y después: «ok entonces no la caguemos con la 02c». Cambia la matemática: va al spec antes que al código. | `docs/investigacion/2026-10-05/finerd/maquetas/LENGUAJE.md` «Wilmer (9 oct): «ok entonces no la caguemos con la 02c» | Elegir entre S1 y S2 en la página «Por semana» (https://claude.ai/artifact/VptQwM7QvPCK7JunKUuxWV). |
| O3 | El carrusel de stickers de Progreso | contestada | 9 oct, opción c: carrusel con los stickers del tamaño de antes y el cuarto asomado. | `docs/investigacion/2026-10-05/finerd/maquetas/LENGUAJE.md` «O3c: carrusel con los stickers del tamaño de antes y el cuarto asomado.» | Ajustar la maqueta y pasar al spec. |
| O4 | Fila del ahorro cuando no apartaste | contestada | 9 oct, opción c: «Por apartar» (inglés «To set aside»). | `docs/investigacion/2026-10-05/finerd/maquetas/LENGUAJE.md` «O4c: «Por apartar» (inglés «To set aside») en la fila del ahorro cuando no apartaste.» | Ajustar la maqueta y pasar al spec. |
| O5 | «Mucho espacio arribita del monto principal»: ¿dónde? | construida en maqueta | 9 oct, opción a: era el espacio de dentro de las cajitas (ya arreglado). | `docs/investigacion/2026-10-05/finerd/maquetas/LENGUAJE.md` «O5a: el espacio era el de dentro de las cajitas (ya arreglado).» | Nada. |
| O6 | Texto de lo de más en la maqueta | contestada | 9 oct, opción c: «Lo de más, a tus deudas» en vez de «Lo de más, al mes». | `docs/investigacion/2026-10-05/finerd/maquetas/LENGUAJE.md` «O6c: «Lo de más, a tus deudas» en vez de «Lo de más, al mes»» | Pasar al spec con su inglés. |
| S1 | «Por semana» gratis: ¿qué cuenta y qué unidad? (opciones S1a a S1d; la a es la recomendada) | abierta | — | `docs/investigacion/2026-10-09/por-semana/build.py` | Elegir en la página «Por semana». |
| S2 | «Por semana» en el PRO, con lo gastado (opciones S2a y S2b) | abierta | — | `docs/investigacion/2026-10-09/por-semana/build.py` | Elegir en la página «Por semana». |
| L32 | Las 15 decisiones de Presupuesto y Progreso | construida en maqueta | 9 oct: «1b · 2c · 3a · 4b · 5c · 6b · 7c · 8c · 9b · 10b · 11b · 12b · 13b · 14b · 15a». | `docs/investigacion/2026-10-05/finerd/maquetas/LENGUAJE.md` «1b · 2c · 3a · 4b · 5c · 6b · 7c · 8c · 9b · 10b · 11b · 12b · 13b · 14b · 15a» | Detalle en `LENGUAJE.md` 32. Pasan al spec cuando se decida W21. |

## 3. Preguntas viejas (W24 a W54) contra la otra rama
Contestadas del todo: W24 a W33 (10). En parte: W34, W43, W49. Siguen abiertas con cita reciente: W36, W45, W48. El resto: sin respuesta en la otra rama.

| Código | Pregunta | Estado | Respuesta de Wilmer | Fuente | Qué sigue |
|---|---|---|---|---|---|
| W24 | D1 · Pago anotado a «Todas mis deudas» antes de armar el plan (doble conteo) | construida en la app | 3 oct «sería un b+c»; 6 oct, P1: «a no pregunta salvo que no alcance, b sí, c no». | [otra] `docs/HOMECOMING-v7-SPEC.md` «D1 (12): «sería un b+c»»; [otra] `docs/HOMECOMING-v7-SPEC.md` «P1 D1: a no pregunta salvo que no alcance, b sí, c no» | Hecha en v7.59 (D1 e). |
| W25 | D2 · «Más abajo» tapa la fecha del pago | construida en la app | 3 oct: «Más abajo» se va solo a los 6–7 s, no a los 3 (punto 13); 6 oct: P4 «lo cubre W8». | [otra] `docs/HOMECOMING-v7-SPEC.md` ««Más abajo» se va solo a los 6–7 s»; [otra] `docs/HOMECOMING-v7-SPEC.md` «P4 D2: lo cubre W8 (la píldora esquiva el título)» | El reloj de 6,5 s va en v7.56; que no tape el título (V56-W8) estaba planeado para v7.58. |
| W26 | D3 · Palabras para quien no tiene salario | construida en la app | 3 oct: «intentemos pero dejémoslo fácil de quitar si no me gusta»; 6 oct, P3: opción A, «tu día de pago». | [otra] `docs/HOMECOMING-v7-SPEC.md` «intentemos pero dejémoslo fácil de quitar si no me gusta»; [otra] `docs/HOMECOMING-v7-SPEC.md` «P3 D3: A, «tu día de pago»» | Hecha en v7.58. |
| W27 | D5 · Camino C (spec 6l B.3) | construida en la app | 3 oct: «sí» (D5, 15); 6 oct: «los textos T1–T8 «sí a todos»». | [otra] `docs/HOMECOMING-v7-SPEC.md` «D5 (15): sí.»; [otra] `docs/HOMECOMING-v7-SPEC.md` «los textos T1–T8 «sí a todos»» | Planeada para v7.58 («D5 con 3»). |
| W28 | D6 · Ajustes (spec 6l B.4) | construida en la app | 3 oct: opción a, «definitivamente» (16 Ajustes); 6 oct: pantalla completa, «hoja completa» (T4d). | [otra] `docs/HOMECOMING-v7-SPEC.md` «16 Ajustes: opción a, «definitivamente».»; [otra] `docs/HOMECOMING-v7-SPEC.md` «T4d pantalla completa («hoja completa»» | Ajustes con una fila por dato: v7.55 (6l Q 16a); pantalla completa: v7.57. |
| W29 | D7 · Compra a cuotas (spec 6l B.5) | construida en la app | 3 oct: sí, «pensando en cuotas y con mate que matchee»; 6 oct: textos T1–T8 «sí a todos» (la frase «Zapatos: última cuota este mes.» es T6). | [otra] `docs/HOMECOMING-v7-SPEC.md` «pensando en cuotas y con mate que matchee»; [otra] `docs/HOMECOMING-v7-SPEC.md` «Hoy: «Zapatos: última cuota este mes.» (T6, espera)» | La siguiente compra: v7.56; la frase: v7.58; la fila: v7.59. |
| W30 | D8 · Lo de más al agregar una deuda desde Deudas | construida en la app | 3 oct: «sí a las recomendadas» (D8, D9, D10 y D11, puntos 18 a 21). | [otra] `docs/HOMECOMING-v7-SPEC.md` «D8, D9, D10, D11 (18–21): sí a las recomendadas.» | Hecha en v7.58. |
| W31 | D9 · Solo compras a cuotas: «₡0» en Hoy | construida en la app | 3 oct: «sí a las recomendadas» (D8, D9, D10 y D11, puntos 18 a 21). | [otra] `docs/HOMECOMING-v7-SPEC.md` «D8, D9, D10, D11 (18–21): sí a las recomendadas.» | Hecha en v7.56. |
| W32 | D10 · «¿Te cayó plata extra?» contra «un pago que ya hiciste» | construida en la app | 3 oct: «sí a las recomendadas» (D8, D9, D10 y D11, puntos 18 a 21). | [otra] `docs/HOMECOMING-v7-SPEC.md` «D8, D9, D10, D11 (18–21): sí a las recomendadas.» | Hecha en v7.58. |
| W33 | D11 · Píldora del idioma «siempre visible» | contestada | 3 oct: «sí a las recomendadas» (D8, D9, D10 y D11, puntos 18 a 21). | [otra] `docs/HOMECOMING-v7-SPEC.md` «D8, D9, D10, D11 (18–21): sí a las recomendadas.» | Se queda como está (D11 «Sin cambio»). |
| W34 | Lo que se ve de v7.51 (hoja oscurecida, «vence el 30», fecha larga, letra de stickers de código, aguinaldo cada año, recarga sola) | abierta | Solo «vence el 30»: 3 oct «si, solo usa el día que es». Lo demás: sin respuesta; el aguinaldo dice «falta que Wilmer lo apruebe». | [otra] `docs/HOMECOMING-v7-SPEC.md` «si, solo usa el día que es»; [otra] `docs/HOMECOMING-v7-SPEC.md` «falta que Wilmer lo apruebe» | Mostrarle lo que falta (todo menos «vence el 30»). |
| W35 | F7 y F9 de v7.51 (volver a donde estabas; IBAN pegado sin aviso) | abierta | — (sin respuesta en la otra rama) | [otra] `docs/BITACORA.md` «F7 de v7.51 ya está construido en el prototipo, aunque esperaba decisión.»; [otra] `docs/BITACORA.md` «F9 (pegar un IBAN en «Monto total pagado» no hace nada y no avisa; pide texto nuevo)» | F9 pide texto nuevo: proponerlo. |
| W36 | «setiembre» o «septiembre» | abierta | — (la otra rama la aplazó) | [otra] `docs/HOMECOMING-v7-SPEC.md` «dominó o bolinchas; «setiembre» o «septiembre»; el presupuesto PRO.» | Aplazada hasta después de la primera tanda de la beta. |
| W37 | La palabra para «lo de más» y dónde va «Me cayó plata extra» (6l B.1 y B.2) | abierta | El «dónde» quedó de hecho: Hoy H2 lleva la fila «¿Te cayó plata extra?» debajo de la tarjeta, 7 oct «h2 es mi gallo». La palabra: nadie la eligió; el prototipo usa «Lo de más» y hoy O6c dice «Lo de más, a tus deudas». | `docs/investigacion/2026-10-05/finerd/maquetas/LENGUAJE.md` «h2 es mi gallo»; [otra] `docs/HOMECOMING-v7-SPEC.md` ««Lo de más» (calza con la pregunta» | Preguntar solo la palabra: «Lo de más» (ya en uso), «El empujón» o «El extra». |
| W38 | Lista b de campos (textos de error nuevos de la revisión de v7.50) | abierta | — (sin respuesta en la otra rama) | [otra] `docs/BITACORA.md` «La lista b de campos (textos de error nuevos).» | Mostrarle los textos. |
| W39 | Recorrido: opciones 0–4 (6e7 B1) | abierta | — (probablemente superada por 6l G y 6l T5; la otra rama no lo dice) | [otra] `docs/BITACORA.md` «B1 Recorrido, opciones 0 a 4.» | Confirmar con Wilmer que 6l G la reemplazó y cerrarla. |
| W40 | Gastos del año: sobre con lo apartado (A) o solo fecha y ✓ (B) | abierta | — (se construyó B, la hoja; el sobre quedó pendiente) | [otra] `docs/BITACORA.md` «El sobre (opción A) sigue pendiente.» | Preguntar si el sobre sigue o se descarta. |
| W41 | Seis colores del anillo y barra del salario (6e7 D) | abierta | — (sin respuesta en la otra rama) | [otra] `docs/HOMECOMING-v7-SPEC.md` «La barra del salario en «Hasta que te paguen»»; [otra] `docs/HOMECOMING-v7-SPEC.md` «Seis colores nuevos, solo para el anillo de «Debés en total»» | Preguntar. (El H2 de LENGUAJE es de Hoy, no del anillo.) |
| W42 | «Me cayó plata extra» para lo que sobra del pago del mes y «mínimos y cuotas» (6e7 D) | abierta | — (la palabra «cuota/mínimo/pagos» la tocó 6l F3 D1, 1 oct; no se dijo que cierre esta) | [otra] `docs/HOMECOMING-v7-SPEC.md` «¿«Mínimos y cuotas»? Hay que probarlo con personas.» | Confirmar si 6l F3 y D10 la cierran. |
| W43a | 6e5 D · intereses estimados en «Ya pagué» | construida en la app | 6 oct: «Decidido (Wilmer, 6 oct): opción A.» | [otra] `docs/HOMECOMING-v7-SPEC.md` «Decidido (Wilmer, 6 oct): opción A.» | Hecha en v7.59 (U2). |
| W43b | 6e5 D · horas con el salario de cada pago, aguinaldo, «La siguiente meta son 6», pólizas en la comparación de órdenes | abierta | Solo la fecha de fin se tocó: 8 oct «Sí, quieta» y «Sin el mes». Lo demás, sin respuesta. | [otra] `docs/HOMECOMING-v7-SPEC.md` «Sí, quieta»; [otra] `docs/HOMECOMING-v7-SPEC.md` «Sin el mes»; [otra] `docs/BITACORA.md` «Horas con el salario de cada pago (si sube el salario, las horas ganadas bajan).» | Preguntar las cuatro que quedan. |
| W44 | v7.29 · que «Me cayó plata extra» reparta sola, el ₡ de las monedas, la semana | abierta | — (el ₡ de las monedas pasó a ¢ en v7.31; no hay respuesta explícita) | `CLAUDE.md` «semana = lo básico × 12 ÷ 52» | «Por semana» está en pausa (S1/S2); las otras dos, preguntar. |
| W45 | Respaldo (6j): decisiones antes de ofrecer «Conectar otro teléfono» | abierta | — (la otra rama escondió el respaldo en la beta, 6 oct; esto sigue aparte) | [otra] `docs/HOMECOMING-v7-SPEC.md` «Sigue pendiente, y no es de la beta: datos de ejemplo y restaurar con el respaldo encendido» | Queda para después de la primera tanda de la beta. |
| W46 | Peso de la app: 5,3 MB (opción: imágenes a 480×360) | abierta | — (sin respuesta en la otra rama) | [otra] `docs/ESTADO.md` «Peso de la app: ~5,4 MB»; [otra] `docs/HOMECOMING-v7-SPEC.md` «medir la primera apertura en 4G» | La prueba de 4G la hace Wilmer en su iPhone (spec 6l U1, prueba 7). |
| W47 | Contraste del botón rojo de noche (2,4:1) | abierta | — (sin respuesta en la otra rama) | [otra] `docs/ESTADO.md` «contraste del rojo de noche» | Cambiar el token rojo pide su aprobación. |
| W48 | Dominó, bolinchas o piedras en la quebrada | abierta | — (la otra rama la aplazó) | [otra] `docs/HOMECOMING-v7-SPEC.md` «dominó o bolinchas; «setiembre» o «septiembre»; el presupuesto PRO.» | Probar con 5 personas, después de la primera tanda. |
| W49 | Cinco preguntas al final de 6e9 B (Tu plata) | abierta | — (la 2, «¿se mantiene el total o lo de más?», la contestó D8: «sí a las recomendadas») | [otra] `docs/HOMECOMING-v7-SPEC.md` «Preguntas para Wilmer: (1) ¿lo básico en un campo con ejemplos» | Preguntar la 1, 3, 4 y 5. |
| W50 | Servidor (finerd): decisiones 1 (a/b/c), 2 y 12, dominio propio, gratis o PRO | abierta | — (es de este chat; la otra rama no lo menciona) | `docs/ESTADO.md` «Esperan a Wilmer: decisiones 1 (a/b/c), 2 y 12 (26–31 toques), dominio propio, gratis o PRO.» | Preguntar con `finerd/servidor/SINTESIS-servidor.md`. |
| W51 | Investigación finerd: las 6 preguntas de E | abierta | — (es de este chat) | `docs/ESTADO.md` «las 6 preguntas de E (E1 recomendada como base)» | Preguntar; E1 recomendada. |
| W52 | ¿Se borra `docs/respaldo-auto/8abb48eb/`? | abierta | — (es de este chat) | `docs/ESTADO.md` «decidir si se borra `docs/respaldo-auto/8abb48eb/`» | Preguntar. |
| W53 | Confirmar la nota de modelos del 6 oct (ESTADO §7) | abierta | — (es de este chat) | `docs/ESTADO.md` «confirmar la nota de modelos del 6 oct (§7)» | Preguntar. |
| W54 | Computadora propia y GitHub Pro | abierta | — (sin respuesta en la otra rama) | [otra] `docs/ESTADO.md` «opcional, GitHub Pro para proteger `main` en GitHub» | Preguntar cuando la tenga. |

## 4. Las once del cierre de v7.56 (V56-W1 a V56-W11)
Se llaman V56 para no chocar con los W de la página. La página de pendientes no las incluye: ninguna sigue abierta.

| Código | Pregunta | Estado | Respuesta de Wilmer | Fuente | Qué sigue |
|---|---|---|---|---|---|
| V56-W1 | Hoy se contradice al terminar las deudas (período de la tarjeta) | construida en la app | 6 oct: «todas las recomendadas, las «a»» («voy a confiarte»). | [otra] `docs/HOMECOMING-v7-SPEC.md` «#### U7 · W1–W11: las once «a»»; [otra] `docs/investigacion/2026-10-05/v756/CIERRE.md` «## Lo que necesita a Wilmer (opciones; la recomendada primero y marcada)» | Hecha en v7.59 (accc24e). |
| V56-W2 | «Cambiar» de «Pago a deudas» sin deudas con saldo | construida en la app | 6 oct: «todas las recomendadas, las «a»» («voy a confiarte»). | [otra] `docs/HOMECOMING-v7-SPEC.md` «#### U7 · W1–W11: las once «a»»; [otra] `docs/investigacion/2026-10-05/v756/CIERRE.md` «## Lo que necesita a Wilmer (opciones; la recomendada primero y marcada)» | Hecha en v7.59. |
| V56-W3 | Recorrido de Tu plata en pantallas bajas | contestada | 6 oct: «todas las recomendadas, las «a»» («voy a confiarte»). | [otra] `docs/HOMECOMING-v7-SPEC.md` «#### U7 · W1–W11: las once «a»»; [otra] `docs/investigacion/2026-10-05/v756/CIERRE.md` «## Lo que necesita a Wilmer (opciones; la recomendada primero y marcada)» | Solo cambia el spec; ya está en 6l R. Sin código. |
| V56-W4 | Arreglo 11 con 2 deudas («Es la más pequeña.») | construida en la app | 6 oct: «todas las recomendadas, las «a»» («voy a confiarte»). | [otra] `docs/HOMECOMING-v7-SPEC.md` «#### U7 · W1–W11: las once «a»»; [otra] `docs/investigacion/2026-10-05/v756/CIERRE.md` «## Lo que necesita a Wilmer (opciones; la recomendada primero y marcada)» | Hecha en v7.58. |
| V56-W5 | Empate de tasa con órdenes distintos (`plan_aval_tie`) | construida en la app | 6 oct: «todas las recomendadas, las «a»» («voy a confiarte»). | [otra] `docs/HOMECOMING-v7-SPEC.md` «#### U7 · W1–W11: las once «a»»; [otra] `docs/investigacion/2026-10-05/v756/CIERRE.md` «## Lo que necesita a Wilmer (opciones; la recomendada primero y marcada)» | Hecha en v7.58. |
| V56-W6 | «Es la más pequeña» de una deuda más grande a la vista (`wz4_why_small_month`) | construida en la app | 6 oct: «todas las recomendadas, las «a»» («voy a confiarte»). | [otra] `docs/HOMECOMING-v7-SPEC.md` «#### U7 · W1–W11: las once «a»»; [otra] `docs/investigacion/2026-10-05/v756/CIERRE.md` «## Lo que necesita a Wilmer (opciones; la recomendada primero y marcada)» | Hecha en v7.58 (el cierre la nombra). |
| V56-W7 | D9 y el préstamo al 0 % | contestada | 6 oct: «todas las recomendadas, las «a»» («voy a confiarte»). | [otra] `docs/HOMECOMING-v7-SPEC.md` «#### U7 · W1–W11: las once «a»»; [otra] `docs/investigacion/2026-10-05/v756/CIERRE.md` «## Lo que necesita a Wilmer (opciones; la recomendada primero y marcada)» | Solo spec: falta pegar la frase (el cierre de v7.59 dice que `v758test` p20 sigue fallando por eso). |
| V56-W8 | «Más abajo» tapa el título «Todo lo de este mes está pagado» a 320 | contestada | 6 oct: «todas las recomendadas, las «a»» («voy a confiarte»). | [otra] `docs/HOMECOMING-v7-SPEC.md` «#### U7 · W1–W11: las once «a»»; [otra] `docs/investigacion/2026-10-05/v756/CIERRE.md` «## Lo que necesita a Wilmer (opciones; la recomendada primero y marcada)» | Planeada para v7.58; el cierre de v7.58 no la nombra: sin confirmar que esté hecha. |
| V56-W9 | Recibo con montos de ocho cifras a 320 | contestada | 6 oct: «todas las recomendadas, las «a»» («voy a confiarte»). | [otra] `docs/HOMECOMING-v7-SPEC.md` «#### U7 · W1–W11: las once «a»»; [otra] `docs/investigacion/2026-10-05/v756/CIERRE.md` «## Lo que necesita a Wilmer (opciones; la recomendada primero y marcada)» | Se acepta como límite conocido. Nada que hacer. |
| V56-W10 | Recibo a menos de 360 px (v7.56) | contestada | 6 oct: «todas las recomendadas, las «a»» («voy a confiarte»). | [otra] `docs/HOMECOMING-v7-SPEC.md` «#### U7 · W1–W11: las once «a»»; [otra] `docs/investigacion/2026-10-05/v756/CIERRE.md` «## Lo que necesita a Wilmer (opciones; la recomendada primero y marcada)» | Queda como está. Nada que hacer. |
| V56-W11 | De gusto (revisor de iPhone, cinco puntos) | contestada | 6 oct: «todas las recomendadas, las «a»» («voy a confiarte»). | [otra] `docs/HOMECOMING-v7-SPEC.md` «#### U7 · W1–W11: las once «a»»; [otra] `docs/investigacion/2026-10-05/v756/CIERRE.md` «## Lo que necesita a Wilmer (opciones; la recomendada primero y marcada)» | Se toma lo recomendado en cada punto, después de la primera tanda de la beta: sin construir. |

## 5. Abiertas que solo viven en la otra rama (según sus cierres y su spec)
Ya están en la página de pendientes, en el grupo «Del otro chat (v7.57 a v7.60): parecen abiertas», con el mismo código. Sin respuesta de Wilmer en lo que leí.

| Código | Pregunta | Estado | Respuesta de Wilmer | Fuente | Qué sigue |
|---|---|---|---|---|---|
| N57-5 | Gusto del revisor de iPhone en v7.57 (G1–G3, D1–D3) | abierta | — (el cierre decidió 1–4; el 5 no aparece en el spec) | [otra] `docs/investigacion/2026-10-06/v757/CIERRE.md` «5. Gusto del revisor de iPhone» | Preguntar o dejar lo recomendado y decirlo. |
| N57-6 | Cambios de comportamiento de v7.57 que ningún texto pide literalmente (animación de 300 ms, «Ver de dónde sale» en el paso 3, atrás desde «Tu mes», lo de más a «Faltan de anotar») | abierta | — (sin respuesta en la otra rama) | [otra] `docs/investigacion/2026-10-06/v757/CIERRE.md` «6. Cambios de comportamiento que ningún texto de Wilmer pide literalmente» | Confirmar o pedir cambio. |
| N57-iPhone | Probar v7.57 en el iPhone: 6, 7, 10, la tira de 4, T4c, T4d, instalar, sin internet, subir de versión, atrás, 4G | abierta | — (solo se sabe que confirmó el doble toque, 8 oct) | [otra] `docs/HOMECOMING-v7-SPEC.md` «6, 7, 10, la tira de 4, T4c, T4d, instalar, sin internet, subir de versión, atrás, 4G»; [otra] `docs/ESTADO.md` «ya revisé, arreglado» | Tarea de Wilmer (2 minutos por cosa). |
| N58-1 | Textos «de las que anotaste»: 14 en ES y 15 en EN, escritos por el constructor; solo aprobó una frase | abierta | — (sin respuesta en la otra rama) | [otra] `docs/investigacion/2026-10-07/v758/CIERRE.md` «1. Textos «de las que anotaste» (14 en ES, 15 en EN)» | Leerlos antes de `beta` (recomendado). |
| N58-2 | «A, B and C» o «A, B, and C» en inglés | abierta | — | [otra] `docs/investigacion/2026-10-07/v758/CIERRE.md` «2. Tres nombres en inglés» | Recomendado: la de hoy, sin coma. |
| N58-3 | «El día de pago, en este orden» (hecho) o volver a «Cuando te pagan, en este orden» | abierta | — (aprobó P3 A, que lo respalda) | [otra] `docs/investigacion/2026-10-07/v758/CIERRE.md` «3. D3 «El día de pago, en este orden»» | Recomendado: dejarlo. |
| N58-4 | «Todas mis deudas»: tocar el tipo cambia «Pago al mes» | abierta | — | [otra] `docs/investigacion/2026-10-07/v758/CIERRE.md` «4. «Todas mis deudas»: tocar el tipo cambia «Pago al mes»» | Recomendado: dejarlo. |
| N58-5 | «36 %» (paso 4) contra «36%» (Tu plan) | abierta | — | [otra] `docs/investigacion/2026-10-07/v758/CIERRE.md` «5. «36 %» (paso 4) y «36%» (Tu plan)» | Recomendado: «36 %» en español y «36%» en inglés en las dos. |
| N58-6 | Hoja «Anotar un pago extra» a 320: el título se parte en dos; botones de «¿Salir sin guardar?» en columna a 360 y 320 | abierta | — | [otra] `docs/investigacion/2026-10-07/v758/CIERRE.md` «6. Hoja «Anotar un pago extra» a 320 px» | Recomendado: dejarlos. |
| N59-F | «Más abajo» tapa el final del texto del paso 4 a 320 px (de antes) | abierta | — | [otra] `docs/investigacion/2026-10-08/v759/CIERRE.md` «F. «Más abajo» tapa el final del texto del paso 4 a 320 px» | Mirar en el iPhone antes de cambiar nada. |
| N60-6 | De gusto de antes de v7.60: «Más abajo» a 320×568; «Each month, in total» parte la línea en inglés | abierta | — | [otra] `docs/investigacion/2026-10-08/v760/CIERRE.md` «6. De gusto, de antes de v7.60:» | Mirar en el iPhone antes de cambiar nada. |
| N60-7 | Probar M (miles al escribir) en el iPhone: escribir 520000, borrar en medio, pegar «520.000», aguinaldo; y un teclado distinto en Android | abierta | — | [otra] `docs/investigacion/2026-10-08/v760/CIERRE.md` «7. Cosas de M que el constructor ya dejó pendientes:» | Tarea de Wilmer (2 minutos). |
| N60-9 | El consejo del recorrido de Deudas dice «el mes en que terminás» y Tu plan ya no dirá el mes | abierta | — (sin respuesta en la otra rama) | [otra] `docs/HOMECOMING-v7-SPEC.md` «Pendiente de Wilmer: el consejo del recorrido de Deudas dice «el mes en que terminás»» | Cambiar el texto del consejo (pide su visto bueno). |
| N-T8 | E14: el aviso de logro espera a que cierre la hoja | abierta | — (el spec dice «Espera decisión») | [otra] `docs/HOMECOMING-v7-SPEC.md` «E14: el aviso de logro espera a que cierre la hoja. Espera decisión.» | Preguntar. |
| N-T6 | Tu plan: «Atrás» vuelve a Hoy arriba, ¿o a la tarjeta? | abierta | — (el cierre de v7.57 lo lista en N57-6) | [otra] `docs/HOMECOMING-v7-SPEC.md` «Atrás vuelve a Hoy arriba; ¿a la tarjeta?» | Se contesta con N57-6. |

## 6. Tareas de Wilmer anotadas en la otra rama
También están en la página, entre las tareas.

| Código | Pregunta | Estado | Respuesta de Wilmer | Fuente | Qué sigue |
|---|---|---|---|---|---|
| X1 | El cuadro 5508 del BCCR, fila «II semestre 2026», desde su teléfono (para el tope de la tasa) | abierta | — (v7.59 trae `RATE_CAP_HASTA`; no se sabe si ya lo mandó) | [otra] `docs/HOMECOMING-v7-SPEC.md` «El cuadro 5508 del BCCR, fila «II semestre 2026», desde su teléfono (U2)» | Preguntarle si ya lo mandó. |
| X2 | Prueba 2 de U3: mandarse el enlace por WhatsApp y tocarlo (¿abre Safari o se queda en WhatsApp?) | abierta | — (sin respuesta) | [otra] `docs/HOMECOMING-v7-SPEC.md` «Prueba 2 de U3: mandarse el enlace por WhatsApp y tocarlo» | Tarea de Wilmer. |
| X3 | Las respuestas del barbero sobre el local y la Caja (ingreso sin día fijo, U5) | abierta | — (sin respuesta) | [otra] `docs/HOMECOMING-v7-SPEC.md` «Las respuestas del barbero sobre el local y la Caja (U5)» | Tarea de Wilmer; bloquea v7.62. |
| X4 | Los nombres de los botones de iOS al agregar a inicio, con captura (U3) | abierta | — (sin respuesta) | [otra] `docs/HOMECOMING-v7-SPEC.md` «Los nombres de los botones de iOS al agregar a inicio, con captura (U3)» | Tarea de Wilmer. |

## 7. Tareas de Wilmer de esta rama

| Código | Pregunta | Estado | Respuesta de Wilmer | Fuente | Qué sigue |
|---|---|---|---|---|---|
| T1 | Contestar las 7 preguntas que siguen abiertas de la bienvenida | abierta | — | `docs/investigacion/2026-10-05/finerd/maquetas/LENGUAJE.md` «Las otras siete preguntas siguen abiertas.» | Tarea de Wilmer. |
| T2 | Generar en ChatGPT la ventana con luna (la noche en vez del sol) | abierta | — | `docs/investigacion/2026-10-05/finerd/maquetas/LENGUAJE.md` «la ventana con luna (`prompt-ventana-luna.md`, por generar)» | Tarea de Wilmer. |
| T3 | Generar la balanza de «Tu plan» y elegir (chorreador o balanza redibujada) | abierta | — | `docs/ESTADO.md` «generar en ChatGPT el chorreador (recomendado) o la balanza redibujada» | Tarea de Wilmer. |
| T4 | La foto del estado de cuenta de la hija (la de la prueba con personas), para las minicuotas | abierta | — | `docs/ESTADO.md` «la foto del estado de cuenta de la hija» | Tarea de Wilmer. |
| T5 | Probar en el iPhone, 2 minutos | abierta | — | `CLAUDE.md` «**Probar en iPhone (2 minutos):** instalada, abrir Ajustes y deslizar desde el borde izquierdo» | Tarea de Wilmer. |
| T6 | Las pruebas 1, 2 y 4 de finerd en tu iPhone, y las capturas de tu automatización | abierta | — | `docs/ESTADO.md` «pruebas 1, 2 y 4 de A §6 en su iPhone (3 minutos; la 2 decide si el atajo abre la app)» | Tarea de Wilmer. |
| T7 | Generar los stickers con Astra | abierta | — | `CLAUDE.md` «Wilmer los genera con Astra (`arte/prompts/stickers-astra.md`) y los sube a `arte/stickers/`» | Tarea de Wilmer. |
| T8 | Revisar los 6 consejos con ojo tico | abierta | — | `CLAUDE.md` «Revisar los 6 consejos con ojo tico» | Tarea de Wilmer. |
| T9 | Prueba con 5 personas reales | abierta | — | `docs/ESTADO.md` «**Prueba con 5 personas reales**, incluidas la tester y su hija.» | Tarea de Wilmer. |
| T10 | Actualizar la tasa «No la sé» en enero 2027 | abierta | — | `CLAUDE.md` «**Actualizar en enero 2027.**» | Tarea de Wilmer. |


---

## 8. Registro de decisiones de arte (24 y 25 set; se conserva tal cual)

<!-- registro-arte -->
# Homecoming — registro de decisiones de arte (2026-09-24 → 25)

## Aprobado
- Paleta, tipografía y tarjetas de v6: se conservan tal cual. No hay rediseño.
- Logo: el 01 de v6 (h serif índigo con puerta albaricoque). Se probaron 9 variantes; ninguna lo reemplaza.
- Compañero: el tarrito con anteojos y sonrisa de lado (registro Frutopia). Se llena con las horas hacia el siguiente logro y "explota" con monedas al llenarse. Otras opciones (moneda, lámpara, chanchito con anteojos) descartadas.
- Monedas: versión 2, con canto estriado, anillo y ₡. La versión 1 "parecía pezones".
- Stickers de logro: 7 hitos, letra a mano, formas tipo Frutopia (estrella, óvalo, píldora, mancha, etiqueta); el texto debe caber dentro de la forma.
- Tarjetas que se quedan de v6: chair, clock, envelope, mug, plant, receipt, scale, window, cards.
- Interacciones: al tocar "Ya pagué" la tarjeta azul desaparece y todo sube; consejos solo en el espacio que queda libre tras un pago; controles nativos siempre, salvo confirmaciones destructivas (hoja propia).

## Rechazado
- Rediseño editorial de la app (fuentes distintas, sin cajitas): "perdimos el aesthetic".
- Mecánicas de casino ocultas: acordado que toda mecánica debe poder explicarse en pantalla.
- Collage con fotos vintage (Frutopia): en pausa.
- Tarjetas en registro suelto/Frutopia, en registro Facci, pulidas por código, geométricas por código, vector limpio por código, y alternativas con escenas por código: todas rechazadas. La causa de fondo: el arte de v6 lo generó un modelo de imagen (ChatGPT) y ningún SVG escrito por código llega a ese acabado.

## Pendiente
- 11 ilustraciones nuevas en el lenguaje de la ventana y la silla, generadas con el mismo tipo de herramienta que v6, con Lexux/El Tramito como referencia de acabado.
- Chanchito de tarjeta y planta: se resuelven dentro de esas 11.
