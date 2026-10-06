# Punto 5: revisión escéptica del mapa de impacto (`p5-impacto.md`)

Revisé el informe contra `.claude/worktrees/l-cambiar/app/index.html` (v7.56, 2825 líneas) y el spec de `l-cambiar/docs/`. Solo lectura: grep y sed por rangos. **No corrí la app ni las pruebas.** Todo lo de abajo sale de leer código: «no comprobado en el navegador ni en iPhone».

(Este archivo reemplaza una revisión escéptica anterior del mismo informe. Volví a comprobar cada punto; los que coinciden van marcados «coincide con la revisión anterior».)

## Veredicto corto

Lo grueso aguanta: el motor no cambia, las horas no cambian y los tres riesgos altos son reales. Pero hay **cinco cosas que corregir antes de que Wilmer lo vea**:

1. **El recorte deja fuera la quincena**, que es el caso que la ley hace más común para trabajo manual. Arregla al barbero, pero no a quien cobra el 15 y el 30.
2. **La prueba nueva cambiaría «por semana» a todos los que cobran por mes** (coincide con la revisión anterior).
3. **El riesgo del respaldo es peor de lo que dice** (basta con abrir la app vieja) **y la opción (c) sí funciona hoy**: hay campos que las versiones viejas ya fusionan sin borrar.
4. **«Sin evento de pago en el .ics» deja el evento viejo en el calendario.** La app no cancela eventos.
5. **Textos propuestos solo en español, y algunos armados con pedazos** (regla 7).

## Lo que se confirma

| Afirmación del informe | Comprobado |
|---|---|
| `simulate` (l. 1434) no usa salario, horas ni día de pago | Sí. |
| `paydays()` (l. 1646–1647): último y siguiente `payday`, `days` entre ellos, mínimo 1 | Sí. |
| `weekAmount()` (l. 1683) = `7 × floor(free ÷ pd.days)`, hacia abajo a miles | Sí. |
| «Por semana» ×7 con pago diario | Rehecho con «Te queda» ₡200 000: hoy (30 días) 7 × 6 666 = 46 662 → **₡46 000**; con `days = 1` → **₡1 400 000**; con 15 días → 93 331 → **₡93 000** (el doble). Correcto. |
| `r_day` usa `pd.days` (l. 1654) | Sí. |
| `monthParts()` usa `since = paydays().last` (l. 1514) | Sí. Solo pesa sin deudas con saldo (`debt: live ? plan : paid`): ahí el número de «Te queda» mismo cambiaría cada día con pago diario. |
| ✓ del ahorro desde `pd.last` (l. 1694, `fundDone`) | Sí. |
| `SH_KEYS` (l. 2573), `shared()` (2613), `applyShared()` borra lo que no viene (2614), `merge3` (2622) | Sí. |
| `normPlan` recorta `payday` a 1–31; un 0 se vuelve 1 (l. 1369–1370) | Sí (`Math.max(1, …||1)`); `null` no se toca. |
| `onbFinish` fija `payday:30` y `hours:173` (l. 1546) | Sí. |
| Bienvenida usa `/173` fijo (l. 1542 y 1545) | Sí. |
| `.ics` con `FREQ=MONTHLY;BYMONTHDAY` y `BYSETPOS=-1` para 29–31 (l. 2341–2343) | Sí. |
| `hero_free` y `hero_all_done` sin uso | Sí: 0 referencias `'hero_…'`. |
| `okShared` no rechaza claves desconocidas | Sí: un teléfono viejo no se desconecta si llega `payEvery`. |
| `mathcheck.py` no cambia; el modelo que sí cambia es `rtest.py` | De acuerdo. El spec (6e9 B, l. 513) dice que cambia `mathcheck.py`: **hay que corregir el spec**, no el informe. |

## Lo que refuto

### R1. El recorte no sirve a la quincena (alto, de producto)

El recorte deja dos modos: «día fijo del mes» y «no tengo día fijo». La quincena queda en «sumá las dos» (`sal_hint`, `ob_h3note`).

- El art. 168 del Código de Trabajo, según el resumen del buscador (primaria **no** abierta, ver Fuentes), no deja pagar más allá de una quincena a quien hace trabajo manual. El spec ya lo cita (l. 513).
- Con el recorte, a quien cobra el 15 y el 30 la app le sigue diciendo «Te quedan ₡X hasta el 30» el día 2, aunque la mitad le llega el 15. Ese es el problema que el punto 5 quería arreglar, y probablemente para más gente que el barbero.
- No hay dato de cuántos cobran por quincena (el spec lo dice: «No hay dato publicado»). Por eso **no** afirmo que sean más; digo que el recorte se eligió por costo de código, no por cuántas personas ayuda, y Wilmer tiene que verlo así.

Opción a ofrecerle: tres modos («cada mes», «cada quincena», «no tengo día fijo») sin semana. La quincena sale con dos `BYMONTHDAY` y el período sigue siendo del mes; no necesita `payDow`.

### R2. La prueba nueva cambiaría «por semana» a todos (alto) — coincide con la revisión anterior

El informe propone «por semana = `free × 12 ÷ 52` y no cambia con la frecuencia».

- Hoy «por semana» depende del largo del período (28 a 31 días). Con ₡200 000: período de 28 días → 7 × 7 142 = 49 994 → **₡49 000**; con 12 ÷ 52 → 46 153 → **₡46 000**. Período de 31 días: hoy ₡45 000, con 12 ÷ 52 ₡46 000. Cambia para quien cobra por mes, que no tiene nada que ver con el punto 5.
- El spec dice las dos cosas: «"por semana" = 7 × el "por día" del recibo» (l. 492 y 501, aceptado el 2026-09-28) y «"Por semana" no depende de cuántas veces te pagan» (l. 513). La invariancia que pide el informe está en el spec; **la fórmula 12 ÷ 52, no**. Y `v734test.py` prueba la fórmula de hoy: las dos pruebas no pasan juntas.
- «Como ya hace el ahorro por escalones (l. 1708 y 2794)»: ahí 12 ÷ 52 se aplica a **lo básico** (`e*12/52`, `S.essentials*12/52`), no a «Te queda». Es otra cantidad.

**Arreglo:** la prueba dice «"por semana" igual en todos los modos para el mismo mes», con «por día» = lo del mes ÷ días del mes en el modo sin día fijo. Cambiar a 12 ÷ 52 para todos es una decisión de Wilmer que va primero al spec (regla 1).

### R3. El respaldo: peor de lo que dice, y la opción (c) existe (alto)

**Peor:** seguí `syncNow` (l. 2627–2640). En el teléfono viejo: la primera vez llega el plan con `payEvery`; `applyShared` solo copia sus `SH_KEYS`, así que `S` queda sin la clave, pero `sy.base` guarda lo que llegó **con** la clave. Al volver a abrir la app con el servidor sin cambios: `M = L` (l. 2633, `rv===sy.ver ? L : …`), sin la clave; `R = base`, con la clave; `SJ(M) !== SJ(R)` → **sube su plan sin la clave**. El teléfono nuevo fusiona: base `'day'`, local `'day'`, remoto ausente → `merge3` devuelve el remoto → se borra. **No hace falta que el viejo cambie nada; basta con abrirlo.** Coincide con la revisión anterior. Sin correr: hay que verlo fallar en `syncfix.py` con v7.56 contra una versión nueva.

**La opción (c) sí funciona y el informe no la concretó:** `merge3` fusiona objetos clave por clave (l. 2625), `applyShared` copia el objeto entero y `okShared` solo revisa algunas subclaves de `fund` (`balance`, `monthly`, `log`) y nada adentro de `dismissed` (`ob(o.dismissed)`). Una subclave nueva dentro de un objeto que ya viaja **la conservan las versiones viejas**. Costo: queda guardada en un lugar que no le corresponde (ahorro o «descartados»), algo raro para quien mantenga el código. Comprobado leyendo; no corrido.

**La opción (d) de la revisión anterior** (que en el teléfono nuevo «remoto ausente» no borre una clave que las versiones viejas no conocen) evita la pérdida, pero crea un vaivén: cada vez que se abre el viejo sube sin la clave y cada vez que se abre el nuevo sube con ella. No se pierde nada, pero son subidas de más en cada apertura. Hay que pesarlo.

**Lo que ninguno de los dos informes dijo:** el riesgo depende de que el respaldo esté encendido en la beta. CLAUDE.md dice que faltan los paquetes 3–4 «antes de ofrecer "Conectar otro teléfono" a la beta». Si la beta sale sin eso, el riesgo alto casi no toca a nadie, salvo los teléfonos de Wilmer. No comprobé si la bienvenida de v7.56 ofrece «Ya uso Homecoming en otro teléfono» a la beta.

### R4. «Diario: no poner evento» deja el evento viejo en el calendario (medio)

El .ics sale con `METHOD:PUBLISH` (l. 2331) y en el código no hay `METHOD:CANCEL` ni `STATUS:CANCELLED`. Quien ya agregó los recordatorios con «día 30» y después elige «no tengo día fijo», vuelve a tocar el botón y recibe un archivo **sin** el evento de pago: el evento viejo «Hoy te pagan» sigue en su calendario cada 30. Mismo `UID` solo reemplaza si el evento viene en el archivo. Opción: mandar ese `UID` con `STATUS:CANCELLED`. **No comprobado** cómo lo maneja el Calendario del iPhone al importar.

### R5. Textos solo en español y frases armadas (regla 7) — coincide con la revisión anterior

El informe propone «Cada cuánto te pagan», «Cuándo te pagan», «El día __ de cada mes», «No tengo día fijo», «Te quedan {amount} este mes», «Cada día», «Cada semana (viernes)», «Cada mes (24)», sin inglés. Además, «El día __ de cada mes» con un campo en medio y «Cada semana ({día})» con el nombre del día armado son frases con pedazos. Cada una necesita su clave completa en ES y EN, con marcador (`{day}`) y los nombres de los días en los dos idiomas.

### R6. Conteos que no cuadran (bajo)

- **«Unos 30 lugares»:** la suma por área da 6 + 6 + 9 + 2 + 1 + 3 + 4 = 31, pero las tablas no calzan con esos números (área 3 tiene 10 filas y dice 9; Ajustes tiene 5 y dice 4) y cuentan filas que dicen «no cambia» (`load`, `freeCash`, `dayCheck`, `hourly`, `wizFundPreview`, `okFile`). Contando solo filas con cambio de código me dan **unos 27**. El orden de magnitud está bien; el número exacto no se puede reproducir.
- **«18 lugares y 10–12 claves» del recorte:** sin desglose, no se puede verificar (coincide con la revisión anterior).
- **Claves:** `mn_order_eb` y `until_body` tienen **0 usos** (la tarjeta se llama `mn_month` desde 6l R); el informe dice que `mn_order_eb` «cambia de sentido», pero no sale en pantalla. `tip37`, `ct_today3n_b` y `f_payday` sí se usan por otra vía. Quedan **unas 18 claves vivas**, no 20 (coincide con la revisión anterior).
- **«`presupuestocheck.py` tiene 32 usos»:** no reproducible. Con `salari|salary|payday|día de pago|quincena` cuento 28 líneas; con `salar|payday|pago`, 22. No cambia la conclusión («no comprobado»).

### R7. Líneas mal citadas (bajo)

- `rem_hint` en español está en la **l. 597**, no en la 772 (en inglés, 996: bien).
- `why_rule`: el texto está en la l. 694 y el uso en la 2254 (el informe dice 2253).
- El resto de las líneas que revisé calzan: 742–744, 762, 772 (`sal_hint`, `mn_order_eb`), 858, 1306, 1365, 1369, 1514, 1546, 1586, 1646, 1649–1655, 1683, 1694, 2341–2343, 2509, 2538, 2540, 2547, 2555, 2573, 2598–2614, 2622.

### R8. Precedente mal citado (bajo) — coincide con la revisión anterior

«Ya pasó parecido con `onbNo` en v7.55 (k22-08) y se resolvió». k22-08 fue el nombre de «Faltan de anotar», resuelto con `restOut`/`restIn` (más parecido a la opción (c) que a la (b)). El caso que sí se parece a la (b) es `onbGone`, donde se aceptó la pérdida. No volví a abrir `docs/investigacion/2026-10-03/revision-v755/` para esto.

## Lo que falta

- **F1. Quien lo necesita no lo va a encontrar.** Todos salen de la bienvenida con `payday:30` (l. 1546). El recorte pone la opción solo en Ajustes, donde menos busca alguien sin educación financiera. Falta una entrada donde aparece el problema (un toque en la tarjeta «Hasta que te paguen»: «¿No te pagan el 30?») o en la bienvenida, con su costo de simpleza. Y no hay forma de saber si un `payday:30` lo eligió la persona o lo puso la bienvenida. Coincide con la revisión anterior.
- **F2. Pareja con dos frecuencias.** El plan es uno solo (6j). Si uno cobra por mes y el otro por día, gana el plan. Hay que decirlo en el spec.
- **F3. El spec pide otra cosa.** 6e9 B (l. 513), después de la beta: cuatro opciones (mes, quincena, semana, mes con adelanto) **y cuánto llega en cada pago**. El informe supone el salario por mes y dos modos. Puede ser el mejor recorte, pero es un cambio de dirección del spec, no un supuesto técnico. Además el spec dice que **en la beta** la encuesta pregunta cada cuánto le pagan: con esa respuesta se elige qué modos construir. El informe no lo menciona; propone construir antes de tener el dato.
- **F4. «Te quedan {amount} este mes» para quien cobra por día.** El día 2 todavía no le entró casi nada. La frase suena a plata en la mano. Es pregunta para la prueba con personas.
- **F5. Datos de ejemplo:** el registro del ahorro de los ejemplos se arma con `D.payday` (l. 1361). Un ejemplo «barbero» sin día fijo necesita igual un día. Bajo.
- **F6. Regla 12:** el modelo de `rtest.py` para las frecuencias lo tiene que diseñar alguien distinto de quien construya el cambio, y verse fallar con v7.56.

## Reglas de CLAUDE.md

| Regla | ¿La rompe el informe? |
|---|---|
| 1 (el spec antes que el código) | No, es propuesta. Pero R2 cambia una fórmula aceptada sin decirlo, y F3 cambia lo que el spec dice para después de la beta. |
| 5 (sin lookbehind) | No. `/^[a-z_]{1,20}$/` no tiene. |
| 6 (`esc()`) | No aplica: las opciones salen del diccionario. Si el día de la semana sale de `toLocaleDateString`, tampoco es texto del usuario. |
| 7 (ES/EN, sin pedazos) | **Sí** (R5). |
| 8 (el código no dibuja arte) | No aplica. |
| 10 (la matemática coincide con mathcheck) | No: el motor no cambia. |
| Simpleza | El recorte va bien encaminado (sin pregunta nueva en la bienvenida), pero deja fuera la quincena (R1) y esconde la opción en Ajustes (F1). |

## Fuentes

El informe no usa fuentes externas; repite dos del spec y dice «no los volví a comprobar». Intenté comprobarlas:

| Fuente | Quién la publica | Evaluación |
|---|---|---|
| [INEC, ECE I trimestre 2026 (PDF)](https://admin.inec.cr/sites/default/files/2026-05/ECE_1T_2026.pdf) | INEC, oficial | Primaria. **Bloqueada** desde este contenedor. El resumen del buscador dice «el 38,2 % se clasificó con empleo informal» (hombres 40,4 %, mujeres 34,7 %; independientes 85,4 %). Coincide con el spec, pero solo lo vi en el resumen: **no comprobado en el documento**. No habla de frecuencia de pago. |
| [Infobae, 5 jun. 2026](https://www.infobae.com/costa-rica/2026/06/05/el-desempleo-en-costa-rica-se-mantiene-estable-en-el-primer-trimestre-de-2026-pero-cae-la-participacion-laboral-femenina/) | Medio de prensa | Secundaria que cita al INEC. Bloqueada; solo vi el título. |
| [Código de Trabajo, CSO (PDF)](https://cso.go.cr/legislacion/leyes/ley_n_2_codigo_de_trabajo.pdf) | Consejo de Salud Ocupacional, oficial | Copia oficial del texto. **Bloqueada.** |
| [SCIJ, Código de Trabajo](https://pgrweb.go.cr/scij/Busqueda/Normativa/Normas/nrm_texto_completo.aspx?param1=NRTC&nValor1=1&nValor2=8045&nValor3=101952&strTipM=TC) | Procuraduría General, oficial | Primaria. No la abrí. |
| [vLex, comentario al art. 168](https://vlex.co.cr/vid/comentario-articulo-168-codigo-1025831981) | Editorial jurídica privada | Secundaria. El resumen del buscador dice: período nunca mayor de una quincena para trabajadores manuales ni de un mes para intelectuales y servicio doméstico. |
| [MTSS, pronunciamiento DAJ-AE-097-11](https://www.mtss.go.cr/elministerio/estructura/direccion-asuntos-juridicos/pronunciamientos/daj-ae-097-11Nancy%20Lorena%20Cardona%20Salarios.pdf) | Ministerio de Trabajo, oficial | La abrí: no trae el texto del art. 168. No sirve para esto. |

**El art. 168 queda «no comprobado en la fuente primaria»**; dos resúmenes del buscador coinciden con lo que dice el spec. R1 se apoya en eso: si la ley dijera otra cosa, R1 pierde fuerza pero no desaparece (el spec ya dice que existe la quincena).

## Cómo llegué aquí

- **Supuse** que v7.56 en `l-cambiar` es la base; las líneas se van a mover con v7.57.
- **Pesé más** lo que cambia un número sin que nadie lo note (R2, R3), lo que deja sin resolver el problema para el grupo más probable (R1) y lo que rompe una regla (R5). Las líneas y los conteos pesan poco.
- **Cómo lo comprobé:** grep y lectura de cada función citada; rehice las cuentas de «por semana» a mano; seguí `syncNow` línea por línea para R3. Nada corrido: el orden exacto del respaldo puede tener un detalle que se me escape, y hay que verlo fallar en una prueba con dos versiones.
- **Dudas:** no sé si la beta sale con el respaldo visible (cambia cuánto pesa R3); no sé cómo trata el Calendario del iPhone un `STATUS:CANCELLED` importado (R4); la ley la vi solo en resúmenes.
- **Sesgos:** había una revisión escéptica anterior en este mismo archivo y la leí antes de empezar; puede que me haya llevado a buscar en los mismos lugares. Por eso volví a comprobar cada punto en el código y marqué cuáles coinciden. Como escéptico, tiendo a inflar los errores chicos; por eso los separé en alto, medio y bajo. R1 y F4 son opiniones de producto: las resuelve la encuesta de la beta y la prueba con personas, no el código.
