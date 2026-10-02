# 05-progreso · Tester en inglés (v7.49)

Reloj fijo: **2026-09-30 10:00 (America/Costa_Rica)** con `page.clock`. Chromium 1194, viewport 390×844 (y 320/360), dispositivo ×2, día y noche.
App en inglés con `S.lang='en'` y `loadDemo(...)` (los 6 ejemplos: base, cards, small, house, tight, split). Scripts y datos: `t1.py`…`t6.py`, `t*.json`, capturas en `shots/`.
Cero errores de consola y cero `pageerror` en todas las corridas.

## Hallazgos

### 05-progreso-T1 · media · CONFIRMADO — Los logros pendientes dicen en pasado que ya los hiciste
- **Dónde:** Progreso → Milestones (filas con cajita vacía) y la hoja de la cajita vacía (`shStk`, index.html:1766-1771, textos `achh_*` en 755-830).
- **Repro:** datos de ejemplo `base`, borrar pagos (`S.payments=[]`), abrir Progress.
- **Evidencia (t3.json, `nopay`):** cajita vacía «No. 03» con «First payment recorded / **You recorded your first payment.**»; «First cushion / **You put away your first emergency savings.**»; con el plan sin armar: «**You finished Build your plan.**». La hoja se abre con aria «See how to earn …» pero dice que ya pasó. En español pasa igual («Anotaste tu primer pago.»).
- **Arreglo:** una pista en infinitivo/imperativo para lo pendiente (p. ej. «Record your first payment.») y el pasado solo cuando está ganado. Claves nuevas en ES y EN.

### 05-progreso-T2 · media · CONFIRMADO — El tarrito y el logro cuentan la misma meta con números distintos
- **Dónde:** Progreso, arriba (`jar_sub`, `jarState()` index.html:1180) y la fila «A month of your life».
- **Repro:** ejemplo `base`, pestaña Progress.
- **Evidencia (t1.json, captura `shots/base-light.png`):** «58 h / hours home» · «Your jar toward A month of your life — **18 of 133 hours**» y más abajo, la misma meta: «A month of your life … **58 of 173 h**». Tras un pago extra: «132 h» y «92 of 133 hours». Para alguien sin educación financiera parecen dos cuentas que no cuadran.
- **Arreglo:** que el tarrito diga lo mismo que la fila («58 of 173 hours») o explicar que cuenta desde la meta anterior. Decide Wilmer.

### 05-progreso-T3 · media · CONFIRMADO — Etiquetas de stickers de código cortadas por la forma del sticker
- **Dónde:** `stickerFR` (index.html:1742-1755), stickers de código 09–26 en la lista y de cerca.
- **Repro:** `small` con `S.earned=ACH.map(a=>a.id)`, abrir cada sticker de cerca (t4.py).
- **Evidencia:** `shots/zoom-grid.png`: «ONE DOWN» (O y N cortadas), «EXTRA CASH» (E cortada), «TWO IN ONE» (T cortada), «HALF YEAR» (H cortada), «ONE YEAR» (R cortada), «8 HOURS» toca el borde. Medido con `isPointInFill` (t4.json): las esquinas del texto quedan fuera del recorte en extra1, extra5, h8, h173, h346, h519, h1038, h2076, debt1, s_early, s_double, s_dec. En español pasa también (MADRUGADOR, UNA MENOS, MEDIO AÑO…). En `debt1` las puntas de abajo también se cortan en el borde del SVG. Visto también: el punto de «No.» no se ve en algunos (No 15, No 20) — PLAUSIBLE, no lo medí.
- **Arreglo:** calcular el tamaño de la letra con el ancho real de la forma a esa altura (o bajar `ty`), no con `SAFE` fijo. No cambia el diseño, solo que el texto quepa.

### 05-progreso-T4 · baja · CONFIRMADO — En inglés, la meta se llama distinto en el tarrito y en el logro
- **Dónde:** `ms_8`/`ms_40` (index.html:1040) contra `ach_h8`/`ach_h40` (795, 798).
- **Evidencia (t5.json):** al ganarlo sale «New achievement: …» con el nombre del logro «A week of work», y al entrar a Progress el tarrito dice «**Full! You earned: A work week.**». En la lista: «A full day» y en el tarrito «Your jar toward **A full workday**». En español son idénticos («Una jornada completa», «Una semana de trabajo»); solo el inglés se separó.
- **Arreglo:** mismo texto en `ms_*` y `ach_h*` en inglés.

### 05-progreso-T5 · baja · CONFIRMADO — «about 1 more months at the end»
- **Dónde:** ¿Y si…? → Surprise expense (`wi_surprise_part`), `plural()` index.html:1091.
- **Repro:** `base`, Surprise expense = 2000000 (también `cards` 450000, `tight` 100000, `split` 100000).
- **Evidencia (t2.json):** «The other ₡200,000 comes out of debt payments: about **1 more months** at the end.» `plural()` solo corrige «1 months» pegado; «more» en medio lo esquiva. En español no pasa porque el orden es otro.
- **Arreglo:** texto sin número pegado («about {months} longer» con `monthsText`) o que `plural` reconozca «1 more months».

### 05-progreso-T6 · baja · CONFIRMADO — «you finish 0 months sooner»
- **Dónde:** ¿Y si…? → I get a raise (`wi_raise_r`, index.html:1852).
- **Evidencia (t2.json):** `small` y `split` con 1 %: «If half goes to the plan (₡3,900), you finish **0 months sooner**. The other half is yours.» Con 0 % en todos los ejemplos; con salario 0: «10% is ₡0 more a month… 0 months sooner». «Si entra plata extra» ya tiene la variante «The month you finish everything stays the same»; el aumento no.
- **Arreglo:** usar una variante «_same» cuando `months` sea 0. Texto nuevo: decide Wilmer.

### 05-progreso-T7 · baja · CONFIRMADO — «Your savings cover ₡0.»
- **Dónde:** ¿Y si…? → Surprise expense con ahorro en 0 (`wi_surprise_part` / `wi_surprise_same`).
- **Evidencia (t2.json, `tight`, fondo 0):** «Your savings cover ₡0. The other ₡100,000 comes out of debt payments…». Y con monto 0: «Your savings cover it completely. You keep ₡0 …».
- **Arreglo:** con ahorro en 0, frase propia («You have no savings yet, so the whole ₡X comes out of debt payments…»).

### 05-progreso-T8 · baja · CONFIRMADO — Si un pago gana dos logros, solo se anuncia el primero
- **Dónde:** `checkAchievements` (index.html:1777-1778): `toast(t('ach_new',{name:t('ach_'+fresh[0])}))`.
- **Repro:** `base`, en Today «Extra money came in» ₡620,000 a Tarjeta BAC (la deja en cero).
- **Evidencia (t5.json):** `S.earned` suma `extra1` y `debt1`; el único aviso es «New achievement: First extra payment». «One debt down», el más importante, no se anuncia (sí aparece en el álbum).
- **Arreglo:** anunciar el de mayor peso o «2 new achievements». Decide Wilmer.

### 05-progreso-T9 · baja · CONFIRMADO — «Weeks with payments» cuenta semanas desde el 1 de enero, no semanas de calendario
- **Dónde:** `activeWeeks()` index.html:1252.
- **Evidencia (t6.py):** miércoles 2026-09-30 y jueves 2026-10-01 → 2 semanas; lunes 2026-09-28 y domingo 2026-10-04 (la misma semana) → 2; 31 dic y 1 ene → 2. Los bloques van de jueves a miércoles en 2026.
- **Arreglo:** agrupar por semana ISO (lunes) o por el lunes de cada fecha.

### 05-progreso-T10 · baja · CONFIRMADO — Frases en inglés poco naturales en el álbum y ¿Y si…?
- **Evidencia (t1.json):** «Every achievement **sticks a sticker**.» (sugerencia: «Every achievement earns you a sticker.»); «**Your plan built**» (sugerencia: «Your plan is ready» o «Plan built»); «Every debt paid **within a month**.» para «One month on time» (se lee como «pagar la deuda en un mes»; sugerencia: «Every debt paid for one month.»); «Nothing is saved. You are just looking.» (sugerencia: «Nothing gets saved. You're just exploring.»).
- **Arreglo:** cambiar los textos en EN (el ES no cambia). Decide Wilmer.

### 05-progreso-T11 · baja · CONFIRMADO (decisión ya tomada, lo anoto por lo que se ve) — Álbum mitad en español, mitad en inglés
- **Evidencia:** `shots/w320-dark-ach.png`: stickers de Astra 01–08 con «MI PLAN», «LO BÁSICO», «PRIMER PAGO», «1 MES AL DÍA», y al lado los de código en inglés («FIRST SAVINGS», «1 MONTH», «8 HOURS»). El spec (línea 628) ya decide mostrar los de Astra en español hasta el set en inglés; lo nuevo es que en inglés conviven los dos idiomas en la misma página.
- **Arreglo:** ninguno ahora. Tenerlo presente al pedir el set en inglés, o usar el de código en inglés mientras tanto. Decide Wilmer.

## Ya reportado (no se repite)
- **R2-09:** el historial de Progress muestra «2026-09-15» crudo. En inglés se nota más porque la hoja de la deuda dice «September 15, 2026».
- **R6-03:** los nombres de los ejemplos siguen en español («Préstamo Popular», «Tarjeta BAC», «Carro»).

## Revisado sin hallazgos
- Números: los 5 pagos de `base` suman 8+15+13+8+14 = 58 h = el número grande; «Lowered the debt ₡139,000» = 70,000+69,000; «Hours home 16 h»; «₡492,000 paid of ₡16,712,000 · 3%». Los carretes llegan al número correcto a 1.7 s (0.9 s y 1.8 s por dígito) y el lector de pantalla recibe «58» en `.sr`.
- Nada fuera de pantalla a 390/360/320 en Progress, stickers de cerca, historial y ¿Y si…? (a 320 solo el tarrito que sale por la derecha en su animación; `scrollWidth` = 320, sin scroll horizontal).
- «Undo the last payment of ₡620,000?» quita el pago y también los stickers que dio (extra1, debt1).
- ¿Y si…? con extra: los montos que manda a cada deuda suman lo que escribiste (1,000,000 = 620,000 + 380,000; 99,999,999 = 16,111,167 + 83,888,832).
- Los 26 textos de logro, los 7 grupos, «No. NN», «Surprise / Revealed when it happens.», las marcas `x of y months` con plural bien («0 of 1 month»).

## No cubierto
iPhone real y VoiceOver; reducir movimiento; el tarrito lleno al 100 % (2,076 h) y «You came home» ganados de verdad; revelar las sorpresas pagando en diciembre o antes del 5 desde la interfaz; recorrido (tour) de Progress en inglés.

## Cómo llegué aquí
- Supuse que los datos de ejemplo con `loadDemo` representan bien lo que ve una persona; los cambié a mano por JS (pagos en cero, salario 0, todos los logros) para llegar a los bordes. Eso no es un recorrido real por la interfaz, salvo el pago extra y el deshacer.
- Pesé más lo que confunde a alguien sin educación financiera (T1, T2) que la gramática. T3 lo subí a media porque es el premio que la persona mira de cerca y se ve roto.
- Dudas: las sugerencias de inglés (T10) son de criterio; un hablante nativo puede preferir otras. El chequeo de T3 con `isPointInFill` es aproximado (usa la caja del texto); la captura lo confirma en seis stickers.
- Sesgo posible: buscaba textos raros en inglés, así que pude ser más duro con frases que en español se aceptarían.
