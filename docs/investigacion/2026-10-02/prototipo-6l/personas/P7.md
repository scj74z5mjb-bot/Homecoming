# P7 · Valeria, 24, cajera en San José (₡450,000; tarjeta casi al tope con tasa cero)

Prototipo: `.claude/worktrees/union/app/index.html` por file://, 390×844 a 2×, locale en-US, reloj fijo 2026-10-15 10:00 -06:00.
Script: `pasos.py` (+ `base.py`, `h.py`). Toques: `toques.json`. Capturas: `NN-*.png`, `t9-icono-*.png`, `t11-resalte-C-mov*.png`.
Sin errores de consola en las dos corridas. T0–T10 en un teléfono; T11 en un teléfono nuevo (otra vez la bienvenida, el recorrido y el plan).

Números que usó Valeria: debe ₡560,000, paga ₡40,000 al mes, le llegan ₡450,000. En Armá tu plan: Tarjeta BAC ₡320,000 (tasa «No la sé», mínimo ₡22,000, día 15) y «Celular tasa cero» (compra a cuotas, ₡12,500 × 12, día 15); ₡5,500 de más; ahorro vacío.

## Tareas

| T | Logrado | Toques (perdidos) | Dónde buscó primero | Lo que la trabó (textual) |
|---|---|---|---|---|
| T0 | sí | 8 (0) | Empezar | «¿Cuánto te llega al mes?» (¿bruto o neto?); «una tasa de 20 % al año» (su tarjeta es «tasa cero») |
| T1 | sí | 4 (2) | Siguiente, después la pestaña Deudas | Tocar la pestaña a media guía no hace nada (la tarjeta se mueve apenas unos píxeles) |
| T2 | sí | 0 | La tarjeta azul | «Más abajo» tapa «Todas mis deudas / Toca pagar el 15» |
| T3 | sí | 2 (0) | «Ya pagué» | «Intereses incluidos», «Pólizas y cargos incluidos»; la fecha sale 10/15/2026 |
| T4 | a medias | 3 (0) | «¿Te cayó plata extra?» en Hoy | «Para un pago extra que ya hiciste»; «Tu plan sugiere Todas mis deudas: con esa terminás antes» |
| T5 | a medias (no sale el paso de elegir) | 20 (0) | 01 Armá tu plan | «Si esta cuota ya viene dentro del pago mínimo de tu tarjeta, no la anotés aparte»; «Este mes pagás ₡74,500» |
| T6 | a medias | 6 (1) | «¿Cómo funciona esta pantalla?» en Deudas (repite la guía) | Las hojas dicen «Pago mínimo» y «Cuota al mes», pero no qué son |
| T7 | sí | 8 (0) | «+ Agregar una deuda» | «¿Cuántas cuotas faltan, contando la de este mes?»; el plan subió solo de ₡40,000 a ₡54,500 |
| T8 | sí | 6 (0) | Engranaje | Ninguna. Al pasar a inglés se enfoca «What I call you» (en el iPhone se abriría el teclado) |
| T9 | sí | 4 (0) | Ajustes → Más | El historial cambia a «$50,000» y «$40,000» sin convertir |
| T10 | sí | 2 + 1 deslizada (0) | El tarrito | «Cuánto del camino llevás 12%»: dice el porcentaje, no los colones |
| T11 | sí | 14 propios de la guía y las formas (0) + 6 deslizadas (más 20 para volver a armar el plan) | Deslizar sobre lo oscuro | Mientras está la guía, la pantalla no baja; C no se ve |

### T0 · Primer uso
- **Idioma:** el teléfono está en inglés, pero la app salió **en español**. Arriba a la derecha había un botón «English». Valeria es tica y no lo necesitó, pero vio dónde estaba. Después de la bienvenida ese botón desaparece y el idioma solo se cambia en Ajustes.
- **El ingreso:** la pregunta «¿Cuánto te llega al mes?» sí calza con ella («si te pagan por quincena, sumá las dos»). Igual duda si va bruto o neto. Puso ₡450,000.
- **El número:** **215 h** («₡560,000, a ₡2,601 la hora de trabajo»). Lo entiende como «casi un mes y medio de cajear». La línea «una tasa de 20 % al año» la confunde: su tarjeta tiene compras a «tasa cero».
- *«¿215 horas? Diay, es como mes y medio de trabajo nada más para pagar la tarjeta.»*

### T1 · El recorrido
- Vio «Saltar» y «Siguiente» sin problema: los dos son grandes y están abajo de la tarjeta.
- Arranca en el paso 1 de 4, «Tu deuda, en horas de trabajo», con la pantalla ya bajada. No muestra primero el próximo pago.
- Tocó Deudas a media guía, dos veces: **no pasa nada**. La tarjeta se mueve unos píxeles y nada dice por qué. Se aburrió y tocó «Saltar».
- *«Toqué Deudas y nada, como si estuviera pegado. Le di saltar.»*

### T2 · Hoy
- Respuesta: **₡40,000, a «Todas mis deudas», «Toca pagar el 15» (hoy)**. El dato llega a medias: el botón «Más abajo» queda **encima** de «Todas mis deudas / Toca pagar el 15». Lo leyó por lo que asomaba.
- Sí sabe que la pantalla sigue hacia abajo, gracias a ese mismo «Más abajo».
- *«Cuarenta mil, para el 15… lo demás lo tapa ese botoncito.»*

### T3 · Ya pagué
- La hoja venía con ₡40,000 ya puestos. Dejó intereses y pólizas en 0, sin entenderlos. La fecha sale en formato gringo: **10/15/2026**.
- Antes de guardar dice: «Bajan ₡40,000 de Todas mis deudas. Eso son 15 horas a casa.» Después cambia la tarjeta («Todo lo de este mes está pagado… hasta que te paguen el 30») y sale un aviso: «Logro nuevo: Primer pago anotado».
- No hay un «Pago anotado» con el monto. «Más abajo» vuelve a tapar «hasta que te paguen el 30».
- *«Me dijo que ya está todo pagado este mes. Bien.»*

### T4 · ₡50,000 de un trabajo extra
- Lo buscó primero en «¿Te cayó plata extra?», en Hoy.
- La hoja dice «Para un pago extra que ya hiciste». Ella venía a anotar plata que **le entró**, no un pago. Igual lo mandó a la deuda.
- Solo confirma con «Logro nuevo: Primer pago extra». La deuda bajó a ₡470,000 (181 h), pero eso queda más abajo y no lo vio sin bajar.
- *«Yo quería decir que me entró plata, no que ya la pagué. Bueno, lo puse a la tarjeta.»*

### T5 · Armá tu plan
- Tiene dos deudas: la tarjeta y la compra a tasa cero. **El paso de elegir no sale.** Después de «Ahorro de emergencia» (paso 3 de 4) va directo a «Así arrancás». Con una sola deuda que cobra intereses no hay nada que elegir.
- La sugerencia aparece en Deudas: «Primero Tarjeta BAC, la única que cobra intereses». Debajo están los botones «La más pequeña primero» (marcado) y «La más cara primero», con el texto «los dos órdenes dan lo mismo». Para elegir el otro orden tocaría ese botón, aunque no cambia nada.
- **Confusión fuerte en «Así arrancás»:** «Este mes pagás **₡74,500**, porque ya anotaste pagos distintos a tu plan». Suma Tarjeta ₡22,000 + Celular ₡12,500 + «Todas mis deudas pagado el 15» ₡40,000. Ella ya pagó ₡40,000 hoy y ₡50,000 extra, y ahora parece que debe ₡34,500 más. Los ₡50,000 extra no aparecen en la lista.
- **Riesgo de contar dos veces:** dice «si esta cuota ya viene dentro del pago mínimo de tu tarjeta, no la anotés aparte». En Costa Rica la tasa cero suele venir dentro del estado de la tarjeta. Valeria no lee esa línea y la anota igual. Es lo más probable en alguien como ella.
- Después de «Empezar mi plan», Hoy dice «TU PRÓXIMO PAGO ₡22,000, Tarjeta BAC, Toca pagar el 15… 1 ya pagado». Ella siente que ya pagó.
- *«¿Setenta y cuatro mil? Si ya pagué cuarenta… no entiendo qué más debo.»*

### T6 · Cuota y mínimo
- Primero tocó «¿Cómo funciona esta pantalla?». Solo repite la guía: toque perdido.
- Las filas dicen «mínimo ₡22,000» y «cuota ₡12,500». Las hojas de cada deuda muestran «Pago mínimo» y «Cuota al mes», **sin explicar** qué son.
- La explicación está solo en Armá tu plan, paso 1, y en «Agregar una deuda», cuando tocás el tipo: «Tarjeta: el banco te pide un pago mínimo cada mes. Préstamo: pagás una cuota fija. Compra a cuotas: … Pagás lo mismo cada mes hasta que se acaba.»
- *«El mínimo es lo menos que me cobran de la tarjeta, y la cuota es lo del celular, ¿verdad? Eso lo vi al principio, aquí no lo dice.»*

### T7 · La tele a cuotas (₡20,000 × 10)
- Llegó por «+ Agregar una deuda» y tocó «Compra a cuotas». Entendió las tres cajas: «¿Cuánto pagás al mes?», «¿Cuántas cuotas faltan, contando la de este mes?» y «¿Qué día te la cobran?». El día viene en «1» y hay que cambiarlo.
- **Dónde aparece después:** en Deudas, bajo «TUS CUOTAS · ₡32,500 AL MES» («Tele ₡20,000 al mes · faltan 10»), en «Cuánto va a cada deuda este mes» y en «Debés en total ₡670,000 · En 3 deudas». En Hoy aparece como «Ver los 4 pagos del mes».
- **Sorpresa:** «Tu plan» pasó de ₡40,000 a **₡54,500** y «Lo de más» quedó en ₡0. Nada le avisó que su pago subió ₡14,500.
- *«Fácil, tres cajitas. Pero ahora el plan dice cincuenta y cuatro mil, ¿y mis cinco mil de más dónde quedaron?»*

### T8 · Día de pago e idioma
- Engranaje → «Día de pago» de 30 a 15 → Guardar. Funcionó, pero sin un aviso de que se guardó.
- Idioma: tocó «English» y todo pasó a inglés al instante («Settings», «Take-home pay a month»). Tocó «Español» y volvió. Detalle: al pasar a inglés queda enfocado el campo «What I call you»; en el iPhone se abriría el teclado.
- *«Lo de la quincena solo deja un día; puse el 15.»*

### T9 · El dibujito de «Tu plata»
- Sin leer la pestaña: **«una bolsita de plata con un ¢»** (`t9-icono-colones.png`).
- Ajustes → Más → «$». El dibujito pasó a una bolsita con **$** (`t9-icono-dolares.png`). Sí cambió.
- Efecto secundario: el historial de Progreso ahora dice «$50,000» y «$40,000». El aviso «Solo cambia el símbolo. No se convierte nada» está ahí, pero ella no lo lee.
- *«Ahora dice que pagué cincuenta mil dólares, jaja, ojalá.»*

### T10 · Progreso
- Salió el consejo del tarrito y lo saltó.
- **34 h** a casa. Próximo sticker: **«Una semana de trabajo»** (34 de 40 h; «Faltan 6 h»). Del total ha pagado **12 %** («Cuánto del camino llevás»).
- No ve el monto en colones sin tocar la fila. El tarrito se ve casi lleno, aunque le faltan 6 h.
- *«Treinta y cuatro horas, me faltan seis para el sticker. Y el doce por ciento… ¿de los 670 o de los 560?»*

### T11 · Deslizar con la guía y las cuatro formas de destacar
- Deslizó con el dedo en los 4 pasos de Hoy y en los 2 consejos de Deudas, desde lo oscuro y desde la tarjeta: **no se movió nada**. La página queda quieta (scrollY igual antes y después), sin saltos ni tapados raros. Para ella se siente «trabado», pero no se rompe nada.
- Lo que sí se tapa con la guía:
  - en Hoy, el paso 1 deja fuera de vista «Tu próximo pago»;
  - en Deudas, la tarjeta de la guía tapa «Primero Tarjeta BAC…» y el mes en que termina, que es justo lo que promete («Cuánto pagás al mes y el mes en que terminás»).
- **Su pago al mes en el consejo «Tu plan»:** ₡40,000.
- **Las cuatro formas** (`56–59-t11-resalte-*.png`):
  - A: raya debajo del número.
  - B: marcador durazno detrás del número.
  - C: no vi nada distinto en 6 cuadros de 250 ms.
  - D: etiqueta «Esto pagás al mes».
- **Elige D:** lo dice en palabras y no tiene que leer el párrafo. B es la segunda: «parece resaltado con marcador, como en el cole». A pasa por subrayado normal. C no la notó.
- *«La de la etiquetita: me dice clarito "esto pagás al mes", no tengo que pensar.»*

## Lo mejor
- Las horas de trabajo pegan: 215 h se entiende de un vistazo.
- «Ya pagué» y «¿Te cayó plata extra?» están a mano en Hoy, y la hoja ya trae el monto.
- La compra a cuotas con tres cajas es clara, y explica tasa cero y Credix con palabras que ella usa.

## Lo peor
- Las cuentas del mes cuando ya anotaste un pago antes de armar el plan:
  - «Este mes pagás ₡74,500»;
  - Hoy pide ₡22,000 a la tarjeta después de «Todo lo de este mes está pagado»;
  - el plan sube a ₡54,500 sin avisar al agregar la tele.
- Para alguien con tasa cero dentro de la tarjeta, el riesgo de contar dos veces es alto: la advertencia es una línea que no lee.

## Para Wilmer (hallazgos concretos)
1. «Más abajo» tapa justo la deuda y la fecha en «Tu próximo pago» (T2, T3), y la etiqueta «Tasa de interés» en Armá tu plan.
2. El idioma no sigue al teléfono: con en-US salió en español. Puede ser a propósito, pero el pedido decía medirlo.
3. Paso 4 «Así arrancás» y «Cuánto va a cada deuda»: el pago a «Todas mis deudas» se suma a los pagos nuevos (₡74,500), y los ₡50,000 extra no aparecen.
4. Al agregar una compra a cuotas desde Deudas, «Lo de más» baja a ₡0 y el total sube de ₡40,000 a ₡54,500. El CLAUDE.md dice «hoy se mantiene el total».
5. «Me cayó plata extra» habla de un pago ya hecho; ella lo buscó para anotar plata que le entró.
6. Fechas en formato 10/15/2026 y tasa «36.48 %» con punto, dentro de la app en español.
7. Cambiar la moneda pone «$» en el historial ya anotado.
8. La forma C no se distingue en las capturas.

## Fuera del personaje
**Qué es suposición del modelo y no de Valeria:**
- Los números (saldo, mínimo, cuota, ₡5,500 de más) y la decisión de anotar la tasa cero aparte.
- Que use ₡450,000 y no el neto.
- Lo que «lee» o «no lee». Las citas son inventadas con base en el perfil.
- Elegir D: es mi juicio de qué entiende alguien que lee poco.

**Lo que vi y una persona real no vería, o al revés:**
- Yo leí el texto completo de la página y los ids de los controles. Una persona no ve los ₡470,000 de abajo después del pago extra.
- Medí scrollY en vez de «sentir» si la pantalla se trabó.
- Usé un reloj falso: las animaciones de CSS corren en tiempo real, así que algunas capturas salen a medio fundido.
- El desliz fue un touch sintético por CDP; en un iPhone real el rebote de Safari podría verse distinto.
- Al revés: una persona real sentiría el teclado al enfocarse «What I call you» y el gesto de cerrar hojas, que yo resolví tocando afuera.
