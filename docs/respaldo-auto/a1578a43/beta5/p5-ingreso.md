# Punto 5 · Ingreso sin día de pago fijo (propuesta, no implementado)

Para Wilmer. 6 oct 2026. Código leído: v7.56 (`.claude/worktrees/l-cambiar/app/index.html`, solo lectura). Regla 1: esto va al spec antes que al código; nada se construyó.

## En corto

- El barbero no tiene «día de pago». Hoy la app igual le pone uno: la bienvenida guarda `payday:30` sin preguntar (`onbFinish`). Entonces Hoy le dice «Te quedan ₡X hasta el 30» y «Nada más que hacer hasta que te paguen el 30». Para él eso es falso.
- «Mes flojo» ya está (`ob_h3note`, `sal_hint`). Sirve para el monto, pero le pide sacar la cuenta de un mes entero con plata que le entra por día. Esa cuenta la tiene que hacer él, de cabeza.
- **Recomiendo la opción 2:** debajo de «¿Cuánto te llega al mes?», un enlace «¿Te entra por día o por semana?». Si lo toca, la pregunta cambia a «En una semana floja, ¿cuánto te queda?». La app lo pasa a mes (× 52 ÷ 12), no le inventa un día de pago y habla de «este mes». A quien tiene salario no le agrega ningún paso.
- Las horas de vida siguen con 173 por defecto. Con el barbero, «horas» deja de ser «sus horas reales» y pasa a ser «horas de una semana de 40». Si querés que sean sus horas de verdad, hay que preguntarle cuántas horas trabaja a la semana. **Decidís vos** (ver sección 4).
- La evidencia de que pase mucho es sólida. La evidencia de que un método (mes más bajo, mes anterior, colchón) **funcione** es casi nula: es consejo de expertos y marketing de apps. Lo que propongo es una hipótesis y hay que probarlo con el barbero.

---

## 1. Cuánta gente está en esto en Costa Rica

**No pude abrir el INEC.** `inec.cr`, `admin.inec.cr` y `sistemas.inec.cr` están bloqueados desde este contenedor (también la prensa: Infobae y GDA). Las cifras salen de los **resúmenes del buscador** sobre los PDF del INEC y notas de prensa que citan al INEC. **No comprobado en la fuente primaria.** Antes de ponerlas en el spec, hay que abrir el PDF desde un navegador.

| Dato | Trimestre | Cifra | De dónde | Estado |
|---|---|---|---|---|
| Personas ocupadas | II trim. 2026 (abril–junio) | 2 182 916 | Resumen del buscador de una nota de GDA (La Nación) citando al INEC | No comprobado |
| Independientes (cuenta propia + patronos) | II trim. 2026 | unas 535 000 | Igual | No comprobado |
| Empleo informal | II trim. 2026 | unas 785 000 personas, «36 %» de los ocupados | GDA e Infobae (7 ago 2026) citando al INEC | No comprobado. La cuenta 785 000 ÷ 2 182 916 = 36,0 % sí cuadra |
| De esas informales, independientes | II trim. 2026 | 438 000 | Infobae, vía buscador | No comprobado |
| Empleo informal | I trim. 2026 (enero–marzo) | 38,2 % | PDF del INEC `ECE_1T_2026.pdf` vía buscador; el spec ya lo cita | No comprobado esta vez (bloqueado) |
| Independientes | I trim. 2026 | 547 000, 25,4 % de los ocupados | PDF del INEC vía buscador | No comprobado |
| Independientes con empleo informal | «85,4 %» | Aparece en los resúmenes del I y del II trimestre | **Dudoso**: 438 000 ÷ 535 000 = 81,9 %, no 85,4 %. Puede ser de un solo trimestre mal atribuido. No usarlo hasta verlo en el PDF |

Lo que sí se puede decir con cuidado: **uno de cada cuatro ocupados trabaja por su cuenta (o tiene negocio), y más de un tercio de los ocupados está en la informalidad** (INEC, ECE, primer semestre de 2026). El barbero no es un caso raro.

No encontré el dato que más importa: **cuántos cobran por día o por semana**. El informe del 29 set ya lo dijo (la ENAHO tiene la variable, pero sus sistemas están bloqueados desde aquí). Tampoco encontré horas promedio de los independientes; solo que el 79–80 % de **todos** los ocupados trabaja 40 horas o más por semana (II y IV trim. 2025, vía buscador; no comprobado).

## 2. Cómo manejan el ingreso que cambia, y qué evidencia hay

### Lo que está probado: el ingreso que sube y baja es común
- **US Financial Diaries** (Morduch y Schneider, NYU, 235 hogares de ingreso bajo y medio en EE. UU., un año): en promedio, 2,7 meses al año con ingreso 25 % sobre su promedio y 2,7 meses 25 % debajo; variación dentro del año del 39 %. Las propinas y comisiones son de lo que más varía. **Evidencia primaria** (diarios de campo), muestra chica y de EE. UU.
- **JPMorgan Chase Institute, «Weathering Volatility 2.0» (oct 2019)**: con datos de cuentas, las familias necesitan unas **seis semanas** de ingreso neto guardado para aguantar un mes en que baja lo que entra y sube un gasto; 65 % no las tiene. **Evidencia primaria** (datos administrativos del banco), EE. UU., clientes de un banco (sesgo: no incluye a quien no tiene cuenta ahí).
- **Diarios financieros de México** (BFA/BANSEFI, 2016; ya en `docs/investigacion/2026-09-29/presupuesto-A.md`, D6): hogares de ingreso bajo con 2,4 meses «bajos» al año. No abierto entonces ni ahora.

### Lo que NO está probado: que un método funcione
Busqué experimentos que comparen «presupuestar con el mes más bajo», «vivir con lo del mes anterior» o «colchón de ingresos» contra no hacerlo. **No encontré ninguno.** Eso no prueba que no existan (no pude buscar en bases académicas), pero lo que aparece es esto:

- **YNAB, guía «Irregular Income»**: presupuestar sobre una base (el promedio, «not forecasted»), guardar lo de los meses buenos para los malos y «hang on to some so you can spend last week's money». **Opinión de quien vende la app**; la guía no cita estudios ni tiene fecha. Su «Age of Money» (meta de 30 días) es una medida suya, no un resultado probado.
- **CFPB, «Your Money, Your Goals»** (gobierno de EE. UU.): si el pago cambia, usar lo de una semana sin horas extra; o promediar tres meses. **Guía de una entidad pública**, sin evaluación de resultados que yo haya visto. Útil porque es la misma idea que «mes flojo»: no la peor semana, una normal sin extras.
- **Extensión de Penn State, blogs, apps** (Even, Lucky Friday, Finviro y otras): «cuenta para suavizar el ingreso», «colchón de 1–2 meses». **Marketing o consejo**, sin evidencia propia.
- **Camerer, Babcock, Loewenstein y Thaler (1997), QJE 112(2)**: los taxistas de Nueva York parecen ponerse una **meta de plata por día** y se van cuando la alcanzan. Es primaria y relevante (gente que gana por día piensa por día), pero **Farber (2015, IZA DP 8562)** con muchos más datos encontró que casi no pasa. Conclusión honesta: no sabemos si el barbero piensa por día o por semana. Hay que preguntarle.
- **Aguila, Kapteyn y Perez-Arce (2017)** (ya en el informe del 29 set, D5): mientras más largo el período entre pagos, más se cae el gasto al final. Apoya partir la plata en semanas.

**Lo que tomo de todo esto:** (1) pedir una cifra conservadora, como ya hace «mes flojo»; (2) lo de las semanas buenas tiene a dónde ir: «Me cayó plata extra» y el ahorro de emergencia por escalones (que ya empieza en una semana, cerca de las seis semanas de JPMorgan); (3) para quien gana por día, **la semana** es mejor unidad que el día: el sábado de un barbero no se parece al martes (supuesto, no comprobado con él). Un «día flojo» × días trabajados daría una cifra demasiado baja.

## 3. Lo que hoy hace la app (y dónde falla)

- Bienvenida, pregunta 3: «¿Cuánto te llega al mes?» + `ob_h3hint` («salario, pensión, alquileres o lo que sacás de tu negocio») + `ob_h3note` («Si te pagan por quincena, sumá las dos. Si cambia, poné lo de un mes flojo.»).
- Ajustes: `sal_hint` («…Si lo que te entra cambia, poné lo de un mes flojo. Si tenés negocio, poné lo que sacás para la casa.»), «Horas que trabajás al mes» (`S.hours`, 173 si se deja vacío) y «Día de pago» (1–31).
- `hourly() = S.salary / S.hours`. Las horas de vida ya usan `S.hours`, no 173 fijo.
- `onbFinish` guarda `payday:30` sin preguntar. `paydays()` arma el período del 30 al 30. Lo usan: `until_left`, `r_left`, `until_body`, `focus_done_b`, `hero_free` (todos con «{payday}»), `ct_today3_b`, `eb_until` («Hasta que te paguen»), `mn_order_eb` («Cuando te pagan, en este orden»), el recordatorio «Hoy te pagan» en el calendario, `weekAmount()` (lo que queda ÷ días del período × 7) y `monthParts()` (qué pagos cuentan en el período).
- Lo que falla para el barbero: **(a)** tiene que convertir lo de cada día a un mes él solo; **(b)** la app le habla de un día de pago que no existe; **(c)** el recordatorio del día 30 no le sirve.

## 4. ¿«Horas de vida» con 173 le sirve a alguien sin jornada fija?

173 = 40 horas × 52 semanas ÷ 12 meses. Para un asalariado de 40 horas, «horas» son sus horas de verdad.

Para el barbero hay dos lecturas, y las dos se pueden defender:
- **Dejar 173.** Las horas dicen «cuánto de tu plata es esta deuda, medido en semanas de 40 horas». Ejemplo: si en una semana floja le quedan ₡150 000, al mes son ₡650 000 y la hora vale ₡3 757. Una deuda de ₡1 000 000 son 266 horas. Es parejo entre personas y no agrega preguntas. Pero si él trabaja 60 horas a la semana, sus horas reales para pagar esa deuda son 1,5 veces más (unas 400), y la app le muestra menos de lo que le cuesta.
- **Sus horas de verdad.** Preguntar «¿Cuántas horas trabajás en una semana?». Con semana y horas, la hora sale directa: ₡150 000 ÷ 60 = ₡2 500, y la deuda son 400 horas. Más fiel a la idea del producto (la vida que cambiás por plata, como en *Your Money or Your Life*). Pero es una pregunta más, el número asusta más, y si trabaja muchas horas la deuda «crece» sin que nada haya cambiado.

**Mi recomendación:** en la beta, 173 por defecto, y en Ajustes el campo de horas en **semanas** para quien eligió «por semana» («Horas que trabajás a la semana», ×52÷12 por dentro). Así el barbero lo puede poner si quiere, sin una pregunta más al entrar. **Decidís vos.** Es la duda más importante de este punto, porque toca el número central de la app.

Fuente del concepto: Dominguez y Robin, *Your Money or Your Life* (libro de divulgación, 1992; leído vía resúmenes, no el libro). No es evidencia: es el origen de la idea.

## 5. Tres opciones

En las tres: la matemática del plan (`simulate`) no cambia. `S.salary` sigue siendo mensual; lo nuevo es cómo se llena y qué dice la app alrededor. `mathcheck.py` no cambia; sí hay pruebas nuevas para el paso a mes, el período y los textos.

### Opción 1 · «¿Cada cuánto te entra plata?»

Una pantalla nueva en la bienvenida, antes del monto: «Cada día · Cada semana · Cada quincena · Cada mes». Después el monto de ese período, flojo. Si es «cada día», una pregunta más: cuántos días trabaja a la semana.

| Clave | ES | EN |
|---|---|---|
| ob_freq_q | ¿Cada cuánto te entra plata? | How often does money come in? |
| ob_freq_d | Cada día | Every day |
| ob_freq_w | Cada semana | Every week |
| ob_freq_q2 | Cada quincena | Every two weeks |
| ob_freq_m | Cada mes | Every month |
| ob_q3d | En un día flojo, ¿cuánto te queda? | On a slow day, how much do you keep? |
| ob_days_q | ¿Cuántos días trabajás a la semana? | How many days a week do you work? |

- A favor: cubre también la quincena (pendiente «después de la beta» en el spec, 6e9 B). El barbero contesta con lo que sabe.
- En contra: una pantalla más para **todos**, dos para el barbero. Un día flojo × días da una cifra muy baja (el sábado no es el martes). Quincena con dos pagos distintos pide cambiar `paydays()` y el recibo. Más código y más pruebas; no cabe tranquilo antes de la beta.

### Opción 2 · Puerta a «semana floja» (recomendada)

Nada cambia para quien tiene salario. Debajo del campo de la pregunta 3, un enlace. Si lo toca, la misma pantalla pasa a pedir la semana. La app guarda la semana, calcula el mes (× 52 ÷ 12, redondeado una vez) y marca «sin día fijo»: el período es el mes del calendario (del 1 al 1) y los textos dicen «este mes» en vez de «hasta el 30».

Bienvenida:

| Clave | ES | EN |
|---|---|---|
| ob_h3_door | ¿Te entra por día o por semana? | Paid by the day or the week? |
| ob_q3w | En una semana floja, ¿cuánto te queda? | In a slow week, how much do you keep? |
| ob_h3whint | Lo que te queda para la casa, después de pagar el local y lo que usás para trabajar. | What's left for home after paying for your space and work supplies. |
| ob_h3wnote | Una semana floja, no la peor. Lo de las semanas buenas va al ahorro. | A slow week, not the worst. Good weeks go to savings. |
| ob_h3_back | Me entra igual cada mes | I get the same every month |

Ajustes:

| Clave | ES | EN |
|---|---|---|
| f_salary_w | Lo que te queda en una semana floja | What you keep in a slow week |
| sal_eqmonth | Son unos {amount} al mes. | That's about {amount} a month. |
| pay_none | No tengo día fijo | No fixed payday |
| f_hours_w | Horas que trabajás a la semana | Hours you work a week |

Textos que cambian solo con «sin día fijo» (los de hoy siguen igual para los demás):

| Clave | ES | EN |
|---|---|---|
| eb_until_nf | Lo que te queda este mes | What you have left this month |
| until_left_nf | Te quedan {amount} este mes | You have {amount} left this month |
| until_body_nf | Libres después de lo básico, deudas, ahorro y gastos del año, en este mes. | Free after essentials, debts, savings and yearly costs, this month. |
| r_left_nf | Te quedan este mes | Left this month |
| focus_done_b_nf | {total} en total. Nada más que hacer este mes. | {total} in total. Nothing else to do this month. |
| hero_free_nf | Después de eso, de lo básico y de tu ahorro, te quedan <strong>{free}</strong> libres este mes. | After that, essentials and your savings, you have <strong>{free}</strong> free this month. |
| ct_today3_t_nf | Lo que te queda este mes | What you have left this month |
| ct_today3_b_nf | Es un cálculo: lo que te queda este mes de lo que te entra. Tocá «Ver de dónde sale» para ver la cuenta. | It's an estimate: what you have left this month from what comes in. Tap “See how it adds up” to see the math. |
| mn_order_eb_nf | Cuando te entra plata, en este orden | When money comes in, in this order |
| mn_set_week | De lo de cada semana, apartá unos {amount} para deudas y ahorro. | Each week, set aside about {amount} for debts and savings. |

`mn_set_week` es lo nuevo que más le sirve: (pago a deudas + ahorro + gastos del año) × 12 ÷ 52, redondeado a mil para abajo como «Por semana». Es su «meta de la semana». Va en Tu plata, solo con «sin día fijo».

- A favor: cero pasos más para el asalariado. El barbero contesta con una semana, que ya trae adentro el sábado bueno y el lunes flojo. Se apoya en lo que existe («flojo», «Por semana», «Me cayó plata extra», escalones del ahorro). El período del 1 al 1 ya funciona con `payday:1`.
- En contra: hay que guardar dos datos nuevos (frecuencia y monto de la semana) y sumarlos a `SH_KEYS`, a `okShared`/`okFile` (validar lo que llega de otro teléfono o archivo) y a «Borrar todo». Diez textos nuevos en dos idiomas. El recordatorio «Hoy te pagan» no aplica: propongo no crearlo con «sin día fijo» (decidís vos si va uno semanal).
- Riesgo: quien gana por mes pero variable (comisiones) no se ve en «por día o por semana». Para ellos sigue «mes flojo».

### Opción 3 · Solo Ajustes y textos

No cambia la bienvenida. En Ajustes, «Día de pago» suma «No tengo día fijo» (`pay_none`), con los textos `_nf` de la opción 2. `ob_h3note` suma una frase:

| Clave | ES | EN |
|---|---|---|
| ob_h3note | Si te pagan por quincena, sumá las dos. Si cambia, poné lo de un mes flojo. Si te entra por semana, multiplicá una semana floja por 4 y un tercio. | If you are paid every two weeks, add both. If it changes, use a slow month. If you are paid weekly, multiply a slow week by 4 and a third. |

- A favor: lo más barato y lo menos riesgoso.
- En contra: le pide al barbero hacer la cuenta (justo lo que no queremos: «gente que mantiene todo en su mente»). Y tiene que encontrar «Día de pago» en Ajustes; mientras no lo haga, ve «hasta el 30».

### Recomendación

**Opción 2.** Es la única que resuelve las tres fallas sin agregarle pasos a nadie más. Construirla con la frecuencia guardada de forma que después se pueda sumar «quincena» (opción 1) sin rehacer.

Antes de escribirla en el spec, preguntale al barbero tres cosas (dos minutos):
1. ¿Sabés cuánto te queda en una semana, o solo en un día?
2. ¿Pagás alquiler del sillón o del local? (para la frase «después de pagar el local»).
3. ¿Más o menos cuántas horas trabajás en una semana?

---

## Fuentes

| # | Fuente | Quién | Tipo | Fecha | Evaluación |
|---|---|---|---|---|---|
| 1 | INEC, ECE I trim. 2026, https://admin.inec.cr/sites/default/files/2026-05/ECE_1T_2026.pdf | INEC (oficial) | Primaria | may 2026 | La mejor fuente, pero **bloqueada**: solo vi el resumen del buscador |
| 2 | INEC, ECE II trim. 2026, https://sistemas.inec.cr/nada5.4/index.php/catalog/384 | INEC | Primaria (catálogo de microdatos) | ago 2026 | Bloqueada |
| 3 | Infobae, 7 ago 2026, https://www.infobae.com/costa-rica/2026/08/07/desempleo-en-costa-rica-se-mantiene-en-7-durante-el-segundo-trimestre-de-2026/ | Prensa internacional | Secundaria, cita al INEC | 7 ago 2026 | Bloqueada; leída vía buscador. Prensa que resume con prisa |
| 4 | GDA / La Nación, https://gda.com/detalle-de-la-noticia/?article=6146251 | Prensa | Secundaria | 2026 | Bloqueada; vía buscador |
| 5 | INEC, noticia «Desempleo se mantiene… 6,9 %», https://inec.cr/noticias/desempleo-se-mantiene-sin-cambios-significativos-se-ubica-69 | INEC | Primaria | 2026 | Bloqueada (403) |
| 6 | US Financial Diaries, https://www.usfinancialdiaries.org/issue1-spikes y Hannagan y Morduch (2015), https://wagner.nyu.edu/files/faculty/publications/Income_Gains_and_Income_Volatility_-_US_Financial_Diaries_-_Hannagan_and_Morduch_-_June_2015.pdf | NYU / Financial Access Initiative | Primaria (diarios de campo) | 2015–2017 | Sólida pero chica (235 hogares) y de EE. UU. Leída vía resumen del buscador |
| 7 | JPMorgan Chase Institute, «Weathering Volatility 2.0», https://www.jpmorganchase.com/content/dam/jpmc/jpmorgan-chase-and-co/institute/pdf/institute-volatility-cash-buffer-report.pdf | Instituto de un banco | Primaria (datos de cuentas) | oct 2019 | Datos grandes; sesgo de clientes del banco; EE. UU. Vía resumen |
| 8 | YNAB, https://www.ynab.com/guide/irregular-income | Empresa que vende la app | Opinión / marketing | sin fecha | Abierta. No cita evidencia |
| 9 | CFPB, Your Money Your Goals, https://files.consumerfinance.gov/f/201603_cfpb_your-money-your-goals_toolkit_english.pdf | Gobierno de EE. UU. | Guía | 2016 | Vía resumen; sin evaluación de resultados vista |
| 10 | Penn State Extension, https://extension.psu.edu/budgeting-with-irregular-income | Universidad (extensión) | Guía | s. f. | Bloqueada; vía resumen |
| 11 | Camerer et al. (1997), QJE 112(2): 407–441, https://econpapers.repec.org/RePEc:oup:qjecon:v:112:y:1997:i:2:p:407-441. | Académicos | Primaria | 1997 | Influyente; discutida por la fuente 12 |
| 12 | Farber (2015), IZA DP 8562, https://www.iza.org/publications/dp/8562/why-you-cant-find-a-taxi-in-the-rain-and-other-labor-supply-lessons-from-cab-drivers | Académico | Primaria | 2015 | Más datos; casi no encuentra la meta diaria |
| 13 | Dominguez y Robin, *Your Money or Your Life*, resumen en https://www.shortform.com/summary/your-money-or-your-life-summary-vicki-robin-and-joe-dominguez | Libro de divulgación | Opinión | 1992 | Solo para el concepto de «hora real» |
| 14 | `docs/investigacion/2026-09-29/presupuesto-A.md` (D1–D8) | Este repo | Informe previo | 29 set 2026 | Código de Trabajo art. 168, Aguila et al. 2017, diarios de México |

## Cómo llegué aquí

- **Supuse** que el barbero sabe mejor cuánto le queda en una semana que en un mes, y que no hace cuentas con gusto (tus palabras del 5 oct: «mantienen todo en su mente»). No lo comprobé con él; por eso las tres preguntas.
- **Supuse** que «lo que te queda» (después del local y materiales) es lo correcto para un negocio, siguiendo `sal_hint`, que ya lo dice así.
- **Pesé más** no agregarle pasos a quien tiene salario (la mayoría: 75 % de los ocupados son asalariados, dato no comprobado) y reusar lo que ya existe en la app.
- **Dudas:** las cifras del INEC no las pude abrir (todo el dominio bloqueado); el 85,4 % no cuadra con las otras y no lo usaría. No sé si el barbero piensa por día o por semana. La decisión de las horas (173 o reales) cambia el número central; no la tomaría sin vos. Tampoco revisé el borrador del presupuesto (`app/presupuesto.html`), que también usa ingreso mensual.
- **Sesgos posibles:** casi toda la evidencia de ingreso variable es de EE. UU.; la tico es solo de cuántos son, no de cómo manejan la plata. Puedo estar favoreciendo la opción del medio por ser la del medio; la elegí porque es la única que arregla «hasta el 30» sin pedir cuentas. Y las guías de apps se leen como evidencia aunque no lo sean: las marqué como opinión.
