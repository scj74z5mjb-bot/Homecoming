# Escéptico · Punto 5, ingreso sin día de pago fijo

Para Wilmer. 6 oct 2026. Revisé `p5-ingreso.md` contra el código v7.56 (`.claude/worktrees/l-cambiar/app/index.html`, solo lectura, con grep) y abrí las fuentes que se dejaron abrir. Rehice las cuentas con Python. No edité el original.

## Veredicto en corto

El diagnóstico del código está bien. Casi todo lo que dice de `onbFinish`, `paydays()`, `weekAmount()` y los textos con «{payday}» es cierto. La opción 2 sigue siendo la más razonable. Pero **no está lista para el spec**. Seis problemas:

1. **Propone un texto para algo que no se ve.** `hero_free` está en el diccionario (líneas 779 y 1178) pero el código nunca lo usa. `hero_free_nf` sobra.
2. **Faltan al menos seis textos** que le hablan al barbero de «cuando te pagan» o «tu día de pago». El costo real es unas 24 claves, no diez.
3. **`mn_set_week` redondea para abajo una plata que hay que apartar.** Si el barbero aparta eso cada semana, le falta plata para el plan cada mes. Rompe la regla 10.
4. **«Te quedan ₡X este mes» sigue sin ser cierto para quien gana por día.** El día 3 del mes no tiene la plata del mes: la va ganando. El informe cambia «hasta el 30» por «este mes», pero no dice que el número es una proyección.
5. **Mezcla al asalariado que cobra por semana con el que gana por día.** La puerta «¿Te entra por día o por semana?» los atrae a los dos, y «semana floja» y «el local» solo le calzan a uno.
6. **El respaldo entre dos teléfonos de versiones distintas puede borrar el dato nuevo.** Lo leí en el código; no lo probé.

---

## 1. Lo que dice del código: qué es cierto y qué no

| Afirmación del informe | Resultado |
|---|---|
| `onbFinish` guarda `payday:30` sin preguntar | **Cierto** (línea 1546). Ojo: le pasa a **todos**. El asalariado que cobra el 15 también ve «hasta el 30» hasta que entra a Ajustes. El problema es más grande que el barbero |
| `ob_h3hint`, `ob_h3note`, `sal_hint` con esos textos | **Cierto** (743, 744; `sal_hint` igual) |
| `hourly() = S.salary / S.hours`; las horas usan `S.hours` | **Cierto** (1393) |
| Horas: 173 si se deja vacío | **Cierto** (2553: `num('sHrs')||173`). El campo se llama «Horas que trabajás al mes» (`f_hours`) |
| Día de pago 1–31 | **Cierto** (2555) |
| `paydays()` arma el período; con `payday:1` va del 1 al 1 | **Cierto** (1646) |
| `weekAmount()` = lo libre ÷ días del período × 7 | **Cierto** (1683), a mil para abajo |
| `monthParts()` cuenta desde `paydays().last` | **Cierto** (1514) |
| Recordatorio «Hoy te pagan» | **Cierto** (`rem_pay_title`, cerca de 2342) |
| Lo usan `until_left`, `r_left`, `until_body`, `focus_done_b`, `ct_today3_b`, `eb_until`, `mn_order_eb` | **Cierto** |
| Lo usa `hero_free` | **Falso.** Aparece solo como definición (ES y EN). Ningún `t('hero_free'…)`. Igual `hero_all_done`. Son textos muertos |
| «El período del 1 al 1 ya funciona con `payday:1`» | **Cierto a medias.** Funciona, pero Ajustes mostraría «Día de pago: 1». Para «sin día fijo» hay que tocar también el campo de Ajustes y su hoja. No está en la lista |

Probé una idea para no sumar dato nuevo: guardar «sin día fijo» como `payday:0`. No sirve: `normPlan` (1369–1370) sube todo `payday` a 1 al cargar y al llegar de otro teléfono. El informe tiene razón en que hace falta un dato nuevo.

## 2. Textos que faltan

Busqué en el diccionario en español «te pag», «día de pago», «{payday}», «tu salario». Estos también le dicen algo falso al barbero y el informe no los cubre:

| Clave | Hoy dice | Problema |
|---|---|---|
| `ct_today3n_b` | Anotá lo básico y te decimos cuánto te queda **hasta tu día de pago**. | Sale en el recorrido si no anotó lo básico. Justo el caso después de la bienvenida (`essentials:0`) |
| `sav_lead` | Lo que te queda, **qué hacer cuando te pagan**, y tu ahorro… | Encabezado de Tu plata |
| `sav_goal_nomo` | …**Cuando te paguen**, apartá lo que puedas. | |
| `tip37` | Apartá el ahorro **el mismo día que te pagan**… | Frase que rota |
| `rem_hint` | …y otro **el día que te pagan**. | Si con «sin día fijo» no se crea ese recordatorio, el texto miente |
| `ct_today3_b` | …lo que te queda **de tu salario**… | El informe sí lo cubre con `_nf`. Bien |

Además, ocho frases que rotan hablan de aguinaldo (`tip02`, `tip13`, `tip26`, `tip38`, `tip49`, `tip50`, `tip54`). Al independiente no le toca. No mienten (dicen «en empresa privada»), pero ocupan lugar. Decidir si se esconden con «sin día fijo».

**Cuenta del costo:** las tablas de la opción 2 ya suman 19 claves (5 de bienvenida, 4 de Ajustes, 10 `_nf`). Menos `hero_free_nf`, más los 5 de arriba: **unas 23–24 claves, cada una en ES y EN**. El informe dice «diez textos nuevos». Está subestimado a la mitad.

## 3. Cuentas rehechas

| Cuenta | Informe | Mía | Nota |
|---|---|---|---|
| 150 000 × 52 ÷ 12 | 650 000 | 650 000 | Bien |
| 650 000 ÷ 173 | 3 757 | 3 757,2 | Bien |
| 1 000 000 ÷ 3 757 | 266 h | 266,2 | Bien |
| 150 000 ÷ 60 → 400 h | 2 500 → 400 | Igual | Bien |
| 785 000 ÷ 2 182 916 | 36,0 % | 35,96 % | Bien |
| 438 000 ÷ 535 000 | 81,9 % | 81,87 % | Bien |
| 173 = 40 × 52 ÷ 12 | «=» | **173,33** | Inexacto. Importa: con `f_hours_w` (×52÷12), quien pone 40 queda con 173,33 y la deuda de ₡1 000 000 da 266,7 h en vez de 266,2. Dos personas iguales ven horas distintas según cómo llenaron el campo. Hay que decidir y probar |
| «75 % asalariados» | 75 % | 100 − 25,4 = 74,6 % | No es un dato medido: es el resto de «independientes». Incluye auxiliares sin pago. Ya dice «no comprobado»; además es derivado |
| «85,4 % no cuadra» | 438 ÷ 535 = 81,9 % | — | **El razonamiento compara trimestres distintos.** Por buscador, el 85,4 % es del **I trimestre** (con 547 000 independientes, daría unos 467 000 informales); el 81,9 % sale del II. Pueden ser ciertos los dos. La cautela está bien; el motivo, no |

### `mn_set_week` redondea mal

La fórmula propuesta: (pago a deudas + ahorro + gastos del año) × 12 ÷ 52, «a mil para abajo como Por semana». «Por semana» es plata **libre**: ahí redondear abajo es prudente. Una **meta para apartar** redondeada abajo deja corto el plan.

| Al mes hay que apartar | Por semana exacto | A mil abajo | Eso × 52 ÷ 12 | Falta al mes |
|---|---|---|---|---|
| ₡200 000 | 46 153,8 | 46 000 | 199 333 | **₡667** |
| ₡123 456 | 28 489,8 | 28 000 | 121 333 | **₡2 123** |
| ₡4 329 | 999,0 | **0** | 0 | **₡4 329 (todo)** |

El último caso es real: alguien con poco plan ve «apartá unos ₡0». A mil **para arriba** sobra hasta unos ₡4 333 al mes, que es prudente, pero entonces «lo apartado» y «Por semana» (libre) ya no suman lo mismo que Hoy. Hay que elegir y escribir una prueba que verifique: lo apartado × 52 ÷ 12 ≥ lo del mes, y que nunca dé 0 con plan mayor que 0.

Además:
- El texto dice «para deudas y ahorro», pero la fórmula suma **gastos del año**. Frase y número no dicen lo mismo.
- No dice si «pago a deudas» es `S.budget` (fijo) o `monthParts().debt` (lo que falta este mes, que baja con cada pago). Si es lo segundo, la meta cambia durante el mes.
- Tu plata ya tiene «Por semana: unos {week}» (`mn_week`) y `mn_o_rest` con `{week}`. Con `mn_set_week` salen **dos cifras por semana** en la misma pestaña: una para gastar y otra para apartar. Va contra la simpleza. Hay que mostrar cómo se ven juntas o quedarse con una.
- «Redondeado una vez» (el paso de semana a mes) no dice a qué: ¿al colón, a mil? 137 000 × 52 ÷ 12 = 593 666,67. Sin eso no se puede escribir la prueba.

### «Semana floja × 52 ÷ 12» es más bajo que «mes flojo»

Un mes con las cuatro semanas y un tercio flojas casi no pasa. Con eso la hora vale menos, las horas de la deuda suben y «Te quedan» baja. Puede ser lo que queremos (prudencia, sin colchón), pero cambia el número central y el informe no lo dice.

## 4. Lo que el informe no ve: el tiempo de la plata

Para quien gana por día, la plata del mes **no está** el día 1: llega de a poco. «Te quedan ₡300 000 este mes» el día 3 suena a que los tiene. No los tiene. El informe arregla «hasta el 30» (un día que no existe) pero deja una frase que también promete plata que todavía no entró.

Y «Cuando te entra plata, en este orden» (`mn_order_eb_nf`) pone primero lo básico, después todas las deudas del mes. Si le entra plata cada día, ¿cada día paga lo básico? La lista es mensual y el título la vuelve diaria. Hay que decidir si la lista se parte por semana (lo que propone `mn_set_week`, pero solo para deudas y ahorro).

Esto es más grande que un texto. Puede que para el barbero el número de Hoy tenga que ser de la semana, no del mes. No lo resuelvo aquí; digo que la opción 2 no lo resuelve y que es la pregunta de fondo.

## 5. Fuentes: qué abrí y qué encontré

| Fuente | Lo que dice el informe | Comprobación |
|---|---|---|
| YNAB, https://www.ynab.com/guide/irregular-income | Base «el promedio», guardar lo bueno, «spend last week's money»; «Age of Money (meta de 30 días)» | **Abierta.** «Last week's money… last month's money»: **sí**. La base: el ejemplo usa **₡5 000 sobre un promedio de 5 100**, o sea, un poco **debajo** del promedio, no el promedio exacto ni un mes flojo. «Age of Money» y «30 días» **no están en esa página**: la cita no respalda esa frase. Sin fecha ni estudios: correcto. Empresa que vende la app: sesgo comercial |
| JPMorgan Chase Institute, Weathering Volatility 2.0 (PDF del informe) | Seis semanas de ingreso neto; 65 % no las tiene; oct 2019 | PDF **bloqueado**. Buscador: seis semanas, 65 %, octubre 2019, datos de cuentas: **sí**. **Pero** «el ahorro por escalones empieza en una semana, cerca de las seis semanas de JPMorgan» no se sostiene: una semana no está cerca de seis, y los escalones de la app se miden en **lo básico**; JPMorgan, en **ingreso neto**. Bases distintas |
| US Financial Diaries, https://www.usfinancialdiaries.org/issue1-spikes y el PDF de Hannagan y Morduch | 2,7 meses arriba y 2,7 abajo del 25 %; 39 %; 235 hogares | Buscador: 2,7 / 2,7 / coeficiente de variación del 39 %: **sí**. «Propinas y comisiones, lo que más varía»: **no comprobado** |
| CFPB, Your Money Your Goals | «Una semana sin horas extra; o promediar tres meses» | PDF no abierto. Buscador (versión 2020 del toolkit, otro URL que el del informe): «usar lo que recibís en una semana en que no trabajás horas extra»: **sí**. «Promediar tres meses»: **no comprobado**. Y ojo: «una semana sin horas extra» es una **semana normal**, no una **semana floja**. El informe dice que es «la misma idea que mes flojo». No lo es: CFPB y YNAB apoyan una base **normal o un poco abajo**, ninguna apoya «la floja». Lo de guardar lo extra de las semanas buenas sí lo dice CFPB |
| Penn State Extension | Colchón, cuenta para suavizar | No abierta; aparece en el buscador. **No comprobado** |
| Camerer et al. 1997; Farber 2015 | Meta diaria de los taxistas, y que casi no pasa | No abiertos. Son de taxistas de Nueva York. Para el barbero solo sirven para decir «no sabemos». El informe lo dice así: bien |
| INEC II trim. 2026 (vía Infobae, buscador) | 2 182 916 ocupados; 785 000 informales (36 %); 438 000 independientes informales | Buscador: **sí**, y además 348 000 asalariados o auxiliares informales (438 000 + 348 000 = 786 000, cuadra con redondeo). Publicado 6–7 ago 2026. PDF del INEC no abierto |
| INEC I trim. 2026 | 38,2 % informal; 547 000 independientes, 25,4 % | No abierto. Ojo: de 38,2 % a 36 % en un trimestre es una caída grande. Puede ser real o puede ser que la prensa use otra base. Verlo en el PDF antes de citar las dos juntas |
| INEC «se ubica en 6,9» vs. Infobae «se mantiene en 7 %» | El informe cita las dos | Es redondeo, no error. No usar «7 %» en el spec |
| Cita de Wilmer del 5 oct «mantienen todo en su mente» | Presentada como palabras tuyas | No está en `docs/ESTADO.md`, `docs/BITACORA.md` ni el spec (grep hoy). Puede venir de la conversación. Desde aquí: **no comprobado** |
| Dominguez y Robin | Origen de «hora real» | Bien marcado como opinión |

Lo que falta: **ningún dato de Costa Rica sobre cada cuánto cobra la gente** (día, semana, quincena). El informe lo admite. Sin eso, «la semana es mejor unidad que el día» es supuesto puro. Tres preguntas a un barbero no alcanzan: que sean al menos las cinco personas de la beta, y que una cobre por semana con salario fijo.

## 6. La gente que la opción 2 no ve

- **Asalariados por semana.** El art. 168 del Código de Trabajo permite pagar por semana el trabajo manual (lo cita el repo, `presupuesto-A.md` D1, y el spec: «también existe el pago semanal»). Esa gente sí tiene día de pago (el viernes) y no tiene «semana floja». Si toca la puerta, «En una semana floja, ¿cuánto te queda?» y «después de pagar el local» no son para él. Si no la toca, multiplica por 4,33 de cabeza. Posible arreglo: la puerta dice «¿Te pagan por semana o te entra por día?», la pregunta dice «una semana normal», y la pista del local sale solo para negocio. No comprobado con nadie.
- **Vendedor sin local** (feria, a domicilio). «Después de pagar el local» no le calza. «Lo que usás para trabajar» sí.
- **CCSS como independiente.** La pista resta local y materiales, no la cuota de la Caja. Si no la resta, la cifra sale inflada. Sumarlo puede ir contra la simpleza; el informe no lo pesa.
- **El presupuesto ya tiene la regla.** El spec 6k (línea 708) dice «al mes, por quincena, por semana; al mes = quincena × 2 = semana × 52 ÷ 12». Hay que usar las mismas palabras y la misma regla en los dos lados. El informe dice que no revisó el presupuesto.

## 7. Reglas de CLAUDE.md

| Regla | ¿La rompe? |
|---|---|
| Simpleza | Opción 2 no agrega pasos al que cobra por mes. **Pero** dos cifras por semana en Tu plata, y la puerta puede confundir al asalariado semanal. Riesgo, no rotura. Opción 3 sí la rompe: «multiplicá por 4 y un tercio» es una cuenta con fracción de cabeza. El informe lo dice |
| ES/EN 1:1 | Las tablas traen las dos columnas. **Faltan** las claves de la sección 2. Los nombres `ob_freq_q` (la pregunta) y `ob_freq_q2` (quincena) se confunden; renombrar |
| Frases armadas | Las `_nf` son frases enteras: bien |
| `esc()` | No hay texto nuevo escrito por el usuario: no aplica |
| Lookbehind | Nada lo pide |
| El código no dibuja arte | No aplica |
| `simulate` y mathcheck | `S.salary` sigue mensual, `simulate` no cambia: cierto. **Pero** el paso semana → mes y `mn_set_week` son matemática nueva. Necesitan prueba propia que falle con el redondeo hacia abajo |
| Respaldo (6j) | El informe lista `SH_KEYS`, `okShared`, `okFile`, «Borrar todo». No dice esto: `applyShared` (2614) hace `if(o[k]!==undefined) S[k]=o[k]; else delete S[k];` para cada clave de `SH_KEYS`. Un teléfono con v7.56 no conoce la clave nueva y no la manda; el teléfono actualizado la **borra** al recibir. El barbero vuelve a «hasta el 30» sin tocar nada. Puede que la fusión de tres vías lo evite antes de `applyShared`; no lo probé. **No comprobado en prueba**: hay que probarlo con dos versiones |
| Dos datos de monto | Guardar semana y mes es tener dos fuentes de verdad. Si cambian el mes en Ajustes, ¿qué pasa con la semana? Más simple: guardar la semana y el modo, y calcular el mes siempre |

## 8. Otras cosas que faltan

- Cambiar de «sin día fijo» a un día (o al revés) a mitad de mes mueve `paydays().last`. `monthParts` cuenta pagos desde ahí: pagos de este mes pueden dejar de contar o contar dos veces. Necesita prueba.
- Con período del 1 al 1, `dueBeforePayday()` (1586) casi siempre da verdadero: casi toda deuda vence antes del 1 siguiente. `focus_done_b_nf` casi nunca sale. No es error, pero el informe lo propone como si se fuera a ver.
- Ninguna maqueta a 320 px del enlace debajo del campo con el teclado abierto.
- El recordatorio: el informe propone no crear «Hoy te pagan». Falta el texto que lo reemplace en `rem_hint` (ver sección 2).

## Qué haría con esto

1. Quitar `hero_free_nf`; sumar las cinco claves de la sección 2, en ES y EN.
2. `mn_set_week`: decidir redondeo (para arriba, nunca 0), qué suma exactamente, y si convive con «Por semana». Con prueba.
3. Decidir si para quien gana por día el número de Hoy es del mes o de la semana. Es la pregunta de fondo (sección 4).
4. Separar «me pagan por semana» (fijo, «normal») de «me entra por día» (variable). Si no, que la pista del local salga solo para negocio.
5. Guardar un solo monto (la semana) más el modo; definir el redondeo del paso a mes.
6. Probar el respaldo con un teléfono en v7.56 y otro en la versión nueva antes de la beta.
7. Abrir desde un navegador los PDF del INEC (I y II trim. 2026) y del CFPB antes de citarlos en el spec. Quitar la frase de «Age of Money».

---

## Fuentes que usé para esta revisión

| Fuente | Quién | Evaluación |
|---|---|---|
| https://www.ynab.com/guide/irregular-income | Empresa que vende la app | Abierta hoy. Sin fecha ni estudios. Sesgo comercial |
| Buscador sobre https://www.jpmorganchase.com/content/dam/jpmc/jpmorgan-chase-and-co/institute/pdf/institute-volatility-cash-buffer-report.pdf | Instituto de un banco, oct 2019 | PDF bloqueado; solo resumen. Primaria, EE. UU., clientes del banco |
| Buscador sobre https://wagner.nyu.edu/files/faculty/publications/Income_Gains_and_Income_Volatility_-_US_Financial_Diaries_-_Hannagan_and_Morduch_-_June_2015.pdf | NYU | Solo resumen. Primaria, 235 hogares, EE. UU. |
| Buscador sobre https://files.consumerfinance.gov/f/documents/cfpb_your-money-your-goals_financial-empowerment_toolkit.pdf | Gobierno de EE. UU., 2020 | Solo resumen. Guía, sin evaluación de resultados |
| Buscador sobre https://www.infobae.com/costa-rica/2026/08/07/desempleo-en-costa-rica-se-mantiene-en-7-durante-el-segundo-trimestre-de-2026/ | Prensa que cita al INEC, 7 ago 2026 | Secundaria. Bloqueada; solo resumen |
| Buscador sobre el I trim. 2026 (85,4 %): https://www.infobae.com/costa-rica/2026/05/11/el-mercado-laboral-costarricense-refleja-profundas-disparidades-y-una-alta-tasa-de-informalidad-segun-el-instituto-nacional-de-estadistica-y-censos/ | Prensa que cita al INEC | Secundaria, solo resumen. **No comprobado** en el PDF |
| `index.html` v7.56 (worktree `l-cambiar`), grep | Este repo | Primaria para lo del código |
| `docs/HOMECOMING-v7-SPEC.md` línea 708 | Este repo | Regla de semana × 52 ÷ 12 del presupuesto |

## Cómo llegué aquí

- **Supuse** que v7.56 en `l-cambiar` es lo que va a la beta. Si `t-ui` o `t-txt` cambian esos textos, parte de la sección 2 puede quedar vieja.
- **Pesé más** lo que se comprueba con grep y con cuentas que las fuentes externas: casi todas están bloqueadas desde aquí y solo vi resúmenes del buscador. Lo marqué en cada una.
- **Dudas:** no corrí la app ni el respaldo. El riesgo de perder la clave nueva entre versiones es lectura de `applyShared`, no prueba. La crítica «semana floja» frente a «semana normal» es de criterio: para gente sin colchón, la floja puede ser justo lo que conviene. La sección 4 (el tiempo de la plata) es una objeción de diseño, no un error de cuenta; puede que con el barbero no importe.
- **Sesgos:** como escéptico busqué fallas. El informe acierta en lo grueso: el problema existe, «hasta el 30» le miente al barbero, y la opción 2 es la más barata para el asalariado mensual. Puedo estar sobrevalorando a los asalariados semanales porque el repo los menciona; no hay cifra de cuántos son. Había un informe escéptico anterior en este mismo archivo; lo usé como punto de partida y comprobé de nuevo cada afirmación antes de mantenerla.
