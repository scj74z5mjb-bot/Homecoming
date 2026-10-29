# Paquetes por hilo: todo lo abierto (29 oct 2026)

Pedido de Wil, 20:02:40Z (cmsg_0133ZathTTJuAGqCPyYETvPGYAh2WBeFeUnh7KUPdi93aY): «Hay que hacer todo lo que dejaron abiertos los hilos». Fuente única: `docs/PENDIENTES.md` (rama `claude/tablero`). Cada fila de aquí es una fila de esa lista.

**Regla para todos.** Una fila se cierra solo cuando su evidencia existe: un commit, un aviso (A/D/T) o un mensaje de Wil. Después Tablero la pasa a `hecho` y `bash tools/pendientes-check.sh` tiene que dar `OK` y `barrido: OK`. Si una fila necesita el sí de Wil, se le pregunta en una tarjeta (máximo 4 preguntas por tanda). Ningún hilo la pospone ni la recorta por su cuenta.

**Cuántas filas tiene cada uno:**
- Navegación (App + Diseño, plan que ya corre): 1 fila viva con 9 unidas, más Progreso. No se duplican abajo.
- App, fuera de la navegación: 24 filas para ahora y 3 para después de la beta.
- Diseño: 3 filas (no tiene hilo abierto).
- Tablero: 2 filas.
- Revisión: 2 filas.
- Directora: 1 fila.
- Wil: 2 filas suyas.

## 0. Ya en el plan de navegación de App (no se reparten otra vez)

| Fila | Qué falta | Dónde | Cómo se comprueba |
|---|---|---|---|
| P045 (junta P001 tour del PRO, P002 total sobre el teclado, P003 rediseño, P004 Pegar, P021 y P030 cajitas, P034 galería, P046 cambiar de lado) | Los 6 pasos del plan de App (hilo de App, 18:23:49Z) | `docs/investigacion/2026-10-29/navegacion/PARA-APP.md` (Diseño, f525153d); spec 6v en `proto/v781` | Cada paso es una versión con spec, prueba de otro agente que falla con la versión anterior, revisor y fotos a 440 de día y de noche. P034: la galería incluye los estados con datos («No alcanza», sin datos, con error), no solo las hojas |
| P005 Progreso | Wil contesta la tanda (4 preguntas); después el spec | `docs/investigacion/2026-10-29/progreso/tanda.md` (rama de App) | Respuesta de Wil con su mensaje; spec en git |

Wil marcó P035 «Ya se hizo» (20:02:40Z): probó la v7.80.1. Con eso la v7.80.2 («Pegar» sin la burbuja, `proto/v7802` @ 167d5fba) puede subir a beta-prueba cuando termine su pasada (salvaguarda 6).

## 1. App (fuera de la navegación)

### Para construir (decidido por Wil)
| Fila | Qué falta | Dónde | Cómo se comprueba |
|---|---|---|---|
| P006 | Construir «¿Ya pagaste?» binario (A102: «4 A y 3 días») y contestar la duda «¿«Sí» solo cierra la tarjeta?» | Borrador parado `docs/investigacion/2026-10-21/yapagaste-binario/LEEME.md` (5b3ba5b7) | Spec + prueba que falla con la v7.80.1 (hoy no hay «Recordame» en `app/index.html`) |
| P007 | El color que la persona elige para cada deuda va en sus barritas; la barra grande de arriba queda azul («Las dos», 28 oct 06:16:05Z) | Spec 6r.12 y 6u.7 («lleva su propio borrador») | Hoy solo los grupos tienen color (`shBgColor`). Prueba: elegir color a una deuda y medir el color de su barrita. **Wil la marcó «Ya se hizo»: Tablero le pregunta qué vio antes de cerrarla** |
| P010 | La v7.72 Bienvenida (ensayo en `proto/v772-sobre-766` @ 741ca4b), la v7.74 «Lista para la beta» (U4: «Contanos», `APP_V`, la guía, la encuesta), el ensayo de Wil y `beta` | Spec, tabla de versiones (v7.72 y v7.74); junta P011 (VIVA-17) y K028 (fecha de la beta) | Unión en beta-prueba con su aviso. Hoy beta-prueba (v7.80.1) no trae la calle ni el yigüirro. **Wil la marcó «Ya se hizo»: Tablero le pregunta qué quiso decir** |
| P013 | En diciembre, propuesta con el tope nuevo del BCCR y fotos (65-P5 A) | Spec 6n.14; `RATE_CAP_HASTA='2026-12-31'` | Propuesta a Wil antes del 31 dic con su respuesta |

### Para preguntarle a Wil con foto (una tanda, máximo 4 por vez)
| Fila | Qué falta | Dónde | Cómo se comprueba |
|---|---|---|---|
| P038 (junta P037) | Los textos de error nuevos de la v7.50 (lista b) y el aviso del IBAN pegado como monto, en ES y EN | Spec, sección 8, nota de la v7.50; DECISIONES W35 y W38 | Respuesta de Wil; textos en el diccionario con paridad |
| P039 | ¿«Me cayó plata extra» reparte sola entre las deudas? | DECISIONES W44; spec 6e8 | Respuesta de Wil |
| K001 | La quincena con un gasto grande en una mitad (alquiler el 30) da un «no alcanza» falso; arreglarlo cambia N7 | Spec 6u.7; Revisión 3, caso `alquiler_el_30` | Respuesta de Wil; después Revisión en xhigh y la prueba del caso |
| K004 | La pregunta de 6t.6 sale una vez a quien paga a tiempo el gasto del año siguiente; una regla más angosta | `docs/handoff/2026-10-28-app.md`, punto 1 | Respuesta de Wil; prueba del caso |
| K017 | 66-Q9: esconder la fila «A {name}» con ₡0 | Spec, 66-Q9 | Respuesta de Wil |
| K023 (junta K024) | Lo que los revisores de la v7.70.1 y v7.70.2 pidieron decirle: `yv_paid_grace` sin aprobar, «Pagado ✓ −₡20,000» en verde, la aclaración del tiempo, el marco cortado a 320 px | Avisos A106 y A107; `/mnt/project-files/app/v7702/revision-subida-v7702-2026-10-28.md` | Respuesta de Wil a cada punto |
| K025 | 66-Q10: el tamaño del número de «Por día» cuando no cabe | Spec, 66-Q10 | Respuesta de Wil (puede ir con las cajitas de P045) |
| K027 | Pareja con dos salarios: ¿sigue para después de la beta? | Spec, sección 6j | Respuesta de Wil |
| K005 (junta K029) | Una persona lee el inglés de 6t.4 y 6t.6; cómo aprueba Wil todos los textos en español antes de abrir la beta | `docs/handoff/2026-10-28-app.md`, punto 5 | Antes de `beta`: lista de textos con el sí de Wil |

### Para arreglar sin pregunta (no cambian lo que ve Wil, o solo corrigen)
| Fila | Qué falta | Dónde | Cómo se comprueba |
|---|---|---|---|
| K002 (junta K014) | Céntimos: la fila de ₡1 el mes siguiente por una deuda de ₡0,60, y el medio céntimo de la coma flotante | `docs/handoff/2026-10-28-app.md`, punto 2; spec, sección T | Spec + `mathcheck.py` + Revisión en xhigh (toca el motor: matemática nueva va con pregunta si cambia un número visible) |
| K003 | Último mes del plan: si las partes suman menos que el pago, «Tus deudas» no llega al ✓ | Handoff del 28 oct, punto 4; spec 6t.7 | Prueba con ese caso que falla hoy |
| K006 | O2, O3, H4 del revisor de la v7.80.1 y el «<» con teclado que compone | `/mnt/project-files/app/handoff-2026-10-29-app.md` | Una prueba por punto (O3 puede quedar dentro de P045) |
| K008 | Escribir los avisos A112 (v7.80) y A113 (v7.80.1) | `docs/avisos.md` de App | Las dos líneas en la rama de App |
| K011 | ¿La prueba L ya mide Ajustes dentro de `#view`? | Memoria del project, lista del lunes punto 10 | Commit que lo cierre, o decir que ya estaba |
| K012 | Borrar `proto/prueba-push-borrar` y `proto/v780-prueba-push` (o decir por qué no se puede) | Handoff de App del 29 oct | `git ls-remote origin` ya no las muestra |
| K013 | «Toca pagar el 20» sin mes; adónde va la plata al terminar las deudas (R6 b) | Spec, sección R | Decir si ya está o traer la pregunta |
| K016 | El aviso `plan_under` cuando el pago es igual a los intereses | Spec, sección U2 | Decir si ya está o traer la pregunta |
| K019 (junta K020) | Spec al día en N-T8 (ya construido, 1e0d556a) y `CLAUDE.md` al día con los 26 stickers (sin Astra) | Spec, línea ~1210; `CLAUDE.md`, «Pendientes» | Commit en la rama de App |
| K022 | Quitar la clave `window` del mapa de imágenes | Aviso A104 | La clave ya no aparece en `app/index.html` |
| K026 | ¿«Tu mes» (6t) ya resolvió «el ✓ por período»? | Spec, sección 8 (v7.34) | Decir si ya está o traer la pregunta |

### Después de la beta (Wil las marcó «Falta hacerlo»; siguen pospuestas con sus palabras)
| Fila | Qué es | Sus palabras |
|---|---|---|
| P012 (junta K030 y K032) | BCCR, dólares y su motor | «todo lo recomendado» (14 oct, T059): sale de la beta |
| P031 (junta P008 y K018) | Respaldo 3–4, abogado, parejas, app nativa con Liquid Glass, pen test, cobrar | Spec, sección U |
| P040 | Peso de la app | «Después de beta» (20 oct 03:04:09Z) |

No se empiezan antes de la beta salvo que Wil lo diga.

## 2. Diseño (3 filas; no tiene hilo abierto)
| Fila | Qué falta | Dónde | Cómo se comprueba |
|---|---|---|---|
| K007 | Hoja de colores: marcar los que ya usa otro grupo; el dorado de noche y el rojo de «faltante» se confunden para daltónicos | Spec 6u.7 | Foto con simulación de daltonismo y propuesta a Wil |
| K015 | La cresta del cerro en la ventana de noche de Hoy es tinta oscura (antes blanca): mostrársela a Wil | Spec 6r.7 | Foto a 440 de noche y respuesta de Wil |
| K021 | Pasar la clasificación de las 43 filas abiertas del libro a `docs/DECISIONES.md` (24 hechas, 6 reemplazadas) | `docs/tablero/libro-abiertas-2026-10-29.md` (rama de Tablero) | Commit en `claude/investigacion-finerd` |

## 3. Tablero (2 filas)
| Fila | Qué falta | Dónde | Cómo se comprueba |
|---|---|---|---|
| K009 | Anotar A106–A111 y las 3 maquetas de Diseño del 28 oct en el libro | `docs/tablero/para-el-libro.md` | Commit en `claude/tablero` |
| K010 | Poner al día o archivar `tab-lunes-26oct` y `meta/camino` del kanban | Kanban https://claude.ai/artifact/66DCi7Eqmaq4UVhErgvzX7 | Copia del kanban en una carpeta nueva |

## 4. Revisión (2 filas)
| Fila | Qué falta | Dónde | Cómo se comprueba |
|---|---|---|---|
| P041 (junta P036 y P044) | Auditoría de las instrucciones; contestarle a Wil lo de medium con la fuente | `/mnt/project-files/revision/auditoria-instrucciones-2026-10-29.md` | El archivo existe; los cambios vuelven a Wil antes de aplicarse |
| P033 | Auditoría semanal de esta lista, desde la semana del 2 nov | `docs/PENDIENTES.md` | Informe semanal con `pendientes-check.sh` y filas hechas revisadas al azar |

## 5. Directora (1 fila)
| Fila | Qué falta | Cómo se comprueba |
|---|---|---|
| P009 | Proponerle a Wil el hilo de la verificación formal (TLA+ o Lean); el PRO ya está en beta-prueba | Respuesta de Wil en una tarjeta |

## 6. Wil (2 filas suyas)
- P014: la captura de los botones de iOS al agregar a inicio (X4) y la foto del estado de cuenta de la hija (T4).
- P016: decir qué falta del respaldo, del id de Weave en git y de Android con Marco.
