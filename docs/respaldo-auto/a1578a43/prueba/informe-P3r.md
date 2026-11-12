# Informe P3r: Kevin, repartidor en Heredia (A contra D)

Capturas: `p3r-A-01..10.png`, `p3r-D-01..09.png`. Toques contados con los `.log.json`, leídos al final.

## Versión A (pestaña «Tu plata»)

**T1: ¿cuánto te queda hasta que te paguen?** Lo logró. 0 toques.
- Buscó primero en Hoy, en la tarjeta «Hasta que te paguen». Respondió **₡41,292**, que era el número correcto en ese momento.
- En voz alta: «¿Hasta el 24? Yo no tengo día de pago, me pagan cada semana.»
- «Hasta el 24» le choca. Tocó «Ver de dónde sale» por curioso. La hoja dice «Salario, el 24», y él no tiene salario.

**T2: +₡20,000 en comida.** Lo logró. 3 toques más el tecleo: «Ver de dónde sale», Comida, escribir 270000, Listo.
- La fila «Comida ₡250,000 ›» estaba en la misma hoja y la vio de una vez.
- El aviso «Listo. Lo cambiamos.» le sirvió.
- En voz alta: «Diay, fácil.»

**T3: ¿cuánto va a deudas y de dónde sale?** A medias. 0 toques útiles y 1 perdido.
- Respondió **₡520,000**, con el texto «Sale de tu plan: mínimos ₡435,500 + ₡84,500 más».
- Tocó «Tus deudas» y no pasó nada (el log dice «toque sin nada»).
- En voz alta: «¿Más de qué? ¿Quién dijo 84 mil?» Sabe el número, pero no de dónde sale el «más».

**T4: ahorro de emergencia.** Lo logró. 2 toques y 1 deslizada: Cerrar, Tu plata, bajar.
- Respondió **₡1,800,000**.
- Casi dice ₡60,000 porque vio «Apartá para imprevistos ₡60,000 Apartado ✓» en la hoja. Se salvó porque fue a buscar a otro lado.
- En voz alta: «¿Plata? Aquí debe estar el ahorro.»
- En Tu plata vio «Unos ₡4,000 por semana». Eso sí le sirve: «Eso es lo que pienso yo.»

**T5: desde Hoy, ¿qué tocás para revisar lo que gastás?** Lo logró. 1 toque después de Hoy: «Ver de dónde sale».
- Lo eligió porque ahí ya había visto Casa y Comida.
- En voz alta: «El nombre no dice gastos, pero ya sé que ahí está.»
- Sin haber hecho T1 antes, no lo habría adivinado. En Hoy nada dice «gastos».

## Versión D (pestaña «Tu mes»)

**T1.** Lo logró. 0 toques. Hoy es igual que en A: respondió **₡41,292**. «Hasta el 24» le choca igual.

**T2.** Lo logró. 3 toques más el tecleo, mismo camino que en A. La hoja es idéntica.

**T3.** Lo logró. Respondió **₡520,000** desde la hoja.
- Después, en la pestaña Tu mes, «Tus deudas ›» sí se abre. Explica los mínimos, lo de más, y dónde se cambia: Deudas → «Cambiar mi pago».
- En voz alta: «Ah, ok, ahí lo cambio.»

**T4.** Lo logró. 3 toques, uno perdido: Cerrar, Progreso (perdido), Tu mes.
- En voz alta: «¿Tu mes? Eso es lo que acabo de ver. El ahorro debe estar en Progreso.» No estaba.
- En Tu mes vio arriba «Ahorro de emergencia · llevás ₡1,800,000», sin deslizar. Respondió **₡1,800,000**.
- Lo tocó y la hoja lo confirma: 2.2 meses, te faltan ₡600,000.

**T5.** Lo logró. 1 toque después de Hoy: la pestaña «Tu mes».
- En voz alta: «Cada cosa del mes: Tu mes. Obvio.»
- «Lo básico ›» abre la lista con «Tocá una parte para cambiarla».

## Sobre «por semana» y «hasta el 24»
- **«Por semana» le sirve mucho.** Pero solo sale en la pestaña (Tu plata o Tu mes), no en Hoy. Kevin lo quiere en Hoy.
- **«Hasta el 24» le choca en las dos versiones.** También «Salario, el 24» y el título «Del 24 de setiembre al 23 de octubre». Kevin no tiene día de pago. Ninguna versión le habla a alguien con ingreso que varía.

## ¿A o D?
**D.** Por tres razones:
1. El nombre «Tu mes» calza con la pregunta de T5.
2. El ahorro aparece arriba y sin deslizar.
3. «Tus deudas» sí explica de dónde sale el número.

Contra D: una persona que busca «plata» o «ahorro» no piensa en «Tu mes», y Kevin perdió un toque en Progreso. En A, «Tu plata» lo llevó al ahorro directo.

## 3 problemas más graves

**A**
1. «Tus deudas» en la hoja del mes parece tocable y no hace nada: toque perdido. No explica el «+ ₡84,500 más».
2. «Apartá para imprevistos ₡60,000 Apartado ✓» se confunde con el total ahorrado. El riesgo de contestar un número equivocado es real.
3. Para el ingreso variable: «Hasta el 24», «Salario, el 24» y el mes del 24 al 23. Kevin no se ve en la app. Esto también pasa en D.

**D**
1. «Tu mes» no dice ahorro. Kevin buscó el ahorro en Progreso primero.
2. Mismo choque de ingreso variable: «hasta el 24», «Salario».
3. La tarjeta de Hoy se sigue llamando «Hasta que te paguen» y el enlace «Ver de dónde sale». Abren una hoja «Tu mes» que repite lo de la pestaña: son dos caminos a casi lo mismo. Además «por semana» no está en Hoy.

## Nota fuera del personaje: límites de la simulación
- Soy un modelo haciendo de Kevin, no Kevin. Leí cada captura completa. Una persona real que se aburre no lee «Apartado ✓» ni la línea «llevás ₡1,800,000».
- Hice A antes que D. En D ya sabía que «Ver de dónde sale» abría la hoja con Comida. Eso favorece a D en T2 y T5. Traté de actuar «desde cero», pero el aprendizaje se cuela.
- El error en Progreso (D, T4) fue una decisión mía de actuar confusión plausible, no algo observado. Con otra corrida podría ir directo a Tu mes.
- En T5 de A contesté «Ver de dónde sale» porque venía de T1. Sin eso, probablemente habría tocado «Tu plata» y luego «Ver tu mes» (visto en `p3r-A-07`), un toque más.
- El prototipo no tiene datos de ingreso variable: el perfil trae salario fijo del 24. La prueba no puede medir cómo vería Kevin su propio caso.
- Los toques son de coordenadas en Chromium a 390×844, no de un dedo en iPhone. No mide lo que cuesta darle a botones pequeños ni la velocidad real.
