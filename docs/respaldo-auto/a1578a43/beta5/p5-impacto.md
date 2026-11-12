# Punto 5 (código): ingreso sin día de pago fijo. Mapa de impacto

Archivo leído: `.claude/worktrees/l-cambiar/app/index.html` (v7.56, 2825 líneas). Solo lectura. Las líneas son aproximadas: otro workflow está cambiando ese archivo (v7.57).
Pruebas leídas: `.claude/worktrees/l-cambiar/pruebas/`.
Es **propuesta** (regla 1). No se tocó nada.

## Lo corto

- **El motor `simulate` no cambia.** No usa salario, horas ni día de pago (revisé las líneas 1434–1461: cero usos). `mathcheck.py` tampoco tiene salario. La matemática de deudas sigue siendo mensual.
- **Las horas de vida (÷173) no cambian** si el salario sigue guardado como «lo que te llega al mes». El cambio se concentra en el **calendario** (cuándo te pagan), no en la plata.
- **Tres cosas se rompen en silencio si se hace a la ligera.** Las tres salen de leer el código; no las corrí:
  1. **«Por semana» se multiplicaría por 7.** `weekAmount()` (l. 1683) divide lo que te queda **del mes** entre `paydays().days`. Si el pago es diario, `days` = 1 y «por semana» daría 7 veces lo que te queda en el mes. Con quincena daría el doble. Lo mismo pasa con «por día» del recibo (`r_day`, l. 1654).
  2. **Los ✓ y lo pagado se cuentan desde el último pago.** `monthParts()` (l. 1514) y el ✓ del ahorro en Tu plata (l. ~1694) usan `since = paydays().last`. Con pago diario, «desde el último pago» es «hoy»: el ✓ del ahorro se apagaría cada mañana.
  3. **El respaldo borra la clave nueva.** Si un teléfono con la versión nueva guarda `payEvery` y el otro tiene una versión vieja, el viejo sube su plan sin esa clave (`shared()` solo manda `SH_KEYS`, l. 2573/2613). La fusión de tres vías (`merge3`, l. 2622–2626) ve «base = mía, el otro la quitó» y la borra; `applyShared` (l. 2614) la elimina de `S`. Resultado: la persona elige «me pagan por día» y al rato vuelve a «por mes». Ya pasó parecido con `onbNo` en v7.55 (k22-08) y se resolvió; hay precedente.
- **Tamaño:** unos **30 lugares de código** y unas **20 claves de texto** (40 frases con el inglés). Una primera versión bien recortada baja a **unos 18 lugares de código y 10–12 claves**.

## Supuesto de diseño del mapa

Para que el mapa tenga sentido supuse esta forma (Wilmer decide; no está en el spec):

- `S.salary` **sigue siendo lo del mes**. No se guarda «lo de un día».
- Clave nueva: `S.payEvery` = `'month'` (o ausente, como hoy) · `'half'` · `'week'` · `'day'`. «No sé / cambia» cae en `'day'` o en un quinto valor `'varies'` (decide Wilmer).
- `S.payday` (día del mes, 1–31) **no se reutiliza** para otra cosa. `normPlan` (l. 1369–1370) lo recorta a 1–31: si se guardara 0 o «diario» ahí, se convertiría en 1 sin avisar, y las versiones viejas mostrarían «hasta el 1».
- Para `'week'` haría falta el día de la semana (`S.payDow`, 0–6). Para `'half'`, los dos días (hoy la app asume uno solo).

Si Wilmer prefiere preguntar «¿cuánto te queda en un día normal?» y multiplicar (× días por semana × 52 ÷ 12), cambia además el onboarding y Ajustes como en la fila de onboarding de abajo, y hay que decidir cuántos días trabaja (otro campo).

## Mapa, por área

Riesgo: **alto** = puede dar un número equivocado o perder datos sin que se vea; **medio** = texto o fecha equivocada visible; **bajo** = cosmético.

### 1. Datos y estado

| Lugar | Línea | Qué cambia con diario o semanal | Riesgo |
|---|---|---|---|
| `sample()` (plan de ejemplo base) | 1306 | Agregar `payEvery:'month'` o dejarlo ausente (= mes). | bajo |
| `demoData()` 6 ejemplos | 1330–1351 | Opcional: un ejemplo «barbero» con `payEvery:'day'`. Si se agrega, va en `DEMOS` y en los textos `demo_*`. | bajo |
| `dataSig()` | 1365 | Sumar `S.payEvery` (y `payDow`): si no, cambiar la frecuencia no cuenta como «cambiaste datos» al cargar un ejemplo. | medio |
| `normPlan()` | 1369–1370 | Normalizar `payEvery` a un valor conocido y `payDow` a 0–6. No tocar el recorte de `payday`. | medio |
| `load()` | 1367 | Nada si ausente = mes. | bajo |
| `onbFinish()` | 1546 | Hoy fija `payday:30` y `hours:173`. Guardar lo que la persona eligió. | medio |

### 2. Respaldo y datos que llegan

| Lugar | Línea | Qué cambia | Riesgo |
|---|---|---|---|
| `SH_KEYS` | 2573 | Agregar `payEvery` (y `payDow`) para que viaje entre teléfonos. | **alto** |
| `shared()` / `restOut` | 2613 | Igual que con `onbNo`: decidir qué ve una versión vieja. Una vieja no conoce la clave y la va a borrar en la fusión (ver «Lo corto», 3). Opciones: (a) que la vieja guarde y reenvíe claves que no conoce (cambio en `applyShared`, pero las viejas ya están instaladas: no se arregla hacia atrás); (b) aceptar que con dos versiones distintas gana «por mes» hasta que las dos se actualicen, y decirlo; (c) guardar la frecuencia dentro de un campo que la vieja ya fusiona sin borrar. Recomiendo (b) para la beta: la recarga sola con versión nueva (v7.51) achica la ventana. | **alto** |
| `applyShared()` | 2614 | Borra de `S` toda clave de `SH_KEYS` que no venga. Con la clave nueva en `SH_KEYS`, una subida de un teléfono viejo la borra. | **alto** |
| `merge3()` / fusión | 2622–2626, 2636 | No necesita cambio para valores simples; el problema es la ausencia (arriba). Sumar un caso a la prueba. | medio |
| `okShared()` | 2598–2611 | Validar `payEvery`: ausente o texto corto `/^[a-z_]{1,20}$/` (como `method`, para que un valor futuro no desconecte a un teléfono viejo, regla de v7.46). `payDow`: ausente, null o entero 0–6. | medio |
| `okFile()` | 2612 | Hereda de `okShared` vía `Object.assign(sample(),d)`. Si `sample()` no trae la clave, un archivo viejo sigue entrando. | bajo |

### 3. Cálculos de «hasta que te paguen»

| Lugar | Línea | Qué cambia | Riesgo |
|---|---|---|---|
| `paydays()` | 1646–1647 | Corazón del cambio. Hoy: último y siguiente día `payday` del mes, y `days` entre ellos. Diario: `last` = hoy, `next` = mañana, `days` = 1. Semanal: el último y el siguiente `payDow`. Quincena: dos días. Todo lo de abajo depende de esto. | **alto** |
| `monthParts()` (`since`) | 1514–1516 | `since` = último pago se usa para «lo que ya pagaste» cuando no quedan deudas. Con diario contaría solo lo de hoy. Para frecuencias que no son mes, `since` tiene que ser el día 1 del mes (o el último día de pago **del mes**). | **alto** |
| `freeCash()` | 1517 | No cambia: sigue siendo lo del mes. | bajo |
| `weekAmount()` | 1683 | `7 × free ÷ pd.days`: con diario da 7 veces el mes. Tiene que dividir entre los días **del mes** (o `free × 12 ÷ 52`, como ya hace el ahorro por escalones, l. 1708 y 2794). | **alto** |
| `shUntil()` recibo | 1649–1655 | `r_lead` «del {from} al {to}» (con diario: «del 6 al 7 de oct.», sin sentido); `r_left` «Te quedan hasta el {payday}»; `r_day` = `free ÷ pd.days` (con diario da lo del mes como «por día»). Con frecuencia distinta de mes, el recibo debería hablar del mes («del 1 al 31») y «por día» dividir entre los días del mes. | **alto** |
| `moneyTop()` / lista «Cuando te pagan» (✓ del ahorro) | ~1684–1702 | `since = pd.last`: con diario el ✓ del ahorro se apaga cada día. Igual que `monthParts`: desde el día 1. El rótulo `mn_order_eb` «Cuando te pagan, en este orden» cambia de sentido si te pagan todos los días. | **alto** |
| Hoy, tarjeta «Hasta que te paguen» | 1576–1579 | `until_left` con `ordDay(paydays().next…)`: con diario diría «hasta el 7» (mañana). Propuesta: rótulo y frase de mes («Te quedan {amount} este mes»). | medio |
| `dueBeforePayday()` | 1586 | Compara vencimientos con el siguiente pago. Con diario siempre es mañana: casi nunca hay deuda antes. Decide si sale «Nada más que hacer hasta…». Con frecuencia ≠ mes, usar fin de mes. | medio |
| Hoy, «Todo pagado» (`focus_done_b`) | 1569 | «hasta que te paguen el {payday}»: con diario no aplica. | medio |
| `dayCheck()` | 2817 | Ya repinta al cambiar de día. Con diario basta. | bajo |

### 4. Horas de vida (÷173)

| Lugar | Línea | Qué cambia | Riesgo |
|---|---|---|---|
| `hourly()` | 1393 | `S.salary ÷ S.hours`. No cambia si el salario es del mes. | bajo |
| Bienvenida, revelación | 1542 | `onbData.sal/173` fijo (no usa `S.hours`). No cambia si la pregunta sigue siendo «al mes». Si se pregunta «por día», hay que convertir antes. | medio |
| Aviso de hora muy baja | 1545 | `sal/173 < 500` (₡). Igual que arriba. | medio |
| Ajustes, horas | 2553 | Vacío → 173. Sin cambio. Para el barbero, «Horas que trabajás al mes» puede ser difícil de contestar; texto opcional. | bajo |
| `tip11`, logros `h40`/`h173`, `ms_*` | 762, 561–566, 828 | Son horas de trabajo, no frecuencia de pago. Sin cambio. | bajo |
| `why_rule` (40 × por hora) | 2253 | Sin cambio. | bajo |

### 5. Recordatorio del día de pago (.ics)

| Lugar | Línea | Qué cambia | Riesgo |
|---|---|---|---|
| `remindersICS()`, evento de pago | 2341–2343 | Hoy: `FREQ=MONTHLY;BYMONTHDAY=`. Semanal: `FREQ=WEEKLY;BYDAY=XX`. Quincena: dos `BYMONTHDAY` (cuidado con el 31). **Diario: no poner evento** (un aviso diario «Hoy te pagan» es ruido). Mismo `UID` para que al volver a tocarlo reemplace el viejo. | medio |
| Textos `rem_hint`, `rem_pay_title`, `rem_pay_desc` | 772 / 996 | `rem_hint` dice «y otro el día que te pagan»: con diario hace falta otra versión sin esa parte. | medio |

### 6. Bienvenida (onboarding) y Armá tu plan

| Lugar | Línea | Qué cambia | Riesgo |
|---|---|---|---|
| Pregunta 3 `ob_q3`, `ob_h3hint`, `ob_h3note` | 742–744 | Hoy: «¿Cuánto te llega al mes?» + «Si cambia, poné lo de un mes flojo». Primera versión: no tocar la pregunta; la frecuencia se pregunta después (Ajustes o Tu plata). Si se pregunta aquí, es un paso más en la bienvenida (hoy son 3 preguntas; la simpleza pesa). | medio |
| `onbNext()` | 1545 | Si se agrega una opción (mes / quincena / semana / día), un paso o un control nuevo y su validación. | medio |
| Restaurar el paso (`o.s`) | 2808 | Si cambia la cantidad de pasos, el tope de paso guardado cambia. | medio |
| Armá tu plan, paso 3 (`wizFundPreview`) | 2221–2227 | Usa `monthParts()`: si `monthParts` queda bien, no cambia. Los textos ya hablan «al mes». | bajo |

### 7. Ajustes

| Lugar | Línea | Qué cambia | Riesgo |
|---|---|---|---|
| `SET_F` | 2538 | Fila nueva «Cada cuánto te pagan» o convertir «Día de pago» en esa fila. | medio |
| `setVal()` | 2540 | Mostrar «Cada día», «Cada semana (viernes)», «Cada mes (24)». | medio |
| Hoja de edición (`field`) | 2547 | Hoy es un número. Hace falta un control de opciones (no existe uno igual en Ajustes): revisar 320 px y noche. | medio |
| Guardar `pay` | 2555 | Guardar `payEvery` y, según el caso, `payday` o `payDow`. | medio |
| `sal_hint`, `f_payday` | 772, 858 | Texto según frecuencia. | bajo |

### 8. Tu plata / Tu mes, consejos y otros textos

Claves que hablan de «te pagan» o de un día de pago. Con diario quedan raras o falsas. Todas van en ES y EN (regla 7).

`eb_until`, `until_left`, `until_body`, `ct_today3_t`, `ct_today3_b`, `ct_today3n_b`, `focus_done_b`, `r_lead`, `r_left`, `r_day`, `mn_order_eb`, `sav_lead`, `sav_goal_nomo`, `tip37`, `rem_hint`, `rem_pay_title`, `rem_pay_desc`, `f_payday`, `sal_hint`, `ob_h3note`. Unas 20.

- `hero_free` y `hero_all_done` (l. 778–779) **no se usan en el código** (solo están en el diccionario). No hace falta cambiarlas; ojo con que la prueba de paridad las cuente.
- `mn_week` («Por semana: unos {week}») y `ct_mn1_b` no cambian de texto; cambia el cálculo (arriba).
- ¿Y si…? «Me sube el salario» (`wi_raise_r`, l. 2509) y «Me quedo sin salario» (`wi_job_r`): usan el mes. Sin cambio. «Salario» suena raro para el barbero, pero es otro tema.
- Aguinaldo (l. 1712, 2133): no depende de la frecuencia. El barbero por cuenta propia no tiene aguinaldo; los textos ya lo piden sin obligar. Sin cambio.

### 9. Fuera de `index.html`

- `app/presupuesto.html` (borrador PRO, aparte) tiene su propio salario y pagos; no lo revisé para este mapa. `presupuestocheck.py` tiene 32 usos de salario/día de pago: **no comprobado** si le afecta.
- `app/sw.js`: subir el caché (regla 3), como cada versión.
- Spec: 6e9 B (l. 513) ya dice «Después de la beta: ¿Cada cuánto te pagan?… cambia `paydays()`, el recibo y `mathcheck.py`». Con lo leído, **`mathcheck.py` no cambiaría** (el motor no usa la frecuencia); lo que sí necesita un modelo independiente es `rtest.py`, que reimplementa el recibo en Python.

## Pruebas afectadas (en `l-cambiar/pruebas/`)

| Prueba | Por qué |
|---|---|
| `v734test.py` | Comprueba la fórmula exacta de `weekAmount()` con `paydays().days` (l. 25), el texto de quincena en el salario (l. 74) y el evento de pago del .ics (l. 76). Hay que ampliarla con cada frecuencia. |
| `rtest.py` | Modelo en Python de «Tu mes» y el recibo (salario, día de pago). El modelo tiene que aprender las frecuencias; es la prueba que puede fallar si `since` o «por día» quedan mal. |
| `v727test.py` | Recibo con `paydays()` (l. 330) y `S.payday=31` (l. 371). |
| `campostest.py` | a14: día de pago, `paydays().next` y `DTSTART` del .ics (l. 284); salario en 0 en `okShared`/`okFile` (l. 99). |
| `hoytest.py` | El recorrido dice «hasta tu día de pago» y Ajustes «Día de pago» (l. 137–141). |
| `qtest.py` | Lista exacta de filas de Ajustes (l. 343): una fila nueva la rompe. |
| `synctest.py`, `syncfix.py`, `seguridadtest.py` | Fusión y validación de lo que llega. Hace falta un caso nuevo: teléfono nuevo + teléfono viejo, ¿se pierde `payEvery`? Y un dato malo en `payEvery` no entra. |
| `v751/` (r1-02, v750-1…8, r6-09, r7-04) | Datos rotos que llegan y NaN en «Te queda». Revisar que un `payEvery` raro no dé NaN. |
| `onbtest.py` | Si cambia la bienvenida: espera horas = deuda ÷ (1 450 000 ÷ 173) (l. 32). |
| `invariantes.py` | Paridad ES/EN de las claves nuevas. |
| `botonestest.py`, `margenestest.py` | Control nuevo de opciones en Ajustes (y en la bienvenida si va ahí) a 320/360/390, día y noche. |
| `journey.py`, `tourtest.py`, `iniciotest.py`, `primerusotest.py` | Mencionan salario o día de pago; revisar si el recorrido cambia de texto. |
| `mathcheck.py` | **No** se ve afectada (no usa salario ni frecuencia). |
| `presupuestocheck.py` | No comprobado (otra página). |

Prueba nueva propuesta: con reloj fijo, para cada frecuencia (mes, quincena, semana, día) y los mismos números, «Te queda» del mes es igual en Hoy, el recibo y Tu plata; «por semana» = `free × 12 ÷ 52` (± redondeo a ₡1000) y **no** cambia con la frecuencia; el ✓ del ahorro anotado el día 3 sigue el día 20. Tiene que fallar con v7.56 si se agrega solo `paydays()` sin tocar `weekAmount` (el error de ×7).

## Tamaño

Contado por lugares, no por horas:

- **Código:** unos 30 lugares. Datos y estado 6 · respaldo y validación 6 · cálculo de «hasta que te paguen» 9 · horas en la bienvenida 2 (solo si se pregunta «por día») · .ics 1 · bienvenida 3 (si va ahí) · Ajustes 4.
- **Textos:** unas 20 claves, 40 frases con el inglés, más 4–6 nuevas («Cada cuánto te pagan», sus opciones, la versión de `rem_hint` sin día de pago).
- **Pruebas:** unas 12 a revisar o ampliar, 1 nueva.

## Qué dejaría fuera en una primera versión

1. **Solo dos modos: «un día fijo del mes» (como hoy) y «no tengo día fijo»** (diario, por trabajo, varía). Fuera quincena y semana con día de la semana: necesitan `payDow` o dos días, el .ics semanal y más pruebas. El spec ya cubre la quincena con «sumá las dos».
2. **La pregunta no entra a la bienvenida.** Va en Ajustes (fila «Día de pago» → «Cuándo te pagan»: «El día __ de cada mes» / «No tengo día fijo») y, si Wilmer quiere, un aviso en Tu plata. La bienvenida sigue con 3 preguntas.
3. **El salario sigue siendo «lo que te llega al mes».** Nada de «¿cuánto te queda en un día?». Las horas de vida y el motor no se tocan.
4. **Con «no tengo día fijo» todo se dice por mes:** «Te quedan {amount} este mes», el recibo del 1 al último día, «por día» = lo del mes ÷ días del mes, ✓ desde el día 1, sin evento de pago en el .ics.
5. **Respaldo:** clave nueva en `SH_KEYS` y en `okShared`; aceptar y decir que con dos versiones distintas puede volver a «día fijo» hasta que el otro teléfono se actualice (la recarga sola de v7.51 lo achica). No comprobado con dos teléfonos reales.

Con ese recorte: unos **18 lugares de código** y **10–12 claves** de texto.

## Fuentes

No consulté fuentes externas para este mapa: todo sale del código y las pruebas. El spec (6e9 B, l. 513) cita el art. 168 del Código de Trabajo y un dato del INEC (38,2 % de empleo informal, primer trimestre 2026); **no los volví a comprobar**.

## Cómo llegué aquí

- **Supuse** que el salario se queda guardado por mes y que la frecuencia es una clave nueva. Si Wilmer quiere preguntar «por día», el mapa crece en la bienvenida y en las horas.
- **Pesé más** lo que puede dar un número falso sin que nadie lo note: «por semana» ×7, el ✓ que se apaga cada día y la clave que el respaldo borra. Lo de textos pesa menos: se ve.
- **Cómo lo verifiqué:** grep y lectura por rangos de `index.html` y de las pruebas. **No corrí nada.** Los tres riesgos altos salen de leer la fórmula, no de verlos fallar: «no comprobado en el navegador».
- **Dudas:** las líneas se van a mover (v7.57 en construcción en otra rama); no revisé `presupuesto.html`; no sé si «diario» y «varía» deben ser lo mismo para la persona; no sé si el barbero sabe cuánto le llega «en un mes flojo» (eso lo dice la prueba con él).
- **Sesgos:** leo como programador y tiendo a querer el modelo completo (quincena, semana). Por eso puse el recorte aparte. También puedo estar subestimando textos: busqué palabras como «te pagan» y «día de pago»; una frase que lo diga de otra forma se me pudo escapar.
