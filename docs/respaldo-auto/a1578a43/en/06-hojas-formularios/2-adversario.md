# 06-hojas-formularios · adversario (app en inglés, v7.49)

Script: `adv/adv.py` y `adv/adv4.py`, salida en `adv/adv.json`, capturas en `adv/shots/`. Chromium 1194, 390×844, `file://` (sin servidor), reloj fijo **2026-09-30 10:00 America/Costa_Rica**, datos de ejemplo «base». Corrí cada caso **en inglés y en español** para ver si es de inglés o de la app. Cero errores de consola.

## Veredictos

### T1 · duplicado (de R8-01; misma causa y arreglo que 01-bienvenida-T1)
- Reproducido igual: `900K`→`S.salary=900`, `1.2M`→1.2, `900 mil`→900. Today: «3,117,844 h · ₡16,220,000 · at ₡5 an hour». `S.earned` suma `h173,h346,h519,h1038,h2076` y siguen ahí después de poner `900,000` (`adv/shots/en-t1-900K.png`).
- **Igual en español** («a ₡5 la hora»; `900 mil` es hábito tico). No es de inglés.
- Por qué no lo cuento como nuevo: el defecto es que `num()` bota las letras en silencio. R8-01 ya lo reporta para «texto pegado» y nombra Ajustes entre los campos afectados; 01-bienvenida-T1 lo reporta con `k/M/mil` y propone el mismo arreglo (error si quedan letras). Que los logros se queden es **regla del spec** (línea 161: «un logro ganado no se pierde aunque cambie el salario»), no un defecto aparte.
- Lo que sí aporta y hay que llevar al arreglo conjunto: R8-02 dice «Salario y horas sí se protegen», y es falso (solo del 0). El salario es el campo donde el error pega más fuerte (5 logros de una vez). Sumar `sSal` con `900K`/`900 mil` a la prueba del arreglo de `num()`.

### T2 · exagerado (media → baja); igual en español
- Reproducido: Money → Marchamo → Change → «Remove from my plan»: `S.yearly` pierde Marchamo, `#confirm` no se abre, no hay «Undo». En español, «Quitar de mi plan» igual.
- Lo que no se sostiene: el spec, línea 83, **no** pide confirmar todo lo destructivo; dice que *cuando* hay confirmación va en la hoja propia y no con `confirm()`. La revisión de 6e8 (spec, línea 356) revisó «gastos del año» y no lo marcó.
- Lo que baja el riesgo: el botón está en otra fila, 16 px debajo de «Save», con borde y 52 px de alto; solo se llega entrando a «Change». Se pierde un gasto de tres campos que se vuelve a escribir en segundos (y el «Ya lo pagué» de ese año).
- Sigue siendo una incoherencia real (la deuda sí pregunta). El texto `remove_confirm` («Remove {name} from your plan? …») casi sirve, salvo «This records no payment.».

### T3 · se sostiene (media); igual en español y peor
- Reproducido: `twenty`, `don't know`, `N/A` → sin error, paso 2, `apr:0, aprUnknown:false`. En español `veinte`, **`no sé`** y `NS` → lo mismo.
- Es más grave de lo que dice el tester: escribir «no sé» en el campo es lo natural para quien no vio la casilla, y la app guarda **0 %** en vez del tope legal que da «No la sé».
- No es duplicado: R8 revisó Armá tu plan y lo dio por bueno («Armá tu plan valida saldo, tasa…»); R8-02/03 son otras hojas. Mismo arreglo (`numOk`).

### T4 · refutado (lo produce el script, no la app)
- El tester abrió la hoja con `shPay('d3')` **sin monto**. Ningún botón de la app hace eso: el único camino es `case 'pay'` → `shPay(id,b.dataset.amount)`, y todos los «I paid» llevan `data-amount`.
- Tocando de verdad «I paid» de Carro en Today (inglés y español): total prellenado `215000`, vista previa «₡197,000 comes off Carro. That is 24 hours home.», sin rojo.
- Busqué el caso borde (pago parcial que deja menos que la póliza): después de pagar ₡200,000, Carro ya no muestra «I paid» (por R1-01), así que tampoco se llega. El rojo solo sale si la persona borra el total, que es R8-07.

### T5 · se sostiene (baja); igual en español
- Reproducido: `₡1,000` en Préstamo Popular (hora = ₡8,382) → «₡1,000 comes off Préstamo Popular. That is 0 hours home.» / «Eso son 0 horas a casa.». La cuenta es correcta (redondea igual que el tarrito); lo discutible es la frase. Pagos tan chicos son raros. Texto nuevo: decide Wilmer.

### T6 · se sostiene (baja), con una corrección
- Reproducido: `<input id="dDue" inputmode="decimal" value="5">`: el `inputmode="numeric"` se pierde (atributo repetido).
- Falso que «así se llega a R8-05»: `debtSave` redondea el día (`Math.round`), `15.5` queda en **16**. R8-05 es del día de pago en Ajustes (`sPay`). Lo único que pasa es que el iPhone muestra la tecla decimal de más. Igual en español.

### T7 · refutado (es lo que pide el spec)
- El código es como dice el tester (cuatro campos con `numeric`), pero es a propósito: el spec, línea 101, pide «teclado numérico» en la bienvenida (`onbIn`), y la investigación del paso 2 (`docs/investigacion/2026-09-28/5-paso-2.md`, tabla «Teclado») pide `inputmode="numeric"` para lo de más al mes (`wBudget`), citando GOV.UK. Son montos redondos (total de deuda, lo de más al mes, aporte al ahorro, aguinaldo) donde los centavos no cambian nada. No es de inglés: la moneda $ existe en los dos idiomas. Si Wilmer quiere uniformar, es decisión de diseño, no un defecto.

### T8 · exagerado; no es de inglés
- Los mismos cuatro nombres están en español: «Tasa anual %» (`f_apr`), «Tasa de interés al año (%)» (`wz_rate_l`), «Tasa al año» (`dv_apr`), «tasa {apr}% al año» (`tot_row`). Y `r_honest` dice «Tocá «Cambiar» en «Lo básico»» mientras la fila dice «Lo básico (tu cálculo)». El inglés solo copia al español.
- «Essentials» sin «(your estimate)» se entiende sin problema: la pastilla «Change» está en esa fila. Es un tema de consistencia de textos, menor, para el mismo lote que 03-deudas-plan-T4.

## Cómo llegué aquí
- **Supuse** que un hallazgo solo vale si se llega tocando la app como una persona. Por eso repetí T4 con clics reales y así cayó: el script del tester llamaba la función sin el monto que siempre le pasa el botón.
- **Pesé más** el spec escrito que la intuición: la línea 161 (logros que se quedan) le quita a T1 lo «nuevo», la línea 83 no dice lo que el tester le atribuye en T2, y la línea 101 más la investigación del paso 2 explican T7.
- **Corrí todo en los dos idiomas:** T1, T2, T3, T5, T6 y T8 pasan igual en español; ninguno es un problema del inglés.
- **Dudas:** en T1 elegí «duplicado» porque el defecto y el arreglo son los de R8-01/01-bienvenida-T1; alguien podría llamarlo «se sostiene» por el camino del salario. Lo dejo dicho para que el arreglo conjunto incluya `sSal`. No probé en un iPhone real (teclados de T6/T7).
- **Sesgos:** como adversario busqué bajar; en T3 terminé subiéndolo (el «no sé» escrito es probable). No encontré base para tumbar T5 ni T6.
