# 08-textos-ingles · Tester con la app en inglés (v7.49)

Reloj fijo: **miércoles 30 de septiembre de 2026, 10:00** (`page.clock.install`). Chromium 1194, 390×844 (y 320/360 para desbordes), día y noche.
Scripts y capturas en esta carpeta: `dump.py` (todo el texto visible de 6 ejemplos × 4 pestañas × 22 hojas × 6 pasos de Armá tu plan × 8 ¿Y si…?, 26 stickers y los 4 recorridos → `dump_en.json`, 1625 textos), `onb.py` (bienvenida completa en inglés, día y noche, con el recorrido), `edge.py` y `edge2.py` (casos puntuales), `over.py` (desbordes a 320/360), `pairs.txt` (las 779 claves ES/EN lado a lado; leí las 779).

No repito lo que ya está en `revision/`: R6-01 (aria «Tema»/«Ajustes»), R6-02 («Todas mis deudas»), R6-03 (nombres de ejemplo en español), R6-05 (nombres de archivo), R6-06 (frases armadas en código), R6-07 (claves muertas), R3-07 (CSV «Capital», «h»), R2-09 (fecha cruda «2026-09-15» en el historial), R2-07 (.ics con el mínimo), R1-04 («Due on the 15th» ya pasado). En inglés se ven igual que como las describen.

## Hallazgos

### 08-textos-ingles-T1 · media · CONFIRMADO — Palabras de Costa Rica sin traducir ni explicar: «aguinaldo», «Marchamo», «Riteve», CIC, SUGEF, MEIC
- **Dónde:** Tu plata → «YOUR AGUINALDO / Your aguinaldo», «Aguinaldo amount»; Hoy (próximo paso) «Marchamo, Riteve, December gifts. Set aside month by month, they weigh less.» (`st_year_b`); 7 consejos del aguinaldo (`tip02`, `tip13`, `tip26`, `tip38`, `tip49`, `tip50`, `tip54`); `tip08/31/43/47/52` (CIC, SUGEF), `tip34` (MEIC).
- **Repro:** app en inglés, ejemplo «Card, loan and car» → Money, bajar a «Your aguinaldo». Ejemplo «Tight payment» → Today, paso «Costs that come once a year».
- **Evidencia:** `sav_bottom.png` («YOUR AGUINALDO», «Your aguinaldo», «It arrives by 20 December.»). En `dump_en.json`, contexto `tight | today`: «Marchamo, Riteve, December gifts…».
- **Además, no es coherente:** la hoja vacía de gastos del año sí traduce (`yearly_empty`: «Car tax, inspection, school start, December gifts»), y `tip12/39/46` dicen «car tax». El próximo paso de Hoy (`st_year_b`) deja «Marchamo, Riteve».
- **Por qué importa:** una persona que habla inglés no sabe qué es un «aguinaldo» (el decimotercer mes / bono de diciembre) y no puede usar esa tarjeta. CIC y SUGEF sin explicar se leen como siglas sueltas.
- **Arreglo:** en EN, `st_year_b` igual que `yearly_empty` («Car tax, vehicle inspection, December gifts…»). Para el aguinaldo: «Your Christmas bonus (aguinaldo)» la primera vez, o «13th-month pay». CIC: «your SUGEF credit report (CIC)». Lo decide Wilmer: son textos.

### 08-textos-ingles-T2 · media · CONFIRMADO — «Your jar toward A month of your life»: el nombre del logro entra con mayúscula a mitad de frase
- **Dónde:** Progreso, el tarrito (`jar_l`: «Your jar toward {name}», con `{name}` = título del logro `ms_173`, etc.).
- **Repro:** ejemplo «Card, loan and car», pestaña Progress.
- **Evidencia:** `prog_0.png`: «Your jar toward A month of your life». Lo mismo en español («Tu tarrito hacia Un mes de tu vida»), por la misma clave.
- **Arreglo:** que el nombre vaya como etiqueta y no dentro de la frase («Your jar · Next: A month of your life»), o comillas: «Your jar toward “A month of your life”». Es texto: lo aprueba Wilmer.

### 08-textos-ingles-T3 · media · CONFIRMADO — Los textos de «On time» cambian de sentido en inglés
- **Dónde:** `achh_ontime1` «Every debt paid within a month.» (ES: «Todas tus deudas pagadas en un mes», que quiere decir un mes al día). `achh_ontime2/3/6/12`: «Two months in a row.», «Three months in a row.»… (se pierde «con todo pagado»: ¿dos meses seguidos de qué?). Stickers de código: `stk_ontime1` «1 MONTH», que es el mismo texto de `stk_fund1` y de `stk_h173`. «2 MONTHS» y «3 MONTHS» también salen tres veces cada uno.
- **Repro:** Progress → Milestones → ON TIME.
- **Evidencia:** `prog_1400.png`: «One month on time / Every debt paid within a month.» y «Two months on time / Two months in a row». En inglés, «Every debt paid within a month» se lee como «pagaste todas las deudas en menos de un mes».
- **Arreglo:** «Every debt paid on time for a month.», «Two months in a row with everything paid.», etc. Stickers: «1 MONTH ON TIME» o «ON TIME ×1». Es texto: lo aprueba Wilmer.

### 08-textos-ingles-T4 · baja · CONFIRMADO — «about 1 more months»: el plural en inglés falla en ¿Y si…? → gasto sorpresa
- **Dónde:** `plural()` en `app/index.html:1091` corrige «1 months» → «1 month» solo si el 1 va pegado a «months». `wi_surprise_part` dice «about <strong>{months} more months</strong>», así que queda «1 more months».
- **Repro:** ejemplo «Card, loan and car» → Debts → What if…? → Surprise expense → monto 1950000.
- **Evidencia:** `edge.py`: «Your savings cover ₡1,800,000. The other ₡150,000 comes out of debt payments: about 1 more months at the end.» En español sale bien («1 mes más»).
- **Arreglo:** en `plural()` (rama EN) agregar `one(/(^|[^\d.,])1 more months/g,'1 more month')`, o cambiar la clave EN a «about {months} months longer» (ese sí lo corrige la regla que ya existe). Prueba: en `invariantes.py`, con `S.lang='en'`, ningún texto visible con `\b1 (more )?(months|hours)\b`.

### 08-textos-ingles-T5 · baja · CONFIRMADO — «All my debts reaches zero…»: el nombre automático en plural con el verbo en singular
- **Dónde:** Debts («All my debts reaches zero in about 3 months.»). Pasa en todas las frases `{name} reaches zero`/`is paid off` cuando la deuda es la de la bienvenida (`ob_debt_name`).
- **Repro:** bienvenida en inglés con 2000000 / 900000 / 600000 → Come in → Debts.
- **Evidencia:** salida de `onb.py`, contexto «8-debts». En español pasa lo mismo («Todas mis deudas queda en cero»). No es R6-02: R6-02 es el idioma del nombre, esto es la concordancia.
- **Arreglo:** un nombre en singular: EN «Everything I owe» / ES «Todo lo que debo». Así «Everything I owe reaches zero…» cuadra. Es texto guardado (ver R6-02): decide Wilmer.

### 08-textos-ingles-T6 · media · CONFIRMADO — Frases literales o raras para alguien que habla inglés
Todas las vi en pantalla (`dump_en.json`, `onb.py`, `edge2.py`). Propongo el cambio al lado; son textos, así que los aprueba Wilmer.

| Dónde (clave) | Se ve | Propuesta |
|---|---|---|
| Armá tu plan paso 1, error (`wz_err_rate`), casilla (`wz_rate_unknown`) | «Add the rate. If you don't know it, tick “I don't know it”.» | «I don't know» · «…check “I don't know”.» |
| Paso 1, error (`wz_err_due`) | «The due day goes from 1 to 31.» | «The due day must be between 1 and 31.» |
| Paso 2 (`wz2_never`), paso 4 (`wz_plan_bad`) | «Careful: with that the debt never finishes going down.» | «Careful: at that amount the debt never gets paid off.» |
| Paso 2 (`wz2_total_q`) | «Did you enter the total? Here goes only what you add on top of ₡10,000.» | «…Only enter what you add on top of ₡10,000.» |
| Hoja «What is each path?» (`sheet_rule`) | «How I suggest: if paying…» | «How I choose what to suggest: …» |
| Debts (`plan_order`) | «ATTACK ORDER» | «PAYOFF ORDER» |
| Bienvenida paso 3 (`ob_q3`), aviso (`ob_warn_pay`) | «How much reaches you each month?» · «…more than what reaches you each month.» | «How much do you take home each month?» · «…more than your take-home pay.» |
| Debts, bajo el monto (`per_month`) | «₡900,000 / a month, to your debts» | «a month toward your debts» |
| Historial de una deuda (`dh_principal`) | «Lowered the debt» (etiqueta de un monto) | «Went to the debt» / «Principal paid» |
| Anillo de «What you owe» (`tot_other`), con 7 deudas o más | «Other 3 · less than 1% of what you owe» | «3 others · …» |
| Hoy, «Until payday» con faltante (`until_gap`) | «That is what this month is short to cover everything.» | «That is how much this month falls short.» |
| Hoy, próximo paso (`st_under_b`), y `plan_under` | «This way the debt grows.» | «At this rate, the debt grows.» |
| Progreso (`ach_lead`) | «Every achievement sticks a sticker. Pending ones show how far you are.» | «Every milestone earns a sticker. The ones still ahead show how far you have to go.» |
| Hoja de gasto del año (`yv_monthly`) | «Set aside a month ₡1,208» | «Set aside per month» |
| Hoy, «Until payday» (`until_body`) | «Free after essentials, debts, savings and yearly costs, until the 24th.» | «Left for you after essentials, debts, savings and yearly costs, until the 24th.» |
| Tu plata (`mn_o_fund_s`) | «In another account or a pocket at your bank» | «In a separate account or savings space at your bank» |
| Bienvenida, botón final (`ob_enter`) | «Come in» | «Let's go» / «Continue» |

- **Por qué importa:** el público no tiene educación financiera. En inglés, «Attack order», «never finishes going down» o «what reaches you» obligan a releer. Lo demás está bien escrito: la mayoría de las 779 claves suenan naturales.

### 08-textos-ingles-T7 · baja · CONFIRMADO — Dos palabras para lo mismo: «achievement» y «milestone»
- **Dónde:** en la misma pantalla de Progress, el título es «Milestones» y debajo dice «Every achievement sticks a sticker». El aviso es «New achievement: Your plan built» (`ach_new`). El recorrido dice «toward your next milestone. Each milestone brings a sticker.» (`ct_prog1_b`).
- **Evidencia:** `prog_0.png`; `dump_en.json` («New achievement: Your plan built», contexto `base | today`).
- **Arreglo:** usar una sola palabra en EN (sugiero «milestone», porque es el título). En ES es siempre «logro».

### 08-textos-ingles-T8 · baja · CONFIRMADO — «Your plan built»: el nombre del primer logro no es gramatical
- **Dónde:** `ach_plan`. Sale en la lista de logros, en el aviso «New achievement: Your plan built» y en el aria «See the “Your plan built” sticker up close».
- **Arreglo:** «Plan built» o «Your plan is ready».

### 08-textos-ingles-T9 · baja · CONFIRMADO — Fecha al estilo británico en un solo lugar
- **Dónde:** `agui_sub`: «It arrives by 20 December.». Todo lo demás usa el orden de EE. UU. («Wednesday, September 30», «by July 2027», `date_dm` = «{month} {day}»).
- **Evidencia:** `sav_bottom.png`.
- **Arreglo:** «It arrives by December 20.»

### 08-textos-ingles-T10 · baja · CONFIRMADO — «basic expenses» en el recorrido y «essentials» en toda la app
- **Dónde:** `ct_today3n_b`: «Add your basic expenses and we tell you what you have left until payday.» (paso 3 de 4 del recorrido de Hoy, cuando falta lo básico). El botón de al lado dice «Add essentials». También dice «we tell you» donde debería ir «we'll tell you» (`ct_mn1n_b` sí lo dice bien).
- **Evidencia:** `onb.py`, tour2: «3 of 4 Until payday Add your basic expenses and we tell you…».
- **Arreglo:** «Add your essentials and we'll tell you what you have left until payday.» Lo mismo con `yearly_empty` («we tell you» → «we'll tell you»).

### 08-textos-ingles-T11 · baja · CONFIRMADO — La voz cambia entre «I» y «we»
- **Dónde:** bienvenida, paso del nombre: «What would you like me to call you?» y justo debajo «Your name or a nickname, so we can say hi.» En Armá tu plan: «I suggest paying…» (`wz_rec_*`) y «We use 36.48%, the maximum…» (`wz_rate_unknown_h`). Ajustes: «What I call you».
- **Evidencia:** `onb.py`, «1-name».
- **Nota:** en español pasa algo parecido («que te llame» / «Usamos»). Es una decisión de tono para Wilmer: el spec dice «Te sugiero», en primera persona singular.
- **Arreglo mínimo:** `ob_name_hint` EN → «…so I can say hi.»

### 08-textos-ingles-T12 · baja · CONFIRMADO (conocido y decidido) — Los stickers de Astra salen en español con la app en inglés
- **Dónde:** Progress → Milestones. Se ven «MI PLAN», «LO BÁSICO», «PRIMER PAGO», «1 MES AL DÍA» al lado de «Your plan built», «Essentials in order»…
- **Evidencia:** `prog_0.png`, `prog_1400.png`.
- **Nota:** CLAUDE.md dice que ya está decidido: primero los 26 en español y después un segundo set en inglés. Lo dejo anotado para la beta en inglés, no como defecto de código.

## Revisado sin hallazgos (cobertura)
- **Paridad:** 779 = 779. Leí las 779 claves EN contra ES (`pairs.txt`).
- **Español en pantallas inglesas:** con 6 ejemplos, 4 pestañas, 22 hojas, 6 pasos de Armá tu plan, ¿Y si…? con 8 montos, 26 stickers y 4 recorridos, lo único en español que queda son los nombres de ejemplo (R6-03), los aria de arriba (R6-01), «Español» (correcto) y el arte de los stickers (T12). Ningún `{x}`, `⟨clave⟩`, `undefined` ni `NaN`. Cero errores de consola en los 4 scripts.
- **Voseo:** ningún resto de voseo en EN.
- **Plurales:** «1 month», «1 hour», «in 1 month», «0 of 1 month», «1 month sooner» salen bien. Solo falla T4.
- **Ordinales:** 1st, 2nd, 3rd, 5th, 15th, 20th, 22nd, 24th bien.
- **Fechas:** en US («Wednesday, September 30», «September 30 to October 30»), salvo T9.
- **Bienvenida en inglés** con locale en-US: arranca en inglés sola. Recorrido de Hoy, Debts, Money y Progress leído completo, día y noche (mismos textos).
- **.ics en inglés:** SUMMARY y DESCRIPTION en inglés («Pay …», «Payday today», «…list in Money…»). El nombre de la pestaña coincide con la barra («Money»).
- **Tono:** las recomendaciones dicen «I suggest» o «Your plan suggests». Hay imperativos en consejos y ayudas («put it in your savings» en `wi_extra_all`). Es igual en español y no lo cuento como defecto.
- **Largo del inglés a 320 y 360 px** (base, tight, house; 4 pestañas, 10 hojas, 5 pasos de Armá tu plan): ningún botón ni etiqueta cortado y sin scroll horizontal. Lo único fuera de pantalla son piezas del tarrito en plena animación (`over.py`), y no son texto.

## No cubierto
- No lo probé en iPhone real ni con VoiceOver: medí el texto y los aria en Chromium.
- No evalué la calidad de los hechos en los consejos (leyes de Costa Rica). Solo cómo se leen en inglés.
- Los textos que solo salen con el respaldo encendido y un servidor (estados «Backed up…», errores de código o clave) los leí en el diccionario, pero no los vi en pantalla.
- No revisé `presupuesto.html`, `guia.html` ni `encuesta.html`: son solo en español a propósito.

## Cómo llegué aquí
- **Supuse** que el lector es una persona que habla inglés y no conoce Costa Rica. Con un lector expat tico, T1 pesa menos, porque «aguinaldo» y «marchamo» son palabras que ya conoce.
- **Pesé más** lo que cambia el sentido (T3, T2) o bloquea entender una tarjeta entera (T1) que el estilo. La tabla de T6 es mi criterio de inglés natural: tómala como propuesta, no como error.
- **Dudas:** «Hours home» / «brings hours back home» es la metáfora del producto y la dejé; a un angloparlante le puede sonar rara, pero cambiarla es de producto. «Come in» es aceptable; lo anoté porque suena a puerta de oficina.
- **Sesgos:** leí 1625 textos normalizados (números y nombres reemplazados), así que un error que dependa de un número concreto se me pudo pasar. T4 lo encontré a propósito, buscando el plural con montos. Mi búsqueda de español usa una lista de palabras propia.
