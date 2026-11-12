# 04-tu-plata · Crítico en inglés (v7.49, commit 3e01769)

Reloj fijo: **2026-09-30 10:00 (America/Costa_Rica)**, salvo donde digo otra fecha (29/9, 5/10, 21/10 y 12/11 para los consejos). Chromium 1194, `locale en-US`, 390 px (y 320/360 donde lo digo).
Scripts y salidas en `en/04-tu-plata/crit/`: `c1.py` (aguinaldo en casos borde, «Short by», montos enormes, gasto del año en un mes que ya pasó, los 56 consejos), `c5.py` (idioma y ejemplos **con los botones de Ajustes**, atrás del navegador y recargar), `c6.py` (recibo a 320/360 con salarios de ₡3,5 M a ₡250 M), `c7.py` (el consejo de Tu plata en días sin pago), `c8.py` (la pista del salario abierta desde el recibo). JSON: `c1a.json` (secciones 1–4, 6, 7), `c5.json`, `c6.json`, `c7.json`. Cero errores de consola en todas.

## Qué no miró el tester (y ahora sí)
1. **El contenido del consejo de Tu plata según el día.** Leyó «tips», pero con el reloj en un solo día. El consejo rota entre las 56 frases, y tres son de «acabás de pagar».
2. **El aguinaldo en casos borde:** sin deudas, sin lo básico, con la meta cumplida, con la deuda objetivo casi pagada.
3. **El estado «Short by»** (lo básico mayor que lo que entra) completo: la pestaña y el recibo.
4. **La línea de quincena** del salario (el enfoque del área la nombra; ninguno de los dos informes la cita).
5. **Ajustes de verdad:** cambiar idioma y cargar un ejemplo con los botones, atrás del navegador con dos hojas, recargar con el recibo abierto.

## Hallazgos nuevos

### 04-tu-plata-C1 · media · CONFIRMADO — Tu plata felicita por un pago que no hiciste
- **Dónde:** tarjeta del consejo (`#moneyTip`, `moneyTop()` index.html l.1396; `tipOfDay()` l.1300). Frases `tip14`, `tip36`, `tip48`.
- **Repro:** ejemplo base, sin pagos este mes (`monthPayments()` todo `paid:null`), pestaña Money, con el reloj en:
  - 2026-09-29 → «THIS ONE IS FOR YOU / Celebrate this payment. No need to spend: a deep breath is enough.»
  - 2026-10-21 → «THIS ONE IS FOR YOU / You just made a payment. That is taking care of yourself, even if it does not feel like it.»
  - 2026-11-12 → «THIS ONE IS FOR YOU / You moved forward today. Now you can take a break from thinking about money.»
- **Evidencia:** `crit/c7.json`, capturas `crit/tip_2026-09-29.png`, `tip_2026-10-21.png`, `tip_2026-11-12.png`.
- **Por qué importa:** en Hoy esas frases solo salen después de «Ya pagué» (`justPaid`, l.1296). v7.35 (spec l.551) llevó «las mismas 56 frases» a Tu plata sin ese filtro, así que 3 de cada 56 días la app le dice a alguien que no pagó que acaba de pagar. Para una persona con deuda atrasada es lo contrario de honesto. Pasa igual en español («Acabás de hacer un pago»). No está en R1–R10.
- **Arreglo (decide Wilmer, cambia comportamiento):** en Tu plata saltar las frases de «después de pagar» (14, 36, 48) y tomar la siguiente; o mostrarlas solo si hay un pago anotado hoy.

### 04-tu-plata-C2 · baja · CONFIRMADO — El aguinaldo sin deudas sugiere «₡0 to —»
- **Dónde:** tarjeta «Your aguinaldo», `agui_plan` (l.1402).
- **Repro:** ejemplo base, `S.debts=[]`, escribir 1000000 en «Aguinaldo amount» y salir del campo.
- **Evidencia (`c1a.json` → `agui.nodebts`, captura `crit/agui_nodebts.png`):** «With ₡1,000,000, I suggest: ₡500,000 to your savings, **₡0 to —**, and ₡500,000 for you. December is for living too.»
- Casos vecinos, mismo origen (una sola frase para todos los casos):
  - Sin lo básico (`essentials=0`, ahorro ₡1,800,000): «**₡0 to your savings**, ₡620,000 to Tarjeta BAC…». La meta es 0 porque no hay lo básico, y la frase parece decir que no ahorres.
  - Deuda objetivo casi pagada (todas en ₡1,000): «₡500,000 to your savings, ₡1,000 to Tarjeta BAC, and **₡499,000 for you**». Lo que la primera deuda no usa va a «for you», no a la siguiente deuda. Puede ser decisión; lo marco para que Wilmer lo vea.
- Quien termina de pagar todo es justo quien más usa esta tarjeta en diciembre. Pasa igual en español («₡0 a —»).
- **Arreglo (textos nuevos ES/EN → Wilmer):** sin deuda con saldo, una frase sin la parte de deudas; con `goal=0`, no hablar del ahorro o mandar a anotar lo básico; y decidir si el sobrante va a la siguiente deuda del plan.

### 04-tu-plata-C3 · baja · CONFIRMADO — «If you are paid every two weeks, add both»: en inglés eso es otra forma de pago
- **Dónde:** `sal_hint`, bajo el salario en Ajustes (l.1868). En Tu plata se llega por el recibo → «Take-home pay» → Change.
- **Evidencia (`c8.py`, captura `crit/sal_hint.png`):** con el foco en `sSal` se lee «If you are paid every two weeks, add both. If what comes in changes, use a slow month. If you run a business, use what you take home.»
- **Por qué importa:** la quincena tica es **dos veces al mes** (15 y 30: 24 pagos al año). En inglés «every two weeks» es *biweekly* (26 pagos al año, a veces 3 en un mes). Quien cobra cada dos semanas y suma dos pagos anota ~7,7 % menos de lo que gana (26/24), y eso cambia «What you have left» y las horas de todas las pantallas. El español («por quincena») está bien; lo que falla es la traducción.
- **Arreglo (texto → Wilmer):** «If you are paid twice a month, add both.» Y, si se quiere cubrir *biweekly*: «If you are paid every two weeks, multiply one paycheck by 26 and divide by 12.» (o dejarlo para la quincena completa de 6e9 B).

### 04-tu-plata-C4 · baja · CONFIRMADO — «a pocket at your bank» no se entiende en inglés
- **Dónde:** fila «Set aside for surprises», subtítulo `mn_o_fund_s`.
- **Evidencia (`c5.json` → `money`, ejemplo house):** «Set aside for surprises / **In another account or a pocket at your bank**».
- Es un calco de «bolsillo», que es el nombre de un producto de algunos bancos ticos. Un angloparlante lee «pocket» como un bolsillo de verdad. No está en T2 ni en R6.
- **Arreglo (texto → Wilmer):** «In a separate savings account, or a savings space in your bank's app.»

### 04-tu-plata-C5 · baja · PLAUSIBLE — Con «Short by», el resto de la pestaña sigue como si alcanzara
- **Repro:** ejemplo base, lo básico = salario − pago + ₡50,000 (queda «SHORT BY ₡138,708»), 320 px, de día y de noche.
- **Evidencia (`c1a.json` → `short`, `crit/short_light.png`, `short_dark.png`, `short_until_light.png`):** el recibo dice «To make it work, you can lower your savings or your debt payment…». Mientras tanto, en la misma pestaña: la lista «When you get paid, in this order» sigue pidiendo «Set aside for surprises ₡60,000» y «Yearly costs ₡28,708» sin ninguna marca; «Saving ₡60,000 a month, you get there by December 2026.»; y el aguinaldo manda la mitad al ahorro. Una persona sin educación financiera ve un número en rojo arriba y una lista que le pide pagar todo.
- Es PLAUSIBLE porque es juicio de diseño (el orden sirve igual). No lo probé con personas.
- **Arreglo (decide Wilmer):** con `free<0`, una línea bajo la lista («This month it does not all fit. Start from the top; see where it comes from ›»), o que la fila del ahorro diga «what you can».

## Probado y sin defecto nuevo (cobertura)
- **Idioma con el botón de Ajustes** estando en Tu plata: se queda en la pestaña, todo pasa a inglés salvo «Regalos de diciembre» / «Seguro de la casa» (R6-03) y los aria-label «Tema» y «Ajustes» (R6-01). **Ejemplo con el botón** («Mortgage, car and microloan»): carga sin preguntar porque no había cambios, lleva a Debts (así está en el código) y avisa con toast en inglés.
- **Atrás del navegador:** desde el formulario del gasto del año vuelve a su hoja («una hoja abierta desde otra vuelve a ella», 6e8). El nombre que escribí se descarta sin preguntar, igual que la X. El segundo atrás cierra y deja Money.
- **Recargar con el recibo abierto:** la app vuelve a Today en inglés. El spec lo pide (l.233: «Al recargar con algo abierto, la app queda en la base»). No lo reporto; ojo: si iOS recarga mientras alguien escribe el aguinaldo, lo escrito sin salir del campo se pierde (familia de T3).
- **Recibo a 320 y 360** con salarios de ₡3,5 M, 9,5 M, 25 M, 99 M y 250 M: nada fuera de pantalla. Las etiquetas se parten en 2–5 líneas («Take-/home pay» con guion a ₡250 M). Solo con montos absurdos de 12 cifras (₡999,999,999,999) los importes del recibo se salen a 320, de día y de noche, en ₡ y en $ (`huge_until_*.png`): es R8-10 (no hay tope).
- **Gasto «Just once» en un mes que ya pasó** (agosto, creado el 30/9): «Due in August: 11 months to go.» y ₡10,000 al mes; lo toma como agosto del año que viene. Es coherente; no lo reporto.
- **Los 56 consejos en inglés:** ninguno con `{…}` sin llenar ni con español. Tip 23 usa ₡ fijo también en dólares (menor; no lo abro como hallazgo).
- **Octubre en dólares:** el paso del aguinaldo en Hoy («Decide where every colón goes…») no salió con el ejemplo base el 5/10. No pude verlo en pantalla, así que no lo reporto (el texto dice «colón» fijo, `st_agui_b`).

## Lo que queda sin probar
- iPhone real (VoiceOver, teclado numérico con «Done», recarga de iOS).
- El .ics del día de pago y la animación del tarrito (otras áreas).
- Quincena real: con una sola fecha de pago, el recibo cubre el mes entero aunque la persona cobre el 15 y el 30. El spec lo deja para después (6e9 B, l.512).

## Cómo llegué aquí
- Supuse que `loadDemo()` + `S.lang` equivale a los botones de Ajustes. Lo comprobé una vez con los botones de verdad (`c5.py`) y el resultado fue el mismo.
- Busqué lo que depende del **día** y del **estado** (consejo rotativo, sin deudas, «Short by»), porque el tester fijó un solo día y usó los ejemplos tal cual. C1 salió de leer `TIP_T` y calcular qué fecha da cada frase. Después lo medí en esas fechas.
- Pesé más lo que una persona sin educación financiera leería mal (C1, C2, C3) que el estilo. C3 lo marqué CONFIRMADO por el texto que se ve. Que alguien anote menos salario es inferencia mía, no lo medí con personas.
- Dudas: C1, C2 y C5 pasan igual en español, así que no son del inglés; los dejo porque nadie los reportó. C5 es juicio de diseño. En C2, que el sobrante vaya a «for you» puede ser a propósito.
- Sesgo posible: leo «every two weeks» con el uso de EE. UU. En inglés británico «fortnightly» es igual de *biweekly*, así que la conclusión no cambia.
