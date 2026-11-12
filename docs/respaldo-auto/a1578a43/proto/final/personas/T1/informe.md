# T1 · Doña (62 años, vive de una renta, préstamo de su hermana) · iPhone 17 Pro Max 430×932 a 2×

Teléfono en inglés (`locale en-US`), reloj fijo 2026-10-15 10:00 −06:00. Lo hice en vivo con Playwright (`srv.py`, que deja el navegador abierto, y `r.py`, que le manda cada paso). `pasos.py` repite lo mismo de un tirón; lo probé en una copia y llega hasta las cuatro formas de resaltar. Toques en `toques.log`, capturas `NN-*.png`.

Sus números: le llegan ₡350,000 al mes de renta. Le debe ₡300,000 a la hermana, sin intereses, y le paga ₡25,000 al mes. No tiene tarjeta.

## Por tarea

| Tarea | Logrado | Toques | Perdidos | Dónde buscó primero | Palabras que la trabaron |
|---|---|---|---|---|---|
| T0 Primer uso | sí | 8 (+3 escrituras) | 0 | — | «la hora de trabajo», «tasa de 20 % al año» |
| T1 Recorrido | sí | 5 | 1 | — | «lo que ganás por hora», «¿Hiciste el pago en el banco?» |
| T2 Hoy sin tocar | a medias | 0 (1 deslizada) | 0 | arriba | «Todas mis deudas»; «Más abajo» tapa «Toca pagar el 15» |
| T3 Ya pagué | sí | 2 | 0 | el botón grande | «Pólizas y cargos incluidos», fecha «10/15/2026» |
| T4 Plata extra | a medias | 3 (+1 escritura) | 0 | «¿Te cayó plata extra?» en Hoy | «Para un pago extra que ya hiciste» |
| T5 Armá tu plan | a medias | 17 (+8) | 0 | «01 Armá tu plan» en Hoy | «Este mes pagás ₡50,000, porque ya anotaste pagos distintos a tu plan» |
| T6 Cuota y mínimo | sí (cuota) | 3 | 0 | la fila de la deuda en Deudas | «pago mínimo» (no le aplica) |
| T7 Compra a cuotas | sí | 7 (+5) | 0 | «+ Agregar una deuda» | «minicuotas, Credix», «pago mínimo de tu tarjeta» |
| T8 Día de pago e idioma | sí | 6 (+1) | 0 | el engranaje | «Horas que trabajás al mes» |
| T9 Dibujito y moneda | sí | 5 (+1) | 1 | Ajustes, después «Más» | «Solo cambia el símbolo. No se convierte nada.» |
| T10 Progreso | a medias | 3 | 0 | arriba | «Una semana de trabajo», «15%» sin decir de qué |
| T11 Deslizar y resaltar | sí | 6 (+4) | 0 | — | — |

Los toques de T5 incluyen los dos «Siguiente/Listo» del consejo de Deudas y la vuelta a Hoy para revisar. Los de T11 incluyen cuatro toques a Deudas que fueron preparación para ver cada forma; la persona no los haría.

### T0
- **Idioma:** salió en **español** aunque el teléfono está en inglés (`navigator.language` = en-US, `lang` = es-CR). Para ella está bien. Arriba hay un botón «English» que la persona no toca.
- **El ingreso:** la pregunta del paso 3 sí le calza: «salario, pensión, alquileres o lo que sacás de tu negocio».
- **El número:** «148 h · ₡300,000, a ₡2,023 la hora de trabajo». No trabaja, así que «hora de trabajo» no le dice nada.
- **La tasa:** «una tasa de 20 % al año» la asusta, porque la hermana no le cobra nada.
- **Formato:** los montos salen con coma de miles (₡300,000).

### T1
- Vio «Saltar» y «Siguiente» grandes y siguió los 4 pasos.
- A media guía toqué la pestaña Deudas: no pasó nada y no hubo ninguna señal. Cuenta como toque perdido. La persona no lo habría hecho sola.

### T2
- **El pago:** ₡25,000. **La deuda:** «Todas mis deudas». **Cuándo:** el 15, o sea hoy.
- **Problema:** la píldora «Más abajo» quedó encima de «Toca pagar el 15.» y no se va. Esperé 6 s y seguía. Hay que bajar para leer la fecha. Captura 11.
- **¿Sabe que sigue hacia abajo?** Sí, gracias a esa misma píldora.
- La tarjeta «¿Cómo te gustaría que te llame?» empuja el pago hacia abajo.

### T3
- La hoja ya trae el monto y avisa «Bajan ₡25,000… 12 horas a casa».
- **Confirmación:** cambia a «Todo lo de este mes está pagado» y sale el aviso «Logro nuevo: Primer pago anotado».
- La fecha sale como «10/15/2026», con el mes primero, por el teléfono en inglés.

### T4
- Lo buscó primero en el botón de Hoy, y estaba ahí.
- **Choque:** el texto dice «Para un pago extra que ya hiciste». Ella recibió plata; no la ha pagado.
- Lo anoté como si se la hubiera dado a la hermana. Con su forma de ser, lo más probable es que se detuviera a preguntar.
- **Confirmación:** «Logro nuevo: Primer pago extra»; la deuda baja a ₡225,000 y suma 37 h.

### T5 (una sola deuda)
- Tiene **una sola deuda**, así que el paso de elegir por cuál empezar **no sale**. Correcto.
- **Lo bueno:** el paso 2 dice «Tu cuota es ₡25,000… ¿Cuánto más podés pagar?» y trae «Nada por ahora». El cálculo de 9 meses (junio 2027) está bien con tasa 0.
- **Hallazgo grave:** el paso 4 dice **«Este mes pagás ₡50,000, porque ya anotaste pagos distintos a tu plan»**. Pone en lista «Préstamo de mi hermana · cuota ₡25,000» y «Todas mis deudas · pagado el 15 ₡25,000».
  - Después, Hoy le pide otra vez **₡25,000 hoy** al préstamo de la hermana, con «1 ya pagado».
  - La hoja de la deuda dice «Todavía no anotaste pagos de esta deuda».
  - Los pagos que hizo antes del plan quedaron en la deuda provisional «Todas mis deudas» y no pasaron a la deuda real. Ella pensaría que debe pagar dos veces este mes.
- Aunque tiene una sola deuda, en Deudas igual aparece «CUÁL VA PRIMERO: La más pequeña / La más cara».
- No hay un tipo «préstamo de familia». «Tené a mano la app o los estados de cuenta de tu banco» no le aplica.

### T6
- **Dónde lo dice:** debajo de «Tipo», en Armá tu plan y en Nueva deuda: «Tarjeta: el banco te pide un pago mínimo cada mes. Préstamo: pagás una cuota fija.»
- En la hoja de la deuda sale «Cuota del mes ₡25,000».
- «Mínimo» no le aplica y en su caso no aparece, salvo en el texto de compras a cuotas.
- La hoja no tiene botón de cerrar, solo la rayita de arrastre. Se cierra tocando lo oscuro, y eso ella no lo sabría.

### T7
- Las tres cajas se entienden: «¿Cuánto pagás al mes?», «¿Cuántas cuotas faltan, contando la de este mes?» y «¿Qué día te la cobran?».
- Aparece el resumen «Te faltan ₡200,000. Termina en julio de 2027».
- **Después aparece en Deudas:** en «TUS CUOTAS · ₡20,000 AL MES», en «Cuánto va a cada deuda este mes» y en Tu plan (₡45,000).
- **Después aparece en Hoy:** «Más $200,000 en compras a cuotas… no entran en estas horas» y «Ver los 3 pagos del mes».
- **Lo confuso:** «Suman ₡70,000: más que tu pago del mes (₡45,000)…», otra vez por el «Todas mis deudas» que quedó colgado.

### T8
- El engranaje solo está arriba. Desde abajo de la página hay que volver a subir.
- El campo «Día de pago» se cambió de 30 a 1 y quedó guardado.
- El botón «Guardar» de Ajustes queda a medio cortar en el borde de abajo a 932 px.
- «Horas que trabajás al mes: 173» no le calza.
- Pasar a English y volver a Español funciona y el botón queda en el mismo lugar.

### T9
- El dibujito es una bolsita de plata con «¢». Con $ pasa a una bolsita con «$» (captura 48b).
- Los montos pasan a «$425,000» sin convertir. Lo avisa la frase «Solo cambia el símbolo. No se convierte nada.»
- Más se abre encima de Ajustes. Hay que cerrar dos hojas.
- Un toque perdido: toqué «lo oscuro», pero caía dentro de la hoja, que empieza casi arriba.
- La pantalla Más la abruma: siete ejemplos y mucho texto.

### T10
- **Horas:** **37 h** a casa.
- **Próximo sticker:** **No. 16 «Una semana de trabajo»**, faltan 3 h.
- **Cuánto lleva pagado:** «Cuánto del camino llevás **15%**». No dice el monto en colones ni de qué es el 15 %, y ella no toca la flecha.
- El tarrito se ve lleno con 37 de 40 h.
- En el historial los dos pagos salen como «Todas mis deudas».

### T11
- **Al deslizar:** durante el recorrido de Hoy (pasos 1 y 2) y el consejo de Deudas, la página está trabada y nada se mueve ni salta. Medí `scrollY` igual antes y después, y la diferencia de imagen dio `None`.
- **Lo que se tapa:** en el paso 2 se ve «Ya pagué», pero no el monto. En el consejo de Deudas el marco corta la tarjeta a media frase («antes.»).
- **El pago al mes del consejo:** ₡25,000 con una sola deuda; $45,000 con la tele.
- **Formas de resaltar (captura 56):**
  - **D**, la etiqueta «Esto pagás al mes», es la que entiende sin adivinar.
  - **A**, el subrayado azul, viene segunda.
  - **B**, el fondo durazno, casi no se ve con anteojos.
  - **C**: en mis cuadros no vi ninguna marca (captura 57); tal vez se mueve más rápido o con el reloj fijo no corre.

## Citas (en el personaje)
- «¿Horas de trabajo? Yo no trabajo, mijo; vivo de la renta.»
- «Ahí dice "Toca pagar el"... ¿el qué? Lo tapa ese botoncito.»
- «Yo no le he pagado nada a mi hermana todavía, a mí me cayó la plata. ¿Entonces qué pongo?»
- «¿Cincuenta mil este mes? Si ya le di los veinticinco.»
- «Esa que dice "Esto pagás al mes" sí la entiendo, la rayita no me dice nada.»

## Fuera del personaje
- **Supuestos míos:** sus montos (₡350k, ₡300k, ₡25k), que la deuda es con la hermana sin intereses, que lee todo y que siguió el recorrido completo. En T4 decidí que sí anotaba los ₡50,000; ella tal vez se detendría. Todas las citas son inventadas.
- **Lo que vi que ella no vería:** la píldora sobre la fecha la medí; el `lang` y el `scrollY` los leí con código. Para ver las formas A–D cambié `localStorage`.
- **Lo que ella sí notaría y yo no puedo medir:** el tamaño de la letra con anteojos, el contraste del gris claro, el cansancio de leer y si de verdad baja la pantalla sin la píldora.
- **Errores de consola:** después de reiniciar el navegador para T11 no los registré.
