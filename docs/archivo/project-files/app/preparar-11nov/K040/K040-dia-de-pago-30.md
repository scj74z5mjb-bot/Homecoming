# K040 · Día de pago 30: un pago del 31 oct y la quincena de noviembre

## Para Wil

Dos preguntas. Son aparte: contestá las dos, con el número de la opción (por ejemplo «11 y 13»).

**Ejemplo:** te llegan ₡1,000,000, ₡500,000 en cada quincena. Lo básico, ₡400,000. Te pagan el 30. El 31 oct pagás lo último de la Visa: ₡300,000.

### Pregunta 1 (fotos 6 y 7) · ¿En cuál quincena de noviembre pesa ese pago?

La foto 6 es el 31 oct, recién pagado. La foto 7 es el 2 nov: el mismo pago se pasó de caja. Dice que del 1 al 15 te quedan ₡300,000 y del 16 en adelante ₡0. Pero esa plata ya salió el 31.

- **10** · Se queda así (lo que se ve en la foto 7).
- **11** · Pesa en «Del 1 al 15», igual que los gastos (la regla que aprobaste el 1 nov). El 2 nov diría: del 1 al 15 ₡0, del 16 en adelante ₡300,000. Esos dos números son cuenta a mano; no hay foto.

Elegí una. **Recomiendo 11.** «Lo que te queda» (₡300,000) no cambia con ninguna; solo cambia cómo se reparte. En contra: es regla de cuenta, pasa por Revisión antes de construirse, y el caso es raro.

### Pregunta 2 (foto 8) · ¿Qué dice el rótulo?

El 20 nov «Tu mes» dice «Pagadas este mes ✓ −₡300,000» (foto 8). El pago fue el 31 oct.

- **12** · Se queda «Pagadas este mes ✓» (foto 8).
- **13** · «Pagadas ✓». Cambia en los dos casos en que sale ese rótulo: este, y cuando todavía debés y ya pagaste todo lo del mes. No hay foto.

Elegí una. **Recomiendo 13:** es cierto siempre y es más corto. Es texto nuevo; el inglés queda pendiente.

Ojo: con cualquiera de las dos, Hoy sigue diciendo «Todo lo de este mes está pagado · ₡300,000 en total». Esa frase no entra en esta pregunta.

**Fotos:** `6-quincena-31oct.png`, `7-quincena-2nov.png`, `8-pagadas-este-mes-20nov.png`. 440×956, de día.

## Técnico (no va a Wil)

Medido en la v7.114 (`proto/v7114-int`, 42f013d2; `app/sw.js` dice `homecoming-v7.114`), Chromium 1243, reloj fijo en Costa Rica. No se cambió la app ni git.

### De dónde viene
`/mnt/project-files/revision/p059/a-plata-2026-11-02.md`, D1 («confunde», dudoso): sin deudas con saldo, un pago del mes pasado que cae dentro del período se cobra a «Del 16 al fin de mes». En la primera vuelta no lo medí; lo señaló revisor-entrega (A1) y lo reprodujo. Aquí está medido de nuevo.

### Pregunta 1 · lo medido (`fotos_k040.py`, `medidas.json`)
Estado: llega ₡1,000,000, lo básico ₡400,000, quincena ₡500,000 del 1 al 15, día de pago 30, Visa ₡300,000 sin interés, toca el 5.

| Día | «Del 1 al 15» | «Del 16 al fin de mes» | Cajita | Lo que te queda |
|---|---|---|---|---|
| 31 oct, antes y después de pagar | Sale −₡500,000 · Queda ₡0 | Sale −₡200,000 · Queda ₡300,000 | del 16 al fin de mes · ₡300,000 | ₡300,000 |
| 2 nov | Sale −₡200,000 · Queda ₡300,000 | Sale −₡500,000 · Queda ₡0 | del 1 al 15 · ₡300,000 | ₡300,000 |
| 16, 20 y 29 nov | igual que el 2 | igual que el 2 | del 16 al fin de mes · ₡300,000 | ₡300,000 |
| 30 nov | Queda ₡300,000 | Queda ₡300,000 | ₡600,000 | ₡600,000 |

- Hoy y Tu plata dan el mismo «Lo que te queda» cada día.
- Por qué pasa: N6 (spec, l. 3051–3055). `dA` suma las filas de `monthPayments()` que vencen el 15 o antes, del mes de calendario. En noviembre no hay filas, `dA` = 0 y `dB = debt − dA` se lleva los ₡300,000. Es N6 al pie de la letra.
- Lo que engaña: del 2 al 15 nov la cajita dice «₡300,000 te queda» para esta quincena, y la plata de esa quincena (la del 30) ya pagó la Visa.

**Con 11:** regla nueva para N6: sin deudas con saldo, lo pagado en el período con fecha anterior al día 1 pesa en `dA`. Es el mismo criterio de 6ad.2 nota E para los gastos (`G1` trae los gastos del mes pasado que están en el período). El 2 nov daría ₡0 y ₡300,000, y la cajita del 1 al 15, ₡0 (6an.5). **Esos números de la opción 11 son cuenta a mano, no medidos: no hay código.** Es regla de cuenta: spec primero, referencia de otro modelo, prueba que falle con la v7.114 y Revisión (xhigh) antes de construir. Falta definir qué pasa el 30 y 31 oct y con otros días de pago.
**Con 10:** no se toca nada. Se anota en el spec que D1 queda aceptado, con la hora de Wil.

### Pregunta 2 · el rótulo
- Fuente: `/mnt/project-files/fable-cierre/decisiones.md`, l. 17: «La cuenta se queda como está y recibe una prueba… La fila no cierra: falta el rótulo… El rótulo es texto: lo decide Wil.»
- La cuenta ya tiene prueba: `pruebas/v7113/k040_pagadas.py` (pago el 31 oct; relojes 31 oct, 2, 20 y 30 nov; días de pago 24 y 30). No la corrí aquí.
- Medido el 20 nov: «Tus deudas · Pagadas este mes ✓ · −₡300,000». La fila abre «Historial de pagos»: «Visa · 31 de octubre · ₡300,000».
- Regla: 6l R6 a y W1 («el mes es el período»).
- Con 13: texto nuevo en ES y EN (el inglés lo propone App y lo aprueba Wil; hoy es «Paid this month ✓»).
- **Una sola clave, `mn_o_debts_done`.** Sale en dos casos (`debtsDone`): sin deudas con saldo, y con deudas con saldo cuando todas las filas del mes están pagadas. Decisión de quien prepara: con 13 cambia la clave y por eso cambian los dos casos. En el segundo «este mes» sí era cierto (va por mes del calendario), pero «Pagadas ✓» también lo es, y partir la clave en dos sería más código y dos textos para lo mismo. Si Wil quiere «este mes» solo donde es cierto, son dos claves: se le pregunta.
- Hoy dice además «Todo lo de este mes está pagado · ₡300,000 en total» (`focus_done_b`); esa frase no entra en esta pregunta.
- La foto 8 se tomó con la app de `/tmp/claude-0/wk023b/app` (K023b integrado: el monto de la fila con ✓ en color normal; medido rgb(37, 43, 58), igual al texto). `foto8_k040.py`, `medidas-foto8.json`. Las fotos 6 y 7 son de 42f013d2.

### Lo demás, medido y sin pregunta

| # | Qué se anota el 31 oct | Cae en | Regla |
|---|---|---|---|
| 1 | «Ya pagué» con octubre sin anotar (hay más deudas) | Octubre | 6t.1 (Wil, 28 oct: «Mes») |
| 2 | La fila de noviembre desde «¿Ya pagaste?» → «Sí» | Noviembre | 6bo.7 |
| 3 | El último pago, sin quincena | Noviembre, hasta el 29 | 6l R6 a |
| 4 | Un gasto en «Otros», con quincena | Noviembre, hasta el 29 | 6u.2 B4 y 6ad.2 nota E |
| 5 | Lo último de la deuda como «Anotar un pago extra» | En ningún mes | los «extra» no cuentan en «Tus deudas» |

Estado de 1, 2 y 4: llega ₡1,200,000, lo básico ₡400,000, Visa (toca el 5) y Préstamo (toca el 10).
- **1:** Visa ₡65,000 «pagado el 31» en octubre. El 1 nov vuelve «toca pagar el 5 · ₡65,000» y sale «¿Ya pagaste?». Lo que te queda ₡675,000 los dos días.
- **2:** se guarda fecha 2026-10-31 y `mes` 2026-11. El 1 nov Visa «pagado el 31 ✓»; Tu mes «Pagado ✓ −₡65,000 / Por pagar −₡60,000»; ₡675,000 antes y después. Historial «31 de octubre». Con quincena (₡600,000), la hoja da ₡275,000 y ₡400,000 el 31 antes, el 31 después y el 1 nov.
- **3:** Visa ₡50,000 sin interés, los últimos ₡25,000 el 31. Del 1 al 29 nov: «₡25,000 en total», «Pagadas este mes ✓ −₡25,000», ₡775,000. El 30 nov: ₡0 y ₡800,000. Control pagando el 29 oct: ₡0 y ₡800,000 todo noviembre.
- **4 (ya decidido, se informa):** Wil, 1 nov 11:16:56Z «Arreglalo ok» (6ad.2 nota E). Gasto de ₡100,000: el 31 oct Hoy y Tu plata ₡575,000; desde el 1 nov sale en «Del 1 al 15» (queda ₡175,000; sin el gasto, ₡275,000) hasta el 29. El 31 oct la cajita dice «del 16 al fin de mes · ₡575,000» y la caja de la hoja «Queda ₡300,000»: difieren a propósito desde 6bl.1 (Wil eligió L: del 16 en adelante la cajita es «Lo que te queda»).
- **5:** los mismos ₡25,000 del caso 3, anotados con «Anotar un pago extra» el 31 oct: Hoy «₡0 en total», sin fila «Tus deudas», Lo que te queda **₡800,000**. Con «Ya pagué»: ₡775,000. La plata salió igual; la app no la resta. No se pregunta aquí: es de «Me cayó plata extra» (plata que no sale del salario).

**¿La F1 de hoy (6bo.7) lo cubre?** Solo el caso 2. No toca D1, ni el 1, el 3, el 4 o el 5. 6bo.11 lo deja dicho: «Conocido, de antes: del día de pago al día 1, Tu mes cuenta las filas del mes del calendario… El adelanto no lo empeora». Tomé «la F1 del 11 nov» como el cambio de 6bo.7 a «la base del mes».

**Las pantallas coinciden** el mismo día en todos los casos (Hoy, Tu plata, cajita y hojas), salvo la diferencia a propósito de 6bl.1. No digo que la plata cuadre: en D1 y en el caso 5 el número no es la plata que la persona tiene.

### Qué se hizo con toques y qué no
- **Con toques** (`fotos_k040.py`: D1 y caso 5): «Ya pagué» de Hoy y su confirmación, las pestañas, la cajita «Esta quincena», la fila «Tus deudas», «Anotar un pago extra» con el monto tecleado.
- **Mezcla** (`sonda/`: casos 1 a 4): «Ya pagué», «Sí» de la tarjeta y las confirmaciones con toques; las hojas «Pagos de este mes», «Por quincena» e «Historial» se abrieron llamando a la función de la app (`shMonth`, `shQuin`, `shPays`); las pestañas con la ayuda `ir()` de las pruebas.
- **Sin toques, siempre:** el estado inicial (escrito en localStorage), los gastos del caso 4 (escritos en el estado) y el cambio de día (reloj y recarga).
- El caso 3 de la sonda y la columna «Ya pagué» del caso 5 se anotaron llamando `shPay`: con octubre pagado la app no tiene ese botón el 31. El camino real (octubre sin anotar y «Ya pagué» de Hoy) lo midió el revisor en `rep_c3a.json` y `rep_c3b.json`, con el mismo resultado; D1 también lo mide con toques.

### No comprobado
- iPhone: todo es Chromium con Inter.
- Inglés, dólares y de noche.
- Otros días de pago (15, 24, 31) y febrero en D1.
- Los números de la opción 11.
- «Al día» y los logros en estos casos.
- No corrí `pruebas/v7113/k040_pagadas.py`.

### Archivos
- `fotos_k040.py`, `medidas.json`, `foto8_k040.py`, `medidas-foto8.json`, las tres fotos.
- `sonda/`: primera vuelta (4 guiones, 7 JSON).
- Guiones del revisor: `/tmp/claude-0/-home-user/c43a8b4e-cb5a-503e-9624-ffde2cc8914c/scratchpad/rev/rep_d1.py` y `rep_d1.json`.

## Cómo llegué aquí
- **Supuse** que K040 era «a qué mes cuenta un pago» y medí cuatro casos sin ir al hallazgo de origen. Fue el error: D1 es de la quincena sin deudas con saldo, y no lo medí hasta que el revisor lo pidió.
- **Pesé más** que el total («Lo que te queda») no cambia con A ni con B. Por eso lo presento como reparto, no como plata perdida. Decidí que la opción 13 cambie los dos casos del rótulo (una sola clave).
- **Dudas:** recomiendo 11 por coherencia con lo que Wil decidió para los gastos, pero no la construí ni la medí. Puede traer casos de borde (el 30 y 31 oct, día de pago 15).
- **Sesgo:** tiendo a preferir una sola regla para gastos y pagos. Para la beta, la 10 también es defendible: el caso es raro y nada suma mal.
- **Skills:** usé `design:ux-copy` para las dos preguntas y el rótulo (aplica a medias: sus plantillas en inglés no; sí claro, corto, mismos términos). No aplicaban: `dataviz`, `artifact-design`, `data:*`.
- **Revisión:** pasó dos vueltas por revisor-entrega; esta versión trae los retoques de la segunda.
