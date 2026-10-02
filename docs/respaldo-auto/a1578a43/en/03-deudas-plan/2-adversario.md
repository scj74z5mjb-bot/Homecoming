# 03-deudas-plan · Adversario (v7.49)

Reproduje todo con mis propios scripts en `adv/` (`a1.py`…`a5.py`, salidas `a1.json`…`a5.json`, capturas en `adv/shots/`). Chromium 1194, 390×844, `file://`, zona America/Costa_Rica. Reloj fijo: **2026-10-02 10:00** para T1 (a1–a3) y **2026-09-30 10:00** para T2–T6 (a4–a5). Cada caso lo corrí **en inglés y en español**. Cero errores de consola. No toqué el repo.

| id | veredicto | en una línea |
|---|---|---|
| T1 | **se sostiene** (media) | Que la tarjeta se vaya y salga el consejo está en el spec, pero justo después del último pago Debts manda a usar un botón que ya no está. Pasa igual en español. |
| T2 | **exagerado** | «Mínimo» para préstamos es una decisión abierta del spec (6e7 D, «¿Mínimos y cuotas?»). No es un defecto nuevo. Pasa igual en español. |
| T3 | **se sostiene** (baja) | Reproducido. Pasa igual en español. Es el mismo hallazgo que 08-textos-ingles-T5. |
| T4 | **exagerado** | Se sostienen «owes» y «Your plan built» (este lo reportan también 08-T8 y 05-progreso). «On top of that» es gramatical, y lo de la póliza son conceptos distintos que el español también separa. |
| T5 | **se sostiene** (baja) | Reproducido. Los textos están aprobados en el spec (6e7 C), pero el spec no pensó en el caso $. Pasa igual en español. |
| T6 | **se sostiene** (baja; solo se llega con un archivo o con otro teléfono) | Reproducido. Además Debts y el paso 4 se contradicen. Pasa igual en español. |

## T1: se sostiene, con matices
- **Reproducido (a1.json), EN y ES:** antes del pago: `extra:1, focus:1`. Después de «I paid»: `extra:0, focus:0, tip:true, jp:true`, y así se queda aunque pases por las 4 pestañas. Al recargar vuelve `extra:1`.
- **Lo que sí está buscado:** el spec, línea 81: «al confirmar, la tarjeta azul "Lo que sigue" **sale** … Un consejo aparece al final de Hoy **solo en esa sesión** y solo después de un pago». O sea, que la tarjeta se vaya y el consejo dure hasta recargar es **exactamente lo que dice el spec**. El tester citó la línea 894 y no vio la 81. Su arreglo («justPaid=false al cambiar de pestaña») cambia algo que está escrito en el spec, así que es decisión de Wilmer.
- **Por qué igual se sostiene:** `data-action="extra"` solo existe dentro de esa tarjeta (index.html:1285 y 1286; `shExtra()` no se llama desde otro lado). Lo probé en el peor caso (a3.json): datos de ejemplo con `S.budget` +100,000 y las 3 deudas pagadas con su mínimo. Al anotar el último pago, Hoy queda con `extra:0` y Debts dice en ese mismo momento: «They add up to ₡453,500. Your debts already have this month's payment; you can log the other ₡166,500 of your monthly payment with “Extra money came in”.» En español: «…podés anotarlos con «Me cayó plata extra»». El botón no está hasta recargar. Esa contradicción es justo el momento en que la frase aparece, así que la gravedad media está bien. `wi_extra_how` («log it with “Extra money came in”») en ¿Y si…? tiene el mismo problema.
- **Matiz de gravedad:** con el ejemplo tal cual (a2.json), Debts no menciona el botón. El tester dijo que Debts y What if «siguen diciendo» eso, pero no lo midió en ese estado. Lo medí yo (a3). En iPhone, «hasta recargar» depende de cuándo iOS cierre la PWA; «por días» no está medido.
- **No es de inglés.**

## T2: exagerado (decisión abierta, no defecto)
- **Reproducido (a4.json):** Préstamo Popular y Carro son `loan`, y Debts dice «min. ₡165,000 · 18% · day 15» y «minimum · due on the 20th». En español: «mín. … · mínimo · vence el 20».
- **Por qué no es un defecto nuevo:** en el spec, 6e7 D (línea 291), para decisión de Wilmer: «"Pagos mínimos" para préstamos: quien solo tiene préstamos piensa en "cuota". ¿"Mínimos y cuotas"? Hay que probarlo con personas.» CLAUDE.md lo tiene en Pendientes («mínimos y cuotas»). El spec 6e9 A (línea 469) pide «cuota» **solo** en la lista del paso 5. Lo que hace la app cuadra con el spec.
- **Lo que aporta:** la diferencia entre el paso 5 y Debts, y que el formulario de Debts no cambia la etiqueta con «Loan» mientras el paso 1 del asistente sí. Es buena evidencia para esa decisión, no un bug aparte. No es de inglés.

## T3: se sostiene
- **Reproducido (a5.json):** EN: «All my debts reaches zero in about 20 months.» ES: «Todas mis deudas queda en cero en unos 20 meses.»
- No es R6-02: ese reporta el idioma del nombre guardado, no la concordancia, y su arreglo (`dName`) no lo resuelve. Es el **mismo hallazgo que 08-textos-ingles-T5**, de otra área (conviene juntarlos). No es solo de inglés.

## T4: exagerado (la mitad se sostiene)
- **Se sostienen:**
  - «Tarjeta BAC owes ₡620,000. Log ₡620,000 here and the other ₡80,000 on another debt.» (a5). En español, «Tarjeta BAC debe ₡620,000», con el mismo problema: la tarjeta no debe.
  - «Your plan built» (`ach_plan`) es solo del inglés. Ya lo reportan 08-textos-ingles-T8 y 05-progreso.
- **No se sostienen:**
  - «How much more can you pay each month, on top of that ₡435,500?» es gramatical: «that» señala los mínimos que se acaban de nombrar. Como mucho, es cuestión de estilo.
  - Lo de la póliza «con tres nombres» mezcla dos conceptos. `f_insm` y `dv_ins` son la póliza mensual de la deuda («Insurance a month» / «Insurance per month»: la misma palabra). `f_ins` es cuánto del pago fue póliza y cargos («Insurance and charges included»). El español hace la misma diferencia («Pólizas al mes» / «Póliza al mes» / «Pólizas y cargos incluidos»).

## T5: se sostiene (baja)
- **Reproducido (a4.json)** con `S.cur='$'`: «…the most interest per colón.» y «For every ₡1,000 you owe, the card charges twice as much.» En español: «por cada colón», «Por cada ₡1,000».
- **Contra:** los textos están aprobados literalmente en el spec 6e7 C (líneas 227, 274 y 275), con ₡ y «cada colón». Pero el spec no pensó en el caso $, así que no es comportamiento buscado para el caso $. No es de inglés (09-numeros-fechas agrega `prog_sub` y `st_agui_b`).

## T6: se sostiene (baja; PLAUSIBLE cómo se llega)
- **Reproducido (a5.json)** con `S.salary=0` inyectado: paso 4: «The interest difference is tiny (₡11,494): less than an hour of work.» / «Interest: ₡79,623, about — hours of your work.»
- **Nuevo:** Debts, en la misma pantalla y con los mismos datos, dice lo contrario: «If you pay the most expensive first, you pay ₡11,494 less interest in total (— hours).» Eso pasa porque `cmp` usa `Math.sign(diff)` cuando `hourly()=0`, y el paso 4 usa `dh=0`. Además, «That is 0 hours of your work.» En español es igual.
- **Cómo se llega:** `onbNext` exige `x>0` y Ajustes también. `okShared` acepta `salary:0` (`n=x=>x==null||number`), así que entra con un archivo o con otro teléfono (la misma puerta que R3-04 y R1-02). R1 probó salario 0 buscando NaN, no esta frase: no está repetido.

## Cómo llegué aquí
- **Supuse** que «buscado por el spec» cuenta solo si el spec lo dice de forma literal. Por eso T1 queda en pie aunque la línea 81 describe la tarjeta que se va: el spec no dice nada del botón que se va con ella.
- **Pesé más** encontrar el estado en que el daño se ve (a3: el último pago con mínimos) que repetir la prueba del tester. Sin eso, T1 bajaba a baja o se caía.
- **Dudas:** en T2, si Wilmer considera la diferencia paso 5 / Debts como un defecto de la implementación a medias de 6e9 A, sería «se sostiene». Lo dejo en «exagerado» porque la decisión está abierta y escrita. En T4, lo que suena bien en inglés es opinión de hablante no nativo.
- **Sesgos:** leí el informe del tester y el código antes de correr, y eso pudo orientarme a confirmar. Para compensar busqué a propósito el spec (línea 81, 6e7 C y D). Como duplicados solo conté los R*.md; los cruces con otras áreas (08-T5, 08-T8, 05) los nombro pero no cambian el veredicto.
