# Para Wil: la mañana del 6 nov

Escrito a las 12:35Z (6:35 a. m. en Costa Rica). Sale de `docs/PENDIENTES.md` y de git.

## 1. Lo que subió a beta-prueba esta noche

| Versión | Commit | Qué trae |
|---|---|---|
| v7.103 | 85d3695d | La barra de color de cada grupo y «Lo que anotaste» con grupos. |
| v7.104 | c1157ea4 | K053: el aviso nuevo, «Con tu pago de ahora la deuda no empieza a bajar. Primero hay que subir el pago.» Una hipoteca a 23 años no lo lleva. P074: las partes del pago extra con céntimos suman exacto lo que sobra. K038 quedó fuera. |
| v7.105 | c258df61 | P107: el teclado ya no deja un hueco debajo de la hoja. P108: el recorrido del PRO sale apenas lo prendés. P106: el lápiz en lugar de los puntitos, 2 px más arriba. |
| v7.107 | 4b5032aa | P110: la hoja «¿Querés ahorrar? Acá te ayudo» en la tarjeta del ahorro de Progreso. El tip37 nuevo. Los intereses del año (P111 y P113) están en el código, pero escondidos hasta tu sí. |

La v7.106 no subió sola: quedó adentro de la v7.107.

Ninguna de estas cosas está comprobada en iPhone. Lo que más importa probar en tu teléfono es el teclado (P107) y el recorrido del PRO (P108).

## 2. Lo que espera tu sí

1. **Intereses del año (P111) y cuánto te ahorrás con tu plan frente al mínimo (P113).** Ya aprobaste las reglas: «si. ya cuando tengamos la muestra lista me avisas para verlas, aprobar y construir» (05:52:06Z). Falta que veás la muestra; las fotos a 440×956 están en `/mnt/project-files/app/intereses-muestra/v7107/`. La revisión de la matemática cambió algunas cosas de lo que aprobaste. Te las van a explicar una por una antes de tu sí.
2. **Ahorro (P110), tres decisiones:**
   - si no anotaste lo básico, la hoja dice que la barra sube, pero en la tarjeta no hay barra: ¿se deja así?;
   - el ₡60,000 de la fila 1 no dice «al mes» y se puede leer como una sugerencia;
   - sugerir cuánto ahorrar: las decisiones C1 a C7 de la propuesta del hilo de Ahorro (spec 6bz.5 y 6bz.6, en su rama; no pasan a beta-prueba sin tu sí). Esto es una regla de cálculo, así que necesita tu sí explícito.
3. **K038, «Pagado» de Tu mes.** Hay una propuesta nueva en la rama `proto/k038`, spec 6bg. «Pagado ✓» de Tu mes pasaría a ser la suma de las filas de «Pagos de este mes». Cambia solo esas dos filas, y solo donde hoy no cuadran: en los casos realistas que se midieron es el 2,2 %, siempre por ₡1. No mueve ningún otro número. El spec también midió la otra forma (C1, «céntimos exactos») y explica por qué no la recomienda; está en 6bg.8.
4. **P109, los íconos repetidos.** La prueba no logró repetir la falla. Hace falta saber qué tocaste antes de la captura.

## 3. Cuánto falta para abrir la puerta de la beta

La puerta está **cerrada: faltan 39 filas.** Anoche faltaban 44; esta noche se cerraron K053, P074, P106, P107 y P108.

De esas 39, **15 llevan tu nombre.** Hoy solo una espera un paso tuyo: P016. Las otras 14 te las traen App, la directora o Narrativa, con la pregunta lista.
- **Para contestar:** K004, la pregunta del gasto del año que le sale a quien ya pagó a tiempo; P005, las 4 preguntas de Progreso; K017, la fila «A {name}» con ₡0; K023, lo que el revisor de la v7.70.2 pidió decirte; K025, el tamaño del número en «Por día»; K027, la pareja con dos salarios; K040, el pago del 31 en la quincena de noviembre; P038, los textos de error de la v7.50; P039, «Me cayó plata extra» que reparta sola.
- **Para leer o probar:** K005, los textos en inglés; K046, bajar el dedo con el teclado abierto cierra la hoja (se cierra con tu video); P016, el respaldo y Android con Marco.
- **Para decidir el cierre:** K062, cómo pasa la versión final a `main`; P059, la ronda adversarial; P089, la narrativa para redes.

Las otras 24 son trabajo de App, Diseño, Ahorro, Narrativa, Revisión, Tablero o la directora. Entre ellas está K063, la garantía: cada cifra que se ve tiene una prueba que puede fallar. App agregó la prueba `k063test.py` en `proto/v7107` después de la subida. Todavía falta el inventario completo.
