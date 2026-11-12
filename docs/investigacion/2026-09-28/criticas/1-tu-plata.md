# C1 · Crítica de 6e9 B: «Tu plata» (reemplaza a Ahorro)

Fecha: 2026-09-28. Leí: 6e9 A y B del spec, §1, §4 y §9; CONTEXTO.md; los veredictos V1 a V6 (y las partes de R1-métodos, R3 y R4 que 6e9 B usa); y el código de la pestaña Ahorro que hoy existe (`vSavings()` y `freeCash()` en `app/index.html`). No abrí fuentes externas: todo dato externo sale de los veredictos, y donde un veredicto refuta, manda el veredicto.

## En una frase

La idea central sirve (un número por semana, un orden para el día que te pagan, el ahorro dentro), pero así escrita **la cuenta de «lo que queda» no cuadra con lo que la lista manda a hacer**, **no dice qué pasa con lo que hoy tiene Ahorro** (el aguinaldo desaparece de la lista), **los ✓ contradicen a «Ya pagué»**, y **le miente a quien cobra por quincena o no tiene sueldo fijo** mientras la quincena quede para después. Cuatro de sus apoyos de evidencia están refutados por los veredictos.

## Qué quiere decir «quincena después» (lo pregunta Wilmer)

6e9 B dice: «Qué entra en la beta: … la pestaña en su fase 1 (1–5 de arriba, **sin quincena**). … Quincena, fase 2 y fase 3, **después**.» O sea: en la beta la app sigue suponiendo **un solo pago al mes**, y la pregunta «¿Cada cuánto te pagan?» (mes / quincena) con dos días de pago se construye después de la beta (6–8 horas aparte). El problema: por ley (Código de Trabajo, art. 168, V4 fila 1) a quien hace trabajo manual **no se le puede pagar por mes**; el máximo es la quincena. Y el sector público cobra por mes con adelanto quincenal (Ley 9635; plausible alto, V4 fila 18). La quincena no es un caso raro del público de la app.

---

## LENTE 1 · Cinco personas

| Persona | Qué entiende | Palabra o idea que no calza | Primera cosa útil y toques | ¿Le dice qué hacer? | Dónde choca |
|---|---|---|---|---|---|
| **Cajera, cobra por quincena** | «Por semana: unos ₡X» sí lo entiende. | «Hasta que te paguen el 30»: a ella le pagan el 15. «Cuando te pagan, en este orden» se reinicia una vez al mes: la mitad de sus días de pago no existen para la app. | 1 toque (la pestaña) y el número está arriba. | Sí, pero para un pago que no es el suyo. Si pagó el alquiler el 15, la lista le pide «lo fijo» otra vez el 30. | Si en «te llega al mes» escribió lo de una quincena (riesgo que R4 señala), todo sale a la mitad: la pestaña le dice «no alcanza» cuando sí alcanza. |
| **Chofer de plataforma, ingreso variable** | Nada de lo que depende de «te pagan». No tiene día de pago; le entra plata casi a diario. | «Hasta que te paguen», «el día que te pagan», «el {payday}». | El número semanal existe, pero sale de un «salario» que él adivinó. | No: la lista del día de pago no le aplica. | La pestaña presenta como cálculo firme lo que sale de un sueldo inventado. 6e9 B no le da salida (V2 corrección 12). |
| **Maestra (MEP)** | Casi todo. Es la que mejor calza. | Cobra dos veces al mes (adelanto quincenal, Ley 9635, plausible) y los dos montos no tienen por qué ser iguales (V4 fila 9). | 1 toque. | Sí. | Su salario escolar de enero no aparece en ningún lado (R4 lo pidió; no es obligatorio). |
| **Joven con su primer préstamo** | Entiende «Tu plata» y el número semanal. | Si vive con la familia, pone lo básico en 0. | 1 toque… y ve un número semanal inflado. | Le dice «tenés para unos ₡X por semana» con X = sueldo − préstamo − ahorro, sin nada de comida. | 6e9 B no define qué pasa con lo básico en 0. Hoy sí: muestra «Agregá tus gastos básicos para ver cuánto te queda». |
| **Señora que vende comida** | «Plata», «súper», «pulpe», «feria», «recibos»: sí. «Pulpe» puede sonarle a juventud; «pulpería» es más clara para gente mayor (R4). | «Te llega al mes»: ¿lo que vende o lo que saca para la casa? | Igual que el chofer. | No. | Mezcla la plata del negocio y la de la casa. Es justo el caso de Drexler, Fischer y Schoar (reglas simples para separar las dos; V2 fila 1) y la app no se lo dice. |

**Qué pierde quien buscaba «Ahorro».** Hoy la pestaña Ahorro tiene tres tarjetas (`vSavings()`): (1) el fondo de emergencia con el chanchito nuevo (el cuadro de Wilmer, v7.32), los escalones de semana, 1, 2 y 3 meses, «Agregué» / «Usé» y el historial de entradas y salidas; (2) los gastos del año; (3) el aguinaldo, con su reparto sugerido. 6e9 B se contradice sobre qué queda:
- La opción 2 dice que el ahorro, los gastos del año y el aguinaldo «quedan dentro, debajo de lo nuevo». Además la frase no cuadra: nombra tres cosas y dice que son «dos de las tres cajitas».
- El punto 4 dice que cada cajita es **una fila con «›» a su lugar**. Pero su lugar era la pestaña Ahorro, que ya no existe.
- El **aguinaldo no está en ninguno de los puntos 1–5**. Solo aparece como palabra en «Regionalización».

También quedan colgados, en el código actual, cosas que apuntan a la pestaña de ahorro (`data-tab="savings"`): el paso «Empezá tu ahorro de emergencia», el «Cambiar» de «Gastos del año» en el recibo (lleva a `yearlyCard`) y los 2 consejos del recorrido de esa pestaña. Hay 6 pruebas que la nombran (invariantes, journey, nametest, onbtest, v725test, v729test).

**¿Contradice Hoy o Deudas?** Sí, en tres puntos:
1. Marcar ✓ en «Tus deudas» no anota nada; «Ya pagué» sí. Ver P3.
2. Para la misma plata se usan tres nombres: Hoy dice «libres», el recibo «Te quedan al mes» y Tu plata «para el día a día».
3. «Hasta que te paguen el 24» junto a «repartido en 4 semanas» es falso cuando faltan 4 días. Ver P5.

**Tono.** Es de maestra paciente casi siempre («Marcalo si querés; no pasa nada si no», «Usarlo no es fallar»). Hay dos excepciones: «Es el orden que **más** ayuda» promete sin respaldo (P7), y «La tarjeta no es para el día a día» suena a regla y además está mal, porque la de débito sí es para el día a día (P11).

---

## LENTE 2 · Ojo tico y honestidad

- **Palabras.** «Plata», «pasajes», «súper», «feria», «recibos», «cuido», «SINPE», «apartá» e «imprevistos» son de la calle (R4, tabla de palabras). «Tu plata» está bien y R4 la recomienda. Tiene un riesgo: puede sonar a que la app ve tu saldo del banco. La frase «Es un cálculo: la app no ve lo que gastás» lo arregla, así que esa frase no se puede quitar nunca. Suenan a manual o están mal: «lo fijo» sin monto, «Riteve» a secas (V4: «revisión técnica (Riteve)»), «tarjeta» sin «de crédito».
- **Defaults y datos inventados o refutados:**
  - «Los nombres siguen el orden de gasto de la ENIGH 2024»: **refutado** (V2 fila 14). Comida va primero (19,3 %) y Casa tercera.
  - Luz y agua aparecen en «Casa» y también en «Recibos» (V4 fila 6).
  - «SINPE mueve más de 2 millones de **pagos**»: son **transacciones** (V1 fila 7, V2 fila 16, V4 fila 3). Es un detalle del texto del spec, no de la pantalla.
  - «Un ahorro con nombre se respeta más»: **refutado** (V2 fila 13, V3 1.4). Ver P9.
  - «Es el check-in del día de pago que recomienda la investigación»: **refutado** (V3 1.5).
  - «Apartar apenas llega el salario (Thaler y Benartzi; Ashraf, Karlan y Yin)»: esos estudios hablan de ahorro **automático o bloqueado**, que la app no puede hacer (V2 filas 3 y 4).
  - «Un número calculado, no estimado (Ülkümen)»: al revés. «Lo básico» lo estima la persona, y el estudio dice que ese número sale corto (V2 fila 6). Ver P6.
  - «Por eso la unidad es la semana (Stephens; Shapiro)»: **no se sigue** de esos estudios. Es una apuesta para probar (V2 fila 8).
  - «Tenés para, nunca te llegan (De La Rosa y Tully)»: el estudio **no prueba frases**. Si algo predice, es que partir la plata en montos más frecuentes **sube** el gasto (V2 fila 9).
- **§9 (toda mecánica se explica con una frase honesta):**
  - El **puntito en el ícono** no pasa (V3 1.1). Sin servidor no se actualiza con la app cerrada, así que no avisa el mes siguiente. Y para mostrarlo, iOS pregunta «¿Permitir notificaciones?» mientras la app dice «No mandamos avisos».
  - La **lista con ✓** pasa en lo formal (no hay racha), pero se justifica con evidencia refutada.
  - La **fase 2** («¿Te alcanzó esta semana?») es la «reflexión semanal» que §1 dejó parqueada, y no lo dice.
  - La **comparación con vos mismo** puede decir que la deuda bajó cuando solo subió el salario (V3 1.6).
- **¿Le miente a quien cobra por quincena o tiene ingreso variable?** Sí, mientras la quincena no exista. «Hasta que te paguen el {payday}» y «Cuando te pagan, en este orden» suponen un depósito al mes. Tampoco se puede decir «es la mitad» cuando llegue la quincena: está refutado, porque el adelanto público no es necesariamente la mitad (V2 punto 4.1, V4 fila 9). Para quien no tiene día fijo no hay ninguna frase.

---

## Problemas (grave = no se entiende, rompe una regla, rompe la matemática o se apoya en un dato refutado)

**P1 · GRAVE · «Lo que queda es para el día a día» no cuadra con la lista.** La lista pide pagar «Lo fijo: casa y recibos» y después dice «lo que queda es para el día a día: unos {week}». Pero {week} sale de `freeCash()`, que ya restó **todo** lo básico: comida, pasajes, salud y cuido. Si la persona hace lo que dice la lista, en el banco le queda más que {week} × semanas. Y si entiende «día a día» como comida y pasajes (lo normal), cuenta la comida dos veces (V2 §3).
*Arreglo:* primera línea «Lo básico: {essentials}», con monto. Última línea «Lo que sobra: unos {week} por semana, para lo que no está en lo básico». En Hoy, recibo y Tu plata, un solo nombre para esa plata (proponer «lo que te queda»).

**P2 · GRAVE · No está claro qué pasa con lo que hoy tiene Ahorro, y el aguinaldo se pierde.** Ver arriba.
*Arreglo:* escribir en el spec que las tres tarjetas actuales (fondo con chanchito, escalones, Agregué/Usé e historial; gastos del año; aguinaldo) **quedan iguales**, debajo de los puntos 1 y 2. Borrar el punto 4 (las tres filas con «›»): las tarjetas están ahí mismo y Deudas tiene su pestaña. Listar los `data-tab="savings"` que hay que redirigir y las pruebas que cambian.

**P3 · GRAVE · El ✓ de «Tus deudas» y el de «Apartá para imprevistos» contradicen a «Ya pagué» y a «Agregué».** El spec dice que «marcar la lista no cambia ningún número». La persona marca ✓ en deudas y la deuda no baja ni se llena el tarrito. Marca ✓ en imprevistos y el fondo sigue igual. Son dos formas de decir «ya lo hice» con efectos distintos.
*Arreglo (el más chico):* la lista **sin ✓**. Queda como guía de qué hacer, que es lo único que la evidencia sostiene (V3 1.5), y sobra `paydayList`. Si Wilmer quiere el ✓: «Tus deudas» y «Imprevistos» no se marcan a mano. Su ✓ sale de lo anotado (pagos del mes en `S.payments`; entrada al fondo en el período) y tocarlas abre «Pagos de este mes» y «Agregué».

**P4 · GRAVE · Quincena y sin día fijo: la pestaña de la beta les dice cosas falsas.** Ver Lente 2.
*Arreglo sin construir la quincena:*
- En la pregunta del salario (bienvenida y Ajustes), una línea: «Si te pagan por quincena, sumá las dos. Si lo que te entra cambia, poné lo de un mes flojo. Si tenés negocio, poné lo que sacás para la casa.»
- En Tu plata, debajo del número: «Este número es para todo el mes. Si te pagan por quincena, lo de cada pago tiene que durarte hasta el siguiente» (V4 corrección 7).
- Título de la lista: «Cuando te llega la plata».
- Cuando llegue la quincena: quitar «Es la mitad de lo del mes» y agregar «Cada semana» (V2 corrección 12).

**P5 · GRAVE · «Por semana» mal definido y engañoso a mitad de mes.** `freeCash()` es del mes entero y no baja con los días. La frase «Lo del mes repartido en {n} semanas, hasta que te paguen el {payday}», leída el día 20 con el pago el 24, dice que quedan 4 semanas cuando quedan 4 días. Además no se dice si {n} es 4 o 4,3. Si la semana es lo del mes ÷ 4 y el día es lo del mes ÷ 30, entonces 7 × (por día) ≠ (por semana) en la misma pantalla.
*Arreglo:* por semana = (por día del recibo) × 7, del mismo cálculo, hacia abajo. Nombrar el período como ya lo hace el recibo: «Es para todo el mes, del 24 de setiembre al 24 de octubre». Y decidir que la semana empieza el día de pago (pregunta 5 del spec), no el lunes.

**P6 · GRAVE (dato refutado) · El número semanal sale inflado y se presenta como firme.** «Lo básico» lo estima la persona, y la gente estima el mes por debajo de lo real (Ülkümen, V2 fila 6). Además, partir la plata en montos más frecuentes puede subir el gasto (De La Rosa y Tully, V2 fila 9).
*Arreglo:* redondear «por semana» hacia abajo, a miles. Corregir el texto del spec: es una apuesta que se prueba con 5 personas, preguntando si el número semanal les hace gastar más. Sin gastos básicos (lo básico = 0), no mostrar «por semana». Mostrar lo mismo que Hoy: «Agregá tus gastos básicos para ver cuánto te queda».

**P7 · GRAVE (dato refutado) · «Es el orden que más ayuda» y «es el check-in que recomienda la investigación».** No hay estudio de una lista dentro de la app. Lo probado son recordatorios que llegan de afuera (V3 1.5) y ahorro automático o bloqueado (V2 filas 3 y 4).
*Arreglo:* en pantalla, «Un orden sencillo para que la plata alcance. Marcalo si querés; no pasa nada si no» (o sin «marcalo», si se acepta P3). En el spec, borrar «que recomienda la investigación».

**P8 · GRAVE (§9) · El puntito en el ícono.** No cumple lo que dice sin servidor. Pide permiso de notificaciones y contradice «No mandamos avisos» (V3 1.1).
*Arreglo:* sacarlo de «Enganche que entra».

**P9 · GRAVE (dato refutado) · «¿Para qué es tu ahorro?; un ahorro con nombre se respeta más».** Un ahorro con destino hace que la gente prefiera endeudarse caro antes que usarlo (Sussman y O'Brien 2016, V2 fila 13, V3 1.4). Choca con el consejo de la misma pestaña, «Usarlo no es fallar».
*Arreglo:* quitar la pregunta y `fund.name`. Queda el consejo «Este ahorro es para cuando algo se rompe o alguien se enferma. Usarlo no es fallar; es para eso».

**P10 · GRAVE (matemática) · «Casa (alquiler o **cuota**)» cuenta dos veces la hipoteca.** Si la casa es un préstamo anotado en Deudas (hay un ejemplo con hipoteca en Ajustes), su cuota ya está en `S.budget`. Pasa lo mismo con préstamos rebajados por planilla (V4 punto 4.2).
*Arreglo:* «Casa (alquiler). Si la casa es un préstamo que ya está en Deudas, no lo sumés aquí.» Y la frase de planilla que V4 pide, para que decida Wilmer.

**P11 · «Lo básico, por partes» son cinco preguntas en una pantalla.** Choca con «una pregunta por pantalla» (V2 §5). Además tiene el error de luz y agua repetidas y el orden de la ENIGH refutado. Tampoco dice qué pasa si alguien después cambia el total de un solo número en el recibo o en Ajustes.
*Arreglo:*
- Que siga siendo un campo, con las cinco partes como ejemplos en la ayuda: «Casa, comida (súper, pulpería, feria), pasajes y gasolina, recibos (luz, agua, internet, celular), salud, estudio y cuido».
- Si Wilmer quiere las partes: van de a una. Y si hay partes, «Cambiar» abre las partes; el total nunca se edita suelto.
- Borrar la frase de la ENIGH.

**P12 · El consejo de la tarjeta.** «Lo pequeño, en efectivo o SINPE. La tarjeta no es para el día a día» le dice a la persona que deje de usar la de débito, que es la que más se usa (V4 fila 5). Además, SINPE no es la regla probada, que era con efectivo (V2 fila 19).
*Arreglo:* «Lo pequeño, con SINPE, débito o efectivo. La tarjeta de crédito no es para el día a día.» En el spec, anotarlo como una adaptación sin probar.

**P13 · «Apartá» sin decir dónde.** Las cajitas son números. La plata sigue junta en la cuenta, y el efecto de Soman y Cheema viene de separar la plata de verdad (V2 fila 5).
*Arreglo:* en la línea de imprevistos, «Apartalo en otra cuenta o en un bolsillo de tu banco». Opcional, de V6: «Si tu banco tiene ahorro automático, usalo».

**P14 · La pregunta sin campo «¿Y lo de vez en cuando?…».** Dice «un poco cada mes ayuda», pero no dice dónde ponerlo.
*Arreglo:* «Si querés, sumalo a lo básico, o anotá los regalos de diciembre en los gastos del año.»

**P15 · La línea final de la lista cuando no alcanza.** El spec quita «por semana» si no alcanza, pero la última línea de la lista sigue usando {week}.
*Arreglo:* si no alcanza, esa línea se reemplaza por la frase sin rojo que ya existe.

**P16 · Quien busca «Ahorro» no lo encuentra.** Es el riesgo que el mismo spec admite.
*Arreglo:*
- Mantener el ícono actual del chanchito en la barra.
- Que el paso «Empezá tu ahorro de emergencia» diga «Está en Tu plata».
- En el recorrido, una vez: «Tu ahorro ahora está en Tu plata».

**P17 · Proceso (regla 1).** 6e9 B cambia la tabla del §1, donde la fila Ahorro contesta otra pregunta. Además retoma dos cosas que §1 dejó parqueadas: «"Dinero" como tab» y «reflexión semanal» (fase 2). No lo dice.
*Arreglo:* en 6e9 B, una línea que actualice §1 y diga que la fase 2 retoma la reflexión semanal parqueada.

**P18 · «Compararte solo con vos».** Si cambia el salario, X e Y se miden con varas distintas (V3 1.6).
*Arreglo:* calcular las dos horas con el salario de hoy.

**P19 · Detalles del texto del spec (no de pantalla).**
- «SINPE… pagos» → «transacciones».
- «CFPB/FCA: la gente se rinde» → «algunas personas se rinden» (V2 fila 10).
- «Ninguno tiene estudios» → «ninguno tiene ensayos aleatorios» (V2 fila 11).
- «art. 168 permite la quincena» → «el máximo para trabajo manual es la quincena» (V4 fila 1).
- Aguinaldo: a los pensionados de la CCSS les llega a fines de noviembre (V4 fila 4).
- El .ics recurrente con el nombre de la deuda ya existe. Lo único nuevo sería el evento del día de pago (V3 1.3).

## Lo que está bien

- Reemplazar Ahorro en vez de sumar una quinta pestaña: menos pantallas y una sola barra que aprender.
- No meter 50/30/20, base cero ni kakeibo, y no pedir anotar gasto por gasto en la fase 1: la evidencia no sostiene ningún método entero (V2).
- «Es un cálculo: la app no ve lo que gastás.» Esa frase honesta es la que hace que «Tu plata» no mienta sobre el banco.
- El mismo `freeCash()` en Hoy, el recibo y Tu plata, con la invariante que lo prueba.
- Sin rojo cuando no alcanza; «Usarlo no es fallar»; «no pasa nada si no»; sin rachas, puntos ni push: todo cumple §9.
- La captura de gastos por fases, sin OCR en la app y con «Pegar» solo después de tener mensajes reales (V1 confirma lo esencial, con cifras corregidas).
- Palabras ticas bien elegidas: «plata», «pasajes», «súper», «feria», «recibos», «cuido», SINPE.
- Admite que no hay dato de cuántos cobran por quincena y deja la pregunta para la encuesta de la beta.

## Fuentes

No abrí fuentes externas en esta crítica. Uso los veredictos del equipo, que sí las abrieron o dicen que solo vieron resúmenes:
- V1: captura de gastos y OCR.
- V2: métodos de presupuesto (RePEc y CFPB abiertos; lo demás, resúmenes).
- V3: enganche (WebKit y NBER abiertos).
- V4: contexto tico (Código de Trabajo del MTSS abierto; La Nación y El Financiero abiertos, algunas notas marcadas «nota ia»).
- V6: apps comparables.

Primario revisado por mí: `app/index.html` (`vSavings`, `freeCash`, `renderNav`, textos `sav_*`, `until_*`, `st_fund_*`) y `pruebas/*.py` (conteo de «savings»).

## Cómo llegué aquí

- **Qué supuse.** Supuse que {week} sale de `freeCash()`, porque el spec dice «el mismo número de Hoy». Supuse que «cuota» en Casa puede ser una hipoteca que ya está en Deudas. Supuse que la cajera podría considerarse trabajo manual: no es seguro, el art. 168 no define «manual». Que las plataformas pagan por semana no lo verifiqué, así que no lo usé.
- **Qué pesé más.** Que la matemática cuadre entre la lista, el número y Hoy (P1, P3, P5, P10), por la regla 10 de CLAUDE.md. Después, los apoyos que los veredictos refutan.
- **Dudas.** El tamaño real del público que cobra por quincena sigue sin dato. Si es chico, P4 pesa menos. Para las cinco personas no hubo gente real: es un ejercicio de lectura, no una prueba.
- **Sesgos.** Como crítico tiendo a marcar grave de más. P6 y P7 son graves por la regla «se apoya en un dato refutado», no porque sepa que la gente se va a confundir. Y sé que prefiero la versión más corta (lista sin ✓, borrar el punto 4), lo que puede chocar con el pedido de enganche de Wilmer.
