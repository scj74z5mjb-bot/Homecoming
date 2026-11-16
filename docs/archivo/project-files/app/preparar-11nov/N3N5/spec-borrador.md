# BORRADOR de spec · N3, N4 y N5: compras a cuotas con el mes pagado a medias

**Estado: borrador. Sin código, sin commits. No está en el spec todavía.**
Pedido de Wil: «arregla mejor de una vez» y «la mate tiene que combinar».
Fuente: `revision/v7114-final-revision-2026-11-11.md`, «Vuelta C1», notas N3, N4 y N5.

Lo que medí yo antes de escribir (sonda propia, app de `proto/v7114-c1`, `5ff75371`): `sonda_n3n5.py` y `sonda_n3n5.out`, en esta carpeta.

## Ojo antes de empezar

- **`/tmp/claude-0/wonb` (rama `proto/v7114-onb`) no trae el arreglo C1 del calendario.** Su línea 3826 salta el mes con cualquier pago adelantado. La de `proto/v7114-c1` solo lo salta si lo adelantado llega a la cuota. `5ff75371` no es ancestro de `wonb`. Este borrador parte de C1: hay que unirlo antes de tocar código.
- **Hallazgo de mi sonda: «Tu lista» ya dice el mes correcto.** En los tres casos de Revisión, Progreso dice el mes bueno y Deudas dice un mes antes, el mismo día. O sea: hoy dos pantallas no combinan. El motor (`simulate`) está bien y no se toca.

| Caso (día) | «La próxima termina en» (Deudas) | «Tu lista» (Progreso) |
|---|---|---|
| N3, adelanta ₡15,000 de dic (1 dic) | marzo de 2027 | abr. 2027 |
| N3 sin adelanto, nov con ₡15,000 de ₡20,000 (11 nov) | febrero de 2027 | mar. 2027 |
| N4, dic pagado con ₡33,333.33 (6 dic) | marzo de 2027 | abr. 2027 |

---

## Texto para el spec (propuesta: 6br · «Las cuotas que faltan, con el mes a medias»)

### 6br.0 · Tres palabras, una sola cuenta

Para una compra a cuotas `d`, y un mes `M` (el de hoy, `M0`, o el siguiente):

- **c** = lo que cobra la tienda cada mes = `cents(d.min)`. Es la c de 6bh.3.
- **p(M)** = la suma de `total` de los pagos normales (sin «extra») de esa compra con `mesDe = M` (6bo.7 regla 2), al céntimo.
- **Mes cerrado con la tienda:** `p(M) ≥ c − 0.005`. También cuenta como cerrado lo que hoy ya cuenta como pagado (`monthDone`).
- **Mes a medias:** `p(M) > 0` y no está cerrado.
- **Lo que falta de ese mes:** `f(M) = mín(c − p(M), saldo)`, al céntimo. En un mes cerrado o sin pagos, `f(M) = 0`.

Solo dos meses pueden tener pagos: el de hoy y el siguiente (6bo.7 regla 7).

### 6br.1 · N3 · «faltan N» cuenta pagos, y el mes a medias es uno

**Regla.** Sea `F` la suma de `f(M)` de los meses a medias y `a` cuántos son (0, 1 o 2).

> **N = a + ⌈(saldo − F) ÷ c⌉**

- Si `saldo − F ≤ 0.005`, el segundo término es 0.
- La división lleva la misma tolerancia de hoy (`− 1e-9`), con `saldo − F` al céntimo.
- **Sin mes a medias, N = ⌈saldo ÷ c⌉: igual que hoy.** Nada se mueve.
- Con mes a medias y saldo múltiplo de la cuota, también da lo mismo que hoy.
- Solo cambia cuando lo que falta del mes es menos que la última cuota corta. Es el caso de N3.

N es `cuoLeft`. Sale en los mismos cuatro lugares de hoy, con el mismo número:
1. la fila de Deudas y de «Tus cuotas» (`cuo_row`, «faltan {n}»);
2. «Cuotas que faltan» en la hoja de la deuda (`dv_left`);
3. el campo de «Cambiar» (`dLeft`);
4. el campo de Armá tu plan al editar (`wLeft`).

**«Termina en» (`cuoEnd`, `cuoEndOf`, «La próxima termina en», el orden de «Tus cuotas»).**

> **mes final = M0 + (1 si M0 está cerrado, 0 si no) + N₉ − 1**

- `N₉` es la misma N, pero contada como manda la regla 9 de 6bo.7: con `balAdv` (el saldo de hoy más lo adelantado) y sin mirar los pagos adelantados.
- Así **el día del adelanto «termina en» no se mueve** (regla 9) y **el día 1 tampoco**.
- «faltan N» sí usa el saldo de hoy y los adelantos, como dice 6bo.7 regla 10 i.

**Calendario (`remindersICS`).**
- Avisa los N pagos que faltan, en meses seguidos. Los meses cerrados se saltan, como hoy.
- Un mes a medias se avisa. Ya era así (C1).
- Si el día de este mes ya pasó y el mes no está cerrado, ese pago no se avisa (6l B5, igual que hoy).
- El último aviso cae en el mismo mes que «termina en». La única diferencia permitida es la de 10 i: un adelanto de más, hasta el día 1.

**Tarjeta de Hoy «última cuota este mes» (`cuoEnding`).** Sale si:
- a. la compra quedó en ₡0 con un pago de este mes (igual que hoy); o
- b. **M0 no está cerrado y N = 1** (antes: `saldo ≤ cuota`); o
- c. el plan del mes la deja en cero (`clears`, igual que hoy).

La última cuota pagada a medias sigue avisando este mes (v7.59, P6): ahí N = 1.

**No cambia:** el motor, «Terminás», «Tu lista», las horas, la fila del mes, `mathcheck.py`.

### 6br.2 · N4 · «termina en» usa lo que cobra la tienda

**Regla.** Todo lo de 6br.1 pregunta «¿el mes está cerrado con la tienda?» (`p(M) ≥ c − 0.005`), no «¿la fila del mes quedó en ✓?».

- Es el mismo umbral que ya usa el calendario para el mes adelantado (C1).
- Lo usan: `cuoEndOf`, `cuoEnding`, el `paidM` del calendario, la línea calculada del formulario (`cuoCalc`) y la etiqueta del campo («¿Cuántas cuotas faltan?» o «…contando la de este mes?»).
- **La fila del mes no cambia.** Con ₡33,333.33 pagados de una fila de ₡33,334 sigue diciendo «Faltan ₡1» (6bh.3, opción X de Wil). Ese colón no es de la tienda.
- `monthDone` no se toca. Lo siguen usando el plan, «Terminás» y «¿Ya pagaste?».

**Consecuencia que hay que aceptar:** ese mes la fila pide ₡1 y el calendario ya no avisa diciembre. Es lo mismo que Revisión ya aceptó con el adelanto exacto.

### 6br.3 · N5 · el archivo .ics dice lo que falta del mes a medias

**Regla (solo el archivo que baja; Android y computadora).**
- Cada mes a medias que todavía se avisa lleva **un aviso aparte**, sin `RRULE`:
  - `UID:homecoming-<id>-<AAAAMM>@homecoming.app`;
  - `DTSTART` el día de pago de ese mes; el mismo título (`rem_title`) y las mismas dos alarmas;
  - `DESCRIPTION` = **`rem_desc`**, la frase que ya existe, con `{amount}` = lo que falta de ese mes en colones hacia arriba: `money(ceil(f(M) − 0.005))` (6bh.6).
- Los demás pagos van en el aviso de siempre: `UID:homecoming-<id>@…`, `RRULE` con `COUNT = N − (los avisos aparte)`, desde el primer mes que no está cerrado ni a medias, con `money(minUp(d))`.
- Si `COUNT` da 0, ese aviso no sale.
- Sin mes a medias el archivo sale **byte por byte igual que hoy**.

**El calendario por suscripción (iPhone, `sub`) no se parte.** Un solo aviso con su `RRULE` y `cal_desc`, sin monto (6ab.2). Un aviso aparte le diría al servidor qué mes está a medias, y no hace falta. Con 6br.1 su `COUNT` ya queda bien.

**Servidor:** no se toca. `servidor/calendario.mjs` ya acepta varios `VEVENT` y no exige `RRULE`.

**Texto nuevo: ninguno.** `rem_desc` («Pago del mes: {amount}. Anotalo en Homecoming cuando lo hagás.» / «This month's payment: {amount}. Record it in Homecoming when you do.»).

---

## Los ejemplos de Revisión, antes y después

«Antes» es lo que medí hoy con `5ff75371`. «Después» sale de las fórmulas: **no está construido ni medido**.

### N3 · Tele, cuota ₡20,000, día 5. Debía ₡95,000. El 11 nov adelanta ₡15,000 de diciembre

Lo cierto: diciembre ₡5,000; enero, febrero y marzo ₡20,000; abril ₡15,000. Cinco pagos, hasta abril.
Cuenta: saldo ₡80,000, `f(dic)` = ₡5,000, `a` = 1. N = 1 + ⌈75,000 ÷ 20,000⌉ = 1 + 4 = **5**.

| Qué | Antes, 11 nov | Antes, 1 dic | Después, 11 nov | Después, 1 dic |
|---|---|---|---|---|
| «faltan» (los 4 lugares) | 4 | 4 | **5** | **5** |
| «La próxima termina en» | abril | **marzo** | abril | **abril** |
| «Tu lista» | abr. 2027 | abr. 2027 | igual | igual |
| Calendario (suscripción) | 5 dic, COUNT 4 (dic a mar) | igual | 5 dic, COUNT **5** (dic a abr) | igual |
| Archivo .ics | un aviso, dic a mar, «₡20,000» | igual | aviso de dic «**₡5,000**» + ene a abr, COUNT 4, «₡20,000» | igual |
| Fila del mes | noviembre ✓ | dic pide ₡5,000 | igual | igual |

Al completar diciembre: saldo ₡75,000, mes cerrado, N = 4 (enero a abril), «termina en abril». No rebota.

**Sin adelanto** (nov pagado con ₡15,000 de ₡20,000, saldo ₡80,000, 11 nov, día 20): antes «faltan 4», «termina en febrero», calendario nov a feb. Después «faltan 5», «termina en marzo», calendario nov a mar. «Tu lista» ya decía mar. 2027.

**Control, saldo múltiplo** (debía ₡100,000, adelanta ₡10,000): antes y después «faltan 5», abril, dic a abr. Solo cambia el archivo: el aviso de diciembre dice ₡10,000.

### N4 · Tele, cuota ₡33,333.33, día 20. El 5 dic paga ₡33,333.33 exactos (saldo ₡133,333.32). Hoy 6 dic

Lo cierto: diciembre pagado a la tienda. Quedan enero a abril.

| Qué | Antes | Después |
|---|---|---|
| «faltan» | 4 | 4 |
| «La próxima termina en» | **marzo** | **abril** |
| «Tu lista» | abr. 2027 | igual |
| Calendario | 20 dic, COUNT 4 (dic a mar) | **20 ene**, COUNT 4 (ene a abr) |
| Archivo, monto | «₡33,334» | igual |
| Fila del mes | «Faltan ₡1» | **igual** (6bh.3) |
| Etiqueta del campo | «…contando la de este mes?» | «¿Cuántas cuotas faltan?» |

Las dos etiquetas ya existen (`wz_cuo_left_now_l`, `wz_cuo_left_l`).

### N5 · Tele, cuota ₡20,000. Debía ₡100,000. Adelanta ₡10,000 de diciembre

| Qué | Antes | Después |
|---|---|---|
| Archivo | un aviso: 5 dic, COUNT 5, «Pago del mes: ₡20,000» | aviso del 5 dic: «Pago del mes: **₡10,000**»; y otro: 5 ene, COUNT 4, «₡20,000» |
| Suscripción | 5 dic, COUNT 5, sin monto | igual |

### El caso con céntimos de N3 (pagar ₡33,333 en vez de ₡33,334)

No lo reproduje. Con el saldo de la sonda de Revisión (₡133,333.65 después del pago) la cuenta de hoy ya da 5 pagos, de diciembre a abril, y la nueva también. Lo que cambia es el archivo: diciembre diría «Pago del mes: ₡1», igual que la fila. Queda para la prueba.

---

## Qué pantallas cambian

Solo cuando hay un mes a medias (N3, N5) o una cuota con céntimos pagada exacta (N4). Si no, nada.

- **Deudas:** «faltan {n}» y «La próxima termina en {month}». También el orden de las filas en «Tus cuotas».
- **Hoja de la deuda:** «Cuotas que faltan».
- **«Cambiar» y Armá tu plan (editar):** el número del campo, su etiqueta y la línea «Te faltan … Termina en …».
- **Hoy:** la tarjeta «última cuota este mes» deja de salir en dos casos donde hoy sale mal (ver abajo).
- **Calendario:** el de suscripción (meses) y el archivo (meses y un aviso aparte).
- **No cambian:** Progreso, Tu plata, «Pagos de este mes», «Ya pagué», «¿Ya pagaste?», Terminás.

Dos casos de la tarjeta de Hoy que salen de la fórmula (**no medidos**):
- Debía ₡35,000 (nov ₡20,000, dic ₡15,000) y pagó ₡15,000 de noviembre. Saldo ₡20,000. Hoy la regla `saldo ≤ cuota` diría «última cuota este mes». Faltan dos pagos: ₡5,000 y ₡15,000.
- Debía ₡66,666.66 y pagó ₡33,333.33 exactos. La fila queda con ₡1 y el saldo es una cuota: hoy diría «última cuota este mes». La última es el mes que viene.

## Pruebas viejas que probablemente se mueven

Buscado con `grep -rlE` en `pruebas/` (cuoLeft, cuoEnd, cuo_row, «faltan», RRULE, COUNT, rem_desc). No las corrí con el cambio: no hay cambio.

**Se mueve seguro**
- `v7114/k2a_f1.py`: casos `f_a_medias_*`. Hoy esperan en el archivo «DTSTART 5 dic, COUNT 5». Con N5 el archivo trae dos avisos. `leer_ics` toma el primer `VEVENT` de la deuda: hay que enseñarle a juntar los dos. Su regla «tantos avisos como faltan» se queda, contando los dos.

**Hay que leerlas y correrlas; creo que no se mueven**
- `cuotastest.py`: 12 comprobaciones de `DTSTART … COUNT=` y la B7 (última cuota a medias, líneas 372–409). En B7, N = 1 antes y después. Lee el .ics por `SUMMARY`, y con dos avisos del mismo nombre toma el primero.
- `v759test.py`: `e8-02` y `e8-06` (COUNT = ⌈saldo ÷ cuota⌉ = meses del motor, 60 planes al azar) y `p6-03`. Si algún plan al azar trae un mes a medias con saldo raro, se mueve. No lo revisé.
- `v7112/ics_monto.py`: espera un `VEVENT` por deuda con `UID homecoming-<id>@`. Sin mes a medias no cambia.
- `v785/calendario.py`: exige `RRULE` en cada aviso de deuda (línea 434). Es del calendario de suscripción, que no se parte.
- `journey.py`: cuenta `VEVENT` y `RRULE`. Sin mes a medias no cambia.
- `v7109minup.py`, `v758test.py`, `v758d.py`: tarjeta de Hoy (`cuoCard`). Sin mes a medias.
- `v7114/p006/t22_cubierto_pantalla.py`, `t07`, `t08`: «termina en» el día del adelanto, con adelanto entero.
- Las que leen «faltan N» en pantalla sin pagos a medias: `v7662/k8-cuotas.py`, `k6-deuda.py`, `v765/t65-p27*.py`, `v764/q18.py`, `v729test.py`, `v782test.py`, `lista6l/l18.py`, `rev761/ronda3–5`.

**Prueba nueva (la escribe otro, desde este texto):**
- Un modelo propio: arma el calendario de pagos mes por mes (lo que falta del mes a medias, cuotas enteras, la última corta) y cuenta.
- Los tres ejemplos de arriba, ES y EN, el día del adelanto y el día 1.
- El barrido de Revisión (`barrido_c1x.py`): los 600 estados de N3 y los 80 de N4 tienen que pasar.
- En cada estado: «faltan» igual en los 4 lugares; último mes del calendario = «termina en» = «Tu lista» (menos el adelanto de más, 10 i).
- El archivo: el aviso aparte con su monto; la suscripción con un solo aviso y sin «₡».
- Tiene que fallar con `5ff75371`.

## Lugares del código a tocar (`app/index.html`, líneas de `proto/v7114-c1`)

| Línea | Qué | Cambio |
|---|---|---|
| ~1998 | `cuoLeft` | Fórmula de 6br.1. Necesita una ayuda nueva (p, f y «cerrado» de un mes) y un modo «regla 9» para `cuoEndOf`. |
| ~2001 | `cuoEnd` | No cambia. Le llega otro `left` y otro `paid`. |
| ~2007–2008 | `cuoEnding` | «cerrado con la tienda» en vez de `monthDone`; `N = 1` en vez de `saldo ≤ cuota`. |
| ~2323 | `cuoEndOf` | `N₉` y «cerrado con la tienda». |
| ~2325, ~3412 | fila y hoja | Nada: ya llaman a `cuoLeft`. |
| ~3625, ~3627 | `cuoCalc`, etiqueta de `wLeft` | «cerrado con la tienda». |
| ~3634, ~3985 | `wizFill`, formulario | El número sale solo. La etiqueta de `dLeft` usa «cerrado con la tienda». |
| ~3824–3830 | `remindersICS` | `paidM` con el umbral de la tienda; contar con N; el aviso aparte si no es `sub`. |
| `app/sw.js` | caché | Sube (regla 3). |

No se tocan: `simulate`, `monthPayments`, `monthDone`, `balAdv`, `advP`, `minUp`, `monthRegular`, el diccionario, el servidor.

**Tamaño honesto**
- Código: unas 12 a 18 líneas tocadas, en 7 lugares. Una función nueva corta.
- Pruebas: una nueva con modelo propio y barrido; una vieja que cambia seguro (`k2a_f1`); unas 20 que hay que correr.
- **Riesgo: medio.** `cuoLeft` alimenta cuatro pantallas, el formulario y el calendario. El motor no se toca, y sin mes a medias todo da lo mismo que hoy: eso se comprueba con el control «igual que antes».
- Lo más delicado: `cuoEndOf` con la regla 9 (dos formas de contar N) y el formulario (duda 2).
- No es «un bug pequeño» de una línea. Es pequeño en líneas y mediano en comprobación.
- **Para hoy:** N4 solo es lo más barato (3 lugares, sin cuenta nueva). N3 y N5 piden la prueba con modelo y el barrido.

## Dudas para Wil (2)

**1. El último pago más corto en el archivo .ics.**
En el ejemplo, abril son ₡15,000 y el archivo va a seguir diciendo «Pago del mes: ₡20,000». Es la misma falla de N5, al final en vez de al principio.
- A (recomendada): también lleva su aviso aparte con su monto, con la misma frase. Unas 4 líneas más. Así ningún aviso dice un monto que no es.
- B: se deja. Solo se ve en Android y computadora.

**2. El campo «¿Cuántas cuotas faltan?» al editar, con el mes a medias.**
Va a decir 5. Si la persona cambia la cuota o ese número, el saldo se guarda como cuota × número: ₡100,000, y debía ₡80,000. Hoy pasa parecido (con 4 no, con 5 sí). Si no toca nada, el saldo se queda (6l B4).
- A (recomendada): el mismo número en los cuatro lugares, como pide la prueba `k2a_f1`. El salto del saldo al editar se anota aparte: es de antes.
- B: el campo sigue con ⌈saldo ÷ cuota⌉. Ahí dos pantallas dirían números distintos.

## Lo que no comprobé

- «Después» no está construido. Todas esas cifras salen de la fórmula, a mano.
- No corrí el barrido de Revisión ni ninguna prueba vieja contra un cambio.
- La cuenta nueva contra «Tu lista» en todos los estados: solo la revisé en mis 5 casos.
- No comprobado en iPhone ni en un calendario de Android: cómo se ven dos avisos del mismo nombre.
- El caso raro de dos meses a medias a la vez (deshacer el pago de este mes después de adelantar): la fórmula lo cubre, nadie lo midió.
- No pasó por `revisor-entrega`.
- Skills: no cargué ninguno. No hay texto nuevo (`design:ux-copy` no aplica) ni página.
