# P038 · Lista (b) de la v7.50: lo que sigue en la v7.114

De 21 puntos siguen **16**. Uno ya se resolvió, tres cambiaron y uno no pedía nada. Los que siguen van en 4 grupos, en el orden en que conviene preguntarte. Cuatro de ellos cambiaron en parte: b1-1, b1-2, b2-1 y b2-13.
**Matemática:** b1-1, b1-2, b1-3, b2-1, b2-2, b2-3, b2-5, b2-6, b2-7, b2-13, b2-14 y b2-15.
**Fotos:** están en `/mnt/project-files/app/p038/`, una por punto. A la izquierda, lo que hacés; a la derecha, lo que hace la app.
**En el iPhone** estos campos piden el teclado de números, así que las letras solo entrarían pegando (no lo comprobé en un iPhone). En cada punto digo cómo entra.
**Otras dos cosas para decidir:** (1) el «Día que toca pagar» de la hoja de una deuda también se cambia sin avisar («15 y 30» queda en 31); es nuevo, el plan no lo traía. (2) Las horas a la semana se sacuden sin ningún texto (b2-4): eso lo decidió quien construyó, no vos, y lo podés cambiar.

## Grupo 1 · Montos y tasas que se guardan sin revisar

**b1-1 y b2-1 (una sola decisión) · Lo que no es número se guarda igual**
- Hoy: pegás la tasa «treinta y seis» y queda en 0 %. Pegás «210 mil» en el Marchamo y queda en ₡210, sin aviso.
- Plan: no guardar y avisar con el texto que ya existe, o con este: «No entendí ese monto. Escribilo solo con números, por ejemplo 150.000.» / «I couldn't read that amount. Use numbers only, for example 150,000.»
- Matemática: sí · Entra solo pegando · Fotos: b1-1.png, b2-1.png

**b2-2 · No hay tope**
- Hoy: pegás un número de cuenta en el salario y lo guarda: un salario de 17 cifras.
- Plan: un tope, de la cifra que vos decidás. «Ese monto es demasiado grande. Revisalo.» / «That amount is too large. Please check it.»
- Matemática: sí · Entra pegando · Foto: b2-2.png

**b2-6 · Tasa de más de 100 %**
- Hoy: escribís «360» (querías 36) y la tarjeta queda al 360 % sin preguntar.
- Plan: preguntar. «Revisá la tasa: ¿es {rate} % al año?» / «Check the rate: is it {rate}% a year?»
- Matemática: sí · Entra escribiendo · Foto: b2-6.png

## Grupo 2 · Tu pago al mes y tus horas salen mal

**b2-3 · Salario fuera de rango**
- Hoy: escribís «650» (querías 650 mil) y Hoy dice que debés 4,317,015 horas.
- Plan: fuera de ₡10.000–₡100.000.000 no guarda; el rango lo decidís vos. «Revisá el salario: tiene que ser lo que te entra al mes, por ejemplo 450.000.» / «Check your salary: it should be what you get each month, for example 450,000.»
- Matemática: sí · Entra escribiendo · Foto: b2-3.png

**b2-14 · Un mínimo mal escrito sube tu pago y no baja**
- Hoy: escribís cuota ₡2,150,000 en vez de ₡215,000. Aunque corregís, tu pago queda en ₡2,370,500 al mes; antes era ₡520,000.
- Plan: que lo de más se mantenga. Al corregir, el pago vuelve a ₡520,000.
- Matemática: sí · Entra escribiendo · Foto: b2-14.png

**b2-13 · Mínimo más grande que el saldo**
- Hoy: debés ₡5,000 y pagás ₡60,000. Hoy y «Tus pagos» ya dicen lo mismo, ₡5,084, pero la fila de Deudas sigue en ₡60,000.
- Plan: que la fila también diga ₡5,084.
- Matemática: sí · Entra escribiendo · Foto: b2-13.png

**b2-7 · Lo de más alcanza para pagar todo de una vez**
- Hoy: el paso 2 ya pregunta «¿Escribiste el total?…» y el paso 5 dice que terminás este mes. Pero tu pago al mes queda en ₡5,056,000 (debés ₡1,120,000).
- Plan: un aviso que no frena. «Con ese monto pagás todas tus deudas de una vez.» / «With that amount you pay off all your debts at once.» Falta decidir qué pago se guarda.
- Matemática: sí · Entra escribiendo · Foto: b2-7.png

## Grupo 3 · Póliza, pagos de céntimos, fechas y día de pago

**b2-5 · Póliza más grande que la cuota**
- Hoy: escribís póliza ₡300,000 con cuota ₡215,000 y la app la baja a ₡215,000 sin decir nada.
- Plan: no guardar. «La póliza tiene que ser menos que la cuota.» / «Insurance must be less than the payment.»
- Matemática: sí · Entra escribiendo · Foto: b2-5.png

**b1-2 · Menos de ₡1 cuenta**
- Hoy: en la bienvenida, «0,01» pasa y Deudas dice «Debés ₡0». Cinco pagos extra de ₡0,01 regalan 3 stickers. Un «Ya pagué» de ₡0,01 ya no marca el mes como pagado.
- Plan: el aviso que ya existe, «Poné un monto mayor que cero.»
- Matemática: sí · Entra escribiendo · Foto: b1-2.png

**b2-15 · Fecha de 1900 en «Ya pagué»**
- Hoy: el pago se guarda y baja el saldo, pero no cuenta para este mes y Hoy sigue pidiendo pagar. Con el 1 de diciembre de 1900 regala 2 stickers.
- Plan: no dejar elegir una fecha anterior al plan. No necesita texto nuevo.
- Matemática: sí · Entra con el calendario; no lo probé con la rueda del iPhone · Foto: b2-15.png

**b1-3 · Día de pago raro en Ajustes**
- Hoy: pegás «15 y 30» y se guarda el 31 sin aviso, y «Por día» puede bajar (en este ejemplo, de ₡3,100 a ₡3,000). «32» queda en 31 y «0» en 1.
- Plan: no guardar y avisar. Hace falta texto nuevo: el que hay habla de la deuda. Propuesta mía: «El día de pago va del 1 al 31.» / «Your payday goes from 1 to 31.» Serviría también en la bienvenida, que hoy usa el de la deuda.
- Matemática: sí · Las letras entran pegando; «32» y «0», escribiendo · Foto: b1-3.png

## Grupo 4 · Stickers regalados y ¿Y si…?

**b2-12 · Stickers por un error de dedo**
- Hoy: escribís salario «650» y ganás 5 stickers. Corregís el salario y los 5 se quedan en el álbum.
- Plan: (a), la que recomienda: se quitan si corregís ese dato. (b): preguntar «¿Seguro? Antes era {antes} y ahora {ahora}.» / «Are you sure? It was {antes} and now it's {ahora}.»
- Matemática: no · Entra escribiendo · Foto: b2-12.png

**b2-8 · ¿Y si…? con el monto borrado**
- Hoy: el campo abre lleno (₡300,000, 10 % o ₡450,000). Si lo borrás, igual responde («Va a Tarjeta»).
- Plan: «Escribí un monto, solo números.» / «Enter an amount, numbers only.»
- Matemática: no · Pasa al borrar el monto · Foto: b2-8.png

**b2-9 · ¿Y si…? «Me entra más» lee mal el porcentaje**
- Hoy: «12,125» lo lee como 12125 % (₡175 millones más al mes). «150» pasa sin preguntar. No guarda nada.
- Plan: «Escribí un porcentaje entre 1 y 100.» / «Enter a percentage from 1 to 100.»
- Matemática: la cuenta en pantalla sale mal, pero no se guarda · Entra escribiendo · Foto: b2-9.png

**b2-10 · ¿Y si…? culpa a tu pago**
- Hoy: tu plan termina, pero con un gasto sorpresa de ₡50 millones dice «Con tu pago de ahora la deuda no empieza a bajar».
- Plan: «Con un gasto así, el plan no termina con tu pago de ahora.» / «With an expense like that, the plan won't finish at your current payment.»
- Matemática: no · Entra escribiendo · Foto: b2-10.png

---

## Anexo técnico

**Cómo se probó.** Playwright, Chromium 1243, 440×956, de día, `beta-prueba` @ b7c29897 (v7.114), reloj fijo en el 30 set 2026. Las hojas se abrieron con funciones (`shPay`, `shDebt`, `shIng`, `shSetField`, `shWhatIf`, `shYearly`, `shEss`, `shBudget`, `wizOpen`). Los campos se llenaron con el teclado de Playwright o pegando con Ctrl+V desde el portapapeles, y «Guardar» se tocó con clic. Los datos son los de ejemplo, con «Préstamo Popular» renombrado a «Préstamo del banco» (P130). Scripts en `/tmp/claude-0/p038/`.

**Lo que ya no está vigente**
- b1-4 y b2-16 (presupuesto): salió de la app publicada (6bl.5, commit 667b86e8). En `borradores/presupuesto.html` sigue igual: «abc» da 0, «1e9» da 19 y «33,333» da 100 %.
- b2-4 (horas): cambió. El rango de 1 a 112 horas a la semana es de 6o.3 e. Que el campo se sacuda sin texto (66-Q7) está en 6o.6, «Decisiones del que construye»: lo decidió quien construyó, no Wil. Todavía se guardan sin aviso «0» (40 h), «abc» (40 h) y «-5» (5 h); eso entra en b1-1.
- b2-11 (largo de nombres): resuelto en el commit 40bb206e (6l N, Wil 3 oct). Tope de 40; comprobado.
- b2-17 (teclado): el plan no proponía cambio. Los montos siguen con `inputmode="decimal"`.

**Detalle por punto**
- **b1-1.** Desde la v7.60 (6l M), los campos de monto borran las letras al escribir o pegar.
  - Aceptan letras la tasa (Armá tu plan y la hoja de la deuda), el día de pago de Ajustes, las horas de Ajustes y «Aumento (%)» de ¿Y si…?.
  - En montos: «650 mil» da 650, «1e9» da 19, «-5000» da 5000 y «12abc» da 12. Un gasto del año con el monto borrado queda en 0.
  - En la tasa: «1e30» da 130 y «-5» da 5.
- **b2-1.** Como el campo borra las letras, «Guardar» ya no las ve. Para avisar, la app tendría que darse cuenta en el momento de borrarlas.
- **b2-2.** Solo se rechaza lo que desborda al pasar a céntimos, unas 307 cifras (6bk.5). 30 nueves se guardan en el salario y en el aguinaldo.
- **b2-7.** a11 (v7.50) quitó del paso 5 los «pagos anotados» falsos, y el paso 2 muestra `wz2_total_q`. Al tocar «Empezar mi plan» queda `S.budget` = 5056000, con `mins()` = 56000.
- **b2-13.** En la v7.50 decían ₡5,083 y ₡5,084. Hoy los dos dicen ₡5,084 (`dueMin`).
- **b2-14.** `if(S.budget<mins())S.budget=mins()` en `debtSave`.
- **b2-5.** `ins=Math.min(min, dIns)` en `debtSave`, y `d.ins=Math.min(d.ins,d.min)` en `wizRead`.
- **b1-2.** `onbNext` y `extraConfirm` solo piden `>0`. Cinco pagos de ₡0,01 dan `extra1`, `s_double` y `extra5`.
- **b2-15.**
  - Ya estaba en g3-deuda-pagos-verificacion.md, línea 39.
  - Para la foto quité por código el pago de setiembre de la tarjeta.
  - El campo muestra «12/01/1900» porque Chromium pone el mes primero.
  - Los stickers dependen de la fecha: el 1 dic 1900 da `s_early` y `s_dec`; el 15 jun 1900 no da ninguno.
  - «Anotar un pago extra» acepta las mismas fechas.
- **b1-3.**
  - «15 y 30» da 31, «32» da 31, «a» y «0» dan 1, «15,5» da 16.
  - Con ₡93,000 libres (lo básico en ₡748,292), «Por día» pasa de ₡3,100 a ₡3,000.
  - **Hallazgo nuevo:** el «Día que toca pagar» de la hoja de la deuda también recorta sin aviso: «15 y 30» da 31, «a» da 1 y vacío da 1.
  - El «Día de pago» de la bienvenida usa `wz_err_due` («El día que toca pagar va del 1 al 31.»), un texto que habla de la deuda.
- **b2-9.** «-10» da 10 %, «1e3» da 13 % y «abc» da ₡0 sin avisar.
- **b2-10.** Según el motor, el plan de hoy termina en 41 meses. Con un gasto de ₡50 millones no termina; con ₡30 millones, sí (215 meses).

**Palabras.** Antes: 2,161. Ahora: unas 2,000 en total (1,060 arriba del anexo).

**Skills (regla 11).**
- `snagly:form-fuzzing`: lo usé para el método (un caso a la vez, juzgar el aviso y no solo que no se caiga, revisar lo guardado al recargar). Dejé fuera su CSV, porque el entregable es este informe.
- `design:ux-copy`: lo usé solo para el texto nuevo de b1-3. Los demás textos son del plan y no los toqué.
- No aplicaban: `artifact-design` (no es una página), `dataviz` (no hay gráficos), `snagly:visual-regression` (no comparo versiones) y los de seguridad (no es una revisión de seguridad).

## Cómo llegué aquí
- **Supuestos:**
  - Pegar en Chromium se parece a pegar en Safari.
  - El teclado de números del iPhone trae coma, pero no letras ni «-».
  - No lo comprobé en el iPhone.
- **Lo que pesé más:** lo que cambia un número guardado sin aviso. Por eso los grupos 1 y 2 van primero.
- **Lo que corregí después de la revisión independiente:**
  - b2-4 no lo decidiste vos.
  - b1-3 necesita texto nuevo y también es matemática.
  - Hay más campos que aceptan letras.
  - b2-7 vuelve a la lista.
  - El campo de b2-8 abre lleno.
  - La foto de b2-9 tenía el nombre viejo de la opción.
- **Duda:** cómo avisar en b2-1 si el campo ya borra las letras.

## Revisión de entrega (regla 12)
- Primera vuelta: agente `revisor-entrega`, modelo Fable, esfuerzo high. Terminó a las 05:23:23Z del 13 nov 2026, después de unos 20 min. Id de la llamada: toolu_01KSjXS6FURbn9z8GP33Zcj3. Veredicto: «no se puede mostrar todavía», con 13 puntos. El fondo se sostuvo con toques reales.
- Los 13 puntos se corrigieron.
- Segunda vuelta: el mismo revisor, Fable en high. Terminó hacia las 05:58Z. Id de la llamada: toolu_015QnkFK5NojNBqbdhPxHS9M. Veredicto: «se puede mostrar, después de cuatro retoques de texto». Doce de los 13 puntos quedaron cerrados. El 13 (sesgos en «Cómo llegué aquí») quedó a medias.
- Los cuatro retoques los hizo App en este archivo: la hora de la revisión, «puede bajar» en b1-3, las dos cosas para decidir arriba y las viñetas en las fichas. Los menores 5, 6 y 9 también.
