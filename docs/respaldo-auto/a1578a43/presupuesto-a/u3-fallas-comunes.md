# u3 · Las cuatro fallas comunes de A y D, hoy

Pregunta: ¿siguen en el prototipo actual (`proto/l-cambiar` @ 241cbc7) las cuatro fallas de la recomendación 2 de `SINTESIS-R2.md`, que se midieron contra v7.50?

**Cómo lo comprobé.** Leí el código de la copia `actual/app/index.html` y la abrí en Chromium con reloj fijo el 30 de setiembre de 2026 a las 10:00 (hora de Costa Rica), a 390×844, de día. Cargué el ejemplo «base» con el botón de la bienvenida (`onb-demo` → `loadDemo('base')`). Para (d) abrí además la app como persona nueva, con sus propios números. Para (a) hice además una prueba el 1 de octubre con los datos guardados el 30. Comparé cada texto con v7.50 (commit cb79a7d). Miré todas las capturas.

## Resumen

| | Falla (v7.50) | Hoy | Veredicto |
|---|---|---|---|
| a | «Vence el 20» sin mes; si ya pasó, no lo dice | «Toca pagar el 20.» Sin mes. El 30 de setiembre no dice que ya pasó. El 1 de octubre el pago de setiembre sin pagar desaparece sin aviso. | **Sigue** |
| b | Ahorro con dos nombres; la fila «₡60,000» parece lo ahorrado | Ya tiene un solo nombre («ahorro de emergencia»). La fila sigue diciendo «₡60,000 · Apartado ✓» en verde, sin «al mes», 513 px arriba de la tarjeta del ahorro de ₡1,800,000. | **En parte** |
| c | «según el plan» / «mínimos»; «Tus deudas» lleva a Hoy | «según el plan» ya no sale; «mínimos» pasó a «pagos». La fila «Tus deudas» todavía lleva a Hoy (ahora con la hoja del mes abierta, sin total). «Tus pagos» ahora nombra dos montos distintos (₡435,500 en Deudas, ₡520,000 en Tu plata). | **En parte** |
| d | Aguinaldo del ejemplo igual al salario; tarjeta con monto antes de ponerlo | Igual que en v7.50: el ejemplo trae aguinaldo ₡1,450,000 y salario ₡1,450,000, y la tarjeta sale con monto y reparto. Una persona nueva ve el campo vacío y sin reparto (ya era así en v7.50). | **Sigue** (es de los datos de ejemplo) |

---

## (a) «Vence el 20»: **sigue**

**Hoy (30 de setiembre, Carro sin pagar, toca el 20):**
- Hoy, tarjeta «Tu próximo pago»: «₡215,000 / Carro / **Toca pagar el 20.**». Clave `focus_body` = «Toca pagar el {day}.» (EN «Due on the {day}.»). Código: `vToday()`, línea 1547, `t('focus_body',{day:ordDay(dueThisMonth(next.d))})`. Solo pasa el día, nunca el mes ni si ya pasó.
- Hoja «Pagos de este mes» (`this_month`): «Carro › / **toca pagar el 20** / ₡215,000 / Ya pagué». Clave `due_on` = «toca pagar el {day}» (EN «due on the {day}»). Código: `shMonth()`, línea 1565.
- Deudas › Tu plan › «Cuánto va a cada deuda este mes»: «Carro / **cuota · toca pagar el 20** / ₡215,000». Mismas claves (`due_on`).
- No existe ninguna clave que diga «ya pasó», «vencido» o «atrasado» para un pago. Lo busqué en todo `I18N.es`: solo sale «antes de atrasarte» en consejos.

**El 1 de octubre** (mismos datos): la tarjeta pasa a «₡140,000 / Tarjeta BAC / Toca pagar el 5.» y la lista del mes muestra los tres pagos de octubre. El Carro de setiembre, que nunca se anotó, desaparece sin decir nada. Es la segunda mitad de la falla («si ya pasó, sin decirlo»), más fuerte de lo que dice la síntesis.

**Qué cambió desde v7.50:** solo la palabra. Antes «Vence el {day}. Este mes ya pagaste {paid} de {total}.»; hoy «Toca pagar el {day}.» (6l F3, G0). El problema de mes y de pago pasado es el mismo.

**De paso:** al abrir Hoy a 390 px, la señal «Más abajo» tapa justo la línea «Toca pagar el 20.» (captura a1). Wilmer ya aceptó que tape una línea (6l G); aquí la línea tapada es la de esta falla. Lo mismo pasa con «Te quedan ₡41,292 hasta el 24» (`until_left`): el 24 es de octubre y no lo dice. El recibo sí lo dice («del 24 de septiembre al 24 de octubre»).

**Capturas:** `u3/a1-hoy-pantalla.png`, `u3/a2-hoy-tarjeta-pago.png`, `u3/a3-hoja-pagos-del-mes.png`, `u3/c1-deudas-tu-plan.png` (abajo), `u3/a5-hoy-1-de-octubre.png`. En `u3/a4-deudas-tus-deudas.png` la fila dice «toca pagar el 20» (`due_day`) como día fijo de la deuda; ahí está bien sin mes.

## (b) El ahorro: **en parte**

**Un solo nombre: ya no falla.**
- Fila de «Cuando te pagan»: «**Apartá tu ahorro de emergencia**». Clave `mn_o_fund` (EN «Set aside your emergency savings»). En v7.50 era «Apartá para imprevistos».
- Tarjeta: «**AHORRO DE EMERGENCIA** / ₡1,800,000 / 2.2 meses de lo básico». Clave `eb_fund`.
- Formas cortas del mismo nombre: «Ahorro» en el recibo (`brk_fund`), «Ahorro al mes» en Ajustes (`f_fundm`). No son un segundo nombre.

**La fila de ₡60,000: sigue.**
- Texto exacto: «Apartá tu ahorro de emergencia / **Apartado ✓** / **₡60,000** ›», todo en verde (`row-btn ok`). Claves `mn_o_fund` y `mn_o_fund_done` = «Apartado ✓». Sin apartar este período: subtítulo `mn_o_fund_s` «En otra cuenta o en un bolsillo de tu banco», y el monto igual. Código: `moneyTop()`, línea 1671; el monto es `money(S.fund.monthly)`, sin «al mes».
- «₡60,000» con «Apartado ✓» en verde se sigue leyendo como lo apartado en total. Que es por mes solo se dice más abajo, dentro de la tarjeta: «Guardando ₡60,000 al mes, llegás en julio 2027» (`sav_goal`).
- Posición (página a 390×844): la fila empieza en y = 798; la tarjeta del ahorro, en y = 1311. Ninguna de las dos se ve al abrir: la barra de pestañas empieza en y = 764. Quien baja encuentra primero el ₡60,000.
- La propuesta «Apartás ₡60,000 al mes» no está construida. No hay clave con ese texto.

**Capturas:** `u3/b1-tu-plata-pantalla.png` (lo que se ve al abrir), `u3/b2-cuando-te-pagan.png`, `u3/b3-tarjeta-ahorro.png`, `u3/b4-recibo.png`.

## (c) «según el plan», «mínimos» y la fila «Tus deudas»: **en parte**

**Ya no falla:**
- «según el plan» no sale. La fila de Tu plata dice «Tus deudas / **Tus pagos de este mes** / ₡520,000». Clave `mn_o_debts_s` (EN «Your payments this month»). En v7.50: «Tu pago del mes, según el plan».
- «mínimos» en plural ya no sale. Deudas › Tu plan: «Tus pagos ₡435,500 / Lo de más ₡84,500 / Al mes, en total ₡520,000» (`wz5_row_mins`, `row_more`, `wz5_row_total`) y «Pagás ₡520,000 al mes: ₡84,500 más que tus pagos. Eso de más va a una sola deuda a la vez.» (`plan_budget`). En v7.50: «… ₡84,500 más que los mínimos».
- «mínimo» en singular sigue en la fila de la tarjeta («mínimo ₡55,500 · 36% · toca pagar el 5», `min_mo_card`). Es lo decidido en 6l D1 (tarjeta «mínimo», préstamo «cuota»); no es la falla.

**Sigue fallando:**
- **La fila «Tus deudas» todavía lleva a Hoy.** Al tocarla, la pestaña cambia a Hoy y se abre la hoja «Pagos de este mes» encima (`data-tab="today" data-sheet="month"`, línea 1670; manejo en `case 'tab'`, línea 2645). Al cerrar la hoja, o con el atrás del navegador, la persona queda en Hoy («Hola»), no en Tu plata. Un segundo atrás sale de la app.
- **La hoja no muestra el total.** Lista ₡140,000 + ₡165,000 + ₡215,000. Para confirmar los ₡520,000 hay que sumar a mano. «Suman ₡520,000, tu pago del mes» (`plan_split_sum`) solo sale en Deudas.

**Nuevo desde v7.50:** «Tus pagos» nombra dos montos. En Deudas, «Tus pagos» = ₡435,500 (los pagos sin lo de más). En Tu plata, «Tus pagos de este mes» = ₡520,000 (con lo de más). Y «Pagás ₡520,000 al mes: ₡84,500 más que tus pagos» compara ₡520,000 con «tus pagos» justo cuando Tu plata le dice «tus pagos» a esos mismos ₡520,000. Es la pregunta de T3 («¿qué es eso?») con otra palabra.

**Capturas:** `u3/b2-cuando-te-pagan.png`, `u3/c1-deudas-tu-plan.png`, `u3/c2-fila-tus-deudas-tocada.png` (detrás de la hoja ya está Hoy), `u3/c3-al-cerrar-la-hoja.png`.

## (d) El aguinaldo: **sigue** (datos de ejemplo)

- `sample()` (línea 1313) sigue con `salary:1450000` y `aguinaldo:1450000`. Los otros seis ejemplos también tienen aguinaldo igual al salario (`cards` 1,200,000; `small` 780,000; `house` 2,400,000; `split` 900,000; `tight` 650,000; `cuotas` 750,000).
- Con el ejemplo «base», la tarjeta sale así: «TU AGUINALDO / Tu aguinaldo / Llega a más tardar el 20 de diciembre. Poné el monto que ya sabés. / Monto del aguinaldo [1450000] / **Con ₡1,450,000, te sugiero: ₡600,000 a tu ahorro, ₡595,000 a Tarjeta BAC, y ₡255,000 para vos. Diciembre también es para vivir.**». Claves `agui_h`, `agui_t`, `agui_sub`, `agui_amount`, `agui_plan`.
- **Persona nueva** (bienvenida con sus números, sin ejemplo): `aguinaldo:0` (`onbFinish`, línea 1526). El campo sale vacío y no hay reparto. Esa mitad de la falla nunca fue de la app: v7.50 también arrancaba en 0. El monto antes de tiempo solo existe en los datos de ejemplo, que es justo lo que ven las pruebas con personas.

**De paso:** el campo muestra «1450000» sin comas (la separación de miles de 6l M está decidida, pero no está construida en esta copia). «Tu aguinaldo» sale dos veces seguidas (rótulo `agui_h` y título `agui_t`).

**Capturas:** `u3/d1-aguinaldo-ejemplo-base.png`, `u3/d2-aguinaldo-persona-nueva.png`.

---

## Archivos

- Capturas: `presupuesto-a/u3/` (14 archivos; a5 es del 1 de octubre).
- Scripts y datos: `presupuesto-a/trabajo-u3/cap.py` (capturas, reloj fijo; textos y claves por captura en `capturas.json`), `extra.py` (atrás del navegador y 1 de octubre), `i18n.json` (diccionario extraído), `v750.txt` (v7.50 sin la línea WEBP, para comparar).
- Sin errores de consola. Solo los avisos de que Playwright bloquea el service worker.

## Cómo llegué aquí

- **Supuse** que «el ejemplo base» es el del botón de la bienvenida (`loadDemo('base')` = `sample()`), igual que en la ronda 2. Supuse que el reloj del 30 de setiembre es el de la ronda 2; con otro día, (a) cambia de intensidad, no de fondo.
- **Pesé más** lo que se ve en pantalla que el código: cada veredicto sale de la captura y del texto de `innerText`; el código solo explica por qué.
- **Dudas:** la frontera entre «en parte» y «sigue» en (b) y (c) es mía. En (b) el problema de fondo (el ₡60,000) sigue entero; lo arreglado es el nombre. En (c) se fueron las palabras, pero el salto a Hoy sigue y apareció «Tus pagos» con dos montos. No probé en inglés en pantalla (solo leí las claves EN). No comprobado en iPhone: la posición de «Más abajo» y de la fila del ahorro puede cambiar con la barra de Safari.
- **Sesgos posibles:** buscaba fallas, así que pude leer «Tus pagos» con más severidad que una persona. Lo dejo como hallazgo nuevo, no como parte del veredicto de las cuatro.
- **Skills:** no cargué ninguno. `artifact-design` y `docs` no aplican: el orquestador pidió un archivo en una ruta fija. `dataviz` no aplica: no hay gráfico.
- **Revisión independiente (regla 12):** este informe no pasó por `revisor-entrega`. Lo decide el orquestador antes de mostrárselo a Wilmer.
