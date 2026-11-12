# Escéptico · Punto 2 «Ya pagué» con el interés del mes

Revisé `p2-interes.md` contra el código (v7.56, `.claude/worktrees/l-cambiar/app/index.html`, solo lectura), `pruebas/mathcheck.py`, el spec 6e5, la bitácora, el texto del folleto de BAC (`fuentes-p2/bac.txt`) y las fuentes web que se pudieron abrir. Rehice las cuentas con un script.

## Veredicto en corto

La recomendación (opción A) **se sostiene**: el problema es real y la dirección es correcta. Pero el informe tiene **un error de lectura del folleto de BAC** que hace ver la estimación más precisa de lo que es, **omite un cargo del 1 %** que el mismo folleto trae, **dice algo falso del plan del ejemplo**, y se apoya en **una prueba con personas simuladas** como si fuera evidencia. Hay que corregir eso antes de llevarlo al spec.

---

## 1. Lo que se comprobó y está bien

- **Código.** `shPay` (línea 2033) arranca `pInt` en 0 en tarjeta y préstamo, y `pIns` con `d.ins||0`; compra a cuotas sin campo. `payConfirm` (2040) hace capital = total − interés − póliza, `k = min(capital, saldo)`, guarda `interest: cents(i+pr-k)` (lo que sobra va a intereses, 6e5 B). `extraConfirm` guarda `interest:0, ins:0, extra:true`. Deshacer (2722) devuelve `principalOf(last)`. `edited()` (2030) compara `value` con `defaultValue`. `merge3` fusiona `balance` como l + r − base. `aprAssumed` y la deuda de la bienvenida al 20 % (1547, 2112). `RATE_CAP={'₡':36.48,'$':30.11}` (2073). Todo cierto.
- **Motor y mathcheck.** `simulate` suma `cents(saldo×apr/1200)` al inicio de cada mes, cobra la póliza primero y después `min − ins`; `mathcheck.py` línea 28 hace lo mismo. Cierto.
- **Cuentas.** Rehice todas:
  - Interés del mes: ₡18,600 / ₡96,000 / ₡88,166.67. Horas: 6.6→4.4, 19.7→8.2, 23.5→13.0. Razones 1.50, 2.39, 1.81. Bien.
  - Un año solo con mínimos: BAC ₡96,314 real contra ₡0 en la app; Carro ₡7,822,916 contra ₡6,836,000 (diferencia ₡986,916). Bien.
- **Fuente 3 (Delfino, 3 jul 2026).** La abrí: dice 36,48 % colones, 30,11 % dólares, 51,51 % microcrédito colones, y cita al BCCR. Bien (también trae 42,65 % microcrédito en dólares, que el informe no menciona).
- **Fuente 1 (folleto BAC).** El enlace responde (200, 1.2 MB). Es versión 9. El texto extraído coincide con lo que se cita, salvo lo de la sección 2.

## 2. Refutado o mal dicho

### R1. «Deuda real» no es el saldo al corte (el ejemplo de BAC está mal armado)

El folleto dice textualmente: «Paso 1 = Saldo al corte del estado de cuenta anterior – Intereses corrientes del estado de cuenta anterior – Intereses corrientes del periodo … – Cargos administrativos … = **Deuda Real**». El informe usó deuda real = ₡620,000 (el saldo al corte entero) y nueva deuda = ₡583,100. Eso no es lo que dice el folleto.

Con la definición del folleto, y suponiendo que el saldo de ₡620,000 ya trae unos ₡18,000 de intereses del corte anterior (supuesto mío, no comprobado):
- deuda real ≈ ₡602,000; amortización real = 55,500 − 18,000 = ₡37,500; nueva deuda = ₡564,500 (sale igual a 620,000 − 55,500, sin importar cuánto interés traía).
- Pagando el día 14: A = 602,000 × 0.03 × 14 ÷ 30 = ₡8,428; B = 564,500 × 0.03 × 16 ÷ 30 = ₡9,032; total **₡17,460**. El estimado de ₡18,600 se pasa por **₡1,140 (6 %)**, no ₡590 (3 %).
- Pagando el día 1: A = ₡602; B = 564,500 × 0.03 × 29 ÷ 30 = ₡16,370.50; total **₡16,972.50**. Se pasa por **₡1,628 (9 %)**, no ₡1,070 (6 %).

El rango correcto, sin el cargo de R2, es **6–9 %**, no 3–6 %.

### R2. El folleto trae un cargo del 1 % que el informe no menciona

Texto del folleto, sección 1.2: «Si realiza el pago mínimo, se estará cobrando un cargo de 1% sobre el saldo financiado, el cual se verá reflejado en su próximo estado de cuenta». El informe dice que lo leyó completo y no lo nombra.

En el ejemplo son unos ₡5,600 al mes (1 % de ₡564,500). Con ese cargo, lo que el banco suma en el mes es unos ₡23,000, y **el estimado de ₡18,600 se queda corto unos ₡4,500 (≈20 %)**. O sea, para quien paga solo el mínimo de una BAC, la opción A sigue contando avance de más, no de menos. Rehecho el año con el 3 % + 1 %: la BAC queda en **₡125,349**, no ₡96,314. No comprobado con un estado de cuenta real, ni si otros bancos cobran algo parecido.

Consecuencia para el texto: decir «se equivoca unos pocos por ciento hacia los dos lados» no es cierto para el caso más común (pagar el mínimo). Hay que decir que en tarjetas, pagando el mínimo, el estimado puede quedarse corto.

### R3. «El plan dice después de este mes la BAC debe ₡583,100»: falso con el ejemplo de la app

El ejemplo (`sample()`, línea 1305) tiene pago al mes ₡520,000 y bola de nieve. Los mínimos suman 55,500 + 165,000 + 215,000 = ₡435,500; los ₡84,500 que sobran van a la BAC (la más pequeña). El plan le da **₡140,000** a la BAC, no el mínimo (los pagos de ejemplo `p3` y `p6` son de ₡140,000). Saldo del plan después del mes: 620,000 + 18,600 − 140,000 = **₡498,600**. El ₡583,100 solo vale para alguien que paga el mínimo, que no es lo que el plan del ejemplo dice ni lo que la hoja trae puesto desde Hoy. El escenario «un año con el mínimo» sirve como hipótesis, pero hay que decirlo así.

### R4. «La prueba con 10 personas dio “Ya pagué” como tarea que salió bien»: no son personas

La bitácora (línea 1395 y la lección 9, línea 645: «Las personas simuladas no son datos») muestra que esas 10 fueron **personas simuladas por agentes**. Además, con el campo en 0 la tarea «sale bien» justamente porque nadie toca los intereses: el error no se ve. Usar eso como razón para preferir A sobre B rompe una lección ya escrita. El argumento de A («cambio más chico, la hoja no cambia de forma») se sostiene solo, sin esa cita.

### R5. Fuente 4 (La Nación) es del semestre equivocado

La abrí: es del **6 de enero de 2026** y da las tasas del **primer semestre** (36,27 % colones, 30,39 % dólares, 51,21 % microcrédito). El informe dice que «confirma» algo del segundo semestre sin haberla abierto. No sirve para lo que se cita; sí dice que tarjetas, préstamos y microcréditos tienen topes por categoría.

### R6. «El aviso “Tu pago no cubre los intereses” de Deudas ya existe»

Existe `st_under_t` (línea 604), pero es un **próximo paso** (línea 2127) que compara el **pago del plan** con `monthCost()`, no un aviso dentro de la hoja de «Ya pagué». Para la hoja hace falta el texto nuevo (`pay_int_over`), como el informe propone; la frase «ya existe» confunde.

### R7. «Tu comprobante dice el número exacto»

Para una tarjeta, el comprobante de un pago (banca en línea, SINPE, caja) normalmente no desglosa intereses: lo desglosa el **estado de cuenta** (el folleto lo dice así, letra g). No comprobado para cada banco. El `pay_hint` de hoy ya dice «comprobante», pero los textos nuevos repiten el problema. Además, el interés que trae el estado de cuenta es el del **corte anterior** (ya está dentro del saldo de ₡620,000), mientras que lo que la app resta es el interés que **viene**. Son números parecidos, no el mismo. Decir «exacto» es más de lo que es.

### R8. «Lo de hoy se equivoca un 100 %» / «50–140 %»

Mezcla dos medidas. Lo de hoy cuenta 1.5–2.4 veces el capital estimado; eso es exagerar el avance en 50–140 %. «100 %» no sale de ninguna cuenta del informe. Y «lo real» en la tabla es el estimado de la app, no el del banco.

## 3. Huecos en la regla de cálculo (sección 5)

1. **Regla 3 con pagos partidos.** En Costa Rica es común pagar por quincena. Si el primer pago del mes es menor que el interés (por ejemplo ₡15,000 contra ₡18,600), la regla 5 lo deja en ₡15,000 de interés, y el segundo pago arranca en 0 porque «ya hay otro pago regular». Se pierden ₡3,600 de interés. La regla debería ser **«interés del mes menos el interés ya anotado en pagos regulares de ese mes y esa deuda»**, no «solo el primero».
2. **Regla 5 contra el motor.** Si el pago no cubre los intereses, la app deja el saldo quieto; el motor lo hace crecer. La prueba propuesta para `mathcheck` («los saldos tienen que ser los del mes 1, tolerancia 1 colón») va a fallar en esos escenarios. Hay que excluirlos o decir que ahí se separan a propósito.
3. **Regla 6 y `edited()`.** Si el tope de la regla 5 cambia el valor del campo cuando cambia el monto, `edited()` va a creer que la persona lo escribió (compara contra `defaultValue`). Hay que actualizar también `defaultValue`, o la regla 6 se rompe sola. Detalle de construcción, pero conviene escribirlo en el spec.
4. **Regla 3 y el cambio de fecha.** Hoy `pDate` no tiene escucha (`shPay` solo escucha `pTotal`, `pInt`, `pIns`). Recalcular al cambiar de mes es trabajo nuevo; está bien pedirlo, pero no es «ya está».
5. **Regla 1 está bien con el código:** `monthStart()` (línea 1492) reconstruye el saldo del inicio del mes sumando `principalOf` de los pagos regulares del mes y deja fuera los extra. Con A eso sigue cuadrando. El informe no lo menciona; sería bueno decirlo en el spec, porque es lo que hace que Hoy y el plan no se rompan.
6. **`pay_int_est_guess` dice «el máximo legal».** Para un microcrédito el máximo es 51,51 %, no 36,48 %. Y la deuda de la bienvenida usa 20 %, que no es máximo de nada. El texto tiene que servir solo para `aprUnknown` y no para microcréditos (la app no distingue microcrédito: no comprobado que importe en la beta).
7. **Préstamo Popular falta en el año de mínimos.** Rehecho: real ₡5,500,156 contra ₡4,420,000 en la app, diferencia **₡1,080,156**: el desvío más grande de los tres, mayor que el del Carro que el informe muestra.
8. **Logros.** `pay1` cuenta cualquier pago (`S.payments.length>=1`), también uno con capital 0. Con la regla 5 eso pasa más seguido (sobre todo con «No la sé»). No rompe nada, pero el informe dice que «horas y stickers llegan más despacio» sin revisar cuáles dependen del capital y cuáles no.
9. **Dos teléfonos.** Con la regla corregida (punto 1), el riesgo de contar doble sigue igual. Sigue sin probarse con `synctest`; bien que lo diga.

## 4. Reglas de CLAUDE.md

- ES/EN: todos los textos nuevos tienen las dos versiones y clave propia. Bien. «cambialo» va con voseo. Bien.
- `esc()`: el informe lo nombra para el nombre de la deuda; los textos nuevos no llevan nombre, solo `{apr}`, `{date}`, `{interest}` (números y fecha que arma la app). Sin problema.
- Sin lookbehind, sin dibujos: nada de lo propuesto los toca.
- Simpleza: A agrega una línea más de texto en una hoja que ya tiene tres o cuatro campos y una línea de ayuda (`pay_hint`). Con `pay_int_est` y `pay_hint` juntos hay dos líneas que dicen casi lo mismo («tu comprobante»). Conviene que `pay_int_est` **reemplace** a `pay_hint` cuando hay estimado, no que se sume.
- La matemática coincide con mathcheck: sí, con la excepción de la regla 5 (punto 3.2).

## 5. Sin fuente o con fuente débil

- Que el método de BAC divide la tasa anual entre 12 («tasa» mensual): interpretación del autor, no comprobada.
- Que el saldo al corte del ejemplo trae unos ₡18,000 de intereses: supuesto mío para R1, no comprobado.
- Reglamento 35867-MEIC y Ley 7472 art. 44 bis: el informe no los abrió y lo dice. No aportan cifras; solo sostienen que el estado de cuenta desglosa intereses, cosa que el folleto de BAC ya dice.
- Préstamos (30/360, TBP + margen, desglose en el comprobante): sin fuente; el informe lo dice.
- Que otros bancos calculan como BAC: sin fuente.
- La prueba con personas: simulada (R4).

## 6. Qué cambiar en el informe antes del spec

1. Rehacer el ejemplo de BAC con la deuda real del folleto (6–9 %) y sumar el cargo del 1 % al pagar el mínimo (el estimado se queda corto ≈20 %).
2. Quitar «el plan dice ₡583,100» o decir que es para quien paga solo el mínimo; con el ejemplo, el plan da ₡140,000 a la BAC.
3. Quitar la prueba con personas simuladas como argumento.
4. Regla 3: «interés del mes menos lo ya anotado este mes», no «solo el primer pago».
5. Regla 5: decir que ahí la app y el motor se separan, y excluir ese caso del chequeo de `mathcheck`.
6. Textos: «estado de cuenta» en vez de «comprobante» para tarjetas, sin «exacto»; `pay_int_est` reemplaza `pay_hint`, no se suma.
7. Cambiar la fuente 4 por la publicación del BCCR (o quitarla).

---

## Cómo llegué aquí

- **Supuestos:** que `fuentes-p2/bac.txt` es el texto fiel del PDF (comprobé que el enlace existe, no volví a extraer el texto); que el saldo de ₡620,000 trae unos ₡18,000 de intereses (solo para rehacer el ejemplo); que «Hoy» trae a la hoja el monto del plan (lo deduje de `monthSplit`, no lo vi en pantalla).
- **Qué pesé más:** lo que el folleto dice textual contra lo que el informe le atribuye, y lo que el código hace de verdad.
- **Dudas:** cómo aplica BAC el cargo del 1 % (si es sobre la nueva deuda o sobre otra base) y si los demás bancos lo cobran; no hay estado de cuenta real para comparar. No corrí la app.
- **Sesgos:** mi papel es buscar fallas, así que pude pesar de más detalles que no cambian la recomendación. La conclusión del informe (A) me parece correcta; lo que falla es la precisión que promete.
