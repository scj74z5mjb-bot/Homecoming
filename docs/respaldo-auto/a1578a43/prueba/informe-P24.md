# Informe P24: Esteban (versión D primero, después A)

**Persona:** Esteban, 39 años. Ingeniero industrial en manufactura de dispositivos médicos, zona franca de Cartago. Gana unos ₡2,000,000. Debe un préstamo personal de ₡6,000,000 de la remodelación. Piensa en procesos y quiere pasos claros.

Ojo: el prototipo trae datos fijos de ejemplo (salario ₡1,450,000, deuda ₡16,220,000, Tarjeta BAC, Préstamo Popular, Carro), no los de Esteban. Contestó con lo que la app mostraba.

Capturas: `p24-D-00` a `p24-D-16`, `p24-A-00` a `p24-A-12`.

---

## Versión D («Tu mes»)

| Tarea | ¿Logró? | Toques | Dónde buscó primero |
|---|---|---|---|
| T1 Plata hasta que te paguen | sí | 0 para el número y 1 para verificar | Hoy, tarjeta «Hasta que te paguen» |
| T2 Comida +₡20,000 | sí | 3 (Comida, escribir, Listo) | la hoja «Ver de dónde sale», que ya tenía abierta |
| T3 A deudas este mes | sí | 1, perdido | la misma hoja, fila «Tus deudas» |
| T4 Ahorro de emergencia | sí | 2 (Cerrar, «Tu mes») | pestaña «Tu mes» |
| T5 Faltante para 3 meses | sí | 1 | fila «Ahorro de emergencia» |
| T6 Marchamo | sí | 2 (Cerrar, «Gastos del año») | fila «Gastos del año» |
| T7 Revisar gasto por cosa | sí | 1 (desde Hoy, «Tu mes») | pestaña «Tu mes» |
| T8 Qué hacer ahora | sí | 1 (Hoy) y bajar | tarjeta «Lo que sigue» |

**T1.** «₡41,292. Grande, arriba, fácil.» Por costumbre tocó «Ver de dónde sale»: 1,450,000 − 800,000 − 520,000 − 60,000 − 28,708 = 41,292. «Cuadra. Bien.» Una duda: «¿Es lo que me queda del mes o lo que me queda hoy, 30 de setiembre? Ya pasaron seis días del período.»

**T2.** «Ahí está Comida, con flechita.» La tocó, escribió 270,000 y tocó Listo. Salió «Listo. Lo cambiamos.» y «Te queda» bajó a ₡21,292. «Bajó 20 mil exactos. Así me gusta.»

**T3.** «₡520,000. Mínimos ₡435,500 + ₡84,500 más.» Tocó la fila para ver cuánto va a cada deuda y no pasó nada. «Toque perdido. ¿₡84,500 más a cuál deuda?» Después vio que la fila de la pestaña «Tu mes» sí abre, pero solo dice lo mismo y lo manda a Deudas → «Cambiar mi pago».
- Número: correcto (₡520,000; suma bien).
- Duda de confianza: la tarjeta de Hoy dice «ya pagaste ₡305,000 de ₡520,000», pero «Pagos de este mes» muestra BAC ₡55,500 y Popular ₡165,000 pagados: son ₡220,500. Faltan ₡84,500 (justo lo «de más») y no dice dónde se pagaron. «O me falta un pago en la lista o el número está inflado.»

**T4.** «Pestaña Tu mes… Ahorro de emergencia: llevás ₡1,800,000. Listo.» Lo leyó en el subtítulo de la fila.
- Duda de confianza: «Te queda ₡21,292 hasta el 24. Unos ₡4,000 por semana.» «Faltan como tres semanas y media. ₡21,292 ÷ 3.5 da unos ₡6,000. ¿De dónde sale 4,000?»

**T5.** Tocó la fila. «₡1,800,000, 2.1 meses. Tres meses son ₡2,460,000, faltan ₡660,000.» Revisó: 820,000 × 3 = 2,460,000. «Ya usa la comida nueva. Consistente.» Detalle: 1.8 ÷ 0.82 = 2.195. «¿2.1 o 2.2? Da igual, pero redondeá bien.»

**T6.** «Gastos del año → Marchamo, diciembre, ₡210,000.»
- Duda de confianza: «Apartá ₡28,708 al mes y ninguno te agarra desprevenido.» «Es el total del año entre 12 (₡344,500). Pero diciembre está a tres meses: Marchamo más regalos son ₡330,000. Con ₡28,708 al mes no llego. Esa frase no es cierta para este año.»

**T7.** «Tu mes. Ahí veo cada cosa.» Un toque. La pestaña muestra «Lo básico ₡820,000» con flecha, y la hoja trae Casa, Comida, Transporte y Familia. Comentario: «Esto es lo que planeé gastar, no lo que gasté. Para revisar de verdad necesito lo real.»

**T8.** «Lo que sigue: Carro ₡215,000, vence el 20. O sea, pagar el carro.» Bajó y vio «Pagos de este mes». «Me dice qué pagar, pero no qué hacer con los ₡21,292 que sobran.» Duda: «Tarjeta pagada el 5, Popular el 15. ¿5 y 15 de setiembre? El período arrancó el 24. ¿Cuentan en este mes o en el anterior?»

**Toques en D (log):** 13, de ellos 1 sin efecto.

---

## Versión A («Tu plata»)

| Tarea | ¿Logró? | Toques | Dónde buscó primero |
|---|---|---|---|
| T1 | sí | 0 y 1 para verificar | Hoy |
| T2 | sí | 3 | la hoja «Ver de dónde sale» |
| T3 | sí | 0 | la misma hoja |
| T4 | sí | 2 (Cerrar, «Tu plata») y bajar | pestaña «Tu plata» |
| T5 | sí | 0 (en la misma tarjeta) | tarjeta «Ahorro de emergencia» |
| T6 | sí | 0 (bajar) | tarjeta «Una vez al año» |
| T7 | sí, con rodeo | 3 («Tu plata», «Lo básico» sin efecto, «Ver tu mes») | pestaña «Tu plata» |
| T8 | sí | 2 (Cerrar, Hoy) y bajar | «Lo que sigue» |

**T1–T3.** Igual que D: la hoja es idéntica. Mismos números y mismas dudas (₡305,000 contra ₡220,500). En T3 ya no tocó la fila (aprendió en D).

**T4.** «Tu plata… arriba dice "Apartá para imprevistos ₡60,000". ¿Eso es lo ahorrado? No, es lo del mes.» Bajó. «Ahorro de emergencia ₡1,800,000.» Pasa un consejo en medio: «Celebrá este pago. No hace falta gastar: con respirar hondo alcanza.» «Eso no me sirve de nada. Lo brinco.»

**T5.** «Aquí mismo: te faltan ₡660,000.» Cero toques. «Mejor que D: ahorro y meta en una sola vista.»

**T6.** Bajó un poco más. «Marchamo, diciembre, ₡210,000.» La misma duda del «ninguno te agarra desprevenido». Debajo vio «Tu aguinaldo»: ₡600,000 al ahorro, ₡595,000 a Tarjeta BAC y ₡255,000 para vos (suma ₡1,450,000, cuadra).
- Duda de confianza: «El marchamo y los regalos caen en diciembre, como el aguinaldo. ¿Por qué no aparta de ahí los ₡330,000? Si no, esos ₡255,000 "para vos" ya están gastados.»

**T7.** «Tu plata.» Tocó «Lo básico ₡820,000» esperando el detalle. Nada. «Sin flecha, sin nada.» Encontró «Ver tu mes ›» abajo. «Tres toques para algo que D me da en uno.»

**T8.** Igual que D.

**Toques en A (log):** 11, de ellos 1 sin efecto.

---

## Al final (en su voz)

**¿A o D?** «D. Es un proceso: una lista, cada fila con flecha, cada flecha abre su detalle. Sé dónde está todo. A mete todo en una pantalla larga con consejos en medio. Para ahorro y marchamo, A es más rápida porque no toco nada, pero para revisar el mes me hizo buscar. Prefiero lo predecible.»

**¿La usaría?** «Tal vez. Me gusta que los números cuadran casi siempre y que al cambiar comida todo se mueve junto. Pero si encuentro un número que no cuadra, como el ₡305,000 contra lo que dice la lista, pierdo la confianza y vuelvo a mi Excel.»

**¿Qué le falta a alguien como yo?**
- Ver qué deuda recibe los ₡84,500 extra y por qué esa.
- Un plan para el préstamo de ₡6 millones: fecha de fin y cuánto ahorro en intereses si pongo más.
- Gasto real contra lo planeado.
- Gastos del año que avisen cuando el plazo no alcanza.
- Menos frases de ánimo y más pasos: «1. Pagá carro. 2. Mandá ₡X a Y.»

### Los 3 problemas más graves

**D**
1. «Ya pagaste ₡305,000 de ₡520,000» contra una lista con ₡220,500 pagados: ₡84,500 sin explicar.
2. «Gastos del año» promete que no te agarra desprevenido, pero el marchamo de diciembre no se cubre con ₡28,708 al mes desde ahora.
3. La fila «Tus deudas» de la hoja no abre, y la de la pestaña no dice a qué deuda van los ₡84,500.

(También: «unos ₡4,000 por semana» no cuadra con ₡21,292 hasta el 24.)

**A**
1. Los mismos ₡305,000 contra ₡220,500 (Hoy es igual).
2. Las filas de «Cuando te pagan» no abren; el detalle por categoría queda escondido detrás de «Ver tu mes».
3. El aguinaldo no toma en cuenta el marchamo y los regalos de diciembre, y el consejo relleno queda en medio del camino al ahorro.

(También: el marchamo, y «unos ₡4,000 por semana».)

---

## Nota fuera del personaje (límites de la simulación)

- Soy un modelo haciendo de Esteban. No tengo prisa real ni un pulgar, y leo toda la pantalla aunque diga «leo rápido».
- Los datos del prototipo no son los de la persona (₡1,450,000 en vez de ₡2,000,000, y otras deudas). Por eso no se pudo probar si el préstamo de ₡6 millones se entiende.
- Hice D primero. En A ya sabía dónde estaban «Ver de dónde sale» y Comida, y en T3 no repetí el toque perdido. Eso favorece a A en toques.
- Los toques son coordenadas sobre capturas. Un pulgar real falla más, sobre todo en filas pegadas.
- Las dudas de ₡4,000 por semana y ₡305,000 las saqué haciendo cuentas. Una persona apurada quizás no las ve, aunque un ingeniero crítico probablemente sí.
- No leí código ni informes de otros probadores. Los logs los leí solo al final, para contar toques.
