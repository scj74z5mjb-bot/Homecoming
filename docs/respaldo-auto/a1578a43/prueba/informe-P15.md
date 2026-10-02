# Informe P15: Andrea, 34, analista financiera (Escazú)

Persona: gana unos ₡1,600,000 netos el 30. Debe unos ₡2,500,000 en tarjetas y el préstamo del carro. Sabe de finanzas, pero nunca ordena las suyas y le da vergüenza. Lee rápido y es crítica con los números.

Ojo: el prototipo trae datos fijos que no son los de Andrea (salario ₡1,450,000 el 24, deuda ₡16,220,000). Ella respondió con los números que ve en la pantalla.

Capturas: `p15-A-01..13.png`, `p15-D-01..12.png`.

---

## Versión A (pestaña «Tu plata»)

**T1. ¿Cuánto te queda hasta que te paguen?** Logró: sí. 0 toques para leerlo y 1 para revisarlo.
- Buscó primero en Hoy, en la tarjeta «Hasta que te paguen»: **₡41,292**.
- «Bien, lo veo de una. Pero, ¿de dónde sale?» Tocó «Ver de dónde sale». La cuenta cuadra: 1,450,000 − 800,000 − 520,000 − 60,000 − 28,708 = 41,292.
- **Duda de confianza:** «Dice "del 24 de setiembre al 23 de octubre" y hoy es 30. ¿Esos ₡41,292 son lo que me queda hoy o lo de todo el mes? Ya gasté una semana.»

**T2. Subir la comida ₡20,000.** Logró: sí. 3 toques (Comida › escribir 270,000 › Listo).
- Buscó en la misma hoja: «Comida, ₡250,000, con flechita. Toco.»
- Se abrió un campo con el número ya marcado. Escribió encima. Salió «Listo. Lo cambiamos.»
- «Lo básico pasó a ₡820,000 y "Te queda" a ₡21,292. Cuadra. Perfecto.»

**T3. ¿Cuánto va a deudas este mes y de dónde sale?** Logró: sí. 0 toques útiles y 1 perdido.
- Lo leyó en la hoja: **₡520,000 = mínimos ₡435,500 + ₡84,500 más**.
- Tocó «Tus deudas» para ver el detalle, pero no abre nada (toque perdido). «¿Y los ₡84,500 a cuál deuda van? No me lo dice.»
- **Duda de confianza:** en Hoy dice «Este mes ya pagaste ₡305,000 de ₡520,000». Los pagos de este mes que muestra son BAC ₡55,500 y Popular ₡165,000, o sea ₡220,500. «¿De dónde salen los otros ₡84,500? Parece que cuenta como pagado lo de más, que no aparece en ningún lado.»

**T4. ¿Cuánto llevás ahorrado para emergencias?** Logró: sí. 3 toques (Cerrar › Tu plata › bajar).
- «"Tu plata" suena a ahorro.» Bajó y encontró «Ahorro de emergencia **₡1,800,000**».

**T5. ¿Cuánto te falta para 3 meses?** Logró: sí. 0 toques.
- En la misma tarjeta: «Te faltan **₡660,000**», con meta ₡2,460,000 = 820,000 × 3. «Ya tomó en cuenta lo de la comida. Bien.»
- Duda menor: «1,800,000 ÷ 820,000 da 2.195. Me pone "2.1 meses". Yo lo redondearía a 2.2.»

**T6. ¿En qué mes es el Marchamo y cuánto?** Logró: sí. 0 toques (estaba justo abajo).
- **Diciembre, ₡210,000.** «Y ₡28,708 al mes es (14,500 + 210,000 + 120,000) ÷ 12. Cuadra.»

**T7. Desde Hoy, revisar cuánto gasta en cada cosa.** Logró: sí. 2 toques (Hoy › «Ver de dónde sale»).
- «Toco "Ver de dónde sale", ahí están Casa, Comida, Transporte.»
- «Pero esto es lo que planeé, no lo que gasté de verdad. Para revisar lo que gasto no sirve.»

**T8. ¿Qué te dice la app que hagás ahora?** Logró: sí. 1 toque (Cerrar) y 1 scroll para confirmar.
- «Arriba: "Lo que sigue: Carro ₡215,000, vence el 20". Me dice que pague el carro.»
- «¿Y los ₡21,292 que me quedan? Sobre eso no me dice nada.» Abajo, «Pagos de este mes» confirma que BAC y Popular ya están pagados.

---

## Versión D (pestaña «Tu mes»)

**T1.** Logró: sí. 0 toques más 1 para revisar. Es igual que en A: **₡41,292**, y la hoja es la misma. Tiene la misma duda del «hasta el 24».

**T2.** Logró: sí. 3 toques, por el mismo camino que en A. Da ₡820,000 y ₡21,292.

**T3.** Logró: sí. 0 toques. Lo leyó en la hoja: ₡520,000 = mínimos + ₡84,500. Tiene la misma duda de los ₡305,000 contra los ₡220,500.

**T4. Ahorro de emergencia.** Logró: sí. 3 toques, 1 de ellos perdido.
- «No veo "ahorro" en la barra. "Tu mes"… eso suena a gastos. Pruebo Progreso.» Progreso tiene horas en casa, logros y un historial: no es ahí (toque perdido).
- **Duda de confianza en Progreso:** el historial solo muestra «Préstamo Popular ₡165,000, 2026-09-15». «¿Y el BAC, que en Hoy dice "pagado el 5"?» Además, la fecha sale en formato de sistema.
- Luego fue a «Tu mes»: «Ahorro de emergencia · Apartado ✓ · llevás **₡1,800,000**».

**T5.** Logró: sí. 1 toque (fila del ahorro). Faltan **₡660,000**. La hoja es corta y queda media pantalla vacía.

**T6.** Logró: sí. 2 toques (Cerrar › Gastos del año). Es el **Marchamo, en diciembre, ₡210,000**.

**T7.** Logró: sí. 3 toques (Cerrar › Hoy › Tu mes) y 1 más para abrir «Lo básico».
- «Esto es "Tu mes", lo dice el nombre.» La hoja «Lo básico, ₡820,000 al mes, tocá una parte para cambiarla» es clara.
- Tiene el mismo reparo que en A: es lo planeado, no lo gastado.

**T8.** Logró: sí. 1 toque y 1 scroll. Es igual que en A: pagar el carro, ₡215,000, vence el 20.

Extra en D: «Tu mes» tiene una sección «También» con «Tu aguinaldo ₡1,450,000, llega en diciembre». «Eso me sirve, en A no lo vi.»

---

## Resumen

| Tarea | A | D |
|---|---|---|
| T1 | sí, 0 (+1) | sí, 0 (+1) |
| T2 | sí, 3 | sí, 3 |
| T3 | sí, 0 (+1 perdido) | sí, 0 |
| T4 | sí, 3 | sí, 3 (1 perdido) |
| T5 | sí, 0 | sí, 1 |
| T6 | sí, 0 | sí, 2 |
| T7 | sí, 2 | sí, 3–4 |
| T8 | sí, 1 | sí, 1 |

No contestó ningún número equivocado. Anotó tres dudas de confianza:
1. Los ₡305,000 pagados no cuadran con los pagos que muestra (₡220,500).
2. No sabe si «Te queda hasta el 24» es lo de hoy o lo del mes entero.
3. El historial de Progreso no trae el pago del BAC. Solo lo vio en D, porque en A no entró a Progreso.

---

## ¿A o D? (en su voz)

«D. "Tu mes" dice lo que es: lo que entra y adónde va. Cada fila se abre y ahí cambio las cosas. Encontré el ahorro dentro, junto con el aguinaldo, que me sirve. En A todo está en una sola pantalla larga y lo encontré más rápido, lo acepto. Pero "Tu plata" no me dice si ahí están los gastos o el ahorro. Con "Tu mes" perdí un toque buscando el ahorro, eso sí. Yo le pondría "ahorro" en algún lado de la barra o de Hoy.»

## ¿La usaría?

«Tal vez. Me gusta que no me regañe y que la cuenta cuadre casi siempre. Pero si un número no me cuadra, como lo de los ₡305,000, dejo de confiar en toda la app. Y si no anota lo que de verdad gasto, a fin de mes voy a volver a Excel.»

## Qué le falta a alguien como Andrea

- Ver lo **gastado de verdad** contra lo planeado, aunque sea anotando a mano o con un total por semana.
- Saber **a cuál deuda van los ₡84,500 de más**, con fila tocable desde «Tus deudas».
- Que «Te queda» diga **lo de hoy**: ya pasaron 6 días del ciclo.
- La tasa de cada deuda y cuánto intereses paga al mes, a la vista. «Soy analista: quiero ver la tasa.»
- Que no le avergüence: la entrada no juzga. Eso está bien.

## 3 problemas más graves

**Versión A**
1. Los ₡305,000 que «ya pagaste» no cuadran con la lista de pagos (₡220,500). Es duda de confianza.
2. «Tus deudas» en «Ver de dónde sale» no se abre y no dice adónde van los ₡84,500.
3. «Te queda hasta el 24» no descuenta lo que ya pasó del ciclo. No se sabe si es de hoy o del mes.

**Versión D**
1. La misma cuenta de ₡305,000 contra ₡220,500.
2. El ahorro no se ve en la barra: «Tu mes» no suena a ahorro y llevó a un toque perdido en Progreso.
3. El historial de Progreso no trae el pago del BAC, y la fecha sale como «2026-09-15».

Hay otros menores en las dos: «2.1 meses» debería decir 2.2, y en D las hojas cortas dejan media pantalla vacía.

---

## Nota fuera del personaje: límites de la simulación

- Soy un modelo haciendo de Andrea, no una persona. No siento vergüenza ni prisa de verdad. La impaciencia y la confianza son supuestas.
- Los datos del prototipo no son los de la persona (₡1,450,000 contra ₡1,600,000, deuda de ₡16 M contra ₡2.5 M). Una analista real lo notaría y podría desconfiar desde el inicio.
- Primero hice A, así que en D ya sabía dónde estaba «Ver de dónde sale» y el campo de Comida. Eso favorece a D en T1–T3.
- Cada llamada repetía los pasos desde cero. No hubo gestos, teclado real ni animaciones, y los toques en filas que no abren no dan ninguna señal.
- Los toques los conté yo desde mis pasos. Los .log.json no los usé para decidir.
- La duda de los ₡305,000 puede tener explicación (el extra ya registrado en otro lado), pero en pantalla no se ve, y eso es lo que cuenta para la persona.
