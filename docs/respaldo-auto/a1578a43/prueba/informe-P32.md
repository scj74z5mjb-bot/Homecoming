# Informe P32 — Verónica, 35, gerente de mercadeo (San José)

Persona: gana unos ₡2,400,000 y debe ₡5,000,000 en tarjetas. Gasta en restaurantes y ropa. Le importa cómo se ve la app y se aburre si parece hoja de cálculo.
Los datos del prototipo no son los de ella (salario ₡1,450,000, deuda ₡16,220,000). Juzgué los números como vienen.
Orden: primero D, después A, cada una desde cero.

## Versión D (pestaña «Tu mes»)

**T1 ¿Cuánto te queda hasta que te paguen?** Logró: sí. 0 toques.
- Buscó en: Hoy, tarjeta «Hasta que te paguen».
- Voz: «₡41,292 hasta el 24. Listo, grande y claro.»
- Número: ₡41,292. Correcto.

**T2 Subir comida ₡20,000.** Logró: sí. 3 toques y escribir (Tu mes → Lo básico → Comida → 270000 → Listo).
- Buscó en: la pestaña «Tu mes». La fila «Lo básico: casa, comida…» con flechita llama a tocar.
- Voz: «Me gusta: toco la parte y la cambio. Me dice "Listo. Lo cambiamos". Rápido.»
- Confusión: ninguna.
- Duda de confianza: «Te queda ₡21,292. Unos ₡4,000 por semana.» Faltan 24 días para el 24. Eso da unos ₡6,200 por semana, no ₡4,000. Antes decía ₡9,000 con ₡41,292, y yo calculaba unos ₡12,000. «¿De dónde sale ese por semana?»

**T3 ¿Cuánto a deudas este mes y de dónde sale?** Logró: sí. 1 toque (fila «Tus deudas»).
- Voz: «₡520,000: mínimos ₡435,500 + ₡84,500 más. Cuadra.»
- Duda de confianza (Hoy): «Este mes ya pagaste ₡305,000 de ₡520,000». Pero en «Pagos de este mes» solo hay dos pagados: 55,500 + 165,000 = ₡220,500. «¿Dónde están los otros ₡84,500? ¿Ya pagué el extra o no?»

**T4 ¿Cuánto ahorrado?** Logró: sí. 0 toques extra. Se ve en la fila: «llevás ₡1,800,000».

**T5 ¿Cuánto falta para 3 meses?** Logró: sí. 1 toque (fila de ahorro).
- «Tres meses, ₡2,460,000. Te faltan ₡660,000.» Ya usa la comida nueva (3 × 820,000). Bien.
- Detalle: dice «2.1 meses», pero 1,800,000 ÷ 820,000 = 2.195. Redondeado sería 2.2. Además usa punto decimal, no coma.

**T6 Marchamo: ¿en qué mes y cuánto?** Logró: sí. 1 toque (fila Gastos del año). Diciembre, ₡210,000.
- Voz: «Apartá ₡28,708 al mes. Pero si el marchamo es en diciembre, faltan 3 meses. Con eso no llego a los ₡330,000 de diciembre.»
- Duda de confianza: «ninguno te agarra desprevenido» no es cierto este año si empiezo ahora.

**T7 ¿Dónde revisás cuánto gastás en cada cosa?** Logró: sí. 1 toque: la pestaña «Tu mes». «El nombre ya me lo dice.»

**T8 ¿Qué te dice la app que hagás ahora?** Logró: a medias. 1 toque (Hoy) y bajé.
- Respuesta: «Pagar el carro, ₡215,000.» Lo saca de «Lo que sigue».
- Voz: «No me da un consejo con mis gastos. Solo me dice qué pago viene.»
- Duda de confianza: «Carro · Vence el 20», pero hoy es 30 de setiembre. «¿Ya se me pasó? ¿O es el 20 de octubre? No lo dice.»

Toques de D en el log: 14 en total, con los cierres y los cambios de pestaña. Ninguno fue en vano.

## Versión A (pestaña «Tu plata»)

**T1** Logró: sí. 0 toques. Hoy es igual a D: ₡41,292.

**T2** Logró: sí, pero con 1 toque perdido. 4 toques y escribir (Tu plata → «Lo básico» (no pasa nada) → «Ver tu mes» → Comida → 270000 → Listo).
- Voz: «Toqué "Lo básico" y nada. No tiene flechita, pero parece lista tocable. Tuve que buscar "Ver tu mes", un link chiquito abajo.»
- Confusión: el desglose está escondido detrás de un link de texto.

**T3** Logró: sí. 0 toques extra. En la hoja «Tu mes» dice «mínimos ₡435,500 + ₡84,500 más». Queda la misma duda de Hoy: pagué ₡305,000 o ₡220,500.

**T4** Logró: sí. 0 toques; bajé en Tu plata. ₡1,800,000.
- Confusión: en la lista se llama «Apartá para imprevistos» y en la tarjeta «Ahorro de emergencia». «¿Es lo mismo?»

**T5** Logró: sí. 0 toques. Faltan ₡660,000.
- Duda de confianza: más abajo, la tarjeta «Tu aguinaldo» sugiere «₡600,000 a tu ahorro». «¿600 o 660?» Parece calculado con el básico viejo de ₡800,000. No se actualizó cuando cambié la comida.

**T6** Logró: sí. 0 toques; bajé. Marchamo en diciembre, ₡210,000. Es la misma duda de los ₡28,708 al mes.

**T7** Logró: sí. 1 toque: la pestaña «Tu plata». Pero el detalle por cosa está detrás de «Ver tu mes». Son 2 toques en realidad.

**T8** Logró: a medias. Igual que D: «Pagar el carro». El consejo de Tu plata («Celebrá este pago. No hace falta gastar: con respirar hondo alcanza») no dice qué hacer con la plata.

Toques de A en el log: 9 en total, con 1 «toque sin nada». Casi todo se ve bajando, sin tocar.

## Al final (en voz de Verónica)

**¿A o D?** D. «En D todo tiene flechita y se toca donde uno espera. Cambio la comida en 3 toques. A tiene todo en una sola página larga: está bien para mirar, pero para cambiar algo me hizo buscar el link. Y en A el aguinaldo me dio un número viejo, eso me quita confianza.» El nombre «Tu mes» también le dice más que «Tu plata».

**¿La usaría en la vida real?** «Tal vez. Es bonita, no parece Excel, y los dibujos le dan cariño. Pero si veo dos números que no cuadran, la borro. Yo reviso.»

**¿Qué le falta a alguien como yo?**
- Restaurantes y ropa, que es donde se me va la plata. «Lo básico» no tiene «gustos» o «salidas». No veo dónde anotarlos.
- Un aviso tipo «este mes te pasaste en salidas».
- Que el consejo de Hoy use mis números: «Si bajás ₡50,000 en restaurantes, salís X meses antes.»

### 3 problemas más graves de D
1. «Ya pagaste ₡305,000 de ₡520,000» contra ₡220,500 marcados como pagados en la lista del mes.
2. «Unos ₡4,000 por semana» (y ₡9,000 antes) no cuadra con los días que faltan para el 24.
3. «Vence el 20» el 30 de setiembre, sin mes. Parece atrasado.
(Menor: los ₡28,708 al mes no alcanzan para el marchamo de diciembre si se empieza ahora. «2.1 meses» debería ser 2.2.)

### 3 problemas más graves de A
1. «Lo básico» parece tocable y no hace nada; el desglose está detrás del link «Ver tu mes».
2. El aguinaldo sugiere ₡600,000 al ahorro, pero faltan ₡660,000. No se actualizó con el cambio de comida.
3. El mismo ahorro tiene dos nombres («Apartá para imprevistos» y «Ahorro de emergencia»). Y trae los mismos problemas de D en Hoy (₡305,000 contra ₡220,500 y «vence el 20»).

## Nota fuera del personaje (límites de la simulación)
- Soy un modelo que actúa como persona. No siento impaciencia de verdad, y leo cada captura completa, más de lo que leería alguien con prisa.
- Los datos no son los de Verónica (salario ₡1,450,000 contra ₡2,400,000; deuda de ₡16 M con carro y préstamo, no ₡5 M en tarjetas). Las reacciones sobre gustos y restaurantes son supuestas.
- Hice cada tarea sabiendo ya la ruta de D cuando llegué a A. Eso favorece a A en los toques (0 toques en T3–T6 porque ya sabía que había que bajar).
- El «toque sin nada» en A pudo ser que no le atiné al lugar, aunque toqué en medio de la fila.
- No revisé el aguinaldo en D (la fila existe en «También», pero no la abrí), así que no sé si D tiene el mismo número viejo.
- Mi cuenta del «por semana» supone días de calendario hasta el 24; la app puede usar otra regla (por ejemplo, mes ÷ 4.33, con redondeo hacia abajo). Igual, para el usuario no se explica.
