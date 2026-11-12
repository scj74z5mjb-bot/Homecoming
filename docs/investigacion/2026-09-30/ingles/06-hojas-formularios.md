# 06 · Hojas y formularios (app en inglés) — síntesis y verificación

Reproduje yo mismo todo lo alta/media y todo lo que estaba en disputa con `sint/s.py` (Chromium 1194, 390×844 salvo C4, datos de ejemplo `base` en inglés, reloj fijo en **2026-09-30 10:00 −06:00**). Resultados en `sint/s.json`, capturas en `sint/shots/`. Sin errores de consola en ninguna corrida.

## Lo que queda

**06-T1 · alta · CONFIRMADO — En Settings, «900K» deja el salario en ₡900 y regala 5 logros para siempre.**
Medí: `900K` → `S.salary=900`, Today «3,117,844 h · ₡16,220,000 · at ₡5 an hour», aviso «New achievement: A month of your life». `1.2M` → 1.2 («at ₡0 an hour»). Los logros h173, h346, h519, h1038 y h2076 siguen después de poner 900,000 (el spec, línea 161, dice que un logro no se pierde). Misma causa que R8-01 y 01-bienvenida-T1 (`num()` bota las letras sin avisar): se arregla en el mismo lote. Lo nuevo: R8-02 dice «Salario y horas sí se protegen», y es falso; solo se protegen del 0. Sumar `sSal` a la prueba del arreglo conjunto. Pasa igual en español: no es de inglés.

**06-C3 · media · CONFIRMADO — «I paid» con un cero de más cierra la deuda y anota ₡5,580,000 de intereses.**
Tarjeta BAC (₡620,000) → total 6,200,000. La vista previa solo dice «₡620,000 comes off Tarjeta BAC. That is 74 hours home.». Se guarda `{total:6200000, interest:5580000}`, saldo 0 y «New achievement: One debt down». «Extra money came in» sí frena este caso con `extra_over`. R8 lo dio por diseño («lo que sobra va a intereses»); lo nuevo es que no hay ningún aviso cuando la diferencia es absurda. Texto nuevo: decide Wilmer.

**06-C2 · media · CONFIRMADO — «1st and 15th» como día de pago y «10/15» como día de cobro quedan en 31, sin error.**
Settings `sPay`=«1st and 15th» → `S.payday=31`, Tu plata dice «…until the 31st.». Change de deuda `dDue`=«10/15» → due pasa de 5 a 31 y la hoja se cierra. Armá tu plan sí lo rechaza con «The due day goes from 1 to 31.». Distinto de R8-05 (decimales). Arreglo: reusar `wz_err_due` (existe en los dos idiomas); qué hacer con quincenas lo decide Wilmer.

**06-C1 · media · CONFIRMADO — «Hours you work a month» acepta 40 o 1730 sin aviso; 1730 regala 3 logros permanentes.**
40 → Today «447 h · … at ₡36,250 an hour». 1730 → «19,352 h … at ₡838 an hour» y h173, h346, h519 ganados, que siguen al volver a 173. Aviso de rango y pista (173 = 40 h a la semana): textos nuevos, decide Wilmer.

**06-T3 · media · CONFIRMADO — Armá tu plan acepta una tasa en palabras y la guarda como 0 %.**
«twenty» e «I don't know» (escrito, sin marcar la casilla) → pasa al paso 2 con `apr:0, aprUnknown:false`, sin error. No es duplicado: R8 dio por bueno Armá tu plan. Arreglo sin texto nuevo: mostrar `wz_err_rate` si la tasa no se entiende.

**06-T2 · baja · CONFIRMADO — Quitar un gasto del año no pregunta ni deja deshacer.**
Marchamo desaparece al primer toque; `#confirm` no se abre. Bajé de media a baja: la línea 83 del spec no exige confirmar todo, solo dice cómo confirmar; el botón está aparte (Change → abajo) y se pierden tres campos. La incoherencia con quitar una deuda (que sí pregunta) es real. Texto nuevo: decide Wilmer.

**06-T5 · baja · CONFIRMADO — Un pago de menos de una hora dice «That is 0 hours home.»**
«₡1,000 comes off Préstamo Popular. That is 0 hours home.». La cuenta está bien; es la frase. Texto nuevo: decide Wilmer.

**06-C4 · baja · CONFIRMADO — En horizontal, Settings abre desplazada.**
667×375: título en y=−132; 568×320: y=−162; foco en `sName`. `openSheet` enfoca el primer campo sin `preventScroll`. En iPhone vertical no pasa. Cambia comportamiento al abrir (quitar el foco automático): decide Wilmer.

**06-T6 · baja · CONFIRMADO — El día de cobro en Change abre el teclado decimal.**
`<input id="dDue" inputmode="decimal" value="5">`: `field()` pone el suyo antes del que se pasa. El efecto es solo la tecla decimal de más; no lleva a R8-05 (debtSave redondea). Arreglo de código sin cambio visible.

**06-T8 · baja · CONFIRMADO (textos) — La tasa tiene cuatro nombres y el recibo cita «Essentials» recortado.**
«Annual rate %», «Interest rate per year (%)», «Yearly rate», «rate {apr}% a year»; r_honest dice «Tap “Change” on “Essentials”», la fila dice «Essentials (your estimate)». El español tiene lo mismo: no es de inglés. Va en el mismo lote que 03-deudas-plan-T4.

**06-C5 · baja · PLAUSIBLE — Enter no hace nada en las hojas; «Name» de deuda sin `autocomplete="off"`.**
Medí: Enter en `pTotal` deja 5 pagos y la hoja abierta; los campos no tienen `autocomplete` ni `enterkeyhint`. Que Safari ofrezca «AutoFill Contact» no lo vi (sin iPhone). Que Enter guarde cambia comportamiento: decide Wilmer.

## Descartados

- **06-T4 — «I paid» de Carro abre con error rojo.** Con un toque real desde Today, los dos botones traen `data-amount="215000"`: total lleno y vista previa «₡197,000 comes off Carro. That is 24 hours home.». El rojo solo sale llamando `shPay('d3')` sin monto (lo hizo el script) o si la persona borra el total, y eso ya es R8-07.
- **06-T7 — cuatro montos con `inputmode="numeric"`.** Es a propósito: el spec (línea 101) pide teclado numérico en la bienvenida y la investigación del paso 2 recomienda `numeric` (GOV.UK). No lo probé en iPhone. Queda como nota: con la moneda en $ no se pueden escribir centavos ahí; si importa, lo decide Wilmer.

## Tabla final

| id | título corto | sev. | estado | lo corrí | decide Wilmer |
|---|---|---|---|---|---|
| 06-T1 | «900K» en salario → ₡900 y 5 logros | alta | CONFIRMADO (causa de R8-01) | sí | sí |
| 06-C3 | «I paid» con un cero de más → ₡5.58 M de intereses | media | CONFIRMADO | sí | sí |
| 06-C2 | «1st and 15th» / «10/15» → día 31 | media | CONFIRMADO | sí | sí |
| 06-C1 | horas 40 o 1730 sin aviso, 3 logros | media | CONFIRMADO | sí | sí |
| 06-T3 | tasa en palabras → 0 % en Armá tu plan | media | CONFIRMADO | sí | no |
| 06-T2 | quitar gasto del año sin confirmar | baja | CONFIRMADO | sí | sí |
| 06-T5 | «That is 0 hours home.» | baja | CONFIRMADO | sí | sí |
| 06-C4 | Settings desplazada en horizontal | baja | CONFIRMADO | sí | sí |
| 06-T6 | dDue con teclado decimal | baja | CONFIRMADO | sí | no |
| 06-T8 | cuatro nombres de la tasa; «Essentials» | baja | CONFIRMADO | sí (grep) | sí |
| 06-C5 | Enter y autollenado en hojas | baja | PLAUSIBLE | en parte | sí |
| 06-T4 | error rojo al abrir «I paid» | — | DESCARTADO | sí | no |
| 06-T7 | inputmode numeric en 4 montos | — | DESCARTADO | no (código) | no |

## Cómo llegué aquí

- Supuse que los datos de ejemplo `base` y el reloj en 2026-09-30 son representativos; no probé con datos propios ni en iPhone.
- Pesé más lo que deja huella permanente (logros que no se pierden, pagos con intereses falsos) que lo feo pero reversible.
- Dudas: C3 puede ser tolerable si Wilmer prefiere no molestar con avisos; C4 solo en horizontal, que poca gente usa; T7 depende de si alguien usa dólares con centavos.
- Sesgo posible: tres informes previos ya apuntaban a `num()`; eso pudo hacerme agrupar de más. Por eso dejé C1 y C2 aparte: no son letras botadas, son números creíbles pero malos o dos números juntos.
- Casi nada de esto es propio del inglés: todo pasa igual en español.
