# Auditoría de la lista de pendientes · semana 1 (P033), 1 nov 2026, 23:10Z

**Pedido.** Wil, 1 nov 22:53:00Z (chat del project, cmsg_0133ZathTTJuAGqCPyYETvPGHJLhuXRzdxKvq4sjACaUCf): «Ok, el usage está a 88%. Y gastémoslo. Ponte a correr procesos, no sé, ¿qué nos hace falta?». La directora (relevo 22:53:14Z) le asignó a Revisión la auditoría semanal de la regla 6: comparar `docs/PENDIENTES.md` contra git y revisar cada fila «hecho» contra su evidencia.

**Qué audité.** `claude/tablero` @ e36d2e1a (22:56:02Z; `PENDIENTES.md` md5 446a6a00). Empecé sobre 88530b8e; la lista cambió mientras trabajaba (K002 y K003 pasaron a «hecho»), así que repetí todo sobre e36d2e1a. `beta-prueba` @ 1d030a22 (v7.87, caché `homecoming-v7.87`). Solo leí. No toqué ninguna rama.

## En corto

- **Nada bloquea.** Las 44 filas «hecho» tienen evidencia, y la evidencia existe.
- **42 commits citados:** existen todos. Los 23 que las filas ponen en `beta-prueba` están en `beta-prueba` (`merge-base --is-ancestor` contra 1d030a22).
- **15 avisos citados:** existen todos. 14 dicen lo que la fila afirma; T094 no (C3).
- **34 mensajes citados:** existen todos. Toda frase que la lista da como de Wil es de Wil, con la hora que dice. Las tarjetas que la lista da como elegidas por Wil tienen su «Chose an option» con `chosen_by` de Wil, a la hora que dice.
- **`pendientes-check.sh`** sobre e36d2e1a: `OK` y `barrido: OK` (23:08:37Z). Con `PUERTA_BETA=1`: «puerta de la beta: CERRADA, 46 fila(s) abiertas».
- **No cuadran:** 5 filas que conviene arreglar (C1–C5) y 6 notas (N1–N6). Todo es texto de la lista o un orden de pasos. Ningún arreglo pide código.

## 1. Lo que corrí

| Prueba | Resultado |
|---|---|
| `tools/pendientes-check.sh` (copia con `cd` al repo), lista e36d2e1a | OK, barrido OK |
| Cada fila «hecho» tiene commit, aviso o `cmsg_` (regla 2) | 44 de 44 |
| Cada commit citado existe (`git log -1`) | 42 de 42 |
| Cada commit de una fila que dice «beta-prueba» está en `beta-prueba` | 13 filas, 23 commits: todas cuadran |
| Cada aviso citado existe en `docs/avisos.md` de App, Diseño o Tablero | 15 de 15 |
| Cada aviso dice lo que la fila afirma (lectura a mano) | 14 de 15 (falla T094, C3) |
| Cada mensaje citado: autor, hora y palabras entre «» | 34 de 34 |
| Tarjetas elegidas por Wil (P056, P060, P061, P062): `decide`, `chosen_by`, hora | 7 de 7 |
| Secciones del spec que citan las filas existen en el spec de `beta-prueba` | 21 de 21 |
| Archivos de revisores citados existen en `/mnt/project-files/app/` y `revision/` | 11 de 11 |
| Afirmaciones sueltas: los 5 pagos de ejemplo (P020), sin «Más abajo» (P022), barras fuera de «Tu mes» (P019, spec 6u.3), K015 en DECISIONES, NAV-* (P043), informe de Tricount y su copia (P076), decisión 22:23:34Z (P077) | todas cuadran |
| Cadena de «seguí» de la salvaguarda 6, de la v7.81.1 a la v7.87 (9 subidas) | 8 con la prueba o el «seguí» escrito de Wil; 1 con una lectura (N6) |
| K033: commits con nombre de modelo desde el 30 oct 01:42Z | no cuadra (C1) |

Scripts: `/mnt/project-files/revision/auditoria-pendientes-2026-11-01-pruebas/` (LEEME.md).

## 2. Filas que no cuadran

### C1 · conviene arreglar · K033: «desde el 30 oct 01:42Z los commits van sin el nombre del modelo» solo es cierto en Tablero

La fila dice: «Desde el 30 oct 01:42Z los commits van sin el nombre del modelo (directora)». Conté los commits con el nombre de un modelo en la línea `Co-Authored-By` desde el 30 oct 01:42:14Z:

| Rama | Con nombre de modelo | Primero y último |
|---|---|---|
| `claude/tablero` | 0 | — |
| `claude/investigacion-finerd` (Diseño) | 9 | 3a1ba820 (30 oct 03:18Z) … fc4a7724 (31 oct 20:45:59Z) |
| `claude/dreamy-faraday-wt46rh` (App) | 2 | 9b0f81fe (30 oct 04:03Z), 90fde3f9 (31 oct 19:51Z) |
| `beta-prueba` (historia) | 117 de 210 | ded361a2 (30 oct 02:29Z) … d945d2c2 (31 oct 06:03Z) |

Desde el 31 oct 20:46Z: 0 en las cuatro ramas. fc4a7724 es la evidencia de P076 y P077.

La lista de excepciones también se queda corta. La fila nombra 9aa20c5b y 29 commits de Tablero. Antes del 30 oct casi todos los commits llevan el nombre: Diseño 1029 de 1058, App 771 de 816, Tablero 947 de 1021 (las historias comparten commits, así que estos números se enciman).

Causa probable (inferido, no comprobado en los otros hilos): el aviso de atribución que el sistema les da a las sesiones pide terminar cada commit con «Co-Authored-By: Claude Opus 5.5». Este hilo lo recibe así.

Qué hacer: Tablero corrige el texto. La excepción real es «todo lo de antes del 30 oct 01:42Z, más estos 128 commits de Diseño y App hasta el 31 oct 20:45Z». No se reescriben, porque haría falta `--force`. Si se quiere un candado, un hook `commit-msg` que falle con el nombre de un modelo. Es un cambio de proceso, así que lo decide Wil.

### C2 · conviene arreglar · P060: dice «con las dos revisiones se cumple P055», pero la segunda corrió después de subir

- La regla viene de P055: App sube «siempre con las dos revisiones (la rápida y la del modelo grande)».
- La v7.83 subió a `beta-prueba` el 31 oct a las 01:01:05Z (d027bcc4).
- La segunda revisión es `/mnt/project-files/app/revisor-v783-tramo2-2026-10-31.md`, con hora de archivo 01:24Z.
- La directora la pidió a las 01:07:12Z: «Tablero only found the fast one».
- La lista de App a las 01:08:05Z dice: «Segundo revisor (faltó antes de subir; corre ahora sobre lo publicado)».

La revisión no halló bloqueos, así que no se rompió nada. Pero es la misma falla que A116 anotó en la v7.81, y esta vez no hay aviso. Qué hacer: que P060 diga que la segunda revisión corrió después de subir, y anotarlo como falla de la salvaguarda, igual que A116.

### C3 · conviene arreglar · K009: el aviso citado (T094) no habla del libro

K009 cita «aviso T094». T094 habla de la compuerta de la beta y no nombra el libro ni A106–A111. El trabajo sí está hecho. `docs/tablero/para-el-libro.md` tiene A106–A111 y los commits bda96e1b, 60bc58e7, 9d560613 y a2da7656. El commit que lo hizo es 24c656de: «Libro al día: A106–A111 y maquetas del 28 oct (K009)». Qué hacer: citar 24c656de.

### C4 · conviene arreglar · P069: la fila dice que espera a Wil y que está hecha

El texto dice «Wil no la ha contestado… espera el sí de Wil a la tarjeta de 02:15:47Z. No se cierra.» y después «Hecho en la v7.84». Lo que pasó en el hilo de App:

1. App retiró la tarjeta de las 02:15:47Z a las 04:29:53Z (cmsg_0133ZathTTJuAGqCPyYETvPGRR1gw2vseHU8xCd8M5ynb5).
2. Wil decidió en palabras a las 04:30:44Z: «Quiero que sugiera a cual deuda pagarle, literalmente si lees mis mensajes vas a ver que ya lo había dicho» (cmsg_0133ZathTTJuAGqCPyYETvPGSvAcshLe6D33wE48LFxA6j).
3. Wil aprobó los textos a las 17:41:06Z, «Todo bien, no es PII y apruebo textos» (cmsg_0133ZathTTJuAGqCPyYETvPGKENM16vYCaDdL92jYgkps1), y a las 17:41:26Z, «Sipi» (cmsg_0133ZathTTJuAGqCPyYETvPGUxKFZRFm4cnu7vaxicAjDi).

Es una regla de cálculo. Por eso importa que la fila no se contradiga sobre el sí de Wil. Qué hacer: borrar las frases viejas y citar los tres ids.

### C5 · conviene arreglar · Cinco filas «hecho» esperan una prueba en el iPhone que ninguna fila abierta guarda

P061, P062 y P065 dicen «Espera la prueba de Wil en su iPhone». P067 y P070 dicen «No comprobado en iPhone». P067 agrega: «el revisor de código pide que Wil repita el pago en su iPhone».

P035, que guardaba estas pruebas, está cerrada y llega hasta la v7.80.1. Con estas cinco en «hecho», la compuerta de la beta (regla 8) no ve que falta la prueba. El relevo de las 07:53:38Z dice «Wil probó la v7.83.1», pero lo que Wil mandó habla de la doble raya y de los recordatorios. No dice nada del pago de una deuda entera (P067).

Qué hacer: una fila abierta en §2, con Wil de dueño: «Probar en el iPhone: pagar una deuda entera (P067), la cajita del ahorro (P062), la raya de "Tus logros" (P065), los dos avisos (P070) y el consejo (P061)». Así la compuerta la ve. Otra opción es dejar las cinco filas en «hecho» y quitarles el «espera». Cuál de las dos lo decide Wil.

## 3. Notas

- **N1 · P061.** «La guía…, borrador comprobado, va a Wil para su sí» ya pasó. Wil aprobó la versión corta (tarjeta A, 31 oct 03:28:32Z; spec 6z.10, 8c9d1c1e), y la guía está en `beta-prueba` (ceca9807). Borrar la frase.
- **N2 · P073.** Dice «así que esta fila sigue abierta» y en la frase siguiente «Hecha». La segunda es la buena: Wil, 31 oct 23:55:17Z, «Calendario, done, mueve el kanban de ser necesario» (comprobado). Borrar la primera.
- **N3 · P058 y P056.** Las dos citan palabras de Wil que Tablero no vio. Las encontré:
  - P058, «Seguí» de las 00:19:30Z: cmsg_0133ZathTTJuAGqCPyYETvPGHKi258VRydqofZ2t1rvcFS (Wil, chat del project).
  - P056, la A de las 05:00:18Z: el toque de Wil en la tarjeta cmsg_0133ZathTTJuAGqCPyYETvPG1GQ4oqZJUsU8myFAAkKCU2, opción «A · Monto y comercio».
  - P056, «Ahora, en la v7.81.1» de las 05:03:55Z: el toque de Wil en la tarjeta cmsg_0133ZathTTJuAGqCPyYETvPG6Kv7JgLvgVncoFQJeEVUdz. Es la etiqueta de la opción, no una frase escrita.
  - Citar los ids.
- **N4 · K021.** La fila dice 43 filas, 24 hechas. El commit d0b77ca5 dice 44 filas: 25 hecho, 6 reemplazado, 12 abierto y 1 no sé. Usar los números del commit.
- **N5 · P033.** Está en «hecho», pero es una tarea que se repite cada semana. Así la compuerta no la ve. Hoy no cambia nada, porque la regla vive en la salvaguarda 7. Sugerencia: anotar en la evidencia la fecha de la última auditoría (esta, 1 nov) y la de la próxima.
- **N6 · Cadena de «seguí» (salvaguarda 6), revisada de paso.** De 9 subidas a `beta-prueba`, 8 tienen la prueba de Wil o su «seguí» escrito antes de subir:
  - v7.81.1 ← «Seguí con la 7.81», 05:11:56Z.
  - v7.82 ← «Segui», 15:40:06Z.
  - v7.82.1 ← «Segui», 18:50:50Z.
  - v7.83 ← «Seguí», 00:19:30Z.
  - v7.83.1 ← Wil probó la v7.83 (su mensaje de las 01:52:25Z).
  - v7.84 ← Wil probó la v7.83.1 (07:53:26Z).
  - v7.86 ← «Sigue…», 20:36:31Z, y «Calendario, done», 23:55:17Z.
  - v7.87 ← «Seguí y pasamw lo de la quincena», 1 nov 22:55:41Z (cmsg_0133ZathTTJuAGqCPyYETvPGNWiQQAQRQms6d1m6Cuz5fD).
  - La que queda es la v7.85 (31 oct 19:48Z). Se apoyó en «Todo bien y ahora que hacemos? Pasamos de chat?» (17:53:58Z, cmsg_0133ZathTTJuAGqCPyYETvPGFb7noQHAXtMLrxT9YAuLK2). App lo leyó como «la v7.84 te anduvo» y le pidió que lo corrigiera si no era así (17:54:17Z). Wil no lo corrigió. Es una lectura, no un «seguí» escrito.
  - Para la v7.88: el «seguí» de las 22:55:41Z cubre solo la v7.86. La directora ya lo dijo a las 22:56:22Z.
- **De paso, en dos filas «después» (fuera del pedido):** P012 y P040 citan «está bien sigo tu recomendación». El mensaje entero dice: «que era p12 y p40? y está bien sigo tu recomendación pero siempre y cuando me des tu buen visto, yo no sé que pasa tras bambalinas, solo vos» (29 oct 20:45:24Z). Wil preguntó qué eran en el mismo mensaje. El estado se sostiene, porque las dos filas tienen palabras anteriores de Wil que ya las posponían (P012: T059, 14 oct; P040: «Después de beta», 20 oct 03:04:09Z). Conviene citar el mensaje entero.

## 4. Lo que esta auditoría no cubrió

- No miré las capturas ni los videos de Wil. Donde una fila dice lo que muestra un video, me apoyé en lo que dijo App.
- No comprobé los artifacts citados (kanban de P049, página de P051).
- No comprobé que cada cambio de código haga lo que dice la fila. Para eso están los revisores. Leí sus archivos solo para ver que existen y que no tienen bloqueos.
- Leí las filas abiertas, «unida» y «sin comprobar» solo para buscar la prueba del iPhone (C5) y los pedidos del mensaje de Wil de las 01:52:25Z (los cinco tienen fila: P065, P066, P067, P068 y P069). No las audité una por una.
- Las palabras de Wil que no traen id en la fila (P060, P062 y P077: tarjetas; P069: «Sipi») las busqué en el hilo de App. Encontré todas, salvo la tarjeta de P077, que está en el hilo de Tricount y no leí.

## 5. Llamadas (hora de la llamada, modelo claude-opus-5-5, esfuerzo xhigh)

| Hora (UTC) | tool_use id | Qué |
|---|---|---|
| 22:55:04Z | toolu_01JDKkHxtMeYQQaKkSa5YNuK | `pendientes-check.sh` sobre 88530b8e |
| 22:58:42Z | toolu_01Q8S87fDBUiS8XL1Sizzhhb | la lista cambió (e36d2e1a) y la v7.87 subió (1d030a22) |
| 22:59:00Z | toolu_01UJ4SSYDUmEXrkvFkQf79FS | filas «hecho» sacadas de nuevo: 44, todos los commits y avisos existen |
| 22:59:17Z | toolu_01L5sfwoB35dqcMmZ5wB1bYF | ramas de cada commit citado |
| 23:00:37Z–23:00:59Z | toolu_0154Prp8eRNmbuhcd18gr5Wj, toolu_01HnSNbdjbEQMv1UKdvT6CU6, toolu_01TV8LqXZYtDvsTGSt9KCFEF, toolu_01EqS3KkP6wkSni1SQuaVuoa, toolu_019dofw6m4UaVkgHmbr9vjxg | los 34 mensajes citados |
| 23:02:35Z | toolu_01DRF9wWnFofsFHYZZLBV5S1 | cuerpos de los commits de subida (v7.83–v7.87) |
| 23:03:00Z, 23:04:02Z, 23:07:21Z | toolu_01Be5R2GorFchxNuccGScSe7, toolu_01SWu29AfsjTBYDu3r5MFbpD, toolu_01PuYps3FERaL6C5m9Huz8Hg | hilo de App, del 30 oct 03:55Z al 31 oct 23:56Z |
| 23:04:03Z | toolu_01HnRqXzFss6rWf4i7UZod63 | hilo de App nuevo (subida de la v7.87) |
| 23:04:14Z | toolu_01FAxbmCrdmRpJJC1qs79Wgo | «Seguí» 00:19:30Z y 22:55:41Z |
| 23:04:36Z | toolu_011Kcd9vLpAa5A6Y7ZVAWrqQ | T092, T094, A105, D031 y el libro |
| 23:05:22Z, 23:05:49Z | toolu_01EnKbLpksAcQzcfuvPJim9o, toolu_013xsF9kvJ1zSyBhKbhr1pVv | K033: conteo por rama |
| 23:06:58Z | toolu_01XEcki51abxoe6c4xULJkQD | mensajes de las filas «después» |
| 23:08:36Z | toolu_01TYmeGeuGf1PRvRM4JK9sEw | `pendientes-check.sh` sobre e36d2e1a: OK; puerta CERRADA, 46 |

Sin subagentes.

## Fuentes

- `docs/PENDIENTES.md`, `docs/tablero/para-el-libro.md` y `tools/pendientes-check.sh` en `claude/tablero` @ e36d2e1a. Primaria. Es la lista que se audita, así que puede tener los mismos errores que busco. Por eso cada afirmación se comparó contra otra fuente.
- `docs/avisos.md` de App, Diseño y Tablero; `docs/ESTADO.md` de App; `docs/DECISIONES.md` de Diseño; el spec y el `index.html` de `beta-prueba` @ 1d030a22. Primarias, pero las escriben los mismos hilos que hacen el trabajo.
- Historia de git (commits, padres de las uniones, `merge-base`). Primaria y la más dura: no depende de lo que diga nadie.
- Mensajes del project (`fetch_messages`, `fetch_thread`). Primarios para lo que escribió Wil y para los toques en tarjetas (`chosen_by`). Los relevos de la directora y los mensajes de App son su lectura, no la de Wil. Los marqué así (C5, N6).
- Archivos de revisores en `/mnt/project-files/app/` y `/mnt/project-files/revision/`. Solo comprobé que existen y su veredicto.

## Cómo llegué aquí

Supuse que «no cuadra» incluye tres casos: evidencia que no dice lo que la fila afirma (C3), texto que se contradice (C4, N1, N2) y una regla que se cumplió fuera de orden (C2). Pesé más lo que cambia una decisión o la compuerta de la beta (C2, C4, C5) que lo que es solo texto (N1–N5). C1 queda en «conviene arreglar» y no en nota, porque la fila afirma algo falso, aunque el daño es nulo. La causa de C1 (el aviso de atribución) es una inferencia: la veo en este hilo, no en los otros. En C5 no sé si Wil probó el pago de una deuda entera en la v7.83.1. Solo leí el relevo, no su video. Puede que esté probado y que la fila solo esté vieja. Sesgo posible: soy Revisión y C2 es una regla de revisiones. Puede que le dé más peso del que tiene, porque la revisión tardía no halló nada.
