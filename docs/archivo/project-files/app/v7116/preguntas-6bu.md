# v7.116, spec 6bu: lo que falta de Wil (13 nov)

Spec en proto/v7116, commit eea0e938. Revisado 3 veces (Fable): «sí, a tarjetas».

## Tarjetas para Wil (4)

**T1. b2-14: al corregir un mínimo mal escrito, ¿a cuánto vuelve el pago al mes?**
Ejemplo: pagás ₡520,000 al mes. Un mínimo de ₡215,000 escrito ₡2,150,000 sube el pago a ₡2,240,500.
- **B (recomendada): vuelve a lo de antes.** Corregido a ₡225,000 → ₡520,000. Corregido a ₡700,000 → ₡790,500.
- A: lo de más se mantiene. ₡225,000 → ₡530,000. ₡700,000 → ₡1,005,000.
Se excluyen: es una u otra. En las dos sale el aviso que ya existe: «Tu pago al mes pasa a ₡520,000.»
Límite: si el error fue al anotar una deuda nueva, o la quitás y la anotás otra vez, corregir no baja el pago.

**T2. Texto nuevo: las horas a la semana fuera de rango o con letras («abc», «-5»).**
Hoy «abc» guarda 40 y «-5» guarda 5.
- **Recomendada:** no guardar y decir «Las horas a la semana van de 1 a 112.» / «Hours per week go from 1 to 112.»
- Otra: no guardar, solo la sacudida de hoy, sin texto.

**T3. Texto nuevo: la tasa que no se entiende («treinta y seis», «-5»).**
Hoy se guardan como 0% y 5%.
- **Recomendada:** no guardar y decir «No entendí esa tasa. Escribila solo con números, por ejemplo 36.» / «I couldn't read that rate. Use numbers only, for example 36.»
- Otra: no guardar, solo sacudida.

**T4. Topes en otras monedas.** (₡50.000.000 al mes y ₡5.000 millones en saldos ya los aprobaste.)
- **Recomendada:** $, € y £: 100,000 al mes, 10,000,000 en saldos, salario de 20 a 100,000. MX$: 2,000,000 al mes, 200,000,000 en saldos, salario de 400 a 2,000,000.
- Otra: los mismos números que en colones para toda moneda.

## Lo que decidió App (se le cuenta, no se pregunta)
1. b2-13: la fila diría «mínimo ₡5,084» y «Sus datos» sigue en ₡60,000 (lo que escribiste). Cuotas y calendario no cambian.
2. b2-7: con compras a cuotas no avisa ni recorta (no se pueden terminar antes). Vale en el paso 5 y en «Cuánto pago al mes». Solo si cambiaste el campo.
3. Al pegar se rechaza «210 mil», «150k», «-5000», «1e9» y dos números. «Total: 12.500» sigue entrando.
4. El aviso que frena se queda abajo hasta que cambiás el campo o cerrás la hoja (hoy se va a los 2,6 s). No comprobado en iPhone con el teclado.
5. Un salario de ₡60.000.000 dice el aviso del salario, no «demasiado grande».
6. Llevan el tope al mes también lo de más y la póliza. Sin tope: aguinaldo, «Ya pagué», «Agregué», «Saqué», «Anotar a mano».
7. La pregunta de la tasa: botones «Sí» y «Cambiar» (ya existen), «360%» sin espacio.
