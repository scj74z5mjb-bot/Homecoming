# Revisión v7.33–v7.34 · lente TEXTOS E IDIOMA

Diff: 7e7b50c (v7.33, paso 2) y 585fc6a (v7.34, Tu plata). Scripts: `probe_textos.py`, `probe2.py`, `probe3.py` en esta carpeta (reloj fijo 2026-09-28, Chromium 1194).

## Lo que está bien (verificado)
- Paridad: `i18nCheck()` = 738/738, ok. Las claves viejas `wz2_row_*`, `wz2_err_min`, `wz2_under*`, `wz2_extra*` se borraron de ES y EN, y ni el código ni las pruebas las usan.
- Plural: `plural()` arregla «unos 1 meses» → «1 mes» y «about 1 months» → «about 1 month» (probado con n=1 en wz2_sooner y con monthsLabel(1)).
- «extra» no aparece en ningún texto nuevo.
- esc(): el nombre de la deuda en `sh_budget_freed` se escapa (probado con `Tarjeta <i>BAC</i>`). moneyTop no muestra texto del usuario.
- .ics: SUMMARY y DESCRIPTION pasan por icsEsc (coma, punto y coma, salto de línea). Plegado a 73 bytes correcto. Título ES «Hoy te pagan» y EN «Payday today». Payday 31 → BYMONTHDAY=28,29,30,31;BYSETPOS=-1.
- No hay desborde a 320 px en EN con Tu plata (scrollWidth − innerWidth = 0) ni en el paso 2.
- No hay lookbehind en el código nuevo.

## Hallazgos

### 1. «Pagadas este mes ✓» con pagos parciales (media)
`app/index.html:1344`: `debtsDone=mp.every(x=>x.paid)`. `x.paid` es cualquier pago regular del mes, sin importar el monto.
Repro: loadDemo('base'); borrar los pagos de setiembre; anotar ₡1,000 en cada deuda con saldo; tab='savings'.
Se ve: «Tus deudas · Pagadas este mes ✓ · ₡520,000», con ₡3,000 pagados contra mínimos de ₡55,500, ₡165,000 y ₡215,000.
Debería: el ✓ solo cuando lo del mes está pagado (al menos el mínimo o el pago del plan de cada deuda). Lo mismo, más leve, con «Apartado ✓» (cualquier entrada > 0 desde el día de pago, aunque sea ₡1).

### 2. «Incluye los {freed} que le pagabas a {name}» dice algo falso (media)
`app/index.html:1751` (shBudget) y claves `sh_budget_freed`/`sh_budget_freed_many` (líneas 682 y 1022).
(a) {freed} es la suma de `d.min` de las deudas en cero, no lo que se les pagaba. En base, con la Tarjeta BAC en cero: «Incluye los ₡55,500 que le pagabas a Tarjeta BAC», pero se le pagaban ₡140,000 (el spec 6e9 A dice {pay} = planPay, «en el ejemplo ₡140,000»; Deudas dice «libera ₡140,000 al mes»).
(b) La frase sale aunque el pago ya se haya bajado. Repro: base; S.debts[0].balance=0; shBudget(); escribir 0; Guardar; shBudget() otra vez. Se ve «En total: ₡380,000 al mes» (= mínimos) y todavía «Incluye los ₡55,500 que le pagabas a Tarjeta BAC… Si lo bajás, terminás más tarde.». No incluye nada.
Debería: mostrarse solo si lo de más cubre lo liberado, y con el monto que la deuda recibía.

### 3. La guía del tester todavía dice «Ahorro» (media)
`app/guia.html:9`: «**Ahorro:** tu ahorro de emergencia, los gastos que vienen una vez al año y el aguinaldo.» La pestaña ahora es «Tu plata» y trae «Lo que te queda» y «Cuando te pagan». El tester va a buscar una pestaña que no existe.

### 4. El caché no subió para v7.34 (media, fuera de la lente)
`app/sw.js:2`: `const CACHE='homecoming-v7.33';` en HEAD (585fc6a). Regla 3 de CLAUDE.md: los teléfonos siguen con la versión vieja.

### 5. La tarjeta «Lo que te queda» reusa el encabezado del recibo (baja)
`app/index.html:1339`: `per=t('r_lead',…)` → «Así sale, con lo que anotaste. Es para todo el mes: del 24 de setiembre al 24 de octubre.» En la tarjeta no hay ninguna cuenta a la que «Así sale» se refiera; y dos líneas abajo `mn_quincena` repite «Este número es para todo el mes». El spec pide solo «Es para todo el mes: del {from} al {to}».

### 6. El recordatorio del día de pago no se puede obtener sin deudas (baja)
`app/index.html:1646`: remindersICS devuelve '' si no hay deudas (toast rem_none) y el botón vive en Deudas. Quien no tiene deudas no recibe el «Hoy te pagan», aunque la lista de Tu plata sí le aparece.

### 7. Claves huérfanas ct_sav1_* y ct_sav2_* (baja)
`app/index.html:603` y `943`: ya no las usa nadie (TIPS.savings usa ct_mn*). No rompen nada, pero inflan «Textos revisados» y la paridad. Tampoco existe la frase del spec «Tu ahorro ahora está en Tu plata.»; `ct_mn1_b` la cubre en parte («Tu ahorro sigue aquí, más abajo»), pero solo la ve quien tiene `S.tips` (quien terminó el recorrido de Hoy nuevo).
