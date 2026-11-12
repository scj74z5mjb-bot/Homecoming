# Borrador · El presupuesto del PRO (v7.80)

28 oct 2026, hilo de App. **Borrador: no entra al spec ni al código hasta el sí de Wilmer** (regla 1). Base: lo que Wilmer eligió con Diseño (`/mnt/project-files/diseno/pro-presupuesto/PARA-APP.md`; la maqueta `opcion-B-colores.jpg` usa la paleta B, la elegida es la C de `colores-B-contra-C.jpg`) y las reglas de la cuenta del PRO v7.70 (spec 6q.2, que vive en `proto/v7702-codigo`, no en esta rama). Revisor (fable, high) 28 oct: «listo con arreglos», 10 hallazgos, todos aplicados abajo (`/mnt/project-files/app/pro-presupuesto/revision-borrador-2026-10-28.md`). Se construye después de la v7.70.2 (6t). Falta: el revisor otra vez, la tanda a Wilmer, prueba de otro y fotos.

## Lo que pidió Wilmer (28 oct, con hora)
- 05:45:58Z: activó el PRO y no vio «el presupuesto de forma clara» (cita tomada de la memoria del project, `pro-rediseno-beta-espera`; no está en ESTADO). 05:56:20Z: «La beta espera».
- 06:15:18Z: **B · cajitas por grupo**, «y recuerda que si la gente escoge colores para sus deudas, ese color debe de ir en las barritas, excepto en la principal superior». 06:16:05Z: «Las dos» (deudas y grupos).
- 06:25:43Z: «ok, entonces arranca limpio» (lo que sobra no pasa al otro mes).
- 06:42:29Z: paleta C. 06:51:27Z: los 5 grupos de B. 06:55:08Z: «Otros» como fila sin monto.
- 02:31:11Z (antes): lo que se vende lleva recorrido.

## Lo que ya está decidido (no se pregunta otra vez)
- **D1 · Los grupos al empezar:** Casa, Comida, Pasajes o gasolina, Familia y salud, Gustitos. Cada uno con un monto al mes, un color y un nombre que se puede cambiar.
- **D2 · «Otros»:** no tiene monto ni cajita. Lo que anotás ahí sale en una fila debajo de las cajitas, solo si hay algo. De dónde se resta lo decide P4 (el «suma al total» del paquete de Diseño es su propuesta).
- **D3 · Arranca limpio:** cada período (P2) empieza con el monto de cada grupo; lo que sobró o faltó no pasa.
- **D4 · Colores (paleta C):** Casa dorado #A77612 / #B17F21; Comida verde #297A4F / #37875A; Pasajes celeste #3D93BF / #2794C6; Familia y salud rosado #C0688E / #D06C98; Gustitos violeta #8867DA / #7B5FC3 (día / noche). Son tokens nuevos en `:root`, aprobados por la elección C (los nombres `--g-dorado` … `--g-violeta` los pone quien construye). El azul (`--cta`) queda solo para la barra grande y no se ofrece. Los 6 del anillo siguen solo para el anillo.
- **D5 · Te pasaste:** la cajita dice «−{x}» y «te pasaste» en negrita; la barrita queda llena en el color del grupo. Sin rojo.
- **D6 · El color de cada deuda en sus barritas** (Deudas y «Tu mes»), menos la barra grande de arriba. Hoy el color del anillo (`--ring-N`) solo sale en «Debés en total»; las tarjetas de Deudas no lo llevan. Esto es aparte del presupuesto y lleva su propio borrador.

## Las reglas de la cuenta
Notación de 6q.2: `inc`, `ess = round(S.essentials)`, `debt`, `fund`, `yr`, `free = inc − ess − debt − fund − yr`. Revisión 3 (Opus xhigh, 28 oct, `/mnt/project-files/revision/v780-revision-presupuesto-pro-2026-10-28.md`) dio bien la cuenta de la tarjeta (0 fallas en 3,500 estados) y pidió los arreglos de B0, B2, cada opción con su cuenta y los casos de cada pregunta. Revisión 4 (xhigh, `v780-revision-presupuesto-pro-r4-2026-10-28.md`) dio bien las fórmulas nuevas y encontró un hueco en 3 de las 8 combinaciones (P2 A con P4 B o con P1 B). Todo aplicado aquí.

### Lo que vale con cualquier respuesta
- **B0 · Cuándo hay grupos.** Los grupos valen si están guardados, `Σ a > 0` y `Σ a = ess` (con P3 sí). Si no, la tarjeta dice solo «Repartí lo básico en grupos ›» y abre «Cuánto va a cada grupo» con los montos guardados ya escritos y arriba «Hoy tenés {ess} de lo básico.». La cuenta sigue con `ess` y no hay cajitas. Así no quedan dos números de lo básico, venga el cambio de donde venga: subir a la v7.80 con el PRO prendido, Ajustes o la hoja «Lo básico» con el PRO apagado, cerrar la hoja sin guardar, un archivo o el respaldo entre teléfonos (`essentials` viaja en `SH_KEYS` y `S.pro` no).
- **B1 · Qué es un grupo.** `S.pro.grp = [{id, n, a, c}]`: `id` ∈ `casa`, `comida`, `pasajes`, `familia`, `gustos`; `n` el nombre (1 a 30 caracteres, con `esc()`; vacío = el de fábrica en el idioma de la app); `a` entero, 0 ≤ a < 10¹²; `c` ∈ `dorado`, `verde`, `celeste`, `rosado`, `violeta`. Dos grupos pueden tener el mismo color. Un `S.pro.grp` de un archivo que no trae los 5 `id` una vez cada uno, con `a` y `c` que valen y `Σ a > 0`, se descarta entero; `__proto__` y nombres con HTML no entran (regla 6, `okFile`).
- **B1b · Sin salario o sin lo básico** (R13): con `inc = 0` o `ess = 0` no hay tarjeta; queda solo la fila «Presupuesto PRO · Activo ›».
- **B1d · Sin cajitas no se resta nada:** en B0 y en B1b, `G = 0` y `Gs = 0`, para que nada baje sin una tarjeta que lo explique.
- **B1c · Cargar un ejemplo** deja los nombres y los colores y pone los montos en 0 (B0). Hoy `loadDemo` cambia `S.pro` entero y se perderían.
- **B3 · Un gasto.** El de R1 (6q.2) con `k` ∈ los 5 `id` u `otros`. Los de la v7.70 se pasan al abrir la app y al leer un archivo viejo: `com` → `comida`, `pas` → `pasajes`, `rec` → `casa`, `gus` → `gustos`, `''` → `otros`. Otro `k` se descarta, como hoy. `g` deja de usarse. Ojo: el día que se sube a la v7.80, la tarjeta del período de Wilmer cambia, porque lo que anotó en Gustitos y Sin grupo pasa a contar en sus grupos.
- **B4 · El período** (P2). Con P2 A: del 1 del mes de hoy a hoy. Con P2 B (como R4 hoy): del último día de pago `L` a hoy. Lo de antes queda guardado y no cuenta; una fecha futura no cuenta hasta su día. «Arranca limpio» es al empezar el período.
- **B5 · Lo gastado.** Por grupo, `s_i = Σ a` del período. `O` = lo de «Otros». `Sg = Σ s_i`.
- **B6 · La tarjeta.**
  - Cada cajita: `r_i = a_i − s_i`, «de {a_i}», barrita `s_i ÷ a_i` (0 a 100 %). Con `r_i < 0`: «−{−r_i}» y «te pasaste». Con `a_i = 0`: «sin monto»; si tiene gastos, «−{s_i}» y la barrita llena.
  - Número grande `X` (P4 dice si «Otros» entra): debajo «te quedan de {M}»; con `X < 0`, «−{−X}» y debajo «te pasaste de {M}».
  - Barra grande (azul): lo gastado que cuenta en `X`, dividido entre `M`, de 0 a 100 %.
- **B8 · Al guardar los montos** (con P3 sí) cambia lo básico, y con eso, como hoy al cambiarlo en Ajustes: «Lo que te queda», Hoy, «Por día», «Siguiente paso», la meta del ahorro (3 meses de lo básico) y sus stickers de 1, 2 y 3 meses (`fundStep`), lo del aguinaldo que va al ahorro (`aguiParts`) y Armá tu plan. Anotar un gasto no mueve nada de eso salvo lo que diga P4. En otra moneda, «Guardar» deja lo básico entero ($850.50 → $851).

### P3 · Lo básico es la suma
«Guardar» escribe `S.essentials = M = Σ a`. Es la única opción que se construye: si lo básico quedara aparte de los grupos, la app tendría dos números de lo básico que no cuadran (Revisión 3, punto 1). Si Wilmer dice que no, se para y se habla.

### P4 · Qué pasa con lo de «Otros» y con lo que te pasás
- **A · Solo se ve en la tarjeta.**
  - «Otros» entra en lo básico: `X = M − Sg − O`. Invariante `X = Σ r_i − O`. Barra grande `(Sg + O) ÷ M`.
  - «Lo que te queda», Hoy, «Por día» y «Tu mes» no cambian al anotar.
  - Lo que se pierde de la v7.70: el «No alcanza por {x} con lo anotado» y el «Gastaste {B}» de «Tu mes» (con P1 A). Nada dice «no alcanza» aunque te pasés por más de lo que te queda.
  - Caso: una tele de ₡300,000 pagada con la plata libre, en «Otros», sobre la maqueta: la tarjeta dice «−₡20,900 · te pasaste de ₡800,000», aunque el único grupo pasado es Gustitos.
  - Quincena (N7): `Gh = máx(0, Sh − eh)`, con `Sh` = todo lo anotado desde el 1 o el 16.
- **B · «Lo que te queda» resta lo que gastás de más.**
  - «Otros» va aparte: `X = M − Sg`. Invariante `X = Σ r_i`. Barra grande `Sg ÷ M`. La fila «Otros {O}» sale debajo de las cajitas.
  - `G = máx(0, Sg − M) + O`. «Lo que te queda» en Tu plata y en Hoy es `free − G`. «Por día» es `dayAmount()` con `free − G` en lugar de `free`: `⌊⌊(free − G) ÷ pd.days⌋ ÷ st⌋ × st`, entre los días del período (6o.1 C1 y C2), y no sale con 0 o menos (C5); la fila «Lo que te queda» de su hoja también es `free − G`. «Tu mes» y el recibo de «Lo que te queda» suman una fila «Otros y lo que te pasaste · −{G}» cuando `G > 0`, para que la cuenta cuadre a la vista (no dice «de más», porque «Otros» puede ser algo planeado, como la tele). Armá tu plan y el plan de pagos no cambian (son el plan).
  - Con `free − G < 0`, la tarjeta «Lo que te queda» dice «No alcanza por {G − free}», como dice hoy cuando el plan no alcanza (`moneyCard`), y «Por día» no sale. El consejo de abajo («Podés bajar el ahorro…», `r_short_b`) sale solo si el plan mismo no alcanza (`free < 0`), porque habla del plan. «Qué podés mover ›» y el rótulo del total de «Tu mes» siguen mirando el plan (`free < 0`): sus opciones («Bajar el ahorro al mes», «Bajar lo de más») cambian el plan, no un gasto.
  - Caso: la misma tele: la tarjeta dice «₡279,100 · te quedan de ₡800,000» (Gustitos −₡8,900) y «Lo que te queda» baja ₡300,000.
  - Quincena (N7): `Gh = máx(0, Sgh − eh) + Oh`, todo desde el 1 o el 16. No resta dos veces: las cajitas de la quincena salen de `q1`, `q2` del plan, no de `free − G`.
  - Cambia R6 y R17 (PRO-2 A: «Hoy no cambia con el PRO»).

### P1 · Lo de la v7.70 que hacía lo mismo
- **A · Sale:** la cajita «Por semana» (vuelve «Por día», 6o.1), las barras de «Tu mes» con sus líneas, y las cajitas «Esta semana» y «Sin grupo». La hoja de cada grupo trae «Lo último» y «Ver los {n} gastos».
- **B · Se queda, con la cuenta nueva:**
  - «Por semana» (N2) con `r = free − Gs`, donde `Gs = máx(0, Sg + O − M)` con P4 A, o `Gs = G` con P4 B.
  - La barra de lo básico de «Tu mes» pinta `(Sg + O) ÷ M` (P4 A) o `Sg ÷ M` (P4 B), con «Gastaste {lo mismo}». La del total pinta `Gs ÷ free`, con «Gastaste {Gs}» o «No alcanza por {Gs − free}»; con P4 B la línea de la barra del total no sale, porque `G` ya está en su fila (no se muestra dos veces).
  - «Esta semana» (N4) igual; «Sin grupo · {n}» pasa a «Otros · {n}».

### La quincena con el alquiler entero en una mitad (se nombra ahora, se pregunta después)
Con cualquiera de las dos P4, comparar cada mitad con la mitad de lo básico da un «Esta quincena no alcanza» falso cuando un gasto grande cae entero en una mitad (Revisión 3, caso `alquiler_el_30`: la tarjeta dice ₡60,000 y la quincena «no alcanza por ₡190,000»). Ya pasaba en la v7.70 con Recibos; con Casa va a pasar seguido. Revisión propone que las dos cajitas sumen siempre lo mismo que la tarjeta (0 falsos en 2,558 estados). Cambia N7, aprobada: va en una pregunta aparte después de esta tanda, porque la quincena se prende aparte. Esa propuesta suponía el mes de calendario; con P2 B (la tarjeta desde el día de pago, la quincena desde el 1 o el 16) se escribe otra vez cuando se pregunte. La prueba lleva el caso desde ya.

## Lo que queda de la v7.70
«Pegar lo del banco» (debajo de la tarjeta), «Anotar a mano» (los 5 grupos y «Otros», en 2 × 3), la hoja de un gasto, la quincena y la fila «Presupuesto PRO · Activo ›». Textos que salen o cambian (se listan enteros en el spec): `pp_off_1` y `pp_ct_mn1_b` cambian; `pp_s2a_n`, `pf_g_rec` (Recibos) y «Sin grupo» salen (con P1 A también los de «Por semana» y «Esta semana»).

## Las pantallas
1. **Tarjeta de lo básico** en Tu plata, arriba de todo como en la maqueta elegida; «Lo que te queda» va justo debajo, con sus dos cajitas. Título según P2. Número grande `X`, «te quedan de {M}», barra azul, la frase «Lo que te queda en cada grupo. Tocá uno para anotar ahí.», las 5 cajitas de papel en 2 × 3 (punto de color, nombre, «›», `r_i`, «de {a_i}», barrita de 8 px) y la sexta cajita «Lo básico al mes · {M} · Cambiar montos y colores». Debajo, si `O > 0`, la fila de «Otros». A 320 se mide al construir si caben 2 columnas.
2. **Hoja de un grupo:** punto y nombre, «Te quedan {r} de {a}», barrita, «¿Cuánto gastaste?», «Anotar en {grupo}», «Lo último» (los 2 más recientes del período) y «Ver los {n} gastos ›». Anotar: 2 toques y el monto.
3. **«Cuánto va a cada grupo»:** título, «Al mes. Tocá el color para cambiarlo.», por grupo el nombre (se toca para cambiarlo), el botón de color de 48 px y el campo; abajo «Lo básico al mes {M}» que se suma al escribir; «Guardar». No guarda si la suma da 0.
4. **«Color de {grupo}»:** 5 círculos con su nombre debajo, el elegido con borde de 3 px en `--text`, una cajita de muestra y «Listo».
5. **Al activar el PRO:** se abre «Cuánto va a cada grupo» (B0).
6. **Las puertas:** tocar «Lo básico» en Hoy y la fila «Anotá lo que gastás» de su hoja llevan a la tarjeta (propuesta de Diseño). Con el PRO apagado, como hoy.
7. **El recorrido del PRO** (pedido de las 02:31Z): al guardar los montos la primera vez, 3 pasos: la tarjeta, una cajita y «Pegar lo del banco». Sus textos van en una tanda aparte, con fotos. Reemplaza el borrador `recorrido-pro/borrador.md` (era de la v7.70).

## Los textos nuevos (propuestos por Diseño y por App; necesitan el sí de Wilmer, regla 7)
| Clave | Español | Inglés |
|---|---|---|
| `bg_title` | P2 A: Lo básico este mes · P2 B: Lo básico hasta tu día de pago | Basics this month · Basics until payday |
| `bg_of` | te quedan de {amount} | left out of {amount} |
| `bg_over_of` | te pasaste de {amount} | over your {amount} |
| `bg_hint` | Lo que te queda en cada grupo. Tocá uno para anotar ahí. | What you have left in each group. Tap one to log there. |
| `bg_over` | te pasaste | over |
| `bg_edit` | Cambiar montos y colores | Change amounts and colors |
| `bg_log` | Anotar en {group} | Log in {group} |
| `bg_left_of` | Te quedan {left} de {amount} | {left} left out of {amount} |
| `bg_last` | Lo último | Latest |
| `bg_all` | Ver los {n} gastos | See all {n} expenses |
| `bg_split_t` | Cuánto va a cada grupo | How much goes to each group |
| `bg_split_b` | Al mes. Tocá el color para cambiarlo. | Per month. Tap the color to change it. |
| `bg_color_t` | Color de {group} | {group} color |
| `bg_color_b` | Se ve en su cajita y en su barrita. | It shows on its box and its bar. |
| `bg_none` | sin monto | no amount |
| `bg_other` | Otros | Other |
| `bg_other_row` | P2 A: Otros este mes {amount} · P2 B: Otros, hasta tu día de pago {amount} | Other this month {amount} · Other until payday {amount} |
| `bg_now` | Hoy tenés {amount} de lo básico. | Right now your basics are {amount}. |
| `bg_start` | Repartí lo básico en grupos | Split your basics into groups |
| `bg_more_row` (solo P4 B) | Otros y lo que te pasaste | Other and what you went over |
| `g_casa`, `g_familia` | Casa · Familia y salud | Home · Family and health |
| `c_dorado` … `c_violeta` | Dorado · Verde · Celeste · Rosado · Violeta | Gold · Green · Sky blue · Pink · Violet |

Ya existen y se usan igual: «Listo», «Guardar», `f_ess` («Lo básico al mes»), `pf_g_com` (Comida / Food), `pf_g_pas` (Pasajes o gasolina / Bus fares or gas) y `pf_g_gus` (Gustitos / Little treats).

## Las preguntas para Wilmer (una tanda, 4; la recomendada va primero)

**Respuesta de Wilmer (hilo de App, 29 oct 00:27:31Z, cmsg_0133ZathTTJuAGqCPyYETvPG4oQRTaK1nFyBnCtCFm5dac):** «Estoy de acuerdo con todas las opciones que son las recomendadas» = **1A 2B 3Sí 4B**. Es su sí escrito a las dos reglas de la cuenta (P3 y P4).
**Dónde va la tarjeta: ABIERTO.** En el mismo mensaje: «no recuerdo haber aprobado que esa tarjeta estuviera arriba encima de la que tiene la imagen». Es cierto en parte: la maqueta B de Diseño la ponía arriba, pero esa maqueta no traía la tarjeta de las repisas; nunca vio las dos juntas. Pidió una consulta sin contexto (Fable) y una revisión de diseño con skill antes de decidir. No se construye la pantalla hasta su respuesta.
La tarjeta va arriba de todo, como en la maqueta que elegiste; «Lo que te queda» va justo debajo. Si preferís al revés, decilo con las fotos. (Ver arriba: esto quedó abierto el 29 oct.)
- **P1 · ¿Quitamos lo de antes que hacía lo mismo?** **A: sí:** salen «Por semana» (vuelve «Por día»), las barras dentro de «Tu mes» y las cajitas «Esta semana». B: se quedan, con la cuenta nueva.
  - Por qué A: con B la pantalla enseña lo gastado dos veces y queda muy larga. Cada pieza la habías aprobado, por eso pregunto.
- **P2 · ¿Cuándo arranca limpio?** **B: el día que te pagan** (la tarjeta dice «hasta tu día de pago»). A: el 1 de cada mes (la tarjeta dice «este mes»; con A, lo que gastás no puede bajar «Lo que te queda», así que P1 y P4 van con A).
  - Por qué B: a quien le pagan una vez al mes a mitad de mes, con A se mezclan dos salarios. Ejemplo, con lo básico de ₡800,000: le pagan el 15 y hoy es 20 de octubre. Anotó el alquiler de ₡380,000 el 3 y ₡200,000 de comida el 10, con la plata de setiembre, y ₡30,000 el 16. Con A la tarjeta dice ₡190,000 (cuenta los tres); con B dice ₡770,000 (solo lo del 16, que es de este salario).
  - B es como cuenta hoy el PRO: no cambia nada de lo que ya aprobaste; A sí. Lo que pierde B: «este mes» se entiende más fácil que «hasta tu día de pago», y «Tu mes» cuenta las deudas por mes.
  - Si elegís A, es regla de la cuenta: necesito tu sí escrito.
- **P3 · Lo básico pasa a ser la suma de los grupos.** **¿Sí?** Al guardar los montos cambian, como hoy al cambiar lo básico: «Lo que te queda», Hoy, «Por día», la meta del ahorro y sus stickers, y lo del aguinaldo. No hay otra opción que cuadre: si lo básico queda aparte, la app tiene dos números de lo básico distintos.
  - **Regla de la cuenta: necesito tu sí escrito.** Si es no, paro y lo hablamos.
- **P4 · Lo que anotás en «Otros» o te pasás, ¿baja «Lo que te queda»?** **B: sí:** «Otros» va aparte de lo básico; lo que gastás de más, y todo lo de «Otros», se resta de «Lo que te queda» y de Hoy, con una fila «Otros y lo que te pasaste» para que la cuenta se vea. A: no: «Otros» se resta de lo básico y lo que te pasás solo se ve en la tarjeta; «Lo que te queda», Hoy y «Tu mes» no lo restan, y se pierde el «No alcanza por…» de hoy.
  - Por qué B: con A, una tele de ₡300,000 pagada con tu plata libre hace que la tarjeta diga «te pasaste», y «Lo que te queda» dice que todavía tenés esa plata. Con B los dos números dicen la verdad. Cambia lo que aprobaste el 15 oct («Hoy no cambia con el PRO»). B solo funciona con P2 B.
  - **Regla de la cuenta: necesito tu sí escrito.**
- **Después, aparte:** la quincena con un gasto grande en una sola mitad, y el color de cada deuda en sus barritas («Tu mes» tiene una sola barra para todas las deudas; el color va en el carrusel de Deudas).

## Cómo se prueba (para quien escriba la prueba, que no sea quien construya)
- Un modelo en Python desde este texto, con las 5 combinaciones que valen (P2 A solo con P1 A y P4 A), recorrido día por día de un pago al siguiente con pago el 15, el 24 y el 30 (nada sube sin que entre plata; el día de pago no trae nada del período anterior): `X`, `r_i`, `G`, barras, «Lo que te queda»; 500 estados al azar más los fijos: la maqueta (₡800,000; ₡279,100; Gustitos −₡8,900), arranca limpio, «Otros» ₡300,000, el alquiler entero en cada mitad, pago el 15 y el 30, `X < 0`, `a_i = 0`.
- Invariantes: `X = Σ r_i − O` (P4 A) o `X = Σ r_i` (P4 B); `ess = M` cuando hay grupos (B0); con P4 A, «Lo que te queda» igual antes y después de anotar; con P4 B, baja exactamente lo que sube `G`; al arrancar el período todo vuelve al monto.
- Dos números de lo básico: Ajustes con el PRO apagado, cerrar sin guardar, archivo con `Σ a = 0` y con `Σ a ≠ essentials`: la tarjeta queda en B0.
- Paso de los gastos de la v7.70 (B3), archivos con grupos rotos o `__proto__`, colores que no existen, nombres con HTML (`esc()`), cargar un ejemplo.
- 440, 390, 360 y 320, de día y de noche, con las dos letras; ninguna cajita cortada; las parejas del mismo alto. Debe fallar con la v7.70.2.

## No comprobado
- iPhone. Las maquetas son de Chromium a 440. Las fotos para la tanda se rehacen con la paleta C y con la tarjeta arriba de «Lo que te queda».
- Cómo se ve la tarjeta a 320 con 6 cajitas.
- La hoja de colores no marca los que ya usa otro grupo.
- El dorado de noche y el rojo de «faltante» se parecen para daltónicos.
