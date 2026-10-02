# R5 — El paso 2 nuevo: ¿arregla la confusión?

Frente 5 · 2026-09-28 · Revisa la propuesta 6e9 A del spec (no construida). Base: textos actuales de `app/index.html` (v7.32), el motor de `pruebas/mathcheck.py` (corrido aquí con el ejemplo de siempre) y fuentes externas evaluadas al final.

Marcas: **[V]** verificado (abrí la fuente o corrí el cálculo) · **[R]** solo vi el resumen del buscador · **[P]** plausible, razonado sin evidencia directa · **[N]** no encontrado · **[S]** simulación (no es evidencia).

## Resumen en 10 líneas

1. Sí, la dirección es buena: preguntar solo lo que la persona decide y mostrar la cuenta una vez al final sigue lo que recomiendan GOV.UK («una cosa por página», «revisar respuestas» al final) y NN/g [V].
2. Pero 6e9 A tal como está escrita tiene 5 problemas de texto que en la simulación confunden a 7 de 10 personas en algún punto [S].
3. «Eso ya está contado» choca con «pago de contado», que es como los bancos ticos llaman al pago total de la tarjeta (contrato de tarjeta del BCR) [V]. Hay que cambiarlo.
4. «Mínimos» no existe para quien solo tiene préstamos: en el paso 1 la app le preguntó «Cuota del mes» [V, textos de la app].
5. La pregunta no dice «al mes». Quien cobra por quincena va a escribir lo de una quincena [P].
6. «Con eso terminás {n} meses antes» no dice antes que qué. Y el número cambia mucho según la comparación: con el ejemplo, 12 meses contra pagar ₡435,500 fijos, pero 22 contra pagar solo los mínimos sin pasar lo liberado [V, motor].
7. La frase de deuda en cero («Sus {min} pasan a {next}») da un número incompleto: a la siguiente deuda pasan ₡140,000, no ₡55,500 [V, motor y código de hoy].
8. «Cambiar mi pago» va a mostrar ₡140,000 a quien escribió ₡84,500 (después de pagar la tarjeta). Sin una línea que lo explique, parece un error, y la persona puede bajarlo a 0 y perder lo que avanzaba [P].
9. El botón «Nada por ahora» es un ancla: en un experimento real, quitar la opción visible de «pagar el mínimo» bajó su elección de 36,9 % a 9,6 % [V, NBER w31926]. Recomiendo que 0 siga siendo fácil, pero como enlace, no como botón del mismo peso.
10. Propongo textos finales ES/EN sin «extra», un aviso suave si parece que la persona escribió el total, y una prueba con 5 personas con 4 preguntas y criterios de éxito.

## Qué trae el paso 2 hoy y qué cambia (para ubicarse)

| | Hoy (v7.32) | 6e9 A (propuesta) |
|---|---|---|
| Pregunta | «¿Cuánto podés pagar al mes, en total, a tus deudas?» | «¿Cuánto podés poner además de los mínimos?» |
| Qué escribe la persona | El total (ej. ₡520,000) | Solo lo que suma (ej. ₡84,500) |
| Mientras escribe | Tres filas que cambian con cada tecla: Pagos mínimos · Más que los mínimos · Total al mes, más una frase | Una sola línea: «Con eso terminás {n} meses antes» |
| La cuenta completa | En el paso 2 | Una vez, en el paso 5 |
| Lo que se guarda | `S.budget` = total | Igual: `S.budget` = mínimos + lo que suma. El motor no cambia |

## Hallazgos con fuente y confianza

### (a) Qué dicen las guías y la evidencia

**H1. Una pregunta por pantalla funciona mejor con gente de poca confianza digital.** [V] GOV.UK: «one thing per page» sirve para gente de confianza alta y baja, en el celular, y para recuperarse de errores; «one thing» puede ser una información para entender, una decisión o una pregunta. Solo se juntan pantallas con evidencia de pruebas con usuarios. *Aplica:* el paso 2 nuevo tiene un dato (los mínimos) y una pregunta. Está en el límite de «una cosa», pero el dato hace falta para entender la pregunta. Confianza: alta en el principio, media en que aplique igual a finanzas (GOV.UK es de trámites públicos).

**H2. El título puede ser la pregunta; la ayuda, una frase corta.** [V] GOV.UK Question pages y Text input: la ayuda («hint») es una frase corta, sin punto final, sin enlaces; si la pregunta necesita explicación larga, se usa un título-afirmación y después la pregunta como etiqueta. *Aplica:* la ayuda de 6e9 A tiene dos oraciones (25 palabras). Conviene una sola.

**H3. Dejar decir «no sé / no tengo» cuando es una respuesta válida.** [V] GOV.UK Question pages. *Aplica:* 0 tiene que ser una respuesta fácil y sin culpa. Esto apoya tener «Nada por ahora», pero no dice que deba ser un botón grande (ver H8).

**H4. Revisar respuestas al final sube la confianza y baja errores.** [V] GOV.UK Check answers: «increase users’ confidence… reduce error rates as users are given a second chance to notice and correct errors». Cada fila lleva «Cambiar» y al volver se regresa a la revisión. *Aplica:* apoya poner la cuenta en el paso 5 y que cada fila (sobre todo «Lo que sumaste») tenga «Cambiar» que lleve al paso 2 y regrese al 5.

**H5. En calculadoras, a la gente le gusta ver el resultado cambiar mientras escribe.** [V] NN/g (Kohler 2024): «Users especially like it when the output is dynamically calculated as they input their information». También: explicar para qué sirve cada dato, ayudar con un ancla de qué es razonable, dar contexto al resultado y evitar valores por defecto engañosos. *Aplica:* no contradice el pedido de «la cuenta al final». Lo que cambia en vivo tiene que ser **un resultado** (meses), no **una resta**. Eso es justo lo que propone 6e9 A. Confianza: media (NN/g estudia calculadoras de exploración, no un plan que se va a seguir).

**H6. Asistentes paso a paso: sirven para novatos y tareas poco frecuentes; su riesgo es que no se puede comparar con lo de pasos anteriores.** [V] NN/g Wizards (Budiu 2017). *Aplica:* la persona no ve en el paso 2 los mínimos que escribió en el paso 1. Un «¿De dónde sale?» que despliegue las deudas con su mínimo o cuota resuelve eso sin poner la resta en pantalla.

**H7. Avisos, no bloqueos, para respuestas raras pero posibles.** [R] Baymard, «Validations vs Warnings»: el aviso alerta y deja seguir; sirve cuando la respuesta suele seguir un patrón pero no se puede validar sin falsos errores. *Aplica:* si alguien escribe un número mayor o igual a los mínimos, probablemente escribió el total. Un aviso suave que deje seguir es la herramienta correcta.

**H8. Mostrar el mínimo baja lo que la gente decide pagar (ancla).** 
- [R] Stewart 2009 (Psychological Science): quienes vieron el pago mínimo pagaron bastante menos que quienes no lo vieron. PDF bloqueado; leí el resumen.
- [R] Navarro-Martinez y otros 2011 (JMR): la información del mínimo baja los pagos.
- [V] Keys y Wang (NBER 22742, publicado en JFE): 29 % de las cuentas paga en el mínimo o cerca. Al menos 9 a 20 % de las cuentas responde por ancla, no por falta de plata. El aviso de la ley CARD con «si pagás $X terminás en 3 años» lo adoptó menos del 1 %.
- [V] Guttman-Kenney y otros (NBER 31926; AEJ: Policy 2025): en una encuesta (N = 7,938), quitar el mínimo de la pantalla subió los pagos 12 puntos. En el campo (N = 40,708), quitar la opción «pagar el mínimo automático» bajó esa elección de 36,9 % a 9,6 %. Pero a los 7 meses **la deuda no bajó**: la gente eligió montos apenas arriba del mínimo, se inscribió menos al pago automático (más pagos atrasados) e hizo menos pagos a mano.
- [V] Hendy, Slonim y Atalay 2021: consejo y anclas altas suben los pagos; con incentivo, el doble.

*Aplica, con cuidado:* (1) En Homecoming el mínimo tiene que estar en pantalla porque la pregunta es «cuánto más». No es el mismo diseño que los estudios, que preguntan el total. Lo que sí se puede evitar es convertir el cero en una opción destacada. (2) «Nada por ahora» como botón se parece a la opción visible de «pagar el mínimo»: esperable que atraiga. (3) La lección honesta de w31926 es que cambiar lo que la gente **elige en pantalla** no garantiza que **pague** más. El número del paso 2 es un plan; lo que cuenta es «Ya pagué». No hay que venderle a Wilmer que este cambio baja deudas: arregla que se entienda. Confianza: alta en que el ancla existe, baja en cuánto pesa aquí.

**H9. Varias tarjetas: el mínimo empuja a repartir la plata entre todas.** [R] Hirshman y Sussman 2022 (Journal of Marketing): los mínimos hacen que la gente reparta los pagos más parejo entre cuentas, y eso sale caro. *Aplica:* la frase «va a una sola deuda a la vez» es necesaria; no quitarla.

**H10. En Costa Rica, «de contado» es el pago total de la tarjeta.** [V] Contrato de tarjeta del BCR, cláusula 16: el tarjetahabiente escoge «entre el pago de contado o el pago mínimo que se le indica en su estado de cuenta». [R] BAC usa los mismos dos términos en su centro de ayuda. *Aplica:* «Eso ya está contado» se puede leer como «ya está pagado de contado». Hay que cambiarlo. «Pago mínimo» sí es palabra conocida para quien tiene tarjeta.

**H11. Para préstamos la palabra es «cuota».** [V] La app misma: el paso 1 pregunta «Pago mínimo del mes» a las tarjetas y «Cuota del mes» a los préstamos (`wz_min_card_l`, `wz_min_loan_l`). El spec ya lo tenía como duda (6e7 D). *Aplica:* «además de los mínimos» le habla a quien tiene tarjeta; quien solo tiene préstamos nunca vio esa palabra en la app.

**H12. Qué número da «terminás {n} meses antes» depende de contra qué se compara.** [V, motor de `mathcheck.py` con el ejemplo]:

| Cómo se paga | Termina en | Intereses |
|---|---|---|
| Solo los mínimos y cuotas, sin pasar lo liberado (lo que haría alguien sin plan) | 63 meses | ₡6,465,262 |
| ₡435,500 fijos al mes (lo de una deuda en cero pasa a la siguiente) | 53 meses | ₡5,622,604 |
| ₡436,500 (₡1,000 más) | 53 meses | ₡5,595,991 |
| ₡440,000 (₡4,500 más) | 52 meses | ₡5,506,618 |
| ₡520,000 (₡84,500 más) | 41 meses | ₡4,125,247 |

Con ₡84,500 más: 12 meses antes que con ₡435,500 fijos, y 22 antes que sin plan. La diferencia en intereses contra ₡435,500 fijos es ₡1,497,357, unas **179 horas** de trabajo con el salario del ejemplo (₡1,450,000 ÷ 173 = ₡8,382 la hora). Con ₡1,000 más, {n} = 0: hace falta una frase para ese caso. En el ejemplo, los dos caminos (la más pequeña y la más cara primero) dan los mismos meses. En otros casos pueden diferir, y el paso 2 va **antes** de elegir el camino.

### (b) Crítica frase por frase de 6e9 A

| Frase de 6e9 A | Problema | Gravedad | Propuesta |
|---|---|---|---|
| «Tus deudas piden, entre todas, {mins} al mes.» | «Piden» se entiende, pero hace hablar a las deudas; un préstamo familiar no «pide». «Entre todas» está bien. No dice de dónde sale el número. | Baja | «Entre todas tus deudas, cada mes te toca pagar **{mins}**.» («te toca» sirve para banco, tienda o familia). Debajo, pequeño: «Son los pagos mínimos y cuotas que anotaste. ¿De dónde sale? ›» |
| «Eso ya está contado.» | Choca con «pago de contado» (H10). Tampoco dice dónde está contado. | **Alta** | «Eso ya va en tu plan.» |
| «¿Cuánto podés poner **además** de los mínimos?» | «Además» se entiende (palabra común). Los problemas son otros: (1) no dice «al mes» (quincena); (2) «mínimos» no sirve para préstamos (H11); (3) «poner» es vago (¿ahorrar, depositar?). | **Alta** | «¿Cuánto más podés pagar cada mes, además de esos {mins}?» Repetir el número en vez de la palabra técnica ancla la suma en algo que la persona acaba de leer. |
| Ayuda: «Lo que pongás además va a una sola deuda a la vez, y así terminás antes. Si ahora no podés, poné 0: está bien para empezar.» | Dos oraciones; GOV.UK pide una (H2). La parte de «una sola deuda» es necesaria (H9). | Media | «Esa plata va a una sola deuda a la vez, y así terminás antes. Si ahora no podés, poné 0.» (El «está bien para empezar» pasa al enlace de cero.) |
| Botón «Nada por ahora» | Ancla (H8): un botón del mismo peso que «Siguiente» invita a no sumar. «Por ahora» está bien: deja la puerta abierta. | Media | Enlace de texto, no botón: «Ahora no puedo pagar más». Escribe 0 y muestra «Está bien para empezar. Cuando podás, lo cambiás en Deudas.» |
| «Con eso terminás {n} meses antes.» | No dice antes que qué (H12). Con montos pequeños da 0. Depende del camino, que se elige después. | **Alta** | «Con eso terminás unos {n} meses antes que pagando {mins} al mes.» Con {n} = 0: «Con eso pagás menos intereses, aunque terminás casi en la misma fecha.» Con 0: «Pagando {mins} al mes, terminás en unos {m} meses.» Calcular con el camino que se va a recomendar en el paso 4 y repetir el dato en el paso 5 con el camino elegido. |
| «Terminás en {m} meses» (con 0) | Es verdad solo si la persona sigue pagando {mins} cuando una deuda queda en cero. Sin plan, serían 63 meses, no 53 (H12). | Media | Mismo texto de arriba (dice «pagando {mins} al mes»). El paso 4 ya explica que lo liberado pasa a la siguiente. |
| Aviso: «Ojo: así la deuda no baja, porque los intereses del mes son unos {interest}. Poné por lo menos {need} además.» | Bien. «Ojo» es tico. Falta la versión con pólizas (hoy existe `wz2_under_ins`). {need} tiene que ser el monto a sumar, no el total. | Baja | «Ojo: así tu deuda no baja, porque los intereses del mes son unos {interest}. Para que baje, sumá por lo menos {need}.» Y la versión «intereses y pólizas». |
| Paso 5: «Pagos mínimos de tus deudas {mins}» · «Lo que pusiste además {more}» · «Total al mes {budget}» | Buena idea (H4). «Pagos mínimos» otra vez deja fuera a los préstamos. Las filas por deuda dicen «mínimo ₡165,000» aunque sea un préstamo (`wz5_min`, `wz5_min_more`). | Media | «Lo que ya te toca (mínimos y cuotas)» · «Lo que sumaste» · «Total al mes». En la lista por deuda, «cuota ₡165,000» para préstamos. «Cambiar» en la fila «Lo que sumaste», que vuelve al paso 5. |
| Paso 3: «Te quedan {free} al mes para todo lo demás.» | «Todo lo demás» es vago: ¿incluye la comida? (lo básico ya la incluye) ¿y los gastos del año? | Media | «Después de lo básico, tus deudas y este ahorro, te quedan **{free}** al mes.» (Si hay gastos del año: «…este ahorro y lo del año…».) |
| «Cambiar mi pago»: «Tus mínimos este mes suman {mins}. ¿Cuánto podés poner además?», campo con `S.budget − mínimos`, «En total: {budget} al mes.» | Después de que una deuda queda en cero, el campo trae más de lo que la persona escribió (con el ejemplo, ₡140,000 y no ₡84,500). Parece error. Si lo baja, pierde lo que avanzaba. | **Alta** | Misma pregunta que el paso 2. Si hay deudas en cero, una línea más: «Incluye los {freed} que le pagabas a {name}, que ya está en cero. Si lo bajás, terminás más tarde.» ({freed} = suma de los mínimos de las deudas en cero; sale de datos que ya existen.) |
| Deuda en cero: «{name} ya está en cero. Sus {min} pasan a {next}. Seguís pagando lo mismo: {budget} al mes.» | «Sus {min}» da un número incompleto: a la siguiente pasa todo lo que recibía la deuda (₡140,000), no solo su mínimo (₡55,500). El paso 5 de hoy ya usa el pago completo (`fPay`). «Sus» es ambiguo (¿de quién?). | **Alta** | «{name} ya está en cero. Los {pay} que le pagabas ahora van a {next}. Seguís pagando lo mismo, {budget} al mes, y así terminás antes.» |

**¿«Además» se entiende?** Sí, es palabra de todos los días [P]. El riesgo no es la palabra: es que la gente lea rápido «¿Cuánto podés…?» y escriba lo que ya sabe, el total. Por eso el aviso de H7.
**¿«Piden» se entiende?** Sí, pero «te toca pagar» es más de la calle y sirve para cualquier deuda [P].
**¿«Mínimos» se entiende con solo préstamos?** No [V para la app: nunca se la preguntó con esa palabra; P para la persona]. Usar el número y «mínimos y cuotas».

### (c) Diez personas simuladas [S]

No son personas reales ni datos de encuestas. Los ingresos son ilustrativos. Sirven para encontrar dónde mirar en la prueba real, no para decidir.

Cada persona lee en voz alta el paso 2 de 6e9 A y contesta «¿Qué tenés que escribir aquí?»; en el paso 5, «¿Qué quiere decir este número?» (₡520,000 o el suyo).

| # | Persona (simulada) | Deudas | Cobra | Paso 2: qué escribe | Paso 5 / después | ¿Se confunde? Palabra |
|---|---|---|---|---|---|---|
| 1 | Ana, 34, secretaria, ₡1,450,000 al mes (el ejemplo) | Tarjeta BAC + 2 préstamos; mínimos ₡435,500 | Mes | ₡84,500 ✓ | ₡520,000 = «lo que pago al mes a deudas» ✓. Cuando la BAC queda en cero, abre «Cambiar mi pago» y ve ₡140,000: «yo puse 84,500» | **Sí**, el número prellenado de «Cambiar mi pago» |
| 2 | Doña Marta, 58, costurera | Cooperativa + electrodoméstico a cuotas (solo préstamos) | Quincena | «¿Mínimos? Yo pago cuotas.» Escribe ₡10,000 (lo que le sobra en una quincena) | Cree que el total es por quincena | **Sí**, «mínimos» y falta «al mes» |
| 3 | Don Carlos, 63, taxista | Tarjeta (a veces la paga de contado) + préstamo del carro | Diario / semana | Lee «ya está contado» como «ya está pagado de contado» y duda si tiene que escribir algo | ✓ | **Sí**, «contado» |
| 4 | Kevin, 23, repartidor, ingreso variable | 1 tarjeta | Semana | No sabe cuánto puede; toca «Nada por ahora» sin pensar | ✓ entiende el total | No se confunde; **ancla** del botón |
| 5 | Josué, 29, construcción | Microcrédito + préstamo de su hermano; cuotas ₡95,000 | Quincena | Escribe ₡150,000: lo que paga en total por mes. Leyó «¿Cuánto podés…?» y no vio «además» | Paso 5 dice ₡245,000 de total: «eso no es» | **Sí**, «además» (escribió el total) |
| 6 | Sofía, 41, maestra | 3 tarjetas | Mes | ₡60,000 ✓ | ✓. Cuando la primera queda en cero, lee «Sus ₡25,000 pasan a…», pero ella le pagaba ₡85,000 | **Sí**, «Sus {min}» |
| 7 | Luis, 51, guarda, lee despacio | Préstamo personal + tarjeta | Quincena | ₡20,000 ✓ (entendió «al mes» por el título de arriba) | Lee «terminás 8 meses antes»: «¿antes de qué?» | **Sí**, «antes» |
| 8 | Karla, 30, enfermera | 2 tarjetas + préstamo | Mes | ₡300,000 ✓ | ✓. Pregunta si «terminás» es todo o la primera; lo resuelve sola | No |
| 9 | Mario, 47, mecánico | «Todas mis deudas» con un mínimo adivinado bajo | Semana | Ve el aviso de intereses, suma lo que le dice ✓ | ✓ | No |
| 10 | Yendry, 22, cajera | Celular a cuotas + tarjeta pequeña | Quincena | ₡15,000 ✓ | En el paso 3 lee «para todo lo demás»: «¿y la comida sale de ahí?» | **Sí**, «todo lo demás» |

**Conteo con 6e9 A tal como está:** 7 de 10 se confunden en algún punto (4 en el paso 2 mismo: Marta, Carlos, Josué, Luis). Palabras: «mínimos» 1 (2 con Josué, que también tiene solo préstamos), falta «al mes» 1, «contado» 1, «además» (escribe el total) 1, «antes» 1, «Sus {min}» 1, número de «Cambiar mi pago» 1, «todo lo demás» 1. Una persona más (Kevin) no se confunde pero cae en el ancla del botón.

**Con los textos de la sección (d):** Carlos, Luis, Sofía y Ana se resuelven con el texto. Josué lo atrapa el aviso de total. Marta mejora («mínimos y cuotas», «cada mes», «si te pagan por quincena, sumá las dos»), pero sigue en riesgo hasta que exista la quincena. Yendry mejora con el paso 3 más explícito. Quedan 1–2 de 10 en riesgo [S].

### (d) Textos finales propuestos (ES / EN), sin «extra»

Paso 2:

| Clave (sugerida) | ES | EN |
|---|---|---|
| `wz2_eb` | Paso 2 de 4 · Tu pago al mes | Step 2 of 4 · Your monthly payment |
| `wz2_fact` | Entre todas tus deudas, cada mes te toca pagar **{mins}**. Eso ya va en tu plan. | All together, your debts take **{mins}** each month. That is already in your plan. |
| `wz2_fact_one` (una deuda) | Cada mes te toca pagar **{mins}** a esta deuda. Eso ya va en tu plan. | Each month this debt takes **{mins}**. That is already in your plan. |
| `wz2_fact_src` | Son los pagos mínimos y cuotas que anotaste. ¿De dónde sale? › | These are the minimum payments and loan payments you entered. Where does it come from? › |
| `wz2_h` | ¿Cuánto más podés pagar cada mes, además de esos {mins}? | How much more can you pay each month, on top of that {mins}? |
| `wz2_hint` | Esa plata va a una sola deuda a la vez, y así terminás antes. Si ahora no podés, poné 0 | That money goes to one debt at a time, so you finish sooner. If you can’t right now, enter 0 |
| `wz2_hint_half` (si algún día se sabe que cobra por quincena) | Si te pagan por quincena, sumá lo de las dos | If you are paid twice a month, add up both |
| `wz2_zero_link` | Ahora no puedo pagar más | I can’t pay more right now |
| `wz2_zero_ok` | Está bien para empezar. Cuando podás, lo cambiás en Deudas. | That is fine to start. When you can, change it in Debts. |
| `wz2_sooner` (plural) | Con eso terminás unos **{n} meses** antes que pagando {mins} al mes. | With that you finish about **{n} months** sooner than paying {mins} a month. |
| `wz2_sooner_one` | Con eso terminás más o menos **1 mes** antes que pagando {mins} al mes. | With that you finish about **1 month** sooner than paying {mins} a month. |
| `wz2_sooner_zero` ({n} = 0) | Con eso pagás menos intereses, aunque terminás casi en la misma fecha. | With that you pay less interest, though you finish at about the same time. |
| `wz2_base` (con 0) | Pagando {mins} al mes, terminás en unos {m}. | Paying {mins} a month, you finish in about {m}. |
| `wz2_total_check` (lo escrito ≥ {mins}) | Ojo: esto se suma a los {mins}. Con lo que escribiste, pagarías **{sum}** al mes en total. Si querías poner el total, escribí solo la diferencia. | Note: this is added to the {mins}. With what you entered, you would pay **{sum}** a month in total. If you meant the total, enter only the difference. |
| `wz2_under` | Ojo: así tu deuda no baja, porque los intereses del mes son unos {interest}. Para que baje, sumá por lo menos {need}. | Note: this way your debt does not go down, because this month’s interest is about {interest}. For it to go down, add at least {need}. |
| `wz2_under_ins` | Ojo: así tu deuda no baja, porque los intereses y las pólizas del mes son unos {interest}. Para que baje, sumá por lo menos {need}. | Note: this way your debt does not go down, because this month’s interest and insurance are about {interest}. For it to go down, add at least {need}. |

Paso 3 y paso 5:

| Clave | ES | EN |
|---|---|---|
| `wz3_free` | Después de lo básico, tus deudas y este ahorro, te quedan **{free}** al mes. | After the basics, your debts and this saving, you have **{free}** left each month. |
| `wz3_free_y` (con gastos del año) | Después de lo básico, tus deudas, este ahorro y lo del año, te quedan **{free}** al mes. | After the basics, your debts, this saving and the yearly costs, you have **{free}** left each month. |
| `wz5_row_mins` | Lo que ya te toca (mínimos y cuotas) | What you already owe each month (minimums and loan payments) |
| `wz5_row_more` | Lo que sumaste | What you added |
| `wz5_row_total` | Total al mes | Total each month |
| `wz5_sooner` | Con esto terminás unos {n} meses antes que pagando {mins} al mes. | With this you finish about {n} months sooner than paying {mins} a month. |
| `wz5_loan` (fila de préstamo) | cuota | loan payment |
| `wz5_loan_more` | cuota {min} + {more} | loan payment {min} + {more} |

Deudas:

| Clave | ES | EN |
|---|---|---|
| `sh_budget_h` | Cuánto pago al mes | How much I pay each month |
| `sh_budget_sub` | Entre todas tus deudas, este mes te toca pagar {mins}. ¿Cuánto más podés pagar cada mes? | All together, your debts take {mins} this month. How much more can you pay each month? |
| `sh_budget_total` | En total: **{budget}** al mes. | In total: **{budget}** a month. |
| `sh_budget_freed` | Incluye los {freed} que le pagabas a {name}, que ya está en cero. Si lo bajás, terminás más tarde. | This includes the {freed} you used to pay {name}, which is now at zero. If you lower it, you finish later. |
| `sh_budget_freed_n` (varias en cero) | Incluye los {freed} que les pagabas a {n} deudas que ya están en cero. Si lo bajás, terminás más tarde. | This includes the {freed} you used to pay {n} debts that are now at zero. If you lower it, you finish later. |
| `plan_zero_roll` | {name} ya está en cero. Los {pay} que le pagabas ahora van a {next}. Seguís pagando lo mismo, {budget} al mes, y así terminás antes. | {name} is now at zero. The {pay} you paid it now goes to {next}. You keep paying the same, {budget} a month, so you finish sooner. |

Notas de redacción:
- La palabra «extra» no aparece. «Más» aparece solo en «cuánto más podés pagar», que es lo que la gente pidió. Evité «de más» (en Costa Rica «pagar de más» es pagar por error de más).
- Todas las frases van con `{variables}`, sin armar pedazos (regla 7). Singular y plural de meses con claves `_one` (ya existe el patrón).
- Pregunta en el título + ayuda de una frase sin punto final (GOV.UK). El dato de arriba es una afirmación, no pregunta.

**Casos borde**

| Caso | Qué pasa |
|---|---|
| Todas las deudas en cero | El paso no se muestra (ya existe `wz_nothing`). |
| Una sola deuda | `wz2_fact_one`. |
| Solo tarjetas | Se puede decir «pagos mínimos» en vez de «mínimos y cuotas» (dos variantes de `wz2_fact_src` y `wz5_row_mins`). Solo préstamos: «cuotas». Mixto: «mínimos y cuotas». Son 3 claves más, pero evitan la palabra que no conocen. |
| Campo vacío | «Siguiente» toma 0 y avanza (como el enlace). No es error: GOV.UK pide no bloquear respuestas válidas. |
| Escribe ≥ {mins} | Aviso `wz2_total_check`, sin rojo; deja seguir. |
| {n} = 0 | `wz2_sooner_zero`. |
| {n} = 1 | `wz2_sooner_one`. |
| El pago no cubre intereses | `wz2_under` / `_ins`; «Siguiente» sigue activo; el paso 4 ya dice `wz_plan_bad`. |
| Lo que suma deja el mes sin alcanzar | Lo dice el paso 3 (como propone el spec). |
| El camino elegido en el paso 4 cambia los meses | El paso 5 repite `wz5_sooner` con el camino elegido. El paso 2 dice «unos». |
| Deudas en cero después, en «Cambiar mi pago» | `sh_budget_freed` o `_n`. |
| Ingresa con coma decimal o con «₡» | Ya se acepta (v7.26); no mostrar error (GOV.UK Text input). |
| Teclado | `inputmode="numeric"` (GOV.UK Text input). |

## Recomendación

1. **Aprobar 6e9 A con cambios de texto, no de estructura.** La estructura (dato, una pregunta, una línea de resultado, la cuenta en el paso 5) está bien apoyada (H1, H4, H5).
2. **Cambiar cinco frases antes de construir:** «ya está contado» → «ya va en tu plan»; la pregunta con «cada mes» y el número en vez de «mínimos»; «terminás {n} meses antes que pagando {mins} al mes»; la frase de deuda en cero con el pago completo ({pay}), no con el mínimo; y la línea de «Cambiar mi pago» que explica por qué el número creció.
3. **Agregar el aviso suave de total** (`wz2_total_check`). Es barato y atrapa el error más probable: escribir el total por costumbre (así estaba la app hasta hoy).
4. **«Nada por ahora» como enlace, no botón.** 0 sigue a un toque, sin culpa, pero sin el peso visual de una opción principal (H8).
5. **«Mínimos y cuotas»** en todas las frases de este paso, o la variante por tipo de deuda. Esto también cierra la duda de 6e7 D.
6. **No prometer que esto baja deudas.** Arregla que se entienda. Los estudios de ancla muestran que cambiar la elección en pantalla no siempre cambia lo que se paga (w31926).
7. Costo extra sobre las 5–7 h del spec: ~1–1,5 h (aviso de total, variantes por tipo, línea de «Cambiar mi pago», caso {n} = 0) [P].

## Qué medir con 5 personas reales

Mezcla: al menos 1 con solo préstamos, 1 que cobre por quincena, 1 con 2 o más tarjetas, 1 de más de 55 años. En su teléfono o uno prestado, con sus deudas reales o con el ejemplo si no quieren.

| Pregunta / tarea | Dónde | Éxito | Si falla |
|---|---|---|---|
| «Leé esto en voz alta. ¿Qué tenés que escribir aquí?» | Paso 2 | Dice «lo que puedo pagar además de lo que ya pago», con sus palabras. 5 de 5. | Si 1 escribe el total: ver si el aviso lo atrapó. Si 2 o más: cambiar la pregunta antes de seguir (regla que ya pone el spec). |
| «Ese número de arriba, ¿qué es?» | Paso 2, `{mins}` | Lo relaciona con lo que anotó (mínimos o cuotas). | Mostrar el «¿De dónde sale?» abierto por defecto. |
| «¿Qué quiere decir “{n} meses antes”?» | Paso 2 | Dice «termino antes que si pago solo eso». | Probar la versión en horas: «y pagás unas {h} horas menos de intereses». |
| «¿Qué quiere decir este número?» (Total al mes) | Paso 5 | «Lo que pago cada mes a todas mis deudas.» Nadie dice «lo que me sobra». | Si alguien lo lee como plata que le sobra: la confusión de «extra» sigue; revisar etiquetas. |
| Con el ejemplo, después de que la BAC queda en cero (cargar escenario): «Abrí “Cambiar mi pago”. ¿Por qué dice ₡140,000?» | Deudas | Lo explica con la línea nueva. | Considerar preguntar el total en «Cambiar mi pago». |
| Cronometrar | Paso 2 | Menos de 30 s de lectura y respuesta [P, umbral a definir]. | — |
| Contar | Paso 2 | Cuántos tocan «Ahora no puedo pagar más». | Si 3 de 5 lo tocan sin leer la pregunta: el enlace pesa demasiado. |

Anotar las palabras exactas que usan (¿dicen «cuota», «mínimo», «lo que pago»?). Eso decide las etiquetas finales.

## Riesgos

- **El total de siempre.** Quien ya usó la app pensando en total va a escribir total. El aviso lo atrapa, pero solo si el total es ≥ {mins}. Si alguien tiene mínimos altos y escribe un total parcial (ej. mínimos ₡435,500 y escribe ₡400,000 «porque es lo que puedo»), no hay aviso: el plan le queda con ₡835,500 al mes. Mitigación: el paso 3 mostrará que no alcanza. [P]
- **Quincena.** Sin soporte de quincena, «cada mes» ayuda pero no alcanza para quien piensa por quincena. [P]
- **Mínimos que cambian.** El motor usa mínimos fijos. En la tarjeta real, el mínimo del BCR se calcula con amortización del plazo más intereses, así que baja con el saldo [V, contrato BCR]. «Te toca pagar {mins}» puede no coincidir con el estado de cuenta del próximo mes. Fuera de este frente, pero la frase lo hace más visible.
- **«Terminás {n} meses antes» según el camino.** Si el paso 4 cambia de camino, el número del paso 2 puede no coincidir con el del paso 5. Se mitiga con «unos» y repitiéndolo en el paso 5.
- **Ancla hacia abajo.** Mostrar {mins} grande puede hacer que la gente sume poco (H8). No hay forma de preguntar «cuánto más» sin mostrarlo. Se acepta, y se mide.
- **La simulación no es evidencia.** Las 10 personas son mías; pueden reflejar lo que ya creía encontrar.

## Preguntas abiertas

1. ¿«Te toca pagar» o «piden»? ¿«Mínimos y cuotas» siempre, o variante por tipo de deuda (3 claves más)? Decide Wilmer; probar con 5.
2. ¿El enlace «Ahora no puedo pagar más» o el botón «Nada por ahora»? La evidencia apunta al enlace; decide Wilmer.
3. ¿La línea en vivo dice meses o también horas («unas 179 horas menos de intereses»)? Las horas son la unidad de la app, pero son dos números. Probar.
4. ¿Con qué camino se calcula {n} en el paso 2, si el paso 4 todavía no se eligió? Propongo el que se va a recomendar.
5. ¿«Cambiar mi pago» pregunta lo que se suma (como el paso 2) o el total (para quien ya tiene el plan andando)? Propongo lo que se suma con la línea de lo liberado; si en la prueba falla, total.
6. ¿El umbral del aviso de total es «≥ {mins}» o algo más fino (ej. > lo que queda libre)? El más simple primero.
7. [N] No encontré ningún estudio que compare preguntar el total contra preguntar «cuánto más» en pagos de deudas. Es la pregunta central y solo la contesta la prueba con personas.

## Fuentes evaluadas una por una

| # | Fuente | Qué es / quién | ¿La abrí? | Sesgo posible | Qué aporta |
|---|---|---|---|---|---|
| 1 | GOV.UK Design System, «Question pages» (fuente en GitHub `alphagov/govuk-design-system`, `src/patterns/question-pages/index.md`) | Guía oficial del Government Digital Service (Reino Unido) | Sí (el sitio está bloqueado; leí el archivo fuente en GitHub) | Trámites públicos, no finanzas; su investigación de respaldo casi no se publica | Una pregunta por página; ayuda de una frase; dejar responder «no sé»; no usar deslizadores |
| 2 | GOV.UK Design System, «Check answers» (GitHub) | Igual | Sí | Igual | La revisión al final sube la confianza y baja errores; «Cambiar» por fila |
| 3 | GOV.UK Design System, «Text input» (GitHub) | Igual | Sí | Igual | `inputmode="numeric"`, prefijo de moneda fuera del campo, no placeholders, aceptar símbolos escritos sin error |
| 4 | GOV.UK Service Manual, «Form structure» (versión archivada en GitHub `alphagov/government-service-design-manual`) | Manual de servicio de GDS, versión vieja | Sí | Archivada; la versión actual puede decir distinto (no la pude abrir) | «One thing per page» sirve para confianza alta y baja; solo juntar con evidencia |
| 5 | NN/g, «12 Design Recommendations for Calculator and Quiz Tools» (Kohler, 2024) | Nielsen Norman Group, consultora de UX | Sí | Vende cursos; estudios cualitativos sin números publicados | La gente prefiere resultados que cambian en vivo; explicar datos; ancla de qué es razonable; defaults engañosos |
| 6 | NN/g, «4 Principles to Reduce Cognitive Load in Forms» (Wang, 2025) | Igual | Sí | Igual | Estructura, claridad, revelar de a poco |
| 7 | NN/g, «Wizards» (Budiu, 2017) | Igual | Sí | Igual | Asistentes para novatos; riesgo de no ver datos de pasos anteriores |
| 8 | Baymard, «Validations vs Warnings» | Instituto de investigación de e-commerce | No (bloqueado); resumen del buscador | Comercio en línea, no finanzas | Avisos que dejan seguir para respuestas raras |
| 9 | Stewart 2009, «The Cost of Anchoring on Credit-Card Minimum Repayments», Psychological Science 20:39–41 | Artículo con revisión de pares (Warwick) | No (PDF bloqueado); resumen del buscador | Experimento hipotético, Reino Unido | Mostrar el mínimo baja los pagos |
| 10 | Navarro-Martinez y otros 2011, JMR 48 | Artículo con revisión de pares | No; resumen | Laboratorio | El mínimo como ancla; subir el mínimo sube los pagos |
| 11 | Keys y Wang, NBER WP 22742 (2016), publicado en JFE 2019 | Datos de 1/4 del mercado de tarjetas de EE. UU. (Wang trabajaba en la CFPB) | Sí (resumen oficial de NBER) | EE. UU.; tarjetas, no préstamos | 29 % paga cerca del mínimo; 9–20 % por ancla; aviso de «3 años» adoptado por < 1 % |
| 12 | Guttman-Kenney, Adams, Hunt, Laibson, Stewart y Leary, NBER WP 31926 (2023), AEJ: Economic Policy 17(4), 2025 | Experimento de campo con la FCA (regulador del Reino Unido) | Sí (PDF de NBER, leí introducción y sección II) | Autores de la FCA y académicos; resultado nulo publicado (baja sesgo de publicación) | Quitar la opción visible del mínimo: 36,9 % → 9,6 %; la deuda no bajó a 7 meses |
| 13 | Guttman-Kenney, Leary y Stewart 2023, «Weighing Anchor on Credit Card Debt» (arXiv 2305.11375) | Documento de trabajo | Sí (resumen en RePEc) | Hipotético | Quitar el mínimo sube los pagos; el total funciona como meta |
| 14 | Hendy, Slonim y Atalay 2021, J. Behavioral and Experimental Finance 30 | Experimento en línea | Sí (resumen en RePEc) | Muestra en línea | Consejo y anclas altas suben pagos |
| 15 | Hirshman y Sussman 2022, Journal of Marketing | Cuatro experimentos | No; resumen | Laboratorio | Los mínimos hacen repartir entre tarjetas (sale caro) |
| 16 | Banco de Costa Rica, contrato de tarjeta de crédito (PDF) | Contrato oficial de un banco tico | Sí | Documento legal del banco | «Pago de contado» y «pago mínimo» son los términos del estado de cuenta; cómo se calcula el mínimo |
| 17 | BAC Credomatic, centro de ayuda «Conceptos estado de cuenta» | Banco tico | No (bloqueado); resumen | Del banco | Mismos términos |
| 18 | CFPB, «Your Money, Your Goals», debt log | Regulador de EE. UU. | No (bloqueado); resumen | — | No lo usé para ninguna conclusión |
| 19 | Homecoming: `docs/HOMECOMING-v7-SPEC.md` (6e9 A, 6e7), `app/index.html` (textos y `fPay`), `pruebas/mathcheck.py` | Propios | Sí; corrí el motor independiente con el ejemplo | — | Mínimos ₡435,500; 53 / 41 / 63 meses; ₡140,000 que pasan a la siguiente; «Cuota del mes» en el paso 1 |

## Cómo llegué aquí

- **Supuse** que la queja real («sigue siendo confuso») es sobre el paso 2 de hoy (total + tres filas en vivo), y que 6e9 A es la respuesta a esa queja. No vi las grabaciones de esas personas.
- **Pesé más** lo que pude verificar: los textos reales de la app, el contrato del BCR y los números del motor. Ahí salieron los problemas más concretos («contado», «Sus {min}», «Cambiar mi pago»). Las guías de GOV.UK y NN/g apoyan la estructura, pero son de otros contextos.
- **Dudas:** la simulación de 10 personas la hice yo; puede estar sesgada hacia los problemas que ya había encontrado leyendo. Los estudios de ancla son de tarjetas en EE. UU. y Reino Unido, con gente que decide un pago real, no un plan. No encontré ningún estudio que compare «total» contra «cuánto más» (lo marqué [N]).
- **Sesgos posibles:** ganas de mejorar la propuesta (tiendo a encontrarle problemas a lo que reviso); preferencia por textos más largos y precisos, que choca con «la simpleza es el secreto». Por eso cada cambio que propongo suma pocas palabras, y la prueba con 5 personas decide.
