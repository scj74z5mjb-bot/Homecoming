# Borrador · El presupuesto del PRO (v7.80)

28 oct 2026, hilo de App. **Borrador: no entra al spec ni al código hasta el sí de Wilmer** (regla 1). Base: lo que Wilmer eligió con Diseño (`/mnt/project-files/diseno/pro-presupuesto/PARA-APP.md`, maqueta `opcion-B-colores.jpg`) y las reglas de la cuenta del PRO v7.70 (spec 6q.2). Se construye después de la v7.70.2 (6t). Falta: revisor, Revisión de la cuenta (Opus xhigh), la tanda a Wilmer, prueba de otro y fotos.

## Lo que pidió Wilmer (28 oct, con hora)
- 05:45:58Z: activó el PRO y no vio «el presupuesto de forma clara». 05:56:20Z: «La beta espera».
- 06:15:18Z: **B · cajitas por grupo**, «y recuerda que si la gente escoge colores para sus deudas, ese color debe de ir en las barritas, excepto en la principal superior». 06:16:05Z: «Las dos» (deudas y grupos).
- 06:25:43Z: «ok, entonces arranca limpio» (lo que sobra no pasa al otro mes).
- 06:42:29Z: paleta C. 06:51:27Z: los 5 grupos de B. 06:55:08Z: «Otros» como fila sin monto.
- 02:31:11Z (antes): lo que se vende lleva recorrido.

## Lo que ya está decidido (no se pregunta otra vez)
- **D1 · Los grupos al empezar:** Casa, Comida, Pasajes o gasolina, Familia y salud, Gustitos. Cada uno con un monto al mes, un color y un nombre que se puede cambiar.
- **D2 · «Otros»:** no tiene monto ni cajita. Lo que anotás ahí sale en una fila debajo de las cajitas, «Otros este mes {x}», solo si hay algo, y suma a lo gastado del mes.
- **D3 · Arranca limpio:** cada mes empieza con el monto de cada grupo; lo que sobró o faltó no pasa.
- **D4 · Colores (paleta C):** Casa dorado #A77612 / #B17F21; Comida verde #297A4F / #37875A; Pasajes celeste #3D93BF / #2794C6; Familia y salud rosado #C0688E / #D06C98; Gustitos violeta #8867DA / #7B5FC3 (día / noche). Son tokens nuevos en `:root` (`--g-dorado` … `--g-violeta`), aprobados por la elección C. El azul (`--cta`) queda solo para la barra grande y no se ofrece. Los 6 del anillo siguen solo para el anillo.
- **D5 · Te pasaste:** la cajita dice «−{x}» y «te pasaste» en negrita; la barrita queda llena en el color del grupo. Sin rojo.
- **D6 · El color de cada deuda en sus barritas** (Deudas y «Tu mes»), menos la barra grande de arriba. Hoy cada deuda ya tiene su color del anillo (`--ring-N`); con esto la persona lo elige. Esto es aparte del presupuesto y lleva su propio borrador (ver P5).

## Las reglas de la cuenta (propuesta; las revisa Revisión)
Notación de 6q.2: `inc`, `ess`, `debt`, `fund`, `yr`, `free = inc − ess − debt − fund − yr`.

- **B1 · Qué es un grupo.** `S.pro.grp = [{id, n, a, c}]`: `id` ∈ `casa`, `comida`, `pasajes`, `familia`, `gustos`; `n` el nombre (1 a 30 caracteres, con `esc()`; vacío = el nombre de fábrica en el idioma de la app); `a` el monto al mes, entero, 0 ≤ a < 10¹²; `c` ∈ `dorado`, `verde`, `celeste`, `rosado`, `violeta`. Dos grupos pueden tener el mismo color (la hoja no lo impide; ver «No comprobado»).
- **B2 · Lo básico es la suma** (P3). Con el PRO prendido y los montos guardados, `ess = M = Σ a`. Cambiar un monto cambia lo básico, «Lo que te queda» y Hoy, igual que hoy al cambiar lo básico. Con el PRO apagado, `ess` vuelve a ser `S.essentials` y los montos se quedan guardados.
- **B3 · Un gasto.** El mismo de R1 (6q.2) con `k` ∈ los 5 `id` o `otros`. Los de la v7.70 se pasan una vez: `com` → `comida`, `pas` → `pasajes`, `rec` → `casa`, `gus` → `gustos`, `''` → `otros`. `g` deja de usarse.
- **B4 · El mes** (P2). Cuenta un gasto si su fecha está entre el 1 del mes de hoy y hoy. Lo de antes queda guardado y no cuenta. Una fecha futura no cuenta hasta su día.
- **B5 · Lo gastado.** Por grupo, `s_i = Σ a` de sus gastos del mes. `O = Σ a` de «Otros» del mes. `S = Σ s_i + O`.
- **B6 · Los números de la tarjeta.**
  - Número grande: `X = M − S` (puede ser negativo: «−{x}»).
  - «te quedan de {M}».
  - Barra grande (azul): pinta `S ÷ M`, de 0 a 100 %. Con `M = 0`, sin barra.
  - Cada cajita: `r_i = a_i − s_i`; «de {a_i}»; su barrita pinta `s_i ÷ a_i` (0 a 100 %; con `a_i = 0` y algo gastado, llena). Con `r_i < 0`: «−{−r_i}» y «te pasaste».
  - Invariante: `X = Σ r_i − O`.
- **B7 · Lo que se pasa del plan** (P4). `G = máx(0, S − M)`: lo gastado de más sobre todo lo básico. Pasarte en un grupo y gastar menos en otro se compensa, porque la plata es la misma.
- **B8 · Lo que no cambia.** «Lo que te queda» (`free`), el total de «Tu mes», Hoy y Armá tu plan no cambian al anotar (R6 de 6q). Lo gastado se ve en la tarjeta nueva.

## Lo que sale de la v7.70 y lo que queda (propuesta)
- **Queda:** «Pegar lo del banco» y «Anotar a mano» (ahora eligen entre los 5 grupos y «Otros»); la hoja de un gasto (grupo, «Quitar», «Listo»); la quincena (N6 a N10 con `G` de B7 en lugar de R5); la fila «Presupuesto PRO · Activo ›».
- **Sale:** la cajita «Por semana» (vuelve «Por día» para todos, 6o.1), las barras dentro de «Tu mes» (las barritas viven ahora en las cajitas) y las cajitas «Esta semana» y «Sin grupo» (la hoja de cada grupo trae «Lo último» y «Ver los {n} gastos»). Motivo: lo mismo no se enseña dos veces y Tu plata queda más corta.
- Esto es propuesta de quien construye; si Wilmer quiere que algo se quede, se queda.

## Las pantallas
1. **Tarjeta «Lo básico este mes»** en Tu plata (P1 dice dónde): número grande `X`, «te quedan de {M}», barra azul, la frase «Lo que te queda en cada grupo. Tocá uno para anotar ahí.», las 5 cajitas de papel en 2 × 3 (punto de color, nombre, «›», `r_i`, «de {a_i}», barrita de 8 px) y la sexta cajita «Lo básico al mes · {M} · Cambiar montos y colores». Debajo, si `O > 0`, la fila «Otros este mes {O}». A menos de 360 px, las cajitas siguen en 2 columnas si el número cabe sin cortarse a 320; si no, una columna (se mide al construir).
2. **Hoja de un grupo:** punto y nombre, «Te quedan {r} de {a}», barrita, «¿Cuánto gastaste?», «Anotar en {grupo}», «Lo último» (los 2 gastos más recientes del mes, cada uno abre su hoja) y «Ver los {n} gastos ›». Anotar: tocar la cajita, escribir, tocar «Anotar en {grupo}» (2 toques y el monto).
3. **«Cuánto va a cada grupo»:** título, «Al mes. Tocá el color para cambiarlo.», por grupo el nombre (se toca para cambiarlo), el botón de color de 48 px y el campo; abajo «Lo básico al mes {M}» que se suma al escribir; «Guardar». No guarda si la suma da 0.
4. **«Color de {grupo}»:** 5 círculos con su nombre debajo, el elegido con borde de 3 px en `--text`, una cajita de muestra y «Listo».
5. **Al activar el PRO** (P3): se abre «Cuánto va a cada grupo» con los campos vacíos y arriba «Hoy tenés {ess} de lo básico.». Hasta que se guarde, lo básico sigue igual y en Tu plata la tarjeta dice solo «Repartí lo básico en grupos ›».
6. **Las puertas:** tocar «Lo básico» en Hoy y la fila «Anotá lo que gastás» de su hoja llevan a la tarjeta (Diseño lo propuso). Con el PRO apagado, como hoy.
7. **El recorrido del PRO** (pedido de las 02:31Z): al guardar los montos por primera vez, 3 pasos: la tarjeta («Lo básico, por grupo»), una cajita («Tocá donde gastaste») y «Pegar lo del banco». Reemplaza los 3 pasos del borrador `recorrido-pro/borrador.md`, que eran de la v7.70.

## Los textos nuevos (propuestos por Diseño y por App; necesitan el sí de Wilmer, regla 7: ES y EN)
| Clave | Español | Inglés |
|---|---|---|
| `bg_title` | Lo básico este mes | Basics this month |
| `bg_of` | te quedan de {amount} | left of {amount} |
| `bg_hint` | Lo que te queda en cada grupo. Tocá uno para anotar ahí. | What you have left in each group. Tap one to log there. |
| `bg_over` | te pasaste | over |
| `bg_month` | Lo básico al mes | Basics per month |
| `bg_edit` | Cambiar montos y colores | Change amounts and colors |
| `bg_log` | Anotar en {group} | Log in {group} |
| `bg_left_of` | Te quedan {left} de {amount} | {left} left of {amount} |
| `bg_last` | Lo último | Latest |
| `bg_all` | Ver los {n} gastos | See all {n} expenses |
| `bg_split_t` | Cuánto va a cada grupo | How much goes to each group |
| `bg_split_b` | Al mes. Tocá el color para cambiarlo. | Per month. Tap the color to change it. |
| `bg_color_t` | Color de {group} | {group} color |
| `bg_color_b` | Se ve en su cajita y en su barrita. | It shows on its box and its bar. |
| `bg_other` | Otros | Other |
| `bg_other_row` | Otros este mes {amount} | Other this month {amount} |
| `bg_now` | Hoy tenés {amount} de lo básico. | Right now your basics are {amount}. |
| `bg_start` | Repartí lo básico en grupos | Split your basics into groups |
| `g_casa`, `g_comida`, `g_pasajes`, `g_familia`, `g_gustos` | Casa · Comida · Pasajes o gasolina · Familia y salud · Gustitos | Home · Food · Bus or gas · Family and health · Treats |
| `c_dorado` … `c_violeta` | Dorado · Verde · Celeste · Rosado · Violeta | Gold · Green · Sky blue · Pink · Violet |
| recorrido | (3 pasos; el texto se escribe con las fotos) | |

«Listo» y «Guardar» ya existen.

## Las preguntas para Wilmer (una tanda, máximo 4; la recomendada va primero)
- **P1 · ¿Dónde va la tarjeta?** **A: debajo de «Lo que te queda» y de las dos cajitas** (el número de arriba sigue siendo el mismo de Hoy). B: arriba de todo, como en la maqueta, y «Lo que te queda» baja.
  - Por qué A: «Lo que te queda» es el número que la app repite en Hoy y en el recibo; si baja, la pantalla dice dos «te quedan» distintos arriba.
- **P2 · ¿Qué es «este mes»?** **A: del 1 al último día del mes** (dice «este mes», calza con la quincena del 1 al 15 y del 16 al fin). B: de un día de pago al siguiente.
  - Riesgo de A: a quien le pagan el 30, el mes del presupuesto empieza el 1 con la plata del 30. La quincena del PRO ya cuenta así.
- **P3 · ¿Lo básico pasa a ser la suma de los grupos?** **A: sí;** al cambiar un monto cambian «Lo que te queda» y Hoy. B: no; lo básico queda aparte y los grupos son solo una guía.
  - Por qué A: con B pueden quedar dos números de lo básico que no cuadran. **Es una regla de la cuenta: necesito tu sí escrito.**
- **P4 · Si gastás más de lo básico, ¿baja «Lo que te queda»?** **A: no;** «Lo que te queda» es lo que planeaste, como hoy (R6), y la tarjeta dice «te pasaste». B: sí; «Lo que te queda» y Hoy restan lo que te pasaste.
  - **Regla de la cuenta: necesito tu sí escrito.**
- **P5 (sin pregunta ahora):** el color de cada deuda en sus barritas va en su propio borrador, después de este, para no mezclar dos cambios en una tanda.

## Cómo se prueba (para quien escriba la prueba, que no sea quien construya)
- Un modelo en Python desde este texto (no desde el código): `X`, `r_i`, `G`, barras; 500 escenarios al azar más los fijos de la maqueta (₡800,000; quedan ₡279,100; Gustitos −₡8,900).
- Invariantes: `X = Σ r_i − O`; `ess = M` con el PRO; «Lo que te queda» igual antes y después de anotar; el 1 del mes todo vuelve al monto.
- Paso de los gastos de la v7.70 (B3), archivo con grupos rotos o `__proto__`, colores que no existen, nombres con HTML (`esc()`).
- 440, 390, 360 y 320, de día y de noche, con las dos letras; ninguna cajita cortada; las parejas con el mismo alto.
- Debe fallar con la v7.70.2.

## No comprobado
- iPhone. Las maquetas son de Chromium a 440.
- Cómo se ve la tarjeta a 320 con 6 cajitas.
- La hoja de colores no marca los que ya usa otro grupo.
- El dorado de noche y el rojo de «faltante» se parecen para daltónicos.
