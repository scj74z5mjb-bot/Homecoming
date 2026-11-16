# P006 · «¿Ya pagaste?» · propuesta de spec sobre la v7.113

Texto para una sección nueva de `docs/HOMECOMING-v7-SPEC.md`. **No está en el spec ni en el código.** Base leída: v7.113 (`8d9642f6`, `app/index.html` y spec). Reemplaza al borrador de la v7.67, versión 6.4 (`fdb286f0`, base v7.66, sin revisión de la 6.3 ni de la 6.4). La letra de la sección (6bm) la pone quien la sube: P007 (el color) también va antes de la beta y puede tomar la misma.

---

## 6bm, v7.114 (propuesta, 10 nov) · «¿Ya pagaste?» (P006)

### 6bm.0 · Lo que Wilmer ya decidió (con hora y palabras)

Cada cita la busqué en la fuente que se nombra. «Verificada» = leí el texto en ese archivo o en el mensaje. Ninguna la leí en el audio ni en la tarjeta original, salvo la del 10 nov 06:47:00Z.

| # | Cuándo | Sus palabras | Qué decide | Fuente (verificada) |
|---|---|---|---|---|
| D1 | 6 oct | «la opción 1 es la que sí vamos a usar porque no cuesta nada y solo es de programar para que el día de pago le pregunte a las personas si ya pagaste» | La idea: preguntar el día de pago | `docs/ESTADO.md:146` de `claude/investigacion-finerd` |
| D2 | 12 oct | «Sí, entra (Recomendado)» | Entra en la beta | `docs/DECISIONES.md:51` de `claude/investigacion-finerd` (fila BETA-YAPAGASTE) |
| D3 | 13 oct, 12:20 p. m. CR | «A», sin nota (kanban `dis-yapagaste-dia`) | Sale el día que te pagan, o la primera vez que abrís la app después | misma fila. Sin palabras suyas: es un toque |
| D4 | 20 oct, 01:56:57Z | «v7.66: 1A 2A 3aB 3bA» | 3bA: el campo «Día de pago» en la bienvenida, junto con «¿Ya pagaste?» | spec v7.113, 6o (l. 2733–2738) |
| D5 | 21 oct, 09:24:13Z (audio transcrito) | «Tanda: 1 B2 · 2 B·a · 3 D · 4 B · Choques A / Nota: Choques A no entendí el primer punto» | 1 B2: «¿Te pagan el 30?» en Hoy y en Tu plata, solo con el PRO. 2 B·a: «Sí» abre la hoja de los pagos; cuenta para el mes de la fila; la fecha no cambia el mes. 3 D: si algo quedó atrás, la tarjeta espera. 4 B: pregunta por lo que vence hasta tu próximo día de pago. Choques A: el error del día usa un texto que ya existe; las cinco reglas de fechas, montos y logros; «¿Te pagan el 30?» iba con el PRO | `docs/tablero/para-el-libro.md:442` de `claude/tablero`; aviso T084; página https://claude.ai/artifact/NGF4BTo5Szw9XnkGy8TXfN (leída) |
| D6 | 21 oct, 09:24:13Z (mismo audio) | «si toco sí, se va la tarjeta. Y en vez de que diga que todavía no […] recuérdame […] Me gustaría pensar en eso.» | La idea del «¿Ya pagaste?» binario. Abre la duda de la pregunta 1 | misma fuente, l. 443; `DECISIONES.md:207` de `claude/investigacion-finerd` |
| D7 | 27 oct, 09:03:12Z | «4 A y que le vuelva a recordar en 3 días por última vez» | «Sí» y «Recordame»; vuelve a los 3 días, una sola vez más | borrador v7.67, sección 6.4 (`fdb286f0`); aviso A102; `para-el-libro.md:524`. La página (https://claude.ai/artifact/TVH39uNUzwMhhWAgSSHDdm, leída) decía: «Si querés que «Sí» solo quite la tarjeta, escribilo en la respuesta.» No lo escribió |
| D8 | 14 oct, 20:19Z | «Aprobar todo» | F1 «La base del mes» (la que cambia 2 B·a) | spec v7.113, l. 1276 y 1293 |
| D9 | 10 nov, 02:20:08Z | tocó «Las dos justo después de la beta» | P006 después de la beta | `docs/PENDIENTES.md`, fila P006, de `claude/tablero` (`25b68366`). No leí la tarjeta |
| D10 | 10 nov, 06:47:00Z | «dale a lo de los colores y todo bien metamos las dos cosas igual vamos a terminar la otra semana» | Reemplaza a D9: P006 y P007 entran antes de la beta | mensaje `cmsg_0133ZathTTJuAGqCPyYETvPGX71zBiExC6f1UPhxBfNKA5`, leído |
| D11 | 6 nov, 06:05:40Z y 06:07:54Z | «nuestra garantía para el usuario es que no importa que, probamos la matemática…»; «la garantía no la tomes subjetiva o solo marketing, es algo que we have to abide» | Toda cifra lleva prueba que puede fallar | `docs/DECISIONES.md` §0 de la v7.113 |

**No encontrado:** `docs/DECISIONES.md` de la v7.113 no tiene filas del 21 ni del 27–28 oct (es el registro de arte, 24 líneas). Lo de esas fechas está en los archivos de la tabla.

**La duda del 21 oct** (¿«Sí» solo quita la tarjeta?, D6) ya no se pregunta (coordinación, 10 nov): la propuesta sigue con D5, 2 B·a. Lo que dice «con T» es lo que va; «con K» queda escrito por si Wilmer lo pide.

### 6bm.1 · Qué es

1. Una tarjeta en Hoy. Pregunta si ya pagaste lo que vence antes de tu próximo día de pago.
2. Sale el día que te pagan. Si ese día no abrís la app, sale la primera vez que la abrís después (D3).
3. Dos botones: «Sí» y «Recordame» (D7).
4. La tarjeta no anota nada sola. «Sí» abre la hoja para anotar cada pago con «Ya pagué», como siempre.
5. Entran con ella dos piezas decididas y sin construir: el campo «Día de pago» de la bienvenida (D4) y «¿Te pagan el 30?» con el PRO (D5, 1 B2).

### 6bm.2 · Cuándo sale

1. **El período** es el de siempre: `paydays()`, del último día de pago (incluido) al siguiente. Un día que el mes no tiene pasa al último día del mes. No cambia.
2. **La ventana** va del inicio a `paydays().next` (sin incluirlo). El inicio es `paydays().last`, o la marca (regla 6) si es más tarde.
3. **La tarjeta sale en Hoy** si se cumplen todas:
   - a. No hay marca, o la marca es anterior a `paydays().next`.
   - b. No es día de esperar a «Recordame» (6bm.5).
   - c. Hay al menos una fila (6bm.3) sin pagar con monto mayor que ₡0.
   - d. No quedó nada atrás (regla 4).
   - e. No estás en la bienvenida, Armá tu plan, el recorrido (abierto o a medias) ni con «Datos de ejemplo» (`S.demo`).
   - f. No está el aviso del día 1 (`k36`, 6ak.2) ni «¿Te pagan el 30?» (6bm.8). Esos van primero; la tarjeta sale cuando se cierran.
4. **Algo quedó atrás (D5, 3 D)** = una fila del mes de hoy sin pagar (`!monthDone`) que vence antes del inicio de la ventana. Para la app, «sin pagar» es «sin anotar». La tarjeta espera hasta que lo anotás, o hasta el día 1 del mes siguiente. Desde el día 1 esa fila es de un mes que terminó: la app no lleva atrasos (Choques A) y la tarjeta sale con las filas reales del mes.
5. **Sin deudas con saldo** (ninguna con ₡1 o más, `DEUDA_EN_CERO`), no sale. Con todas las filas de la ventana pagadas, no sale.
6. **La marca.** Al contestar se guarda `S.nudge.yp = localISO(paydays().next)`. Vale por teléfono, como las demás fechas de `S.nudge` (U3 3A): no entra al restaurar un archivo. «Borrar todo» la borra. Una marca que no es `AAAA-MM-DD` cuenta como «no hay marca».
7. **Cuenta como contestar:** «Sí», y «Todavía no» cuando vuelve (6bm.5). «Recordame» la primera vez no cuenta.
8. **Al terminar la bienvenida** se guarda la marca con el día de pago nuevo. La tarjeta no sale en ese período (Y15 de la v7.67, [24 h]).
9. **Sin plan armado** sale igual, con la deuda de la bienvenida (Y16, [24 h]).
10. **Recargar sin contestar:** sale otra vez. Recargar después de contestar: no sale.
11. **Cambiar el día de pago después de contestar** no pregunta otra vez lo mismo: la regla 3a con la marca lo evita (ejemplo del borrador: contestó el 30 oct con el 30, marca 30 nov; el 2 nov pone el 15; no sale hasta el 15 nov, y entonces solo con lo que vence del 30 nov al 14 dic).

### 6bm.3 · Las filas (por cuáles pagos pregunta)

1. **Regla (D5, 4 B):** por cada deuda con saldo, el pago que vence dentro de la ventana. El día de la deuda en un mes es `min(d.due, días de ese mes)` (`dueIn(d, M)`; hoy `dueThisMonth` solo sabe el mes de hoy). Una deuda del 31 dice 30 en una fila de noviembre (Choques A).
2. **Solo dos meses posibles:** el mes de hoy y el siguiente. La ventana mide un mes y empieza hoy o antes.
3. **Una fila de un mes anterior al de hoy no sale**, aunque su día caiga en la ventana (no hay atrasos).
4. **Una deuda puede tener dos filas** (febrero: con día de pago 30 y deuda del 28, vencen el 28 feb y el 28 mar). Van las dos, en orden de fecha.
5. **Una fila pagada no sale.** Para el mes de hoy, «pagada» es la de `monthPayments()`. Para el siguiente, la de 6bm.4 regla 2.
6. **Hueco conocido (aceptado en 4 B):** con día de pago del 29 al 31 y deudas del 28 al 30, alrededor de febrero, una deuda puede no tener fila en un período y dos en el siguiente (54 de 35,526 combinaciones, modelo del borrador).

### 6bm.4 · Los montos (de dónde sale cada número)

**La tarjeta no tiene cuenta propia.** Cada monto es el que la app ya da en otro lugar, o el que va a dar el día 1.

1. **Fila del mes de hoy:** `x.amount` de `monthPayments()` (lo que falta; con un pago a medias, lo que falta, no la parte entera). Es el mismo número de «Pagos de este mes» y de la tarjeta grande de Hoy.
2. **Fila del mes siguiente (M):** lo que «Pagos de este mes» va a pedir el día 1 de M si, antes de ese día, cada fila sin pagar del mes de hoy se anota con «Ya pagué» con la hoja sin tocar, y no se anota nada más. «Con la hoja sin tocar» quiere decir: el monto de la fila; los intereses del campo de `payInt` con su tope; la póliza de `insLeft`; el capital nunca más que el saldo (`payConfirm`). Se calcula corriendo **`monthPayments` con el mes M** sobre una copia de los datos con esas filas anotadas. Sin el atajo de `monthEnd`. Con 3 D no hay nada atrás, así que todas las filas sin pagar del mes de hoy están en la tarjeta.
3. **Con el mes de hoy ya pagado,** la regla 2 da lo mismo que el mes 1 del motor con los saldos de hoy (borrador, E1 y E2). Medido para la foto: datos de ejemplo, te pagan el 24, noviembre anotado con «Ya pagué»; el 24 nov la regla da Tarjeta ₡140,000, Préstamo Popular ₡165,000 y Carro ₡215,000, y el 1 dic la app pide lo mismo (corrido en Chromium; **no es prueba**: usa el mismo código).
4. **Lo que hace falta en el código para la regla 2:** que `monthPayments`, `monthRegular`, `d1State`, `goneOf`, `xcOf`, `recInt`, `insLeft` y `payInt` reciban el mes. Sin mes, el de hoy: nada de lo de hoy cambia.
5. **«Hasta el {date}»** es el día antes de `paydays().next`, con `date_dm`.
6. **Redondeo:** el de cada pantalla que ya existe (`money()` por fila). Ninguna suma se redondea dos veces.

### 6bm.5 · «Recordame» (D7)

1. **La primera vez** en el período: la tarjeta se va y sale el aviso corto (texto 4). Se guarda `S.nudge.ypR` = hoy + 3 días (fecha del teléfono, sin hora) y `S.nudge.ypP` = `localISO(paydays().next)`.
2. La tarjeta no sale antes de `ypR`. Ese día o después, la primera vez que abrís Hoy, vuelve si se cumple 6bm.2 regla 3.
3. **La segunda vez** («por última vez») vuelve con «Sí» y el botón «Todavía no» (texto 5). Ese botón la quita hasta el próximo período y guarda la marca. Lectura de quien escribe: un «Recordame» que ya no recuerda engaña.
4. **Si el período cambia** antes de los 3 días (`ypP` distinto de `paydays().next`), `ypR` se olvida y el período nuevo empieza con la tarjeta de siempre.
5. La app no avisa con el teléfono cerrado. «Recordame» quiere decir: vuelve cuando abrís la app ese día o después. Para que el teléfono avise ya está «Recordármelos en el calendario».
6. **Costo dicho el 27 oct:** el día que vuelve, la tarjeta y «Tu próximo pago» pueden pedir lo mismo.

### 6bm.6 · «Sí»

**Con T (lo que va; D5 2 B·a con D6 «se va la tarjeta»):**
1. La tarjeta se va (guarda la marca) y se abre la hoja «Pagos hasta el {date}» (texto 6). Es la hoja de «Pagos de este mes» con las filas de la ventana: arriba «Por pagar» y «Pagaste», después las filas, «Ya pagué» y «Recordármelos en el calendario».
2. «Por pagar» = la suma de lo que muestran las filas sin pagar. «Pagaste» = la suma de lo anotado a las filas de la ventana. Juntas dan el total de las filas, como `mpSplit`.
3. Cada «Ya pagué» abre la hoja de siempre **con el mes de la fila**. Si en esa hoja cambiás la fecha, manda el mes de la fila (D5, B·a): los intereses y la póliza siguen siendo los de ese mes.
4. **El orden:** el «Ya pagué» de una fila del mes siguiente sale cuando esa deuda no tiene ninguna fila del mes de hoy sin pagar (`monthDone`, que cuenta también el modo «cubierto»). Así el interés del adelanto se calcula sobre el saldo que queda.
5. **Si cerrás la hoja sin anotar nada** (hueco 4a de la revisión): la tarjeta vuelve **una sola vez**, el día siguiente (fecha del teléfono), la primera vez que abrís Hoy. Trae el mismo título y las mismas cajitas, y un solo botón: «Anotar» (`pp_add`, ya existe: «Anotar» / «Log it»), que abre la misma hoja. Se guarda `S.nudge.ypS` = el día de «Sí». Vuelve solo si ninguna fila de la ventana se anotó desde ese día y si 6bm.2 regla 3 (c a f) se cumple; nunca después del fin del período. Si la volvés a cerrar sin anotar, no sale más en el período. Lo que falta se anota desde el día 1, como siempre.
6. **Si anotaste una parte y cerrás**, la tarjeta no vuelve: lo que falta se anota desde el día 1. La hoja solo se abre desde «Sí» (o desde «Anotar» del punto 5).
7. «¿Pagaste todo?» (6t.4) y «Sí, era todo» funcionan igual en una fila del mes siguiente, con su mes.
8. «Deshacer» de cada pago es el de siempre.

**Con K (no va; queda escrito):** «Sí» solo quita la tarjeta y guarda la marca. No abre nada ni anota nada. 6bm.6 y 6bm.7 no van; el día 1 Hoy pide los pagos como siempre.

### 6bm.7 · A qué mes cuenta un pago adelantado (solo con T) · REGLA DE LA CUENTA

**Cambia F1 (aprobada el 14 oct, D8).** Wilmer aceptó el cambio al elegir 2 B·a: la opción decía «Cambia una regla que aprobaste el 14 oct («La base del mes»)».

1. **El campo `mes`.** Un pago anotado desde la hoja de 6bm.6 para una fila del mes siguiente guarda `mes: 'AAAA-MM'`. La fecha es la de hoy.
2. **`mesDe(p) = p.mes || p.date.slice(0,7)`.** Todo lo que agrupa pagos por mes usa `mesDe`: `monthRegular`, `goneOf`, `d1State`, `insLeft`, `payInt` (lo anotado del mes) y el aviso del día 1 (`k36`). `xcOf` no cambia: «Me cayó plata extra» no se adelanta y cuenta por su fecha.
3. **La base del mes M (regla nueva):** el saldo de hoy más el capital de los pagos normales con `mesDe` igual a M **o después**. Sin adelantos da lo mismo que la regla del 14 oct. Va en `monthPayments`, `monthBase`, `d1State` y la base de `payInt`.
4. **El fin del mes de hoy** (`monthEnd`) parte del saldo de hoy más el capital de los adelantados de cada deuda. Sin esto «Terminás» se movería el día del adelanto.
5. **6bh.2 se lee con `mesDe`:** un pago para un mes que todavía no empieza no cuenta en el mes de hoy en ninguna pantalla.
6. **Por la fecha, como hoy:** el historial, el CSV, «Intereses en {año}», «Tus pagos de este mes» sin deudas con saldo (6l R6 a) y los logros. Un pago adelantado el 30 no gana «Madrugador» (Choques A).
7. **Lo que llega de un archivo** (`okFile`, `cleanPays`): `mes` vale solo si es `AAAA-MM` y es el mes siguiente al de su fecha. Si no, se borra y el pago cuenta por su fecha. Nunca rechaza el archivo.
8. **Invariante principal:** anotar el 30 lo de noviembre desde la hoja deja el 1 de noviembre los mismos saldos, filas, «Terminás», meses que faltan, horas, «Tu lista», «Cuánto del camino llevás» y logros (menos «Madrugador») que anotarlo el 1 con «Ya pagué». Solo cambian la fecha guardada y el campo `mes`.
9. **El día del adelanto no se mueve** «Terminás», la fecha quieta ni los meses que faltan (F3 de la v7.61).

### 6bm.8 · Las dos piezas que entran con ella

**a. «Día de pago» en la bienvenida (D4, 3bA; Choques A).**
1. Va en la pantalla «¿Cuánto te llega al mes?», al lado del monto, en una fila de dos campos. Rótulo `f_payday` («Día de pago»), que ya existe.
2. Vale un número entero de 1 a 31, escrito con dígitos (`/^[0-9]{1,2}$/` sin espacios de los lados). No se lee con `num()`: `num()` lee «-5» como 5 y «1e1» como 11.
3. Si no vale, la bienvenida no avanza y sale `wz_err_due` («El día que toca pagar va del 1 al 31.»), que ya existe. Con el monto y el día mal, primero el error del monto.
4. `onbFinish` guarda `payday` con ese día (hoy guarda 30 para todos, l. 2171) y `S.diaOk = true`.
5. Recargar en la bienvenida retoma el día; un día raro en el borrador se descarta y vuelve a esa pantalla.
6. Desde el primer día, «Hasta tu día de pago», «Por día», la quincena del PRO y «¿Ya pagaste?» usan ese día.

**b. «¿Te pagan el 30?» (D5, 1 B2).**
1. Solo con el PRO prendido. En Hoy y en Tu plata (arriba de la cajita). Una sola respuesta para las dos.
2. Sale a quien tiene el 30 y no contestó (`S.diaOk !== true`). Botones: «Sí» (texto 2) lo deja; «Cambiar» (`r_change`, ya existe) abre «Día de pago». Guardar el 30 sin cambiarlo cuenta como respuesta.
3. Mientras está, «¿Ya pagaste?» espera.
4. `S.diaOk` va en `S` y en `SH_KEYS` (borrador 6.3). Contestada = `=== true`; otro valor cuenta como sin contestar y se limpia en `normPlan`.
5. Costo que ya aceptó: sin el PRO, quien tiene el 30 viejo y cobra otro día ve «¿Ya pagaste?» el 30.

### 6bm.9 · Dónde va y cómo se ve

1. En Hoy, debajo de la tarjeta del pago (la pila, 6ai), donde van las de instalar y de copia (`.card.nudge`). Arriba de «Anotar un pago extra».
2. Título (texto 1), una columna de cajitas, una por fila, y los dos botones. En cada cajita, el nombre y la fecha (`date_dm`) a la izquierda y el monto a la derecha: todos los montos en la misma columna, aunque un nombre parta en dos renglones. Ninguna cajita queda sola en una fila de dos. **Por debajo de 360 px** cada cajita va como las de siempre: nombre, monto, fecha, una debajo de la otra; los montos quedan alineados a la izquierda. Fotos: `p006-Q-dia.png` (título corto) y `p006-U-dia.png` (título largo).
3. Mientras sale, las tarjetas de instalar y de copia esperan. No espera los 7 días entre tarjetas.
4. Cada nombre pasa por `esc()` (regla 6). Todo texto en ES y EN (regla 7).
5. Medido en Chromium con la maqueta (3 filas, datos de ejemplo): a 440 la tarjeta mide 371 px con el título corto y 397 con el largo; a 320, 460 y 485 px. En los dos anchos los tres montos quedan en la misma línea (a 440, borde derecho en 380 px; a 320, borde izquierdo igual), sin desborde ni página más ancha. A 320×568 la tarjeta entera no cabe en una pantalla con la pila arriba: hay que bajar. Faltan 360 y 390, de noche, en inglés y con las dos letras. **No comprobado en iPhone.**

### 6bm.10 · Casos

| Caso | Qué pasa |
|---|---|
| Recargar sin contestar | Sale otra vez |
| Recargar después de «Recordame» | No sale hasta `ypR` |
| «Sí» y cerrar la hoja sin anotar nada | Vuelve una vez al día siguiente, solo con «Anotar» |
| Dos teléfonos | Cada uno pregunta por su cuenta: la marca es por teléfono. El respaldo no está en la beta (6bl.5). Un pago con `mes` viaja dentro de `S.payments` si se pasa por archivo; `S.diaOk` también |
| Sin deudas, o todas en ₡0 | No sale |
| La deuda ya está pagada (₡0) | No tiene fila. Si era la única, no sale |
| Una deuda termina con la fila del mes de hoy | No tiene fila el mes siguiente; su parte pasa a las otras, como el día 1 |
| Día de pago 31 en noviembre | El período empieza el 30; sale el 30 |
| Día de pago 30 en febrero | Sale el 28 (29 en 2028) |
| Te pagan el 1 | Sale el 1 con las filas reales del mes |
| Te pagan el 15 | Sale el 15 con lo que vence del 15 al 14 del mes siguiente: puede mezclar los dos meses |
| Algo del mes quedó sin anotar | No sale hasta que lo anotás o el día 1 (3 D) |
| Abrís la app por primera vez en el período el 3 | Sale con lo de la ventana del mes de hoy; lo del mes anterior no |
| PRO prendido | La tarjeta es igual. Antes va «¿Te pagan el 30?» si toca. «Por semana» y la quincena cuentan el adelanto en su mes |
| PRO apagado | La tarjeta es igual. No sale «¿Te pagan el 30?» |
| Datos de ejemplo | No sale |
| «Borrar todo» | Borra la marca y `ypR` |
| Restaurar un archivo | Las fechas de `S.nudge` de este teléfono se quedan (U3 3A) |
| El aviso del día 1 está en pantalla | La tarjeta espera a que lo cerrés |

### 6bm.11 · Lo que no cambia

El motor (`simulate`, `monthSplit`) y `pruebas/mathcheck.py` en lo de hoy; `paydays()`; «Pagos de este mes» sigue siendo del mes del calendario; Ajustes guarda el día como hoy; el `.ics` no cambia (un recordatorio de algo ya adelantado puede salir: lo dice `rem_hint`, «Si cambiás tus deudas, tocalo otra vez»). **Conocido, de antes:** del día de pago al día 1, «Tu mes» cuenta las filas del mes del calendario (conflicto 7 de 6o.5). El adelanto no lo empeora: cuenta en su mes.

### 6bm.12 · Las cifras y la garantía (D11)

Los números de la primera columna son «cifra 1» a «cifra 8».

Cada cifra lleva: una **referencia escrita por otro modelo** desde este texto, sin ver el código; una **prueba que puede fallar** (se ve fallar con la v7.113 y con su mutante); y **Revisión xhigh** de la cuenta antes de construir.

| # | Cifra | Dónde | De dónde sale | ¿Nueva? |
|---|---|---|---|---|
| 1 | Cuáles filas y su fecha | Tarjeta, hoja | 6bm.3 | Nueva |
| 2 | Monto de una fila del mes de hoy | Tarjeta, hoja | `monthPayments()` | Ya existe: la prueba compara las dos pantallas |
| 3 | Monto de una fila del mes siguiente | Tarjeta, hoja | 6bm.4 regla 2 | **Nueva** |
| 4 | «Por pagar» y «Pagaste» de la hoja | Hoja (T) | 6bm.6 regla 2 | Nueva |
| 5 | «Intereses incluidos», póliza, «Bajó la deuda», «Horas a casa» de un adelanto | Hoja «Ya pagué» (T) | `payInt` e `insLeft` con M y la base nueva (6bm.7 regla 3) | **Nueva** |
| 6 | Saldos, «Terminás», meses que faltan, «Tu lista», horas, «Cuánto del camino llevás», «Tu mes» (lo que te queda, tus deudas, por día, quincena del PRO) después de un adelanto | Todas | 6bm.7 | Cambia (la base nueva) |
| 7 | «Hasta el {date}», el día de vuelta de «Recordame» | Tarjeta, aviso | 6bm.4 regla 5, 6bm.5 | Nueva |
| 8 | Todo lo que usa el día de pago, con el día de la bienvenida | Hoy, Tu plata | `paydays()` | Entrada nueva, cuenta igual |

### 6bm.13 · Lo que la prueba tiene que tener (la escribe otro agente, desde este texto)

Reloj fijo, hora de Costa Rica. Cada caso falla con la v7.113 (no hay tarjeta) y con su mutante.
1. **Cuándo sale:** el día de pago; la primera apertura después; no antes; no dos veces en el período; recargar sin contestar la trae; después de contestar no. Mutante: marca comparada con «no es» en vez de «anterior».
2. **Cambiar el día después de contestar:** el caso del 30 al 15 de 6bm.2 regla 11. No pregunta dos veces lo mismo ni salta un pago.
3. **«Recordame»:** el 30 oct → no sale el 31 ni el 1 nov; sale el 2 nov; ahí con «Sí» y «Todavía no»; «Todavía no» la quita hasta el próximo período; sin abrir la app hasta el 5 → sale el 5; anotás todo en esos días → no sale. Mutantes: 2 días; vuelve una tercera vez.
3b. **«Sí» y cerrar sin anotar (6bm.6 punto 5):** vuelve al día siguiente una sola vez, solo con «Anotar»; «Anotar» abre la misma hoja; cerrada otra vez, no vuelve en el período; con un pago anotado desde «Sí», no vuelve. Mutantes: vuelve todos los días; vuelve con «Sí» y «Recordame».
4. **Algo atrás (3 D):** la Visa de octubre sin anotar el 30 → no sale; la anotás → sale; no la anotás → sale el 1 nov con las filas reales.
5. **Las filas (4 B):** día de pago 15 (Visa del 20 oct y Préstamo del 10 nov); día 30; día 1; día 31 en noviembre; febrero con dos filas de la misma deuda; deuda del 31 en noviembre dice 30. Mutante: `dueThisMonth` con el mes de hoy.
6. **Montos del mes siguiente (cifra 3):** igual a lo que pide «Pagos de este mes» el día 1 (oráculo: anotar cada fila sin pagar con «Ya pagué» y leer el día 1), en estados al azar con bola de nieve y avalancha, compras a cuotas, pólizas, la deuda de la bienvenida, modo cubierto, céntimos y un pago a medias. Casos fijos del borrador que separan reglas: E13b (redondeo), E16 (tope de la hoja), E17 (deuda sin fila), E18 (pago al mes redondeado). Mutante: el atajo de `monthEnd`.
7. **Invariante del adelanto (solo T):** anotar el 30 lo de noviembre = anotarlo el 1 (saldos, filas, «Terminás», meses, horas, «Tu lista», logros menos «Madrugador»). Mutantes: el pago cuenta por su fecha; la base sin los adelantados; `payInt` con el mes solo al abrir la hoja (E19).
8. **El día del adelanto** no se mueven «Terminás», la fecha quieta ni los meses que faltan (E8c).
9. **El orden:** el «Ya pagué» de noviembre de una deuda no sale con su fila de octubre a medias (E14b deja ₡833 que no se deben).
10. **Bienvenida:** «», «0», «32», «-5», «1e1», «15,5», « 7 », «07»; error `wz_err_due`; recargar retoma el día; `onbFinish` guarda el día y la marca.
11. **«¿Te pagan el 30?»:** solo con el PRO; en Hoy y Tu plata; una respuesta quita las dos; guardar el 30 sin tocarlo cuenta; mientras está, «¿Ya pagaste?» espera.
12. **Sin deudas, deuda en ₡0, datos de ejemplo, Armá tu plan, el recorrido, el aviso del día 1:** no sale.
13. **Archivos raros:** `mes` mal formado, de otro año o de dos meses después → se borra y cuenta por la fecha; el archivo entra.
14. **Pantalla:** a 320, 360, 390 y 440, día y noche, ES y EN, las dos letras: nada fuera de pantalla; nombres con HTML no se ejecutan; paridad del diccionario.
15. Después: `mathcheck.py`, `invariantes.py`, `hoytest.py`, `v759test.py`, `onbtest.py`, `journey.py` y las pruebas de 6ak, 6bh y 6bl, sin errores de consola.

### 6bm.14 · Tamaño

Grande. Hay cuenta nueva (cifras 3 y 5) y cambia una regla aprobada («La base del mes»), con referencia de otro modelo y Revisión xhigh antes del código. Con K pasaría a mediano: se van 6bm.6 (menos la regla K) y 6bm.7, y quedan las cifras 1, 2, 3 y 7.

---

## Cómo llegué aquí

- **Qué supuse:** que lo decidido el 21 y el 27 oct sigue en pie sobre la v7.113 (busqué cambios después: 6ak.2, 6bh.2, 6ai y 6bl no los contradicen); que la marca va en `S.nudge` como el aviso del día 1, y no dentro de `S` como decía el borrador 6.3 para la otra marca; que «por última vez» quiere decir que la segunda vez ya no hay «Recordame».
- **Qué pesé más:** no preguntar lo que ya contestó; que ningún número de la tarjeta salga de una cuenta propia (siempre la del día 1).
- **Dónde tengo dudas:** si la tarjeta con 3 cajitas es demasiado alta a 320 (460 px); si la cuenta de los montos del mes siguiente cambió por algo de la v7.67 a la v7.113 que no vi (6bh.3 K064 y 6ak.1 tocan `monthPayments`: no lo corrí contra la regla 2 salvo el caso de la foto). Los números E13b–E19 son del borrador, sobre la v7.66: hay que correrlos otra vez.
- **Sesgos:** leí mucho el borrador de la v7.67 y puedo haber heredado su forma. Las fotos usan los datos de ejemplo sin `S.demo` (como la prueba de 6ak.2) para que la tarjeta pueda salir.
- **Skills:** cargué `design:ux-copy` para los textos (principios: claro, corto, la misma palabra en todos lados, botones que dicen lo que hacen). No aplicaban: `dataviz` (no hay gráficos), los de código y seguridad (no hay código), los de artefactos (Wilmer pidió archivos).
- **No comprobado en iPhone** ni con la letra angosta. Nada de esto pasó todavía por `revisor-entrega` ni por Revisión.
