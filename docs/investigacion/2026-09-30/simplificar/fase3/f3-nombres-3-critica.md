# Un nombre por cosa · crítica: ¿qué se pierde con cada variante?

2026-09-30 · sobre `1-propuesta.md`, `2-p-mayor.md`, `2-p-hija.md` y v7.50. No toqué el repo.

Qué hice además de leer: cargué la app real con los textos de la combinación que las dos personas prefieren (G0 + D1-A + D2-A + D3-A) sobreescribiendo el diccionario en memoria, en 430×932 y 320×568, día y noche, con tres estados de r6: 8 deudas con nombres largos, la tester (una deuda) y todo pagado. Medí alturas de filas y botones antes y después, desbordes y errores de consola (cero). Script, 192 capturas y `medidas.json` en `../f3-nombres-critica/`. Las maquetas del proponente muestran solo el ejemplo con nombres cortos y dibujan «Cambiar mi pago a deudas» como enlace, no como el botón que es; por eso se le escaparon las cosas de abajo.

## 0. En corto

- **Ninguna variante cambia una cuenta** (regla 10). Todo es texto. Pero una clave de G0/D1 (`plan_snow`) le pone el nombre equivocado a un número correcto, y eso sí toca la confianza en el número.
- **G0 es lo que más vale y lo que menos pierde.** Pierde poco en tres lugares medibles: el botón «Cambiar mi pago a deudas» se parte en dos líneas (430 y 320 px), la fila «Ahorro de emergencia» del recibo se parte a 320, y «toca pagar el 15» alarga las filas de Hoy y Deudas a 320 con nombres largos.
- **D1-A (cuota) resuelve lo que le pasó a la tester** («no entendió qué eran los mínimos» en Deudas y Tu plan). **D1-B (mínimo) la deja igual.** Las dos tienen un hueco que la propuesta no vio: el paso 2 con una sola deuda dice «esas cuotas» en plural, y el paso 5 sigue diciendo «mínimo» en las tarjetas (D1-A) o «cuota» en los préstamos (D1-B) porque `wz5_min`/`wz5_cuota` no están en las tablas.
- **D2 no resuelve nada de la sesión** (Wilmer no contó nada de las horas). D2-A pierde voz y pierde poco más; D2-B deja «h de tu vida» sin explicación en Deudas y pega peor a quien ya viene abrumado.
- **D3-A y D3-B no son «borrar dos claves sin uso»**: `wz_snow_name` y `wz_aval_name` son hoy los **botones** que abren las hojas («Bola de nieve» y «Avalancha» en Deudas y en el paso 4, función `termBtn`, línea 1649) y el rótulo de cada hoja (línea 1660). Quitar los apodos obliga a rediseñar qué se toca para abrir «¿Cuál me conviene?» y a juntar dos hojas en una. Es estructura, la aprueba Wilmer, y contradice 6e7 C y 6g tal como están.
- **Lo que ninguna variante arregla y sí trabó a la tester:** no saber que la pantalla sigue, «Saltar» invisible, «muchas cajas», letra pequeña, la pregunta del salario. Este frente es necesario pero no suficiente; las dos personas lo dicen y tienen razón.

## 1. Lo que no depende de la variante (aplica a todas)

1. **Regla 7, inglés.** No hay ni una clave en inglés. `invariantes.py` falla hasta que se escriban 72 + 28 + 14 + 20 claves. Y no es traducir: «cuota» para una tarjeta en inglés («installment») está mal; en inglés la tarjeta dice «minimum payment». D1-A necesita su propia decisión en inglés (por ejemplo, «payment» para las dos). D3-A borra `wz_snow_name`/`wz_aval_name` en los dos idiomas.
2. **Spec.** Todo contradice texto vigente y hay que reescribirlo antes del código (regla 1): 6e7 C (paso 4 con «Bola de nieve», «Avalancha», «¿Qué es?», «¿Qué es cada camino?»; «Registrar»; «Cuánto pago al mes»), 6g («la más pequeña primero (bola de nieve)…»), 6h («Tu colchón», «Ya de vuelta en casa» en los carretes), 6b («Cuánto del camino llevás»), 6e9 A (aprobado y construido: «Mínimos y cuotas / Lo que pusiste además / Total al mes»; «los préstamos dicen “cuota” y las tarjetas “mínimo”»), 6e9 B («Apartá para imprevistos»), 6e («Tu ritmo. Tu plan.»). D1 es, literalmente, la decisión pendiente de 6e7 D («“Pagos mínimos” para préstamos… ¿“Mínimos y cuotas”? Hay que probarlo con personas»): la propuesta la resuelve sin la prueba que el spec pide.
3. **Lo que la propuesta dice que cierra y no cierra.** Dice «glosario cerrado de 16 conceptos» y «de tu vida desaparece», pero en el diccionario quedan: `hero_hours` («…horas de tu vida a casa», Progreso), `achh_h8` («8 horas de tu vida de vuelta»), `hero_hours_zero` («Tu primer pago **registrado**»), `sav_hero` («{months} de **gastos básicos**», Tu plata), `wz5_fund` («…para **imprevistos**», paso 5), `focus_body` («**Vence** el {day}», Hoy), `ob_warn_low` y `ob_h3hint` («salario»). El concepto «lo que te llega» (salario, renta, pensión) no está en el glosario y queda con tres nombres («salario neto», «lo que te llega», «cuando te pagan»): es justo el caso de la tester.
4. **Comportamiento que la propuesta manda «aparte al spec»** (con una deuda no mostrar «cuál va primero»; con 0 deudas y todo pagado, Deudas sigue diciendo «Pagás ₡30,000 al mes: ₡30,000 más que las cuotas», medido): ninguna variante lo empeora ni lo arregla. Si no se construye junto, el nombre nuevo se lee igual de raro que el viejo.

## 2. G0 · la base

**Qué se pierde.** Poco, y medible.
- **Diseño, medido en la app real:** «Cambiar mi pago a deudas» ya no cabe en el botón: pasa de 52 a 75 px de alto (dos líneas) a 430 **y** a 320, y arrastra a «¿Y si…?», que queda de 75 px con una sola línea de texto (`.btnrow .btn{flex:1;min-width:140px}`). No es token ni tamaño: es una etiqueta que no cabe. Arreglo sin tocar diseño: «Cambiar mi pago» (como hoy) con la hoja titulada «Tu pago a deudas», o «Cambiar el pago».
- **Recibo «Hasta que te paguen» a 320:** la fila «Ahorro de emergencia · Cambiar · −₡10,000» pasa de 33 a 53 px (la etiqueta se parte en «Ahorro de / emergencia» junto al botón Cambiar). A 430 cabe. «Ahorro» solo, en ese recibo, no chocaba con nada: el recibo ya dice «Pago a deudas», «Lo básico» en corto. Sugerencia: dejar `brk_fund` como «Ahorro» (el recibo es lista de corto) o aceptar la fila más alta.
- **Filas de Hoy y Deudas a 320 con nombres largos (r6):** «toca pagar el 12» es 3 palabras más que «día 12». Con nombres de 30+ caracteres la línea gris se parte: en Deudas 3 de 8 filas crecen 19 px; en «Pagos de este mes» las 8 filas crecen 20 px (+160 px en Hoy a 320); en el paso 5, 8 filas crecen 20 px. A 430 nada cambia. Con el ejemplo de la propuesta (nombres cortos) no se ve, por eso dijo «cabe en una línea».
- **Tu plata a 320:** «Apartá tu ahorro de emergencia» pasa de 106 a 128 px (el título se parte). A 430 cabe.
- **Comprensión (r4):** no esconde nada; al contrario, explica el ahorro y los gastos del año en su primera pantalla. Gana. El único texto que las dos personas leen dos veces es «Tu pago a deudas» («deudas» dos veces en «Tus deudas · Tu pago a deudas de este mes»; «pago a deudas» no es como habla la mayor). Alternativa que no inventa nada: «Lo que pagás de deudas».
- **Confianza en el número:** «Ya pagué» como título de la hoja repite el botón: bien. «Anotado» en vez de «registrado» no cambia nada.
- **Regla 7 (pedazos):** G0 no arma frases nuevas por pedazos; las filas de Deudas ya se arman hoy con `min_mo + ' · ' + due_day` (línea 1332) y G0 hereda eso. No empeora.
- **Estados raros:** todo pagado y sin deudas quedan igual de raros que hoy (ver §1.4). Dos años de uso: «Pagos anotados», «Cuánto llevás pagado · 100% pagado» leen bien.
- **Matemática:** cero cambios.

**¿Resuelve lo de la tester?** Parte: «plan» antes de existir (pregunta 2) y «día de pago» con dos sentidos sí eran suyos. Lo demás de G0 es limpieza buena que ella no llegó a ver.

**Riesgo: bajo.**

## 3. D1-A · «Cuota»

**Qué se pierde.**
- **Confianza en el número, concreto:** `plan_snow` pasa a «…y su **cuota** de {min} pasa a {next}», pero `{min}` no es la cuota: es `tgFree = planPay(...)` (línea 1309: «lo que el plan le da cada mes (mínimo + extra)»). Medido con 8 deudas: «Credix zapatos… su cuota de **₡58,000** pasa a Préstamo de doña Marta», cuando la cuota de Credix es ₡8,000 (₡8,000 + ₡50,000 de más). El texto de hoy («libera ₡58,000 al mes para…») es correcto. La persona que sabe que su cuota es ₡8,000 deja de creer el número. Arreglo: «y los {min} que le pagabas pasan a {next}» (es la misma frase que 6e9 A ya usa: «Los {pay} que le pagabas ahora van a {next}»).
- **Comprensión, caso de la tester (una deuda):** `wz2_h` no tiene versión singular (línea 1675 solo cambia `wz2_fact`/`wz2_fact_one`). Con su préstamo lee «¿Cuánto más podés pagar al mes, además de esas cuotas (₡30,000)?» y abajo «Tu cuota es ₡30,000». Hoy «además de esos ₡30,000» sirve para uno y para varios. Hace falta `wz2_h_one`. Lo mismo, más leve, en «justo las cuotas» y «Las cuotas» del paso 5 (la mayor lo notó).
- **Incompleto:** el paso 5 sigue diciendo «mínimo» en cada tarjeta (`wz5_min`, línea 1694 elige por tipo) y «Además de las cuotas» arriba. Medido: «Tarjeta Davivienda Mastercard · mínimo ₡32,000» debajo de «Las cuotas». Justo la mezcla que D1 quería quitar.
- **Tarjetas:** «cuota» para el mínimo de una tarjeta va contra lo que dice el estado de cuenta («pago mínimo»). La línea de ayuda del paso 1 lo aclara una vez, en gris, y la hija dijo que no la lee. Para la hija (Credix, Tasa Cero) es ganancia neta; para quien solo tiene tarjetas es una palabra nueva que el banco no usa. Riesgo real pero acotado: el número es el suyo y lo reconoce (la hija lo dijo).
- **Diseño:** «cuota ₡8,000 · 0% · toca pagar el 5» es más largo que «mín. ₡8,000 · 0% · día 5»; el costo a 320 ya está contado en G0.
- **Regla 7:** `wz5_min_more` «cuota {min} + {more}» sigue siendo pedazo unido con «·» a `due_on`, como hoy. `plan_budget_min` «justo las cuotas, lo menos que te cobran» es una frase completa. Bien.
- **Spec:** contradice 6e9 A (aprobado y construido) y resuelve 6e7 D sin la prueba con personas que pide.
- **Matemática:** cero cambios. `sh_budget_freed` «la cuota de {freed}» sí es correcto: `fr` suma los mínimos de las deudas en cero (línea 1818).

**¿Resuelve lo de la tester?** Sí. Es la única variante del frente que quita la palabra en la que ella se trabó, en las dos pantallas donde la vio.

**Riesgo: medio**, por `plan_snow` y el singular; los dos se arreglan con una clave cada uno.

## 4. D1-B · «Mínimo»

**Qué se pierde.**
- **Comprensión:** todo lo de D1-A (`plan_snow` con «su mínimo de ₡58,000», sin singular en `wz2_h`, paso 5 con «cuota» en los préstamos vía `wz5_cuota`/`wz5_cuota_more`) y además la palabra sigue siendo la que la tester no entendió. La hija lee «Mínimo del mes» cinco veces en compras a cuotas donde no hay mínimo. La explicación («En un préstamo, el mínimo es la cuota») sale una vez, en el paso 1, que la tester no armó sola.
- **Confianza en el número:** «mínimo» en un Credix de cuota fija dice algo falso (que se puede pagar menos). Es peor que un nombre raro: es un nombre que contradice el contrato.
- **Consistencia:** la propuesta misma deja en D1-B ocho claves con «mínimo» sin tocar y `wz5_cuota` con «cuota»: quedan dos nombres, no uno.
- Diseño, regla 7, matemática: igual que D1-A.

**¿Resuelve lo de la tester?** No. La deja igual. Se ve más pareja, nada más.

**Riesgo: alto** para el objetivo del frente (es la única variante que no mueve el problema).

## 5. D2-A · «Horas de trabajo»

**Qué se pierde.**
- **Voz:** «horas de tu vida» es la frase de la casa desde v6 (6e, 6h: «Tu deuda en horas de tu vida» rueda en carrete). Se pierde a propósito. Es decisión de Wilmer, no de medición.
- **Incompleto:** quedan `hero_hours` («Ya trajiste {hours} horas de tu vida a casa», Progreso) y `achh_h8` («8 horas de tu vida de vuelta»); la propuesta no los lista. Con D2-A «de tu vida» no desaparece: queda en dos lugares, sin regla.
- **Comprensión:** «Horas a casa» como rótulo de Hoy es más corto (mejor a 320) pero, como dicen las dos personas, sigue sin explicarse sola; D2 le pone nombre fijo, no explicación. La línea «a ₡2,601 la hora de trabajo» sí explica la unidad en la primera pantalla: gana.
- **Estados raros:** con 2 años de uso y muchas horas («2,076 horas de trabajo») lee bien. Para quien no trabaja por hora (la tester, renta) el número sigue ajeno con cualquier nombre; el frente no lo puede arreglar.
- **Arte (regla 8):** los stickers 15–21 del prompt dicen «8 HORAS», «1 SEMANA», «1 MES», «UN AÑO»: calzan con «Un mes de trabajo». Ninguno generado todavía (solo 01–08), así que no hay arte que rehacer.
- **Diseño, matemática, regla 7:** nada.

**¿Resuelve lo de la tester?** No: Wilmer no contó nada de las horas. Limpia 4 nombres → 2, y eso vale por m2, no por la sesión.

**Riesgo: bajo.**

## 6. D2-B · «Horas de tu vida»

**Qué se pierde.**
- **Comprensión (r4):** la unidad depende de una línea que no está en todas partes. En Deudas la fila dice «1,200 h de tu vida» sin la línea; en Progreso «Un mes de tu vida · 40 de 173 h» junto a «Una semana de trabajo · 40 de 40 h»: dos nombres para la misma escala, uno al lado del otro (`ach_h40` sigue en «de trabajo» y D2-B no lo toca). La propuesta admite que es su punto débil; las dos personas lo confirmaron sola con la maqueta.
- **Carga emocional:** la hija («me pega como regaño, ya vengo abrumada») y la mayor («a mi edad pesa»). Es suposición de agentes, no dato; pero es plausible y va contra el §1 del spec («No dice nada de tu valor»).
- **Consistencia:** «de trabajo» queda en 6+ claves «donde es literal»: son dos nombres a propósito, y eso es lo que m2 midió como problema.
- Diseño, matemática, regla 7, arte: nada.

**¿Resuelve lo de la tester?** No.

**Riesgo: medio** (no rompe nada; pierde claridad justo en Deudas, la pantalla que ella sí vio).

## 7. D3-A · Sin apodos

**Qué se pierde.**
- **Es estructura, no texto.** La propuesta dice «borrar dos claves sin uso». Son las más usadas de la pantalla: `termBtn` (línea 1649) las pinta como **botones** con `data-action="method-info"` en Deudas («¿Qué es cada camino? [Bola de nieve] · [Avalancha]», línea 1327) y en cada tarjeta del paso 4 («Bola de nieve ¿Qué es?»), y la hoja las usa de rótulo (línea 1660). Lo comprobé: con `plan_methods` cambiado, la línea sigue diciendo «¿Cuál me conviene? **Bola de nieve · Avalancha**» (captura `430-dia-tester-propuesta-deudas.png`). Para D3-A hay que: convertir «¿Cuál me conviene?» en el botón, quitar los dos `termBtn`, quitar el «¿Qué es?» de cada tarjeta del paso 4 (o dejarlo con otra etiqueta), y juntar las dos hojas en una (`shMethod(m)` hoy abre una por método; la maqueta muestra una sola con las dos). Son cambios de interacción aprobados en 6e7 A («¿Qué es?» con hoja de bola de nieve y avalancha) y 6g. Wilmer los aprueba; no son gratis ni «sin mover diseño».
- **Comprensión:** «La más cara primero» sigue necesitando su línea; a 320 la tarjeta del paso 4 crece 20 px con «la que más intereses cobra; pagás menos en total» (medido). Cabe. En Deudas, `order_aval`/`order_snow` (los dos botones) no llevan la línea: ahí «cara» sigue sin explicarse hasta que se elige (`plan_aval`) o se abre la hoja. Igual que hoy; no empeora.
- **Quien trae el nombre:** la hija lo reconoce por la descripción (las dos personas lo dicen). Se pierde la búsqueda por nombre («hacé la bola de nieve ahí»). Costo real pero pequeño.
- **Regla 7:** gana: desaparece la única línea de la app armada por pedazos con botones adentro (`plan_methods` + dos `termBtn` + «·»).
- **Estados raros:** con 1, 0 deudas o todo pagado, «Cuál va primero» sigue saliendo (r6 §2.7); la propuesta lo manda al spec aparte. Con D3-A sin ese comportamiento, la mayor pregunta lo mismo que hoy: «¿primero de qué, si solo tengo una?».
- **Spec:** 6g y §3 usan «bola de nieve»/«avalancha» como nombres internos del motor (`snowball`, `avalanche`): no se tocan; solo la interfaz. Bien.
- **Matemática:** nada. `wz_rec_*` cambian palabras, no la regla de 40 horas.

**¿Resuelve lo de la tester?** Sí, en parte, y es la pantalla que Wilmer más quiere arreglar: quita «camino», «ataque», los dos apodos y la promesa de «¿Qué es cada camino?». Lo que no resuelve: la cantidad de texto de la hoja (otro frente) y «88 horas / 40 horas» (redacción de la recomendación, no nombre).

**Riesgo: medio**, solo por el costo escondido de estructura. Si Wilmer lo acepta como cambio de interacción, es la mejor de las dos.

## 8. D3-B · El apodo una vez, dentro de la hoja

**Qué se pierde.** Lo mismo que D3-A (misma estructura), más:
- **Comprensión:** «bola de nieve» en Costa Rica es, en la prensa, la deuda que crece; la mayor lo leería así, justo debajo de la opción que a veces se sugiere. Está al final de la hoja, en gris, donde ella no llega. Daño chico, pero es una línea que solo sirve a quien ya trae el nombre.
- **Regla 7:** no arma pedazos: «A este orden le dicen «bola de nieve».» es una clave completa. Bien.
- **Diseño:** una línea más en la hoja; nada más.

**¿Resuelve lo de la tester?** Igual que D3-A. La única diferencia es para la hija, que «casi nunca llega» a esa línea (ella misma).

**Riesgo: bajo** respecto a D3-A (no quita nada; agrega poco). Entre las dos, A es más limpia y B más amable con quien viene de YouTube; ninguna pierde algo que importe.

## 9. Resumen por variante

| Variante | Qué se pierde de verdad | Resuelve lo de la tester | Riesgo |
|---|---|---|---|
| G0 | Botón «Cambiar mi pago a deudas» en 2 líneas (430 y 320); fila «Ahorro de emergencia» del recibo y «Apartá tu ahorro de emergencia» partidas a 320; +20 px por fila en Hoy/Deudas/paso 5 a 320 con nombres largos; «pago a deudas» tieso; 7 claves viejas que quedan | Parte («plan» antes de existir, «día de pago») | bajo |
| D1-A cuota | `plan_snow` llama «cuota» a mínimo + lo de más (₡58,000 por ₡8,000); `wz2_h` sin singular; paso 5 sigue con «mínimo» en tarjetas; «cuota» no es la palabra del estado de cuenta; contradice 6e9 A | Sí | medio (dos claves lo dejan en bajo) |
| D1-B mínimo | Todo lo de D1-A y la palabra sigue siendo la que no entendió; falsa en compras a cuotas; quedan dos nombres | No | alto |
| D2-A trabajo | Voz de la casa; `hero_hours` y `achh_h8` quedan con «de tu vida»; «Horas a casa» sigue sin explicarse | No (no era de la sesión) | bajo |
| D2-B vida | Filas de Deudas sin la línea; «Un mes de tu vida» junto a «Una semana de trabajo»; pesa a quien viene abrumado | No | medio |
| D3-A sin apodos | Es estructura: los apodos son los botones que abren las hojas y el rótulo de la hoja; dos hojas → una; contradice 6e7 A/C y 6g; se pierde buscar por nombre | Sí, en parte (la pantalla que Wilmer más quiere) | medio (por el costo escondido) |
| D3-B apodo una vez | Lo de D3-A; «bola de nieve» con el sentido de la prensa, al final de la hoja | Igual que D3-A | bajo |

## 10. Qué le pediría al proponente antes de llevarlo al spec

1. `plan_snow`: «y los {min} que le pagabas pasan a {next}» (no «su cuota»).
2. `wz2_h_one` para una deuda; `plan_budget_min` y `wz5_row_mins` en singular cuando hay una.
3. `wz5_min`/`wz5_cuota`/`wz5_cuota_more` en las tablas de D1.
4. `change_budget` que quepa en el botón (medido: no cabe ni a 430).
5. Decidir `brk_fund`: «Ahorro» en el recibo (corto) o aceptar la fila más alta a 320.
6. Las 7 claves que quedan con nombres viejos (§1.3) y el concepto «lo que te llega».
7. D3: escribir el cambio de interacción completo (qué se toca, una hoja o dos) para que Wilmer apruebe eso, no «dos claves».
8. El inglés, con su propia decisión para «cuota».
9. Probar «toca pagar el 15», «cuota» en tarjeta y «cuando te pagan» con 5 personas, como pide 6e7 D. Son las tres palabras sin fuente escrita.

## Cómo llegué aquí

- **Qué supuse.** Que la combinación que hay que medir es la que eligieron las dos personas (G0 + D1-A + D2-A + D3-A); las otras cambian menos claves y sus riesgos de diseño son iguales o menores. Que «se pierde» incluye lo que la propuesta afirma y no cumple (claves que quedan), no solo lo que empeora.
- **Qué pesé más.** Lo que medí en la app real por encima de las maquetas; lo que calza con el relato de la sesión (mínimos, plan, elegir camino) por encima de lo que solo se ve mejor; el código (`tgFree`, `termBtn`, línea 1675) por encima de lo que la propuesta dice del código.
- **Dónde tengo dudas.** «Cuota» para una tarjeta lo juzgo por el estado de cuenta de BAC, no por personas. La carga emocional de «horas de tu vida» viene de dos agentes actuando; no hay dato. Las alturas son de Chromium con otra letra; en iPhone el botón partido puede caber o partirse igual, pero 24 caracteres en 168 px a 16 px no caben en ninguna letra. No revisé una por una las 72 claves de G0 contra el código; revisé las que se dibujan en filas, botones y recibo.
- **Sesgos posibles.** Soy el mismo modelo que escribió la propuesta y las dos personas; tiendo a estar de acuerdo con la combinación preferida. Para compensar busqué dónde falla en la app y no en la maqueta, y encontré cuatro cosas que ninguno de los tres vio. También vengo de la línea que escribió «horas de tu vida»: eso puede hacerme suave con D2-B; por eso la puse en medio y no en bajo.
