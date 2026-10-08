# INFORME v7.58 Textos (proto/v758)

## Commits (10ded26..HEAD)
- 0c27420 Pruebas v7.58 «Textos»: v758test.py escrita por otro agente desde el spec; con la base 10ded26 fallan 20 de 22 casos (solo pasan los dos controles)
- 2451ff6 6l S arreglo 1 (T1): la hoja y el formulario de «Todas mis deudas» dicen «Pago al mes» (ES) y «Payment a month» (EN)
- bc550dc T5: «Día que toca pagar» sin «(1–31)» (la lista 1–31 ya lo dice); en inglés «Day the payment is due»
- b3f5f47 6l S arreglo 9 y T2: en una compra a cuotas «Ya pagué» no deja anotar más que el saldo; con una sola deuda el aviso es «{name} debe {balance}.»
- 9cf1fed 6l S D10 (T3, P5): el botón de Hoy y su hoja dicen «Anotar un pago extra» / «Log an extra payment»
- d08524c 6l S D3 (P3 A): palabras que sirven sin salario: «tu día de pago», «Me entra más», «Sin ingreso» (ES y EN)
- 556b129 6l S D8 (T4): al agregar una deuda desde Deudas, lo de más se queda; la hoja avisa «Tu pago al mes pasa a {amount}.»
- c16dd57 6l S D7 (T6): Hoy dice «Zapatos: última cuota este mes.» y, con varias, «Zapatos y Ropa: últimas cuotas este mes.» (ES y EN)
- be57229 6l S D6 y cierre de v7.57 (4): en Ajustes, el atrás del navegador o el gesto del iPhone con un dato sin guardar pregunta «¿Salir sin guardar?»
- 9cb390f 6l S 11 (T7) y W4: con la tasa de arriba poco clara el paso 4 dice «Es la más pequeña.» / «It is the smallest.», con 2 deudas o más
- 98a5fe1 6l U7 W5: con empate en la tasa más alta y órdenes distintos, Tu plan dice «Primero {name}, una de las más caras ({apr}% al año).»
- d2a6f21 6l U7 W6: paso 4, cuando la bola de nieve elige por los pagos de este mes una deuda que a la vista es más grande, dice «Con los pagos de este mes, es la más pequeña.»
- 1e254bc Pruebas viejas al día con D7 y D3: «{name}: última cuota este mes.» y «Hasta tu día de pago»
- 8ada5e0 6l S D5 (T8): el paso 4 tiene dos botones del mismo tamaño que nombran cada camino; un toque elige y pasa al paso 5, que abre con «Tu plan empieza por {name}»
- 8483b18 Cierre de v7.57 (1): con «Faltan de anotar» más pequeña o más cara, el paso 4 dice «de las que anotaste» (15 textos ES y EN)
- d4942ed 6l U7 W8: «Más abajo» no tapa el título de la tarjeta de Hoy
- 491add3 6l S D8: el pago al mes sube solo por lo de más que ya tenías, contando lo que se quita de «Faltan de anotar»
- 0247ce0 Prueba v758b: «de las que anotaste» en la rama «más cara», con compras a cuotas y en inglés
- 5f7eaca Caché v7.58
- 76a320f v734test: el evento del día de pago del calendario se llama «Día de pago» (texto aprobado, D3 / P3 A), ya no «Hoy te pagan»

## Suite completa (Chromium, un navegador a la vez; HEAD 5f7eaca, v734test corregido en 76a320f)
Pasan con exit 0: invariantes, journey, onbtest, wiztest, v710, achtest, mathcheck, stktest, nametest, hoytest, v725, v727, v729, synctest, v740, presupuestocheck, presupuestotest, syncfix, seguridadtest, botonestest, margenestest, campostest, cuotastest, v751test (38 de 38), etiquetadtest, anillotest, qtest, cazatest, rtest, listatest, cambiartest, iniciotest, ntest, primerusotest, tourtest, paso3test, ttxttest, v758b, v734test (tras arreglo).
- v734test falló (ics_payday): buscaba «Hoy te pagan»; el texto aprobado D3 es «Día de pago». Prueba cambiada en 76a320f.
- tuitest u15 (WebKit, «la página se queda donde estaba»): inestable, también falla a veces con la base 10ded26 (1 de 3 corridas); no es regresión.
- v758test: 21 de 22 casos pasan; falla p20 (spec W3/W7): ver abajo.
## Lo que no entró / pendiente
- W3 y W7 (solo spec): el spec con 6l R/S/U vive en la rama claude/dreamy-faraday-wt46rh (prohibida); el spec de proto/v758 es anterior a 6l y no tiene esas líneas. Hay que aplicarlos allá: W3 «a 360 y 320 px el marco del recorrido puede dejar el total afuera» -> «en pantallas bajas (menos de unos 740 px de alto) el marco puede dejar afuera las últimas filas y el total»; W7 «un préstamo al 0 % cuenta como hoy» -> «un préstamo al 0 % es deuda sin intereses: si las demás son compras a cuotas, las horas de Hoy cuentan todo». p20 sigue rojo hasta entonces.
- Matemática (P2 b, P6, U2, D1 matemático, W1, W2): v7.59. Coma de miles: v7.60.
- Caché v7.58 quedó en 5f7eaca; después solo hay un commit de prueba.
## No comprobado
iPhone ni Safari real. Inglés de los ~14 textos «de las que anotaste» sin aprobar por Wilmer. Hueco: nada prueba que el código no una nombres con «y» a mano (regla 7).
