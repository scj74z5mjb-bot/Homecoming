# C2 — Crítica de 6e9 A (paso 2) y de la parte técnica de 6e9 B

2026-09-28 · Revisé el spec 6e9 contra `app/index.html` (v7.32) y `pruebas/`. Corrí el motor independiente de `pruebas/mathcheck.py` (`sim`, `due_min`) con casos propios. Cuando un veredicto (V2–V5) contradice a un informe, sigo el veredicto.

Marcas: **[V]** lo vi en el código, lo corrí o abrí la fuente · **[P]** plausible, razonado sin evidencia directa · **[N]** no encontrado.

## Resumen en 8 líneas

1. El motor no cambia: `S.budget` sigue siendo el total. `simulate`, `monthSplit`, `monthPayments` y la invariante «lo del mes suma `S.budget`» quedan igual [V]. Bien.
2. **Grave:** el aviso del paso 2 («si el pago no cubre los intereses del mes») no atrapa todos los planes que nunca terminan. Con un caso de dos deudas, pagar ₡1,000 más que los mínimos cubre los intereses del mes, pero el motor dice que no termina nunca. La línea «terminás {n} meses antes» quedaría sin número (Infinity) [V, motor].
3. **Grave:** `wz3_gap_pay` manda «volver al paso 2 y pagar hasta {maxpay}», y {maxpay} es un **total**. En el campo nuevo («además») la persona escribiría el total, y el pago quedaría en mínimos + total [V, texto y código].
4. **Grave:** el asistente guarda el total (`wiz.budget`) y lo ajusta con `Math.max(wiz.budget, wizMins())`. Si la persona vuelve al paso 1 y agrega una deuda, «lo de además» baja solo, sin avisar. Pasa lo mismo al agregar una deuda desde Deudas (`debtSave`) [V].
5. **Grave:** las pruebas llenan `#wBudget` con **totales** (wiztest, v725test, v727test, journey). Con el campo nuevo siguen corriendo y salen con código 0, pero prueban otra cosa. Hay que reescribirlas, no solo ajustarlas [V].
6. **Grave (B):** el puntito en el ícono no cumple lo que promete sin servidor, iOS pide permiso de «notificaciones» cuando la app dice «No mandamos avisos», y en Android no existe (browser-compat-data de MDN: `chrome_android: false`) [V].
7. **Grave (B):** «Casa (alquiler o **cuota**)» dentro de lo básico cuenta dos veces una hipoteca que ya está en Deudas; y «lo que queda es para el día a día» cuenta dos veces la comida y los pasajes, que ya están en lo básico (V2 §3). Las dos cosas bajan o inflan «Hasta que te paguen».
8. Lente 2: la estructura de 6e9 A arregla lo que la gente pidió (preguntar solo lo que decide y ver la cuenta una vez). Pero hace falta cambiar 5 frases (V5) y el paso 3, y la bienvenida pregunta «en total» minutos antes, lo que entrena el error contrario.

---

## LENTE 1 — Técnica y matemática

### 1. ¿`S.budget` sigue siendo el total en el motor? Sí [V]

- `wizFinish` guarda `S.budget = wiz.budget`; `simulate(debts, budget, method)` recibe el total; `monthSplit` y `monthPayments` reparten ese total. 6e9 A dice «se guarda `S.budget = mínimos + lo de además`». Si se respeta, el motor, la lista del mes y las invariantes del §2 no cambian.
- `mins()` y `wizMins()` ya usan `dueMin` (lo que se puede cobrar: el mínimo, o el saldo con intereses y póliza si es menos; 0 sin saldo). Las deudas en cero no suman. Bien.
- Detalle que hay que fijar: el campo es `max(0, S.budget − mins())` al abrir, y al guardar `S.budget = mins() + lo escrito`. Si se usa otra base (por ejemplo, los mínimos al inicio del mes), el total cambia sin que la persona toque nada.

### 2. `dueMin` y las deudas en cero [V]

- Cuando una deuda queda en cero, `dueMin` pasa a 0, `mins()` baja y «lo de además» (`S.budget − mins()`) crece solo. Es lo que el spec quiere («seguís pagando lo mismo»).
- En el último mes de una deuda (saldo menor que el mínimo), `dueMin` es menor que `d.min`. «Lo de además» sube unos colones ese mes. Es correcto, pero «Cambiar mi pago» va a mostrar un número que no escribió la persona. La línea que propone V5 (#5, «Incluye los {freed} que le pagabas a {name}…») cubre las deudas en cero; no cubre este caso ni el de una deuda **quitada** o **agregada**. Arreglo más chico: en «Cambiar mi pago», decir siempre «En total: {budget} al mes» (el spec ya lo trae), y cambiar «Tus mínimos **este mes** suman» por «Tus mínimos **ahora** suman». `mins()` usa los saldos de hoy, no los del inicio del mes: si una deuda se terminó de pagar este mes, ya no suma, y «este mes» sería falso.
- **Deuda agregada (grave para que se entienda):** `debtSave` hace `if(S.budget<mins())S.budget=mins()`. Con el total fijo, agregar una deuda de ₡30,000 de mínimo baja «lo de además» de ₡84,500 a ₡54,500 sin decir nada. En el asistente pasa igual: `wizNext` en el paso 1 hace `wiz.budget=Math.max(wiz.budget,wizMins())`. Arreglo: en el asistente, guardar lo que la persona escribe (`wiz.more`) y calcular el total en cada paso (`wizMins()+wiz.more`), no guardarlo. En Deudas, lo decide Wilmer: (a) mantener el total y decir en el aviso de guardado «Tu pago sigue en {budget}; ahora van {more} además de los mínimos», o (b) sumar el mínimo nuevo al total. (a) no toca el motor.

### 3. «Con eso terminás {n} meses antes»: ¿mismo motor? Hay que definirlo; tal como está, falla [V]

- El spec no dice con qué se calcula. Tiene que ser `simulate(wiz.debts, wizMins()+more, wiz.method).months − simulate(wiz.debts, wizMins(), wiz.method).months`. Es el mismo motor. La base es «pagando {mins} al mes con lo liberado pasando a la siguiente» (53 meses en el ejemplo), no «sin plan» (63). V5 lo confirmó.
- **Caso que rompe (corrido con `sim` de mathcheck.py):** tarjeta ₡1,000,000 al 36 % con mínimo ₡20,000, y préstamo ₡300,000 al 20 % con mínimo ₡15,000. Mínimos: ₡35,000. Intereses del mes: ₡30,000 + ₡5,000 = ₡35,000.
  - Con 0 además: `ok=false` (no termina nunca).
  - Con **₡1,000 además** (total ₡36,000, **mayor** que los intereses del mes): `ok=false` con los dos caminos. El aviso del spec («si el pago total no cubre los intereses del mes») **no sale**, y {n} = Infinity − Infinity.
  - Hace falta unos **₡3,000 además** para que termine (219 meses). Con ₡5,000: 103 meses. Con ₡20,000: 41.
  - Por qué: el mínimo de la tarjeta no cubre sus intereses; la tarjeta crece mientras se paga el préstamo, y cuando le llega lo liberado ya es más grande.
- Arreglo más chico: el aviso sale de `simulate(...).ok`, no de comparar con `monthCost()`. {need} = lo menos «además» con lo que `ok` da verdadero. Se busca por bisección (unas 15 simulaciones, instantáneo) y se redondea hacia arriba a ₡1,000. Frases para cada caso, sin «Infinity» ni «NaN» (la misma regla que ¿Y si…? cumple desde v7.25):
  - base no termina y con lo escrito sí: «Con eso tu deuda sí termina: {cuándo}.»;
  - ninguna termina: el aviso con {need};
  - {n} = 0: la frase de V5 (#3);
  - {n} = 1: clave `_one`.
- Plantilla: el spec dice «Terminás en {m} meses.», pero `monthsLabel(m)` ya devuelve «en N meses (mes año)» (`wz_in`). Si se usa como está, sale «en en». Reusar `monthsLabel`, sin «meses» fijo en la frase.
- Camino: el paso 2 va antes de elegir camino (paso 4). Usar `wiz.method` (hoy `S.method` o bola de nieve) y decir «unos». En mis pruebas los dos caminos dieron los mismos meses (ejemplo de siempre: 53 y 41; tarjeta cara más préstamo sin intereses: 34, 26, 19). Que pueden diferir es [P]. Si difieren, el paso 5 repite la línea con el camino elegido (V5).

### 4. Paso 3 y paso 5 con «además» [V]

- **`wz3_gap_pay` (grave):** «Podés volver al paso 2 y pagar hasta **{maxpay}** a tus deudas», con `maxpay = Math.floor(room)`, un total. Con el paso 2 nuevo hay que decir cuánto **además**: `{maxmore} = Math.floor(room) − wizMins()`. Texto: «Podés volver al paso 2 y poner hasta {maxmore} además de los mínimos.» Si no, la persona escribe el total en el campo de «además» y el pago se duplica.
- Paso 5, tres filas: «mínimos + además = total» cuadra siempre si «además» se define como `wiz.budget − wizMins()`. Ojo: el paso 5 muestra `mpSum`, la suma de `monthPayments`, que respeta lo ya pagado este mes. Si lo pagado este mes supera el total (se pagó de más antes de editar el plan), `mpSum > budget` y las filas no cuadran con la lista de abajo. Arreglo: la fila «Total al mes» usa el mismo número que el encabezado `wz5_month` (`mpSum`), y una prueba lo compara.
- «Cambiar» en la fila «Lo que pusiste además» del paso 5, que lleve al paso 2 y vuelva al 5 (GOV.UK «Check answers», verificado por V5). Es la segunda oportunidad para quien escribió el total.
- Recorte del paso 3: el recibo sale de `wizFundPreview`. Si se deja solo la línea `wz3_free`, se conservan `wz3_gap`, el botón `wz3_use_max`, `wz3_gap_pay` (corregido) y `wz3_gap_tight`. No se borran.

### 5. Validación que desaparece y bienvenida [V]

- `wz2_err_min` (hoy bloquea un total menor a los mínimos) ya no hace falta: con «además», el total nunca queda bajo los mínimos. El spec no lo dice (V5 lo notó). Hay que borrar la clave en ES y EN a la vez (paridad).
- La bienvenida pregunta `ob_q2` «¿Cuánto pagás al mes, **en total**, a tus deudas?» y guarda eso en `S.budget`. `wizOpen` copia `S.budget` en `wiz.budget`, así que el campo del paso 2 vendría con `onbData.pay − wizMins()`. Puede ser negativo. Arreglo: prellenar con `max(0, …)`, y el spec lo dice. Riesgo [P]: la misma app pregunta «en total» y a los 5 minutos «además». Es otra razón para el aviso suave de V5 (lo escrito ≥ {mins}: «esto se suma a los {mins}…»).

### 6. «Extra» fuera de «Me cayó plata extra» [V]

- 6e9 A no la usa. Pero siguen `plan_budget` en Deudas («Pagás {budget} al mes, {extra} más que los mínimos») y `wz5_min_more` («mínimo {min} + {more}»). No dicen «extra», pero dicen «más que los mínimos», no «además». Para que la app hable igual en todas partes, `plan_budget` pasa a «…{more} además de los mínimos». Y el nombre de la variable `{extra}` se cambia a `{more}` para que nadie la reuse.
- Quedan con «extra» y están bien (son de la plata de sorpresa): `extra_btn`, `sh_extra_*`, `wi_extra*`, logros `ach_extra*`, `stk_extra1`, `grp_extra`, `dh_row_extra`.

### 7. Frases armadas por pedazos e I18N [V]

- Las plantillas de 6e9 A y B van enteras con `{variables}`. No encontré pedazos concatenados. Faltan dos plurales: «{n} meses antes» necesita `_one`, y «{n} semanas» también (ver §9).
- Los textos EN del spec traen solo 8 claves. Faltan en inglés el aviso de intereses nuevo, el caso {n} = 0, el caso «no termina», `wz3_gap_pay` nuevo, las filas de «Tu plata», la lista del día de pago y los consejos. `i18nCheck()` marca ✗ si falta una. Hay que escribir la lista completa de claves nuevas y borradas antes de codificar.

### 8. Campos nuevos de B: respaldos y «Borrar todo» [V]

- `load()` hace `S=JSON.parse(...)` sin completar valores por defecto. El teléfono de alguien que ya usa la app no va a tener `essParts`, `payFreq`, `payday2`, `paydayList` ni `fund.name`. Todo el código nuevo tiene que leerlos con `||` (como `S.tips=S.tips||{}`). Si no, `S.essParts.reduce` tumba la app al abrir.
- **Restaurar:** `restoreFromFile` hace `S=Object.assign(sample(),d)`. Si `sample()` trae los campos nuevos llenos (el ejemplo con lo básico por partes o con la lista marcada), un respaldo viejo **hereda los del ejemplo**: `essParts` del ejemplo con `essentials` de la persona. Eso rompe la invariante «suma de `essParts` = `essentials`». Arreglo: los campos nuevos no van en `sample()`; van en `demoData()`, o se borran después del `Object.assign` si el respaldo no los trae.
- **Dos números guardados para lo mismo:** `essParts` más `essentials` va contra el §2 («nunca se guarda un total»). Hoy escriben `S.essentials` tres lugares: `shEss` (`eEss`), Ajustes (`sEss`) y la bienvenida. Si hay partes y la persona cambia el número único, las partes quedan mal. Arreglo: una sola función que escribe `essentials`. Si hay partes, `essentials` sale de su suma. Cambiar el número único borra las partes, con una línea que lo dice.
- «Borrar todo» (`case 'reset'`) borra `KEY` y pone `S=sample()`. Si todo vive en `S`, se borra bien. No usar otra clave de localStorage para `paydayList`. Si no, sobrevive a «Borrar todo».
- `dataSig()` (el aviso antes de cargar un ejemplo) no incluye los campos nuevos. Si la persona solo cambió las partes de lo básico o el nombre del ahorro, cargar un ejemplo no pregunta y lo pierde. Agregarlos a `dataSig()`.
- `fund.name` es texto de la persona: `esc()` en HTML; `icsEsc()` en el calendario, sin `esc()` (regla 6).

### 9. «Por semana» × semanas ≤ lo del período [V en el código, cuenta propia]

- `paydays()` da entre 28 y 31 días. El recibo ya usa `r_day = floor(free / pd.days)`.
- Si se define «por semana» como `free / 4` (4 semanas enteras), cubre 28 días y la plata se acaba 2 o 3 días antes del pago. Si se define como `free / 5`, queda más bajo y no cuadra con «unos {day} por día». La única forma que cumple la invariante y cuadra con la línea de al lado es **semana = 7 × día**: `7·floor(free/days) × days/7 = days·floor(free/days) ≤ free`.
- «Lo del mes repartido en **{n} semanas**» da 4,3 o 4,4 semanas: no se dice así a este público. Arreglo: «Lo del mes repartido del {from} al {to}» (ya existe `r_lead` con esas fechas). La prueba nueva es `week === 7*day && week*days/7 <= free`.
- «Por semana» es el promedio del mes entero, igual el día 1 que el día 29 (la regla de 6e7: nunca ÷ los días que faltan). La frase «Es un cálculo: la app no ve lo que gastás» tiene que estar a la par, no en otra tarjeta.

### 10. Doble conteo en lo que la persona anota (B) [V en el spec; efecto P]

- **«Casa (alquiler o cuota…)»:** si la cuota de la casa (hipoteca) ya está en Deudas, entra en `S.budget` **y** en `S.essentials`, y «Hasta que te paguen» sale más bajo por el monto de la cuota. El ejemplo «hipoteca, carro y un microcrédito» de Ajustes ya tiene una hipoteca como deuda. El texto de hoy (`st_ess_b`: «Alquiler, comida, recibos y transporte») no dice «cuota». Arreglo: «Casa (alquiler)», y en ayuda: «Si pagás casa o carro con un préstamo anotado en Deudas, no lo sumés aquí.» Es parecido al rebajo por planilla que marcó V4.
- **«Lo que queda es para el día a día»:** la comida y los pasajes ya se restaron dentro de lo básico. Si la semana es «para el día a día», se cuentan dos veces (V2 §3). Arreglo: «para lo demás: lo que no está en lo básico», o sacar comida y pasajes de lo básico. Decide Wilmer. No es solo texto: cambia el número.

### 11. ¿Algo necesita servidor o APIs que Safari iOS no tiene? [V]

- **Badging API** (`navigator.setAppBadge`). Abrí browser-compat-data de MDN (`api/Navigator.json`):
  - `safari_ios` desde **16.4**, «solo para web apps guardadas en la pantalla de inicio»;
  - `webview_ios`: no;
  - **`chrome_android`: no**; Firefox: no;
  - `setAppBadge(0)` borra el número.

  V3 abrió los blogs de WebKit (2023): el número se ve solo con permiso de **notificaciones** pedido desde un toque, y solo cambia con la app abierta o con un push, y el push necesita servidor. Consecuencias:
  - (a) el mes nuevo empieza con el número viejo, justo cuando haría falta;
  - (b) iOS muestra «…quiere enviarte notificaciones» y la app dice «No mandamos avisos», lo que choca con §9;
  - (c) en Android no existe. No hay dato de cuántos usan iPhone en Costa Rica (StatCounter no abrió; V3).

  Arreglo más chico: sacar el puntito de la fase 1.
- **Push:** el spec lo deja fuera. Correcto (V3).
- **Recordatorio del día de pago (.ics):** `remindersICS()` ya hace un evento **por deuda** en su día de cobro, recurrente (`RRULE:FREQ=MONTHLY`, con 29–31 por `BYSETPOS=-1`), y con el monto fijo `d.min` en la descripción. Un evento recurrente del día de pago «con el nombre de lo que toca» **se congela** el día que se descarga: en 3 meses nombra una deuda que ya está en cero y montos viejos. Arreglo: el evento del día de pago va sin montos ni nombres de deuda: «Hoy te pagan. Abrí Homecoming y seguí la lista.» Además, 6e9 lo presenta como nuevo, pero la mitad ya existe (V3).
- **Pegar (fase 3):** `navigator.clipboard.readText()` existe en Safari iOS 13.1+ (V1). Fuera de la beta. Nada más de B necesita servidor.

### 12. «Tu plata» reemplaza Ahorro: pestaña, recorrido y pruebas [V]

- El §1 del spec **parquea «"Dinero" como tab» fuera de v7**, y su tabla dice «Ahorro | ¿Cómo ahorro…?». La regla 1 (spec antes que el código) pide actualizar el §1 y CLAUDE.md («cuatro pestañas (Hoy, Deudas, Ahorro, Progreso)») en el mismo cambio que apruebe 6e9 B.
- Se puede dejar el id interno `savings` (lo usan `stepsList` con `data-scroll="yearlyCard"`/`"agui"`, el recibo con `data-tab="savings"` y las pruebas). Cambian `tab_savings` («Tu plata» / «Money») y lo de arriba de la pestaña.
- **Recorrido:** `TIPS.savings` ilumina `#fundCard .fundbar` y `#fundBtns` («Tu colchón para imprevistos», «Cuando ahorrés o lo usés»). Con lo nuevo arriba, los dos consejos apuntan a cosas que quedaron abajo, y ninguno explica «Por semana» ni la lista. Además, quien ya vio los consejos tiene `S.tips.savings === true` y **nunca** va a ver los nuevos. Arreglo: consejos nuevos con otra clave (por ejemplo `S.tips.money`): 1) «Por semana», 2) la lista del día de pago. El consejo del ahorro queda en la hoja del ahorro. `ct_sav2_b` ya dice «Usar el ahorro no es fallar»: el consejo 5 de B lo repite; usar uno solo.
- Ya existe y no es de 6e9: `ct_today3_b` dice «hasta el **día de pago**», palabra prohibida por el §4. Arreglarlo cuando se toque el recorrido.

### 13. Pruebas que hay que cambiar [V]

| Prueba | Qué hace hoy | Qué pasa con 6e9 A/B | Cambio |
|---|---|---|---|
| `wiztest.py` 50–54 | Lee `budget_default`; llena 150000 y espera `below_mins_warning`; llena 260000 y lee `extra_line` (filas) | La validación y las filas desaparecen; 260000 se volvería mínimos + 260000 | Reescribir: prellenado = `max(0, S.budget − mins)`; «Nada por ahora» → `wiz.budget === wizMins()`; línea «{n} meses antes» = diferencia de `simulate`; caso que no termina (el de §3) sin «Infinity»; volver al paso 1, agregar deuda, y «además» igual |
| `v725test.py` 309, 356 | Llena `#wBudget` con **totales** (`budget`, 427049) y revisa `wiz.step===3` | Sigue pasando con código 0 pero con total = mínimos + 427049: **prueba otra cosa sin fallar** | Pasar «además» (`budget − mins`); `rev2_wiz_accepts_shown_min` pasa a «0 además → total = mínimos entero» |
| `v727test.py` 147 | `step2_rows`: espera «Pagos mínimos / Más que los mínimos / Total al mes» en el paso 2 | Falla (a propósito) | Mover la revisión al paso 5 (tres filas que suman `mpSum`) y revisar que el paso 2 no tenga «extra» |
| `v727test.py` 233 (`a_paso4`) | Busca totales `bs` donde cambia la recomendación y los escribe en el paso 2 | Escribiría mínimos + total: la recomendación ya no cambia donde la prueba espera | Escribir `bs − mínimos` |
| `journey.py` 49–50 | Llena 90000 y revisa que el tema no lo borre | Sigue sirviendo | Solo revisar que 90000 sea «además» |
| `v729test.py` 96–154, 220 | Pestaña `savings`: `#fundCard`, `#yearlyCard`, consejos `S.tips.savings` | Consejos y orden cambian | Nuevos consejos con otra clave; `#fundCard` y `#yearlyCard` siguen |
| `invariantes.py`, `v725test.py` 234/337 | Recorren `['today','debts','savings','progress']` buscando inglés en español | Siguen, con la pestaña nueva | Agregar la hoja de lo básico por partes |
| **Nuevas** | — | — | «Hasta que te paguen» de la pestaña = Hoy = recibo; `week === 7*day` y `week*days/7 ≤ free`; suma de partes = `essentials`; cambiar el número único borra las partes; respaldo viejo sin campos nuevos no hereda los del ejemplo; «Borrar todo» borra la lista; marcar la lista no cambia ningún número |

Y `mathcheck.py` no cambia con A (el motor es el mismo). Con quincena sí cambia: `paydays()` va a `mathcheck.py` antes que al código, como dice el spec.

### 14. La lista «Cuando te pagan» (B): datos, no enganche [V código; efecto P]

- `paydayList {periodo, marcados}`: el período tiene que ser `paydays().last` (del pago a pago), no el mes del calendario. Pero «Pagos de este mes» (`monthRegular`) usa el **mes del calendario**. Con pago el 24, el ✓ de «Tus deudas» del 24 de setiembre corresponde a pagos que vencen el 5 de octubre. Son dos calendarios en una misma fila.
- «Tus deudas: {budget}» con un ✓ a mano, y al lado «Pagos de este mes» con pendientes: dos verdades que pueden no coincidir [P]. Arreglo más chico, y más fiel al §2 (todo se deriva): esa fila no se marca a mano, sino que muestra ✓ cuando `monthPayments()` no tiene pendientes. «Apartá para imprevistos» muestra ✓ si hay un «Agregué» en `fund.log` dentro del período. Solo «Lo fijo» se marca a mano. Así `paydayList` guarda uno o dos booleanos, no cinco.
- «Es el check-in del día de pago que recomienda la investigación» está refutado (V3 1.5). SMarT y Ashraf son ahorro automático o bloqueado, que la app no puede hacer (V2 #3, #4). La lista puede entrar como guía de qué hacer, sin esa justificación.

---

## LENTE 2 — ¿6e9 A arregla la confusión?

**El feedback real** (spec 6e9 A y 6e7 A): (1) la persona tenía que calcular el total en la cabeza; (2) leía una resta que cambiaba con cada tecla; (3) antes, «extra» se leía como plata que sobraba.

**Lo que sí arregla** [V por V5, con GOV.UK y NN/g abiertos]: preguntar solo lo que la persona decide, una línea de **resultado** (meses) en vez de una resta, y la cuenta una vez al final con revisión. Sin «extra». La dirección es correcta.

**Lo que no arregla o empeora:**

1. **La bienvenida entrena el error contrario.** `ob_q2` pregunta «en total» y la persona lo contestó hace minutos. Es probable que escriba el total en «además» [P]. El paso 3 lo atrapa solo si hay gastos básicos, y el paso 5 solo si la persona lee las filas. Arreglo: el aviso suave de R5/V5 (`wz2_total_check`, sin rojo, deja seguir) cuando lo escrito ≥ {mins}, más «Cambiar» en la fila del paso 5. V5 señaló un hueco: escribir un total parcial **menor** que los mínimos no tiene aviso. Nadie propuso una frase confiable para eso; lo cubre la prueba con 5 personas.
2. **«Eso ya está contado»** choca con «pago de contado» (contrato BCR verificado por V5). La confusión es hipótesis, pero el cambio es barato: «Eso ya va en tu plan.»
3. **«Mínimos» a quien solo tiene préstamos:** el paso 1 le preguntó «Cuota del mes» [V]. Decir «mínimos y cuotas», o repetir el número: «¿Cuánto más podés pagar cada mes, además de esos {mins}?» (V5 #2). La pregunta de 6e9 A no dice «al mes».
4. **«{n} meses antes» sin decir antes que qué**, y sin plan para el caso que no termina (§3 arriba). Arreglo: «…antes que pagando {mins} al mes», más las frases para {n} = 0 y para «no termina».
5. **Deuda en cero:** «Sus {min} pasan a {next}» da un número incompleto. Pasan ₡140,000, no ₡55,500 (V5 verificó con el motor). Usar `planPay()` como `wz5_first`.
6. **«Cambiar mi pago» crece solo** después de una deuda en cero, al quitar una deuda o en su último mes (§2 arriba). Sin una línea que lo diga, parece error [P].
7. **Paso 3 contradice al paso 2** (`wz3_gap_pay` en total, §4). Si no se cambia, el paso 3 manda escribir un total en el campo de «además».

**Veredicto de la lente 2:** 6e9 A resuelve el feedback **si** se cambian 5 frases (V5 #1–#5), el paso 3 (`wz3_gap_pay`) y la base del campo (`wiz.more`), y se agrega el aviso de total. Sin eso, cambia una confusión («¿qué es este total?») por otra («¿escribo el total o lo de encima?»). La regla del spec («si alguien escribe el total en vez de lo de además, se cambia la pregunta») sigue siendo la prueba que decide. Hay que hacerla con los textos corregidos, no con los de 6e9 A tal como están.

**Costo:** las 5–7 h del spec no incluyen reescribir las pruebas de §13 (cinco archivos) ni `wz3_gap_pay`, `plan_budget` y la bisección de {need}. Estimo 2–3 h más [P, estimación propia sin base medida].

---

## Qué está bien (no tocar)

- Motor intacto: `S.budget` es el total y las invariantes del §2 siguen.
- `mins()`/`wizMins()` ya cuentan con `dueMin` (sin deudas en cero); el campo ya tiene `inputmode="numeric"` y acepta coma decimal (v7.26).
- La cuenta una sola vez en el paso 5, con la lista por deuda que ya sale del motor (`monthPayments`).
- Sacar «extra» del paso 2 y dejarlo solo para la plata de sorpresa.
- Caso «todas en cero» ya cubierto (`wz_nothing`); una sola deuda con su frase.
- B opción 2 (4 pestañas): no cambia la barra ni `ct_today4_b` («las 4 pantallas»); el id `savings` puede quedar.
- B no necesita servidor salvo el puntito; push fuera; OCR fuera; «Pegar» con API que Safari iOS tiene.
- «Hasta que te paguen» de la pestaña = `freeCash()`, el mismo número de Hoy y del recibo.

## Fuentes

| Fuente | Qué es / quién | Sesgo | ¿La abrí? |
|---|---|---|---|
| `app/index.html` v7.32 (`simulate`, `dueMin`, `mins`, `wizMins`, `wizNext`, `wizFinish`, `wizBudgetPreview`, `wizFundPreview`, `shBudget`, `debtSave`, `paydays`, `shUntil`, `freeCash`, `load`, `save`, `restoreFromFile`, `reset`, `dataSig`, `remindersICS`, `TIPS`, I18N) | Código del producto | — | Sí |
| `pruebas/mathcheck.py` (`sim`, `due_min`) | Motor independiente del repo | Reimplementación, no la app | Sí; lo corrí con casos propios |
| `pruebas/wiztest.py`, `v725test.py`, `v727test.py`, `v729test.py`, `journey.py`, `invariantes.py` | Pruebas del repo | — | Sí (las líneas citadas) |
| browser-compat-data de MDN, `api/Navigator.json`, `setAppBadge` | Mozilla y comunidad, datos de compatibilidad | Mantenido por voluntarios; se actualiza con retraso | Sí (vía leer.py) |
| Blogs de WebKit sobre badging y web push (2023, 2025) | Apple | Presenta bien su plataforma | No; los abrió V3 |
| V2, V3, V4, V5 (veredictos) | Equipo de investigación | Escépticos por encargo | Sí |

## Cómo llegué aquí

- **Supuse** que lo que más le importa a Wilmer es que la matemática no se rompa y que la gente entienda. Por eso leí el código antes que los informes y corrí el motor con un caso armado para romper el aviso de intereses.
- **Pesé más** lo que se ve en el código (`wz3_gap_pay`, `Math.max(wiz.budget, wizMins())`, `Object.assign(sample(), d)`, las pruebas que llenan totales) que lo plausible. Lo marqué [P] donde es razonamiento sin datos (confusión por la bienvenida, dos ✓ que no coinciden, costo).
- **Dudas:** no probé en un iPhone el diálogo de permiso del badge; confío en V3 y en MDN. No encontré un caso donde los dos caminos den meses distintos en el paso 2; que difieran es plausible, no mostrado. El caso que no termina lo armé yo: es posible con datos reales (mínimo de tarjeta bajo), pero no sé qué tan frecuente es.
- **Sesgos:** como crítico tiendo a marcar como «grave» lo que es arreglable en una línea. Usé «grave» solo si rompe la matemática, una regla del producto, o hace escribir un número equivocado.
