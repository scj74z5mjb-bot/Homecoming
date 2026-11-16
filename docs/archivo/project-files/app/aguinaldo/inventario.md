# Aguinaldo · inventario (v7.113)

10 nov 2026. Base: `8d9642f6` (v7.113, la de `beta-prueba`), copia de solo lectura en `/tmp/claude-0/w7113run`. No toqué `app/` ni `docs/`.
Medí en Chromium 1243 con el reloj fijo (America/Costa_Rica, 10:00). Los guiones están en el scratchpad de esta sesión (`agui_estados.py`, `agui_extra.py`); no son pruebas del repo.

**En corto:** la app no calcula el aguinaldo. La persona escribe el monto y la app muestra **5 números**: el monto, «A tu ahorro», «A {deuda}», «Para vos» y nada más (las horas, «Por día» y «Te llega al mes» no cambian). Los 5 cuadran con el spec en todo lo que medí. No hay NaN, «₡-0» ni desbordes a 320. Hay **un hueco grande**: en Hoy, el paso «Tu aguinaldo» casi nunca se ve (sección 5, E1).

---

## 1. Qué dice el spec

### 1a. Las reglas vigentes

| # | Regla | Dónde (spec) | Aprobación |
|---|---|---|---|
| R1 | El dato: `S.aguinaldo` (monto) y `S.aguiYear` (el año en que se anotó). Viaja con el respaldo. | §2 l. 29; 6j l. 653; 6o.2 d l. 2782 | §2 base; `aguiYear` sale de R2-08 (v7.51) |
| R2 | **Cómo se anota:** la hoja «Lo que te llega al mes» › «Cambiar» › «Monto del aguinaldo», en una fila de dos con «Día de pago». «Guardar» lo guarda con el año de hoy. | 6o.2 b l. 2777; Q13 l. 2434 | Wilmer, 20 oct, 01:56:57Z («2A») y C11 (12 oct) |
| R3 | **Cómo se calcula el monto:** no se calcula. La persona pone el que sabe. | 6o.2 a l. 2771 (salió «Poné el monto que ya sabés», `agui_sub`) | C11, «salen los dos» (12 oct) |
| R4 | **Lo que se ve, cerrada:** la fila «Aguinaldo», con «llega en diciembre» debajo, y el monto de este año o «—». | 6o.2 a l. 2771; 6ba.9 1 d l. 5132 (filas, no cajitas) | 20 oct (2A); filas: Wilmer, 5 nov, 07:41:27Z |
| R5 | **C32:** solo cuenta si es de este año. De otro año: «—», sin sugerencia; el dato no se borra. | 6o.2 a l. 2774 | «24 h, A»: Wilmer contestó la tanda sin cambiarla (20 oct). No lo dijo con sus palabras. |
| R6 | **C8:** el aguinaldo no entra en «Te llega al mes», «Por día» ni las horas, tampoco en diciembre. | 6o.2 a l. 2775 | igual que R5 |
| R7 | **La sugerencia (C15):** `A = round(aguinaldo)`; `ahorro = round(min(max(0, 3 × lo básico − ahorro de hoy), round(A × 0,5)))`; `resto = A − ahorro`; `deuda = min(round(saldo), round(resto × 0,7))`; «Para vos» = `resto − deuda`. Suma exacto. | 6o.2 c l. 2779 | La forma de la cuenta: «24 h, A». **Los porcentajes (½ y 70 %) nunca los aprobó Wilmer: W43b abierta** (6o.4 l. 2801; 6e5 D l. 195). |
| R8 | **C33:** la deuda es la de «Anotar un pago extra» (`extraTarget() || targetDebt()`). Sin ninguna, sin fila. | 6o.2 c l. 2780; F6 l. 1299 | «24 h, A» |
| R9 | **24 A:** sin fila «A {name}» cuando da ₡0. | 6q.8 l. 3162 | Wilmer, 20 oct, 18:57:34Z |
| R10 | **En qué mes cae:** «llega en diciembre». Calendario tico: a más tardar el 20; pensionados de la CCSS con la pensión de fines de noviembre. | 6o.7 l. 2852; 6e9 B l. 515 | textos de 6o.7 (12 oct, «1 sí») |
| R11 | **El paso «Tu aguinaldo» de Hoy:** del 1 nov al 20 dic, si no hay monto o es de otro año. Abre la hoja con los campos abiertos y el foco en el monto. | 6f l. 591 y 595; 66-Q4 l. 2829; L32 7c-b l. 2330 | 6f: 26 sep. **R2-08 (otro año): «falta que Wilmer lo apruebe»** (l. 595 y l. 4623). |
| R12 | **R2-08:** tocar el paso con un monto ya anotado lo cuenta como de este año. | 6f l. 595; 6o.2 d l. 2782 | sin aprobar (l. 4623) |
| R13 | **66-Q5:** con «Cambiar» y el monto de otro año, el campo sale vacío; guardar sin tocarlo no cambia nada. | l. 2830 | decisión de quien construye |
| R14 | **Ejemplos:** aguinaldo 0 en los 7; del 1 nov al 20 dic Hoy lo pide. | 6l R (R7) l. 986 | 3 oct |
| R15 | **PRO:** el aguinaldo no es PRO. Con «Del 1 al 15» anotado, la hoja suma esa fila (antes 2 × 2 cajitas). | 6q.4 10 l. 3082; 6ba.9 1 d l. 5132; regla del PRO l. 560 | 20 oct; 5 nov |
| R16 | **Siete consejos del día** sobre el aguinaldo (tip02, 13, 26, 38, 49, 50, 54), fuente MTSS. | 6e8 D l. 386–441 | v7.29 |
| R17 | Guardar en la hoja = guardar en Ajustes (mismo `S`); `aguiParts` cambia con lo básico. | 6o.2 b; 6u.2 B8 l. 3692 | — |

### 1b. Lo que el spec deja abierto o se contradice

| # | Qué | Dónde | Qué hace el código |
|---|---|---|---|
| A1 | **Fechas del paso:** 6f dice «1 de noviembre al 20 de diciembre»; 6o.2 d dice «**octubre** al 20 de diciembre». | l. 591/595 contra l. 2782 | Noviembre (`mo===10`). La prueba r2-08 exige que el 31 oct no salga. **6o.2 d está mal.** |
| A2 | **Cuántos pasos se ven:** 6f dice «máximo 3»; la app muestra 1 (comentario del código: «spec 6l A, F4, Hoy A»). El aguinaldo es el último de 8. | l. 591; `index.html:3430` | `slice(0,1)`. Ver E1. |
| A3 | **El reparto (½ al ahorro, 70 % del resto a la deuda):** escrito como fórmula en C15, pero «queda como hoy, pendiente de W43b». Tampoco aparta primero lo de diciembre (marchamo, regalos). | 6e5 D l. 195; 6o.4 l. 2801; D4 del presupuesto l. 742 | Lo hace así. |
| A4 | **R2-08 sin aprobar** (l. 595, l. 4623), pero 6o.2 d lo repite como «lo que no cambia». | — | Lo hace. Ver E2. |
| A5 | **Filas en ₡0:** 24 A esconde «A {name}» en ₡0; «A tu ahorro ₡0» sigue saliendo. Propuesta de esconderla en `fable-cierre/decisiones.md` (Mejoras propuestas), sin decidir. | l. 3162; 6o.2 c («tres filas») | Muestra «A tu ahorro ₡0». |
| A6 | **Texto viejo en el spec:** la tabla de §1 dice que Tu plata tiene «Aguinaldo repartido» (l. 13); 6e9 E (l. 554) cita la frase «Con {amount}, te sugiero… Diciembre también es para vivir.» y 6e9 B (l. 510) la tarjeta en Tu plata. Todo eso salió en la v7.64 y la v7.66. | l. 13, 510, 554 | — |
| A7 | **«Lo pago con el aguinaldo»** para gastos de diciembre (6e7 B2 a), **D4** del presupuesto (el aguinaldo cubre diciembre) y «Próximos 6 meses» con el aguinaldo (6k): propuestas sin construir. | l. 268, 724, 742 | No existen. |
| A8 | **Cómo calcularlo:** el spec no pide calcular nada. tip02 explica la regla legal, pero no hay ayuda para sacar el monto. | — | — |

Notas viejas de Wilmer (`/mnt/project-files/fable-cierre/decisiones.md`): K017 (24 A) cerrado con `t66-sug` y `t70-c04`; «Fila A tu ahorro ₡0» como mejora propuesta, sin el sí. `docs/DECISIONES.md` no menciona el aguinaldo.

---

## 2. Qué hace la app

### 2a. Funciones (`app/index.html`)

| Función o lugar | Línea | Qué hace |
|---|---|---|
| `load()` | 1869 | Si hay monto sin `aguiYear`, le pone el año de hoy y guarda (R2-08). |
| `sample()` / `demoData` | 1812, 1826–1847 | Ejemplos con `aguinaldo:0`. Bienvenida: `aguinaldo:0` (l. 2172). |
| `dataSig()` | 1861 | Incluye `S.aguinaldo` (Armá tu plan empieza de nuevo si cambia). |
| `aguiOk()` | 2692 | `S.aguinaldo > 0` y año = hoy (sin año cuenta como de hoy). |
| `aguiParts()` | 2693 | La cuenta de C15 y C33. Devuelve `{A, toFund, toDebt, you, tg}`. |
| `ingSug()` | 2694–2695 | Las filas de la sugerencia. «A {name}» solo si `toDebt > 0` (24 A), con `esc()`. |
| `stepsList()` | 3423 | El paso `agui`: noviembre, o diciembre hasta el 20, sin monto de este año. Último de la lista. |
| `stepsHTML()` | 3430 | Muestra **solo el primer paso** (`slice(0,1)`). |
| `shIng(edit, fo)` | 4014–4016 | La hoja: filas «Cada mes», «Día de pago», «Del 1 al 15» (con quincena), «Aguinaldo». Con «Cambiar», el campo `sAgui` (vacío si es de otro año). |
| `ingDirty()` / `ingBack()` | 4017–4018 | «¿Salir sin guardar?» si cambió el monto. |
| `ingSave()` | 4019–4020 | Si se editó el campo: `S.aguinaldo = num('sAgui')`, `S.aguiYear` = año de hoy. |
| `case 'agui-step'` | 4302 | Tocar el paso: si hay monto (de cualquier año), lo pasa a este año y guarda; abre la hoja con el foco en el campo. |
| `SH_KEYS` | 4072 | `aguinaldo` y `aguiYear` viajan entre teléfonos. |
| `okShared` / `okFile` | 4102 | Valida el monto que llega (número ≥ 0). |
| `tipOfDay()` | 2286 | El consejo rota por día (índice = días desde el 1 ene 2026 mod 56), sin mirar la temporada. |
| `money()` | 1896 | `Math.round`, separador en-US, sin «₡-0». |

### 2b. Textos (I18N)

| Clave | ES | EN | Dónde sale |
|---|---|---|---|
| `st_agui_t` | Tu aguinaldo | Your aguinaldo | paso de Hoy |
| `st_agui_b` | Decidí antes de que llegue a dónde va cada colón. | Decide where every colón goes before it arrives. | paso de Hoy (dice «colón» también en dólares) |
| `ing_agui` | Aguinaldo | Aguinaldo | fila de la hoja |
| `ing_agui_when` | llega en diciembre | arrives in December | debajo de la fila |
| `agui_amount` | Monto del aguinaldo | Aguinaldo amount | campo |
| `ing_sug_h` | Con tu aguinaldo, te sugiero | With your aguinaldo, I suggest | sugerencia |
| `ing_sug_fund` | A tu ahorro | To your savings | fila |
| `ing_sug_debt` | A {name} | To {name} | fila |
| `ing_sug_you` | Para vos | For you | fila |
| `tip02, 13, 26, 38, 49, 50, 54` | (6e8 D) | (paridad) | consejo del día en Hoy |
| `agui_h` | Tu aguinaldo | Your aguinaldo | **sin uso** (spec l. 2403 dice que deja de usarse; la clave sigue) |

### 2c. Los números visibles

| Número | Dónde | Fórmula del código | ¿Cuadra con el spec? |
|---|---|---|---|
| N1 · Aguinaldo | hoja del ingreso, fila «Aguinaldo» | `aguiOk() ? money(S.aguinaldo) : '—'` | Sí (R4, R5). `money` redondea igual que `A`. |
| N2 · A tu ahorro | sugerencia | `round(min(max(0, ess×3 − fondo), round(A×0,5)))` | Sí (C15). |
| N3 · A {deuda} | sugerencia | `min(round(tg.balance), round(resto×0,7))`, `tg = extraTarget() || targetDebt()`; sin fila si da 0 | Sí (C15, C33, 24 A). |
| N4 · Para vos | sugerencia | `resto − toDebt` | Sí. Nunca negativo. |
| N5 · el campo | «Cambiar» | el monto con coma de miles, vacío si es de otro año | Sí (R13). |
| — | «Te llega al mes», «Por día», horas, Hoy, Tu plata | no usan el aguinaldo | Sí (C8, medido). |

---

## 3. Estados medidos en Chromium

Datos base: salario ₡900,000; lo básico ₡400,000; ahorro ₡100,000; Tarjeta ₡300,000 (36 %), Préstamo ₡1,500,000 (20 %); pago ₡100,000; bola de nieve; marchamo anotado. Aguinaldo ₡650,000.
Modelo escrito aparte (C15): A = 650,000; ahorro = min(1,100,000, 325,000) = **325,000**; resto 325,000; deuda = min(300,000, 227,500) = **227,500**; vos = **97,500**.

### 3a. Por fecha (ES y EN dieron los mismos números)

| Estado | 31 oct | 10 nov | 1 dic | 15 dic | 20 dic | 21 dic | 31 dic | 5 ene |
|---|---|---|---|---|---|---|---|---|
| Sin aguinaldo: paso en Hoy | no | **sí** | sí | sí | sí | no | no | no |
| Sin aguinaldo: fila | — | — | — | — | — | — | — | — |
| Con aguinaldo y deudas: fila | ₡650,000 | ₡650,000 | ₡650,000 | ₡650,000 | ₡650,000 | ₡650,000 | ₡650,000 | **—** |
| Con aguinaldo y deudas: sugerencia | 325,000 / Tarjeta 227,500 / 97,500 | igual | igual | igual | igual | igual | igual | sin sugerencia |
| Aguinaldo de 2025: fila / paso | — / no | — / sí | — / sí | — / sí | — / sí | — / no | — / no | — / no |

Todo cuadra con el modelo y con el spec. El 5 ene la sugerencia se va (C32): lo anotado en diciembre ya es «de otro año».

### 3b. Otros estados (10 nov y 15 dic; ES y EN)

| Estado | Lo que se ve | ¿Correcto? |
|---|---|---|
| Sin deudas (saldo 0) | ₡650,000 · A tu ahorro ₡325,000 · Para vos ₡325,000 (sin «A …») | Sí (6o.2 c) |
| Sin deudas (lista vacía) | igual; el paso visible es «Armá tu plan» | Sí |
| PRO prendido, quincena ₡400,000 | «Del 1 al 15 ₡400,000» antes de «Aguinaldo»; la sugerencia igual | Sí (6ba.9 1 d) |
| PRO apagado, quincena anotada | igual que prendido | Sí: la quincena es gratis desde 6ad.1 |
| Sin `aguiYear` (dato anterior a v7.51) | `load()` le pone 2026; se ve como de este año | Sí (R2-08) |
| Céntimos: ₡452,317.49; lo básico ₡150,000.50; ahorro 0 | ₡452,317 · 226,159 · Tarjeta 158,311 · 67,847 (suma 452,317) | Sí (modelo: 226,159 / 158,311 / 67,847) |
| Dólares: $2,000; lo básico $900; Card $800 | $2,000 · $1,000 · Card $700 · $300 | Sí |
| Enorme: ₡99,999,999,999 | 1,100,000 · Tarjeta 300,000 · 99,998,599,999 | Suma bien. Ver E4: la Tarjeta recibe su saldo entero. |
| Guardar «1.234.567,89» | ₡1,234,568 · 617,284 · Tarjeta 300,000 · 317,284 | Sí |
| Guardar «₡650 000» | ₡650,000 | Sí |
| Guardar «abc» o vacío | «—», el paso sigue | Sí |
| Datos de ejemplo el 10 nov | aguinaldo 0; Hoy muestra «Tu aguinaldo» | Sí (R14) |
| C8, 15 dic, con y sin aguinaldo | Hoy (₡40,000 / ₡390,000 / ₡100,000) y Tu plata: los mismos montos | Sí |

**A 320 px** (Inter y la letra angosta, ES y EN; con céntimos, dólares, 11 cifras, PRO y un nombre de deuda de 44 letras): nada fuera de pantalla. No vi NaN, «₡-0», `undefined` ni errores de consola. Lo único que falló en consola fue un 404 de un recurso, que viene del servidor de prueba y no del aguinaldo. **No comprobado en iPhone** (Safari, letra de Apple).

### 3c. Contra la ley

La app no calcula el aguinaldo, así que la ley solo pesa en los textos y en las fechas.

| Lo que dice la app | Ley 2412 (empresa privada) | ¿Bien? |
|---|---|---|
| tip02: «lo que ganaste de diciembre a noviembre, dividido entre 12» | art. 2 (reformado por Ley 3929, 1967): promedio de los salarios ordinarios y extraordinarios de los 12 meses antes del 1 de diciembre | Sí. «Lo que ganaste» incluye horas extra; no lo dice explícito. |
| tip13 y «llega en diciembre»; el paso dura hasta el 20 dic | art. 4: «dentro de los veinte primeros días del mes de diciembre» | Sí |
| tip38: los meses trabajados | art. 3: proporcional, con al menos un mes de servicio | Sí. Le falta el mínimo de un mes (detalle). |
| tip26: sin cargas sociales | art. 7: no cuenta para las cuotas de la CCSS; art. 9: exento de renta | Sí. «Solo la pensión alimentaria»: no lo verifiqué. |
| tip49 (un año para reclamar), tip54 (Inspección) | no están en la 2412 (prescripción del Código de Trabajo) | No verificado por mí |

**Fuente y cuánto confiar:** leí el texto de la Ley 2412 reproducido por [Bufete de Costa Rica](https://bufetedecostarica.com/ley-pago-de-aguinaldo-a-servidores-empresa-privada-en-costa-rica-2412/). Es secundario: no es SINALEVI ni el MTSS, aunque marca las reformas por número de ley. El SINALEVI oficial no me cargó. Sitios de prensa ([Delfino 2025](https://delfino.cr/2025/11/aguinaldo-2025-ocho-aspectos-clave-para-su-correcto-pago), [El Financiero](https://www.elfinancierocr.com/finanzas/calculadora-de-aguinaldo-en-costa-rica-2026/WUQHSBCHNVH7NAKZV4FIHA2FBU/story/)) coinciden: suma del 1 dic al 30 nov ÷ 12, a más tardar el 20 dic. El sector público va por la Ley 1835, que no revisé.

### 3d. Consejos del día en estas fechas

La rotación no mira la temporada. tip13 sale el 15 dic (bien). tip50 («Antes de que llegue el aguinaldo…») sale el 26 nov (bien) y también el **21 ene 2027**, ya cobrado. tip02 sale el 4 dic. Detalle, no error.

---

## 4. Pruebas que ya existen

Corrí `v766/t66-sug.py`, `v766/t66-ing.py`, `v751/r2-08.py` y `v770/t70-c04.py` sobre la v7.113: **las 4 pasan**, sin errores.

| Número o regla | Prueba que lo mira | Qué le falta |
|---|---|---|
| N2–N4, la sugerencia (C15, C33) | `v766/t66-sug.py`, con modelo aparte (`_v766.sugerencia`), 9 casos y mutantes (`v766/mutantes.py`); `v780/c09-guardar.py` (`aguiParts` igual por los dos caminos, también en dólares) | Solo ES, solo 390, solo el 5 nov. Sin escenarios al azar. |
| 24 A (sin «A {name}» en ₡0) | `v766/t66-sug` (`centimos_sin_pago`), `v770/t70-c04` (`ok_24a`) | — |
| N1, la fila; C32 (otro año) | `v766/t66-ing` D (14 oct 2027); `v7101test` te-llega; `v770/t70-c05` (orden con «Del 1 al 15»); `v7112/ingreso_hoja.py` | El cambio de año (31 dic → 1 ene) con un monto de diciembre no tiene prueba. |
| C8 | `v766/t66-ing` H (oct y dic, en la página y en pantalla) | — |
| Guardar, «Cambiar», «Atrás», foco | `v766/t66-ing` E y F; `v766/t66-guardar` | — |
| El paso de Hoy, fechas y año | `v751/r2-08.py` (31 oct, 1 nov, 15 y 20 nov, 1, 20 y 21 dic, varios años; respaldo; archivo); `hoytest.py`; `rtest.py` r15 (ejemplos el 15 nov) | Todas preparan el estado **sin otros pasos antes**. Ninguna mira que el paso puede quedar escondido (E1). |
| R2-08: tocar el paso con el monto de otro año | `v751/r2-08` caso 3 (lo da por bueno) | Ninguna prueba mira «Atrás» sin guardar (E2). |
| Textos ES/EN | `v766/t66-semana`; paridad en `invariantes.py` | — |
| 320 px | `v766/t66-ing` (una vista a 320); `botonestest`, `margenestest` (genéricos) | La sugerencia a 320 con montos largos y EN no tiene prueba propia (medido aquí: bien). |

**Números sin prueba:** la sugerencia en inglés y a 320; la sugerencia del 1 al 31 de diciembre y del 1 de enero; un monto con céntimos que llega por respaldo o por archivo; montos de 11 cifras en la sugerencia; la deuda sugerida cuando su pago del mes todavía falta (E4).

---

## 5. Lo que propongo

### Errores y riesgos (con evidencia)

- **E1 · El paso «Tu aguinaldo» casi nunca se ve.** Hoy muestra un solo paso (`stepsHTML`, `slice(0,1)`) y el aguinaldo es el último de 8. Con el marchamo sin anotar, `stepsList()` da `["yearly","agui"]` y solo se ve «Gastos que vienen una vez al año» (medido del 10 nov al 20 dic). Igual pasa sin ahorro de emergencia (`fund`), sin lo básico, con una tasa «No la sé» o con el plan sin armar. Un usuario nuevo de la beta tiene casi siempre alguno pendiente. Así que en diciembre casi nadie va a ver el aguinaldo, y la hoja solo se abre desde Ajustes o desde «Te llega al mes». **Necesita decisión de Wilmer** (orden de los pasos, o que en temporada el aguinaldo vaya primero).
- **E2 · Tocar el paso con el monto de otro año lo pasa a este año, aunque salgas con «Atrás».** Medido: monto de 2025, el 1 dic se toca el paso, «Atrás» sin guardar; `aguiYear` queda en 2026, el paso se va y la hoja sugiere ₡325,000 / ₡227,500 / ₡97,500 con el monto del año pasado. Es lo que dice R2-08, pero R2-08 sigue «sin aprobar» y choca con el espíritu de 66-Q5 (el de otro año no se usa sin tocarlo). **Decisión de Wilmer.**
- **E3 · Spec contradictorio:** 6o.2 d dice «octubre» (l. 2782); 6f y el código dicen noviembre. Hay que corregir el spec (sin cambio de código).
- **E4 · «A {deuda}» puede pagar de más.** Usa el saldo entero de hoy, sin restar el pago del mes que todavía falta. Con un aguinaldo grande sale «A Tarjeta ₡300,000» (el saldo completo) mientras el plan también le pide su pago del mes. Si la persona hace las dos cosas, se pasa. C15 lo dice así («saldo de la deuda»). Cambiarlo es matemática nueva: **Wilmer.**
- **E5 · Spec viejo:** l. 13, 510 y 554 todavía describen la tarjeta y la frase de Tu plata. Hay que limpiarlo.
- **E6 · Detalles:** `agui_h` sin uso; `st_agui_b` dice «colón» también en dólares; tip50 sale en enero.

### Huecos de prueba (sin decisión: no cambian lo que se ve)

1. Una prueba de la sugerencia con modelo aparte y **escenarios al azar** (céntimos, dólares, 1 a 12 cifras, ahorro lleno, sin lo básico, sin deudas, varias deudas, pagos del mes hechos y no hechos), en **ES y EN**, a **320 y 390**, en las fechas del 10 nov al 5 ene.
2. El paso de Hoy **con otros pasos pendientes** (documentar E1 hasta que Wilmer decida).
3. El **cambio de año**: monto del 15 dic visto el 31 dic (cuenta) y el 1 ene (no cuenta).
4. E2: «Atrás» sin guardar después de tocar el paso con el monto de otro año (que diga lo que Wilmer decida).
5. Cada prueba se ve fallar con un mutante (½ → ⅓, sin `round`, `targetDebt` en vez de C33, `aguiYear` ignorado, `slice(0,1)` → orden cambiado).

### Matemática o texto nuevos (decide Wilmer antes de construir)

- **W43b:** el reparto (½ al ahorro hasta 3 meses de lo básico, 70 % del resto a una deuda). ¿Se queda, cambia, o primero aparta lo de diciembre (marchamo, regalos; 6e7 B2 a, D4)?
- **«A tu ahorro ₡0»:** esconder o no (cambio a lo aprobado; propuesta en `fable-cierre`).
- **Ayuda para calcular el aguinaldo** (suma de diciembre a noviembre ÷ 12, con horas extra): matemática y texto nuevos.
- **Que la sugerencia se pueda anotar** (un toque a «Anotar un pago extra» o a «Agregué» del ahorro): texto y flujo nuevos.
- **E1, E2 y E4**, arriba.

---

**Cómo llegué aquí.** Supuse que «PRO encendido» es `S.pro.on` con una quincena anotada (lo único del PRO que toca esta hoja). Le di más peso a lo medido en Chromium que a los comentarios del código. Los números esperados los saqué de la fórmula C15 a mano, no de la pantalla. Dudas: no lo comprobé en iPhone; la ley la leí en una reproducción y no en SINALEVI; no revisé la Ley 1835 (sector público). Sesgo posible: buscando errores, pude haber exagerado E4, que el spec permite.
