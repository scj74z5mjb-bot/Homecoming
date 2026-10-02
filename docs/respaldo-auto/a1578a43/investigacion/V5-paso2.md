# V5 — Escéptico del frente 5 (paso 2 nuevo)

2026-09-28 · Reviso R5-paso2.md contra fuentes y el código. Prioridad: lo que 6e9 A usa o cambia, y lo marcado [V] que decide algo.

Aviso de entrada: la sección 6e9 A del spec **no cita ninguna fuente externa**. Todo lo externo de R5 es apoyo indirecto (trámites públicos, tarjetas en EE. UU. y Reino Unido). Lo que decide de verdad son los textos de la app, el motor y el vocabulario tico.

## Confirmadas (abrí la fuente o corrí el cálculo)

| Afirmación de R5 | Evidencia |
|---|---|
| Motor con el ejemplo: 53 meses / ₡5,622,604 con ₡435,500; 52 con ₡440,000; 41 / ₡4,125,247 con ₡520,000; +₡1,000 da 0 meses menos; bola de nieve = avalancha en el ejemplo | Corrí `sim()` de `pruebas/mathcheck.py` con los datos de `sample()` (index.html línea 1057). Mismos números. |
| «Sin plan» (mínimos fijos, sin pasar lo liberado): 63 meses, ₡6,465,262 | Recalculado aparte: d1 14, d2 59, d3 63 meses; intereses ₡6,465,262. Ojo: supone mínimos fijos; el mínimo real de tarjeta baja con el saldo (contrato BCR), así que «sin plan» sería aún más largo en la tarjeta. |
| ₡1,497,357 de diferencia ≈ 179 horas | 5,622,604 − 4,125,247 = 1,497,357; ÷ (1,450,000/173) = 178,6. |
| A la siguiente deuda pasan ₡140,000, no ₡55,500 | Asignación del mes 1 con ₡520,000: BAC 140,000. El paso 5 de hoy (`wz5_first`) ya usa `fPay` = `planPay()`, el pago completo. |
| «Cambiar mi pago» con el campo `S.budget − mínimos` traería ₡140,000 después de la BAC | 520,000 − (165,000 + 215,000) = 140,000. Lo dice el propio spec. |
| Paso 1 pregunta «Pago mínimo del mes» a tarjetas y «Cuota del mes» a préstamos | `wz_min_card_l`, `wz_min_loan_l` en index.html. Y `wz5_min` dice «mínimo» también a préstamos. |
| BCR: «pago de contado» y «pago mínimo» son los dos modos de pago | Contrato BCR (CSB-TJT-CON-886-12_V7), cláusula 16 «Condiciones de pago», abierto. También el Folleto explicativo de tarjetas del BCR: «dos tipos de pago: pago de contado y pago mínimo». Matiz: el pago de contado es lo adeudado a la fecha de corte, no «toda la deuda». |
| NBER w31926: survey N = 7,938, +12 puntos; campo N = 40,708; Autopay mínimo 36,9 % → 9,6 %; deuda sin cambio a 7 ciclos; más pagos atrasados | PDF de NBER abierto (intro). Publicado en AEJ: Economic Policy 17(4):72–105, nov. 2025 (AEA, visto en buscador). |
| Keys y Wang: 29 %, 9–20 % por ancla, < 1 % adoptó el pago sugerido de la CARD Act | Resumen oficial NBER w22742 abierto. JFE (en línea 2018, vol. 2019). |
| GOV.UK: dejar responder «no sé»; ayuda de una frase corta sin punto final ni enlaces; revisar respuestas sube confianza y baja errores; «Cambiar» por fila; `inputmode="numeric"`; no dar error por símbolo de moneda | Fuentes `.md` de alphagov/govuk-design-system en GitHub, abiertas. |
| NN/g Kohler (19-04-2024): gusta el resultado calculado en vivo; ancla de qué es razonable; defaults engañosos | Página abierta. |
| NN/g Budiu (25-06-2017): wizards para novatos; cuesta comparar con pasos anteriores | Página abierta. |
| Hirshman y Sussman (J. of Marketing, 2022; en línea dic. 2021): los mínimos hacen repartir entre tarjetas | Resumen de SAGE/AMA en buscador. Matiz: en Homecoming la app reparte sola; la frase «una sola deuda a la vez» explica, no evita una decisión del usuario. |
| Hendy, Slonim y Atalay 2021, JBEF 30 | RePEc/ScienceDirect en buscador: consejo y anclas suben pagos; con incentivos, aprox. el doble. |
| El campo del paso 2 ya usa `inputmode="numeric"`; `mins()` ya usa `dueMin` (lo que se puede cobrar) | index.html (`wBudget`, línea 1127). |

## Refutadas o bajadas

1. **«Un botón del mismo peso que «Siguiente» invita a no sumar» (tabla b, H8).** El spec dice «un botón **pequeño** «Nada por ahora»». R5 critica algo que el spec no propone.
2. **«Enlace, no botón» como recomendación con evidencia (H8, recomendación 4).** w31926 no apoya esto: quitar la opción del mínimo cambió la elección en pantalla pero **no la deuda**, bajó la inscripción y subió los pagos atrasados. Lo más cercano que dice la evidencia es que esconder el cero no cambia lo que se paga y puede empujar a poner un monto simbólico. Queda como preferencia de diseño [P], a probar; no como hallazgo.
3. **«7 de 10 personas se confunden» (resumen, línea 2) y «quedan 1–2 de 10» con los textos nuevos.** Son personas inventadas por el mismo agente. Un conteo así no debe aparecer en el resumen ni llegar al spec o a Wilmer como dato.
4. **«Quien cobra por quincena va a escribir lo de una quincena» (resumen 5).** Sin evidencia; tampoco hay dato de cuántos cobran por quincena en Costa Rica (el spec lo admite). Agregar «cada mes» es barato y sensato, pero la afirmación no está probada.
5. **«Si lo baja, pierde lo que avanzaba» (Cambiar mi pago).** Falso como está dicho: bajar el pago no borra pagos hechos ni saldo bajado; solo termina más tarde. El texto propuesto por R5 (`sh_budget_freed`) ya lo dice bien.
6. **«"Eso ya está contado" se va a leer como "pagado de contado"» como hallazgo.** Lo verificado es solo que los bancos usan «pago de contado». Que la frase confunda es una hipótesis (Don Carlos es simulado). Cambiar la frase igual conviene porque es barato; pero la gravedad «Alta» no está demostrada.
7. **«BAC usa los mismos dos términos» [R].** No pude abrir el folleto de BAC (el proxy no respondió; tampoco Promerica ni Cathay). Queda sin verificar; el BCR sí está verificado.
8. **Baymard «Validations vs Warnings» [R] y Stewart 2009 [R].** No pude abrirlos (bloqueados). Siguen sin verificar. Stewart 2009 existe y su hallazgo es conocido, pero no leí el texto.
9. **«Costo extra ~1–1,5 h».** Estimación sin base; no citar como dato.

## Fuera de las restricciones (o en el borde)

- `wz2_hint_half` («si te pagan por quincena, sumá lo de las dos») depende de `payFreq`, que no existe y el spec deja la quincena fuera de la beta. No se puede mostrar condicional; si se muestra siempre, es texto de más para quien cobra por mes.
- «¿De dónde sale? ›» desplegable más aviso de total más línea en vivo más enlace de cero: en una pantalla de «una pregunta» son cuatro piezas además del campo. Choca con la simpleza. Si se prueba, empezar sin el desplegable.
- Tres variantes por tipo de deuda (solo tarjetas / solo préstamos / mixto): más claves y más ramas de prueba. Una sola frase «mínimos y cuotas» cumple y es más simple.
- Ninguna recomendación de R5 rompe lo duro (localStorage, un solo archivo, sin servidor, iOS).

## Lo que faltó

- Buscar términos en más bancos ticos (BAC, Popular, BN, cooperativas): solo hay BCR verificado. En Costa Rica las tarjetas también tienen «cuotas» (tasa cero, extrafinanciamiento), así que «cuota» no es exclusiva de préstamos.
- Literatura cercana no mencionada: Adams y otros 2022 (Economica, «Do nudges reduce borrowing…», FCA); Salisbury 2014 (avisos de mínimo, JPPM); un experimento de 2024 sobre simplificar el estado de cuenta y defaults (J. Behavioral and Experimental Economics 110); uno de 2026 «Improving credit card repayments, one nudge at a time». Solo vistos en buscador, no abiertos.
- El diseño nuevo quita la validación `wz2_err_min` (hoy bloquea un total menor a los mínimos). Con «además» ya no hace falta (el total nunca es menor), pero el spec no lo dice ni dice qué pasa con la prueba de `wiztest.py` que la cubre.
- Nadie revisó cómo se ve la línea en vivo cuando el paso 4 cambia de camino y el número del paso 2 ya no coincide: R5 lo nombra como riesgo, pero el ejemplo da igual en los dos caminos, así que no se probó un caso donde difieran.
- El riesgo más probable, escribir un total parcial menor a los mínimos (ej. ₡400,000 con mínimos de ₡435,500) queda sin aviso; el plan pasa a ₡835,500. R5 lo nombra; nadie propone qué frase lo atrapa en el paso 2.

## Correcciones concretas al spec 6e9 A

1. «Tus deudas piden, entre todas, **{mins}** al mes. Eso ya está contado.» → «Entre todas tus deudas, cada mes te toca pagar **{mins}**. Eso ya va en tu plan.» (el BCR usa «pago de contado» para el pago total del corte; cambio barato).
2. «¿Cuánto podés poner **además** de los mínimos?» → «¿Cuánto más podés pagar cada mes, además de esos {mins}?» (el paso 1 dice «Cuota del mes» a préstamos; falta «al mes»).
3. «Con eso terminás {n} meses antes.» → «Con eso terminás unos {n} meses antes que pagando {mins} al mes.», y agregar el caso {n} = 0 (con el ejemplo, ₡1,000 más da 0 meses): «Con eso pagás menos intereses, aunque terminás casi en la misma fecha.» Definir que {n} se compara contra `S.budget = mínimos` con lo liberado pasando a la siguiente (53 meses en el ejemplo), no contra «sin plan» (63).
4. «{name} ya está en cero. Sus {min} pasan a {next}.» → «{name} ya está en cero. Los {pay} que le pagabas ahora van a {next}.», con {pay} = `planPay()` como en `wz5_first` (₡140,000 en el ejemplo, no ₡55,500).
5. «Cambiar mi pago»: agregar después de la pregunta, solo si hay deudas en cero: «Incluye los {freed} que le pagabas a {name}, que ya está en cero. Si lo bajás, terminás más tarde.»
6. Paso 5: «Pagos mínimos de tus deudas {mins}» → «Mínimos y cuotas {mins}»; y en la lista por deuda, «cuota» en vez de «mínimo» para préstamos (`wz5_min`, `wz5_min_more`).
7. «un botón pequeño «Nada por ahora»»: mantener pequeño; no afirmar que un enlace sea mejor: medir en la prueba de 5 cuántos lo tocan sin leer.
8. Casos borde: agregar «la validación de hoy (`wz2_err_min`) desaparece: con "además" el total nunca queda bajo los mínimos».

## Fuentes que abrí

| Fuente | Quién | Abierta | Sesgo |
|---|---|---|---|
| Contrato de tarjeta BCR, cl. 16 | Banco de Costa Rica | Sí (PDF) | Documento legal del banco |
| Folleto explicativo de tarjetas BCR | BCR | Sí (PDF) | Del banco |
| NBER w31926 (PDF) y ficha AEA | Guttman-Kenney y otros; FCA | Sí / buscador | Autores de la FCA; resultado nulo publicado |
| NBER w22742 | Keys y Wang | Sí (resumen) | EE. UU., tarjetas |
| GOV.UK Design System (GitHub) | Government Digital Service | Sí | Trámites públicos |
| NN/g Kohler 2024, Budiu 2017 | Nielsen Norman Group | Sí | Consultora; cualitativo |
| Hirshman y Sussman 2022; Hendy y otros 2021 | Revistas con revisión | Solo buscador | Laboratorio / en línea |
| Baymard; Stewart 2009; folletos BAC, Promerica, Cathay | — | No (bloqueados / sin respuesta) | — |
| `app/index.html`, `pruebas/mathcheck.py` | Homecoming | Sí; corrí el motor | — |

## Cómo llegué aquí
- Supuse que lo que más pesa para Wilmer son los textos y los números del ejemplo; por eso corrí el motor y leí el código antes que los estudios.
- Pesé más lo verificable (motor, contrato BCR, textos de la app) y bajé todo lo que salía de la simulación de 10 personas.
- Dudas: no pude abrir BAC ni Baymard; «contado» como confusión real es hipótesis.
- Sesgo: como escéptico tiendo a refutar; algunas «refutadas» (quincena, contado) son en realidad «sin evidencia», no falsas.
