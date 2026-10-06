# Punto 2 · «Ya pagué» con el interés del mes

Propuesta para el spec (6e5 D, «intereses estimados en Ya pagué»). No se implementa nada todavía (regla 1).
Código leído: `.claude/worktrees/l-cambiar/app/index.html` (v7.56), solo lectura. Spec 6e5 (líneas 137–200). `pruebas/mathcheck.py`.

## En corto

- Hoy, si la persona no toca el campo «Intereses incluidos», **todo el pago cuenta como si bajara la deuda**. El campo arranca en 0.
- Con el ejemplo de la app, pagar el mínimo de la Tarjeta BAC 12 meses seguidos sin tocar ese campo deja la tarjeta **en cero en la app**, mientras en el banco todavía se deben **unos ₡96,000**. En el Carro, la app queda **unos ₡987,000 por debajo** de lo real en un año.
- Recomiendo la **opción A**: el campo arranca con el interés estimado del mes (saldo × tasa ÷ 1200) y una línea dice que es estimado y que el comprobante manda. Es el cambio más chico, no cambia la hoja que ya probaron las personas, y deja el saldo igual al que el plan ya predice.
- Límite honesto: la estimación **no va a coincidir** con el estado de cuenta de una tarjeta. Los bancos cuentan por días entre la fecha de corte y la de pago. En un ejemplo con el método que publica BAC la diferencia es de ₡590 a ₡1,070 sobre ₡18,600 (3–6 %). Por eso se dice «estimado» y se deja cambiar.

---

## 1. Cómo baja hoy el saldo con un pago

Función `shPay(id, amount)` (abre la hoja) y `payConfirm(id)` (guarda). Líneas ~2033–2045 del archivo.

1. La hoja trae:
   - «Monto total pagado» (`pTotal`), con el monto que sugiere Hoy.
   - **Tarjeta:** «Intereses incluidos» (`pInt`) **en 0**.
   - **Préstamo:** «Intereses incluidos» **en 0** y «Pólizas y cargos incluidos» (`pIns`) con la póliza guardada de la deuda (`d.ins`).
   - **Compra a cuotas:** sin campos de intereses (spec 6l: todo baja el saldo).
   - Debajo: «Tu comprobante los muestra. Solo el resto baja la deuda y trae horas a casa.» y la vista previa «Bajan ₡X de {deuda}. Eso son N horas a casa.»
2. Al guardar:
   - capital = total − intereses − póliza;
   - lo que baja la deuda es `k = min(capital, saldo)`; si el pago es mayor que el saldo, lo que sobra se guarda como intereses (6e5 B);
   - se guarda `{id, debt, date, total, interest, ins}` y `saldo = saldo − k`.
3. Las horas en casa salen de la suma de capital de todos los pagos (`principalOf(p) = total − interest − ins`) ÷ (salario ÷ 173).
4. «Deshacer el último pago» devuelve `principalOf(último)` al saldo: queda exacto, sea cual sea el interés anotado.
5. «Me cayó plata extra» (`extraConfirm`) guarda siempre `interest: 0, ins: 0, extra: true`. Está bien: los intereses del mes ya van en el pago regular.
6. El saldo **nunca suma intereses solo**. La app no tiene reloj de intereses: el único lugar donde el interés entra a la cuenta es el campo de «Ya pagué».

Consecuencia: con el campo en 0, la app cree que cada pago baja la deuda completo. Entre mes y mes, el banco suma intereses y la app no.

### Cómo lo hace el motor

`simulate` hace, cada mes y por deuda: `interés = saldo × tasa ÷ 1200` (en céntimos), lo suma al saldo, cobra la póliza del pago y resta el resto. `pruebas/mathcheck.py` reimplementa exactamente eso (`it = cents(max(balance,0)*apr/1200)`).

Por eso el plan y «Ya pagué» hoy **no hablan igual**: el plan dice «después de este mes la BAC debe ₡583,100»; si anotás el mínimo sin tocar el campo, la app pone ₡564,500. Es la causa de lo que el spec 6e5 D ya anota: «después de "Ya pagué" esas fechas pueden salir un mes antes».

---

## 2. Cuánto se equivoca hoy (datos de ejemplo de la app)

Deudas del ejemplo: Tarjeta BAC ₡620,000 al 36 %, mínimo ₡55,500; Préstamo Popular ₡6,400,000 al 18 %, cuota ₡165,000; Carro ₡9,200,000 al 11.5 %, cuota ₡215,000 con póliza ₡18,000. Salario ₡1,450,000 → la hora vale 1,450,000 ÷ 173 = ₡8,381.50.

| Deuda | Interés estimado del mes | Baja hoy (campo en 0) | Baja con el estimado | Horas hoy | Horas con estimado |
|---|---|---|---|---|---|
| Tarjeta BAC | 620,000 × 36 ÷ 1200 = **₡18,600** | 55,500 | 55,500 − 18,600 = **₡36,900** | 6.6 | 4.4 |
| Préstamo Popular | 6,400,000 × 18 ÷ 1200 = **₡96,000** | 165,000 | 165,000 − 96,000 = **₡69,000** | 19.7 | 8.2 |
| Carro | 9,200,000 × 11.5 ÷ 1200 = ₡88,166.67 → **₡88,167** | 215,000 − 18,000 = 197,000 | 215,000 − 88,167 − 18,000 = **₡108,833** | 23.5 | 13.0 |

Hoy la app cuenta 1.5 veces lo real en la BAC, 2.4 veces en el Popular y 1.8 veces en el Carro («casi el doble» del spec es correcto).

**Un año pagando solo el mínimo, sin tocar el campo** (cálculo mes a mes, interés redondeado a colones):

- BAC: lo real = saldo × 1.03 − 55,500 cada mes → **₡96,314** después de 12 meses. La app: 620,000 − 12 × 55,500 → **₡0** (llega a cero en el mes 12). La app diría «la pagaste» y el banco te sigue cobrando.
- Carro: lo real → **₡7,822,916**. La app → **₡6,836,000**. Diferencia **₡986,916**.

Eso también infla las horas en casa, los logros y los stickers. Es el error de matemática más grande que queda abierto en «Ya pagué».

---

## 3. Lo que hacen los bancos (y por qué no va a cuadrar exacto)

### Tarjetas

Según el folleto explicativo de BAC (fuente 1, versión 9, 2025):

- Los intereses corrientes «corresponden a los intereses calculados sobre los saldos al corte del estado de cuenta del mes anterior».
- Fórmula (cita del folleto, reordenada):
  - A = (deuda real × tasa) × días de la fecha de corte a la fecha de pago ÷ 30
  - B = (nueva deuda × tasa) × días de la fecha de pago a la nueva fecha de corte ÷ 30
  - intereses corrientes = A + B
  - «deuda real» = saldo al corte anterior menos intereses y cargos de ese corte; «nueva deuda» = deuda real menos lo que el pago amortizó.
- Hay 14 días entre el corte y la fecha de pago.
- Si pagás de contado en la fecha, se reversan los intereses del período (compras del mes).
- El estado de cuenta desglosa cuánto del pago mínimo es intereses y cuánto va al principal. **Esto importa: la persona ya tiene el número exacto en el papel.**

Según las definiciones del Reglamento de Tarjetas de Crédito y Débito, Decreto 35867-MEIC (fuente 2; texto **no comprobado directamente**, lo leí citado en resultados de búsqueda porque el sitio oficial está bloqueado desde aquí): los «intereses corrientes del período» se calculan desde la fecha de compra hasta la fecha de corte; el estado de cuenta debe traer en rubros separados la tasa aplicada, el monto de intereses, el pago mínimo, el pago de contado y los pagos hechos.

**Ejemplo con el método de BAC** (mi lectura: «tasa» es la mensual, 36 % ÷ 12 = 3 %, porque la fórmula divide los días entre 30; **no comprobado** con un estado de cuenta real):

- Tarjeta con ₡620,000 al corte, sin compras nuevas, pago del mínimo ₡55,500 que amortiza 55,500 − 18,600 = ₡36,900 → nueva deuda ₡583,100. Ciclo de 30 días.
- Pagando el día 14 (fecha límite): A = 620,000 × 0.03 × 14 ÷ 30 = **₡8,680**; B = 583,100 × 0.03 × 16 ÷ 30 = **₡9,329.60**; total **₡18,009.60**. La estimación de la app (₡18,600) se pasa por **₡590** (3 %).
- Pagando el día 1 después del corte: A = ₡620; B = 583,100 × 0.03 × 29 ÷ 30 = ₡16,909.90; total **₡17,529.90**. Se pasa por **₡1,070** (6 %).
- Con compras nuevas sin pagar de contado, el banco cobra además intereses del período sobre esas compras: la estimación se queda corta. La app no sabe de compras.

Conclusión: para tarjetas, la estimación mensual **casi nunca** coincide con el estado de cuenta. Se equivoca en unos pocos por ciento hacia los dos lados. Equivocarse un 3–6 % es mucho mejor que equivocarse un 100 % (lo de hoy), pero hay que decir «estimado».

### Préstamos

Cuota fija con intereses sobre el saldo del préstamo, mensual. Lo usual es que el comprobante desglose intereses, póliza y amortización. **No comprobado con fuente primaria** en esta ronda (no conseguí reglamento ni folleto de préstamo). La estimación debería quedar más cerca que en tarjetas (no hay compras), pero cambia con: días del mes (30/360 o días reales), tasas variables (TBP + margen) y atrasos.

### Tope legal («No la sé»)

Segundo semestre 2026: 36.48 % en colones y 30.11 % en dólares para créditos que no son microcrédito; microcrédito 51.51 % colones (fuentes 3 y 4). La app ya usa 36.48 % y 30.11 %.

---

## 4. Opciones

Las tres comparten la misma regla de cálculo (sección 5). Cambia cuánto se ve.

### Opción A · El campo arranca con el estimado (la del spec) — **recomendada**

- La hoja es la misma de hoy. «Intereses incluidos» arranca en el estimado en vez de 0.
- Debajo, una línea: «Estimado con tu tasa (36 %). Tu comprobante dice el número exacto: si es otro, cambialo.»
- La vista previa ya existente se mueve sola: «Bajan ₡36,900 de Tarjeta BAC. Eso son 4 horas a casa.»
- Pro: cambio mínimo; la hoja que las personas ya entendieron (la prueba con 10 personas dio «Ya pagué» como tarea que salió bien) no cambia de forma; la persona ve el número y lo puede corregir.
- Contra: un número dentro de un campo se lee como un dato. Por eso va la línea «estimado».

### Opción B · El reparto se hace solo y los campos se esconden

- La hoja pide solo el monto y la fecha. Debajo: «De ₡55,500, unos ₡18,600 son intereses (estimado). Bajan ₡36,900 de Tarjeta BAC: 4 horas a casa.» y un enlace «Corregir con mi comprobante» que abre los campos.
- Pro: más simple a primera vista (dos campos en vez de tres o cuatro).
- Contra: cambia una hoja que funciona; esconde algo que la persona debería mirar; necesita textos y prueba con personas nuevos. Para la beta es más riesgo que ganancia.

### Opción C · El campo sigue en 0, pero la app avisa

- Si el campo de intereses queda en 0 y la deuda tiene tasa, debajo sale: «Con tu tasa, unos ₡18,600 de este pago son intereses.» y un botón «Usar ₡18,600».
- Pro: no pone números que la persona no escribió.
- Contra: si no toca el botón, el error de hoy sigue igual. Depende de que lea. Para nuestro público, lo que no se hace solo, no se hace.

### No es opción, pero ayuda: actualizar el saldo con el estado de cuenta

Ninguna estimación evita el desvío para siempre. Lo que lo corrige es que la persona ponga el saldo del estado de cuenta de vez en cuando («Cambiar» el saldo en la hoja de la deuda ya existe). Queda para el check-in mensual que está en pendientes (después de la beta). No es parte de esta decisión.

---

## 5. La regla de cálculo (para A, B o C)

1. **Base:** el saldo de la deuda al inicio del mes del pago. Para el primer pago del mes es el saldo de hoy.
2. **Estimado** = saldo × tasa ÷ 1200, redondeado a colones enteros. Es el mismo número que suma el motor en su mes 1 (diferencia de céntimos por el redondeo).
3. **Solo en el primer pago regular del mes** de esa deuda (según la fecha del pago, no la de hoy). Si ya hay otro pago regular ese mes, arranca en 0 y lo dice. Si la persona cambia la fecha a otro mes, se recalcula.
4. **«Me cayó plata extra»:** sin cambios (interés 0). El interés del mes ya va en el pago regular.
5. **Tope:** el estimado nunca pasa de total − póliza. Si el pago no alcanza para los intereses, el campo queda en total − póliza, capital 0, y sale una línea que lo dice. La app no hace crecer la deuda (no lo hace hoy tampoco); el aviso «Tu pago no cubre los intereses» de Deudas ya existe.
6. **Si la persona escribió en el campo, la app no lo vuelve a tocar** aunque cambie el monto (la app ya tiene `edited()`).
7. **Tarjeta:** un campo (intereses). **Préstamo:** intereses estimados + la póliza guardada (como hoy). **Compra a cuotas:** sin cambios, sin campo.
8. **Tasa «No la sé»** (`aprUnknown`): se estima con el tope legal (36.48 % o 30.11 %) y la línea lo dice. Es el lado seguro: la app cuenta menos avance del real, nunca más. Ojo con préstamos grandes: el Préstamo Popular con «No la sé» daría 6,400,000 × 36.48 ÷ 1200 = ₡194,560, más que la cuota de ₡165,000 → capital 0 → 0 horas. Correcto según la regla, pero desanima: la línea tiene que invitar a buscar la tasa en el comprobante.
9. **Tasa 0 %** (préstamo de familia): estimado 0. Igual que hoy.
10. **Pago que deja la deuda en cero:** la regla de 6e5 B sigue (lo que pasa del saldo cuenta como intereses).
11. **Pagos viejos no cambian.** Nada se recalcula para atrás. Los saldos e historiales de hoy quedan igual; solo los pagos nuevos usan el estimado. (Recalcular para atrás cambiaría horas y stickers ya ganados: no.)

### Deshacer

No cambia: devuelve `principalOf(pago)` al saldo, queda exacto con o sin estimado. Hay que probarlo igual.

### Respaldo entre dos teléfonos

- El interés queda guardado dentro del pago, viaja con él. El saldo se fusiona por diferencias (`merge3` con `balance`: l + r − base), así que dos pagos a deudas distintas, o al mismo en meses distintos, cuadran.
- **Riesgo que queda:** si en el mismo mes cada teléfono anota un pago a la **misma** deuda antes de que llegue el del otro, los dos se creen «el primero del mes» y los dos estiman intereses. El interés del mes cuenta doble (en la BAC, ₡18,600 de menos en lo que bajó). Pasa con parejas que pagan la misma tarjeta. Opciones: aceptarlo y dejar que el comprobante lo corrija; o, al fusionar, si quedan dos pagos regulares del mismo mes y deuda con estimado, avisar. Recomiendo aceptarlo para la beta y anotarlo. **No comprobado** con `synctest`.

### Deuda de la bienvenida («Todas mis deudas»)

Tiene tasa supuesta 20 % (`aprAssumed`). Se estimaría con 20 % sobre la suma de todas las deudas. **Duda:** ¿la línea dice «con 20 %, una tasa supuesta»? Ver «dudas».

---

## 6. Textos nuevos (ES / EN)

Todos con clave propia en el diccionario, sin armar frases con pedazos (regla 7). Los nombres de deuda van con `esc()` (regla 6).

| Clave (propuesta) | Español | English |
|---|---|---|
| `pay_int_est` | Estimado con tu tasa ({apr} %). Tu comprobante dice el número exacto: si es otro, cambialo. | Estimated with your rate ({apr}%). Your receipt shows the exact number: if it is different, change it. |
| `pay_int_est_guess` | Estimado con {apr} %, el máximo legal, porque no sabés tu tasa. Tu comprobante dice el número exacto. | Estimated at {apr}%, the legal maximum, because you do not know your rate. Your receipt shows the exact number. |
| `pay_int_done` | Los intereses de este mes ya están en tu pago del {date}. | This month's interest is already in your payment on {date}. |
| `pay_int_over` | Este pago no alcanza para los intereses del mes (unos {interest}): la deuda no baja. | This payment does not cover this month's interest (about {interest}): the debt does not go down. |
| `pay_int_card` (opcional, solo tarjetas) | El banco cuenta los intereses por día, así que el de tu estado de cuenta puede ser un poco distinto. | The bank counts interest by the day, so the one on your statement may be a little different. |

Solo opción B: `pay_split` «De {total}, unos {interest} son intereses (estimado).» / "Of {total}, about {interest} is interest (estimated)." y `pay_fix` «Corregir con mi comprobante» / "Correct it with my receipt".
Solo opción C: `pay_int_nudge` «Con tu tasa, unos {interest} de este pago son intereses.» / "With your rate, about {interest} of this payment is interest." y `pay_int_use` «Usar {interest}» / "Use {interest}".

Para A recomiendo `pay_int_est`, `pay_int_est_guess`, `pay_int_done` y `pay_int_over`. `pay_int_card` lo dejaría fuera (más texto; la palabra «estimado» ya lo cubre). El `pay_hint` de hoy se queda.

---

## 7. Pruebas y cambios en `mathcheck`

Una prueba nueva (por ejemplo `pruebas/interestest.py`, con `assert` y reloj fijo). Cada caso tiene que **fallar con v7.56** (donde el campo arranca en 0) y que lo diseñe alguien distinto de quien lo construya (regla 12).

1. Tarjeta BAC del ejemplo: el campo arranca en 18600; la vista previa dice ₡36,900. (Falla hoy: arranca en 0.)
2. Carro: intereses 88167 y póliza 18000; capital 108833.
3. Compra a cuotas: sin campo de intereses (no cambia; prueba de que no se rompe).
4. «No la sé» en colones: estima con 36.48 y muestra `pay_int_est_guess`; en dólares, con 30.11.
5. Segundo pago regular del mismo mes y deuda: arranca en 0 y muestra `pay_int_done`. Cambiar la fecha al mes anterior (sin pagos ese mes) lo vuelve a estimar.
6. «Me cayó plata extra»: interés guardado 0 (igual que hoy).
7. Pago menor que el estimado: el campo queda en total − póliza, capital 0, línea `pay_int_over`, y se puede guardar.
8. La persona escribe 17,530 en intereses y después cambia el monto: el campo no vuelve al estimado.
9. Deshacer después de un pago con estimado: saldo exacto, al céntimo.
10. Pagos viejos: cargar el ejemplo, abrir la app; ningún pago guardado ni saldo cambia.
11. Dos teléfonos (`servidor/local.mjs`): pagos a deudas distintas el mismo mes cuadran; el caso de la misma deuda queda documentado como límite conocido (la prueba imprime cuánto se cuenta doble).
12. 320, 360 y 390 px, día y noche: la línea nueva no saca nada de pantalla (`margenestest`, `botonestest`).
13. Paridad ES/EN (ya la verifica `invariantes.py`).

**En `mathcheck.py`:**

- Agregar `est_interest(balance, apr) = round(balance × apr / 1200)` escrito desde el spec, no copiado del código.
- Caso nuevo, «anotar lo que dice Hoy»: para N escenarios, la prueba anota en la app cada fila de «Pagos de este mes» con los valores que la hoja trae puestos, sin tocarlos. Los saldos que quedan tienen que ser los del mes 1 de la reimplementación de Python (tolerancia de 1 colón por el redondeo). Esto cierra el hueco de 6e5 D: después de «Ya pagué» el plan ya no sale un mes antes. Hoy este caso falla (los saldos quedan más bajos).
- El motor `simulate` no cambia. Las 240 + 400 comparaciones de hoy siguen igual.

---

## 8. Recomendación

**Opción A** para la beta, con los cuatro textos de la tabla (sin `pay_int_card`).

Por qué:
- Arregla el error grande (en un año, la app dice «BAC pagada» y el banco cobra ₡96,000) con el cambio más chico.
- La hoja no cambia de forma: la tarea que salió bien en la prueba con personas sigue igual.
- El saldo después de «Ya pagué» queda igual al que el plan ya promete. La app habla igual en todas partes.
- Equivocarse un 3–6 % en una tarjeta, y decirlo, es honesto. Equivocarse 50–140 %, sin decirlo, no.

Lo que hay que aceptar: las horas y los stickers llegan más despacio que hoy. Es lo correcto (§9: nunca mostrar un logro antes de ganarlo), pero es un cambio que la persona va a sentir. Probar B con 5 personas después de la beta, si A confunde.

Lo que decide Wilmer:
1. A, B o C.
2. ¿Va `pay_int_card`?
3. ¿Se acepta el riesgo de dos teléfonos en la misma deuda y el mismo mes?
4. La deuda de la bienvenida con tasa supuesta de 20 %: ¿se estima o se deja en 0?

---

## Fuentes

1. **BAC Credomatic, «Folleto explicativo tarjeta de crédito», versión 9** — https://www.baccredomatic.com/sites/default/files/2025-07/cr_folleto_explicativo_tarjeta_de_credito.pdf
   Publica: el banco emisor. Primaria para el método de BAC (es lo que BAC dice a sus clientes que hace); no es norma ni vale para otros bancos. Sesgo: documento comercial, pero describe su propio cálculo. Fecha: carpeta de julio 2025. Leído completo (texto extraído del PDF). La interpretación de «tasa» como mensual es mía: **no comprobada**.
2. **Reglamento de Tarjetas de Crédito y Débito, Decreto 35867-MEIC (2010)** — https://pgrweb.go.cr/scij/Busqueda/Normativa/Normas/nrm_texto_completo.aspx?param1=NRTC&nValor1=1&nValor2=67564&nValor3=94010&strTipM=TC
   Publica: Procuraduría General (SCIJ), fuente oficial y primaria. **No la pude abrir** (el sitio está bloqueado desde este entorno; también vLex e INA). Las definiciones que cito (intereses del período desde la compra hasta el corte; rubros del estado de cuenta) vienen de resultados de búsqueda que la citan: **no comprobado**. Tampoco comprobé si sigue vigente o si fue reformado. Hay que leerla antes de llevar esto al spec.
3. **Delfino.cr, «Topes de usura tendrán ajustes mixtos para el segundo semestre», 3 de julio de 2026** — https://delfino.cr/2026/07/topes-de-usura-tendran-ajustes-mixtos-para-el-segundo-semestre
   Publica: medio digital costarricense. Secundaria (cita al BCCR). Da 36.48 % colones, 30.11 % dólares, 51.51 % microcrédito colones. Coincide con lo que ya usa la app.
4. **La Nación / búsqueda sobre tasas máximas 2026** — https://www.nacion.com/economia/estas-son-las-tasas-maximas-para-tarjetas/LWEQS7P2BBDW5MMM2ZZ4QYKI6E/story/
   Secundaria; solo la vi en resultados de búsqueda, no la abrí. Confirma que las tarjetas no son microcrédito y les aplica el tope general.
5. **Ley 7472, artículos 36 bis (tasa máxima) y 44 bis (tarjetas; reformado por la Ley 9859)** — https://sinalevi.go.cr/ResultadosNormativa/Informacion?param1=91663&param2=121084&param3=1&param4=
   Primaria oficial. **No la pude abrir** (bloqueada). Lo que digo de ella (que el 44 bis exige detallar en el estado de cuenta las comisiones y la tasa cobrada) viene de un resumen de búsqueda: **no comprobado**.
6. **BCCR, publicación oficial de tasas máximas** — no la abrí en esta ronda (el enlace al reglamento de tarjetas de pago devolvió 404). Para el spec conviene citar la publicación del BCCR en La Gaceta, no la prensa.

No busqué folleto de préstamos de ningún banco: lo que digo de préstamos es **no comprobado**.

---

## Cómo llegué aquí

- **Supuestos:** que la persona escribe el saldo de su estado de cuenta cuando anota la deuda; que el «mínimo» que paga ya incluye los intereses del mes; que «tasa» en la fórmula de BAC es mensual (por el ÷30); que los demás bancos hacen algo parecido a BAC (no lo comprobé); que la beta no tiene muchas parejas pagando la misma tarjeta el mismo mes.
- **Qué pesé más:** que el saldo de «Ya pagué» quede igual al del motor (la regla 10: la matemática es lo más importante, y el spec 6e5 D ya marca que las fechas salen un mes antes). Después, no cambiar una hoja que salió bien con personas. Por eso A sobre B, aunque B es más simple a primera vista.
- **Dónde tengo dudas:** (1) no pude leer las normas oficiales (SCIJ y Sinalevi bloqueados); lo de la ley y el reglamento es de segunda mano; (2) el ejemplo con el método de BAC es mi aplicación de su fórmula, sin un estado de cuenta real para comparar; (3) cómo reacciona la gente al ver menos horas por pago: no lo sé, hay que probarlo; (4) la deuda de la bienvenida con 20 % supuesto: estimar ahí puede ser más ruido que ayuda; (5) el caso de dos teléfonos no lo corrí.
- **Sesgos que pudieron influir:** prefiero lo que ya está en el spec (la propuesta de A venía de 6e5 D), y eso pudo hacerme ver menos a B. El único folleto que leí completo es de BAC, el banco del ejemplo de la app: pude haber generalizado su método. Y me apoyo en mis propias cuentas; la tabla y el año de mínimos los calculé con un script corto, no con la app ni con `mathcheck`.
