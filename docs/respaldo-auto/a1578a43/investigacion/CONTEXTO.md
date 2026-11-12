
===== SPEC §1–2 (qué es v7, modelo de datos, reglas de matemática y lenguaje) =====
# Homecoming v7 — especificación (fuente de verdad)

Versión 0.2 · 2026-09-26 (0.1 era del 2026-09-24) · Este documento manda sobre el código. Si el código y el spec no coinciden, el bug está en el código.

## 1. Qué es v7

Consolidación de v6.15. Cero features nuevas. Tres preguntas, una pantalla por pregunta:

| Pantalla | Pregunta que contesta | Lo único que muestra |
|---|---|---|
| Hoy | ¿Qué hago este mes? | Una frase con tres datos: qué pagar, cuánto queda libre, horas en casa. Lista de pagos del mes. |
| Deudas | ¿Cómo salgo de esto? | Total en colones y horas. El plan en dos frases. Orden de ataque. Lista de deudas. `Cambiar mi pago` · `¿Y si…?` |
| Ahorro | ¿Cómo ahorro sin descuidar la deuda? | Fondo de emergencia en meses. Gastos anuales con apartado mensual. Aguinaldo repartido. |
| Progreso | ¿Cuánto llevo? | Horas en casa (lámpara). Barra de capital pagado. Logros. Historial. |

Ajustes (tuerca): idioma, tema, tus números, respaldo. Nada más.

Fuera de v7 (parqueado, no borrado): tour de 9 pasos (se reemplaza por 3 pasos a pedido, una vez que las pantallas estén cerradas), calendario como tab, "Dinero" como tab, escenarios como tab, Cash Flow Index como opción visible, "saldo vinculado", "cómo pagaste", copos/snowflakes como concepto separado (un pago extra es un pago), reflexión semanal, notas, muestras de plan.

## 2. Un solo modelo de datos

```
S = {
  lang: 'es'|'en', theme: 'auto'|'light'|'dark',
  salary, hours, essentials, payday, budget, method: 'snowball'|'avalanche',
  debts: [{id, name, balance, apr, min, due, ins}],
  fund: {balance, monthly},
  yearly: [{id, name, amount, month}],
  aguinaldo,
  payments: [{id, debt, date, total, interest, ins}]
}
```

Reglas:
- Todo lo demás se deriva. Nunca se guarda un total, un pago mensual ni horas. Se calculan.
- No existe "modo saldo total" separado. Si el usuario no quiere detallar, se crea una sola deuda llamada "Todas mis deudas". Misma estructura, misma lista.
- El DOM nunca es fuente de verdad. Un input escribe en S y S vuelve a renderizar. (v6 leía `$('payS').value` y `$('bIncome').value` al guardar: por eso había dos pagos mensuales distintos.)
- Una deuda con saldo 0 y nombre por defecto no se crea. El formulario no guarda hasta que hay nombre y saldo. (v6: "Enfocate en New debt · ₡303,000" con la deuda en ₡0.)
- Capital pagado = total − intereses − pólizas. Solo el capital baja el saldo y trae horas.

## 3. Motor (reglas de cálculo)

- Interés mensual = saldo × tasa anual / 1200. Presupuesto total fijo. Primero mínimos (menos pólizas), el resto a UNA deuda según el orden. Cuando una queda en cero, su mínimo se suma al resto (rollover).
- Snowball = menor saldo primero. Avalancha = mayor tasa primero. Cash Flow Index se elimina de la interfaz.
- Si el presupuesto no cubre los mínimos: el plan no se simula; Deudas muestra la frase de faltante en rojo.
- "Pierdo el trabajo": ingreso = 0. Se responde meses de cobertura = fondo / (esenciales + mínimos). No se calcula fecha de fin ni "pago ajustado".
- "Gasto sorpresa": primero sale del fondo; lo que no cubre el fondo se resta del primer mes del plan.
- "Me sube el salario": la mitad del aumento va al plan; se reporta meses antes.
- Fecha de libertad: NO se muestra (decisión con la primera tester). Se muestra el horizonte cercano: "X queda en cero en unos N meses".
- Dinero libre del mes = salario − esenciales − presupuesto de deudas − ahorro mensual − apartado anual mensual.

## 4. Idioma

- Diccionario por clave (`t('hero_pay')`), NO por frase en inglés. v6 traducía el DOM ya renderizado buscando la frase inglesa exacta; cualquier frase compuesta en código (`(buf/needs).toFixed(1)+' months'`) quedaba en inglés. Por eso "1.4 months", "Cover minimums first…", "173 hours".
- Ninguna frase se compone concatenando. Se usan plantillas con `{variables}`.
- Al arrancar, `i18nCheck()` compara claves ES y EN. Si falta una, es error de consola y el ajuste muestra ✗. Antes de entregar: ✓ obligatorio.
- Español costarricense, voseo, sin jerga: "lo básico", "te pagan", "la más pequeña", "la más cara". Prohibido: "reserva", "día de pago", "índice", "saldo vinculado".
- Formato de dinero: ₡ + separador de miles con coma (₡520,000), igual que v6 y que los bancos ticos.

## 5. Invariantes que se prueban antes de cada entrega

===== SPEC §9 mecánicas de enganche =====
## 9. Mecánicas de enganche: qué entra y qué no (2026-09-25)

Regla: toda mecánica se explica en pantalla con una frase. Si la explicación honesta la mata, no entra. Nada "escondido".

Entra (ya construido): progreso dotado (el tarrito arranca con lo ya pagado); gradiente de meta (tarrito y "te faltan N horas"); recompensa por conducta, no por azar (el tarrito se llena solo con capital pagado); cita fija con el día de pago; racha sin pérdida ("semanas con pagos" solo suma; nunca se rompe); anticipación visible (tarrito casi lleno antes de pagar); celebración breve al cumplir; consejo solo después de pagar (recompensa variable en contenido, no en resultado).
Entra (por construir): hito pequeño temprano (8 h) para el primer pago; mensajes de logro con variedad (varias frases por hito, elegidas por fecha); "efecto IKEA" al poner tus propias deudas con nombre.
No entra: casi-gano (near miss) artificial; pérdidas disfrazadas de ganancias; rachas que se rompen; notificaciones a la hora de la ansiedad; escasez o contadores falsos; scroll infinito; recompensas aleatorias sobre dinero; cualquier cosa que no se pueda explicar en pantalla.


===== SPEC §6g Armá tu plan =====
## 6f. Próximos pasos dinámicos (aprobado por Wilmer, 2026-09-26)

- «Tus próximos pasos» es una lista de cosas por hacer, no un resumen. Cada paso tiene una condición para aparecer y otra para irse, medidas con datos que la app ya guarda. Se muestran máximo 3, en este orden: 1) Tu pago no cubre los intereses (pago ≤ intereses del mes); 2) Armá tu plan (no hay deudas, o solo existe la deuda única del onboarding, o el plan no se armó); 3) Pagos de este mes (hay pendientes; vuelve cada mes); 4) Tus gastos básicos (en 0); 5) Empezá tu ahorro de emergencia (saldo y aporte en 0); 6) Revisá una tasa (alguna deuda usa la tasa máxima porque el usuario marcó «No la sé»); 7) Gastos que vienen una vez al año (ninguno anotado; se puede cerrar con «No tengo»); 8) Tu aguinaldo (del 1 de noviembre al 20 de diciembre, sin monto).
- Arriba, «X de 4 listos» con una barra, contando los cuatro pasos de arranque (plan, gastos básicos, ahorro, gastos del año). Desaparece cuando están los cuatro.
- Cuando un paso se cumple, desaparece y el siguiente sube. Si no queda ninguno, la tarjeta completa desaparece.
- «Tu plan» y «Siguiente logro» salen de esta tarjeta: viven en Deudas y en Progreso.

## 6g. Armá tu plan (aprobado por Wilmer, 2026-09-26)

- Pantalla completa, sin pestañas, con el mismo estilo del onboarding. Se abre desde el paso «Armá tu plan», desde el aviso en Deudas (cuando solo existe la deuda única) y desde «Revisar mi plan paso a paso» en la tarjeta del plan.
- Inicio: qué se va a hacer, qué tener a mano (app o estados de cuenta), «Si salís antes de terminar, no se cambia nada». Nada se guarda hasta el final.
- Paso 1, tus deudas una por una: tipo (tarjeta o préstamo, explicado en una línea), nombre, cuánto debés hoy (dónde verlo), tasa al año (con «¿Dónde la encuentro?» y «No la sé»), pago del mes, día de pago, y pólizas solo en préstamos. «Guardar y agregar otra» / «Ya anoté todas». Las deudas reales que ya existían aparecen en la lista y se pueden quitar; la deuda única del onboarding se reemplaza.
- «No la sé» usa la tasa máxima legal vigente en Costa Rica para créditos que no son microcréditos: 36,48 % en colones y 30,11 % en dólares (BCCR, segundo semestre 2026). Es el peor caso, así el plan no queda corto. La deuda queda marcada y aparece el paso «Revisá una tasa». Hay que actualizar este número cada enero y julio.
- Paso 2, cuánto podés pagar al mes: mínimo la suma de los mínimos; muestra en filas los pagos mínimos, lo que pagás más que los mínimos y el total (6e7); avisa si el pago no cubre los intereses.
- Paso 3, cuánto apartás al mes para imprevistos (cero vale): muestra lo que queda libre o lo que falta, si hay gastos básicos.
- Paso 4, el método, con los números del usuario (se salta si hay una sola deuda): la más pequeña primero (bola de nieve) y la más cara primero (avalancha), cada una con primera deuda en caer, cuándo termina todo e intereses en colones y en horas. Se recomienda la avalancha solo si ahorra al menos una semana de trabajo (40 horas) en intereses; si no, la bola de nieve.
- Resultado: qué se paga este mes a cada deuda (la suma es el pago mensual), cuál cae primero y cuándo su pago pasa a la siguiente, cuándo termina todo, el ahorro. «Empezar mi plan» guarda deudas, pago, ahorro y método.
- Todos los números salen del mismo motor (`simulate`) que usa la app. Pagos viejos de una deuda que se quita conservan su nombre en el historial.

## 6h. Logros de colección y números que ruedan (v7.14, 2026-09-26, pedido por Wilmer)

===== SPEC 6e8 C recorrido (tono) =====
### G. Arte nuevo y ejemplos siempre a mano (v7.32, aprobado por Wilmer, 2026-09-28)

- **Cuatro piezas nuevas (generadas en ChatGPT, aprobadas por Wilmer):** `tendedero` (tendedero con cuatro prendas de menor a mayor) en la hoja «Lo que debés, deuda por deuda»; `calc` (calculadora índigo con monedas, sin números) en la hoja de «Avalancha / La más cara primero»; `domino` (cuatro fichas crecientes, la pequeña cae) en la hoja de «Bola de nieve / La más pequeña primero»; `piggy` se reemplaza por la versión con un cuadro personalizado de Wilmer (foto del perezoso con el chanchito). `hourglass` sigue en la tarjeta «Debés en total» y `scale` en Tu plan y en el paso 5. El dominó queda mientras se prueban alternativas (bolinchas o piedras en la quebrada, prompts en el chat del 2026-09-28).
- **Archivos:** resolución completa en `arte/aprobadas/4-nuevas-v732/` (día y noche). En la app, mapa `WEBP`, 1200×900 webp como las demás; se borran los restos invisibles del recorte (opacidad < 13 de 255).
- **Noche de una pieza nueva:** `herramientas/noche_nueva.py`. No dibuja: cada píxel se lee como mezcla de dos colores de la paleta y cada color pasa a su valor de noche, medido en las noches aprobadas (tinta → crema #F6F1E7, índigo → #2D52B6, albaricoque y durazno casi iguales, papel igual, celeste → pizarra #31405E). Por pieza: el celeste de la ropa del tendedero queda celeste (es ropa); las teclas de la calculadora pasan a pizarra. En el chanchito, el cuerpo conserva la tinta de día (método de `noche_chanchito.py`) y el cuadro con la foto queda como de día (es un objeto físico, como el papel).
- **Ejemplos para probar (pedido de Wilmer):** «Datos de ejemplo» en Ajustes se ve siempre, no solo con datos de ejemplo (reemplaza la regla de 6e7). Con datos propios, la nota dice: «Para probar la app con otros casos. Cargar un ejemplo reemplaza tus datos: antes tocá «Descargar respaldo», más abajo, y con «Restaurar un respaldo» volvés a lo tuyo.» Cargar un ejemplo sobre datos propios siempre pregunta antes (como ya pasaba con un ejemplo cambiado).

### C. Textos del recorrido nuevo (v7.29)

Hoy (una sola vez al entrar; se ilumina lo que dice cada tarjeta):
1. Tu deuda en horas (#hoursCard): «Tu deuda, en horas» — «Es lo que debés, contado en horas de tu trabajo. Cada pago trae horas de vuelta a casa.»
2. El botón «Ya pagué» (o «Pagos de este mes» si no hay nada pendiente): «Cuando pagués, tocá aquí» — «¿Hiciste el pago en el banco? Tocá «Ya pagué». Así baja tu deuda aquí.»
3. «Hasta que te paguen»: «Es un cálculo: lo que te queda de tu salario hasta el día de pago. Tocalo para ver de dónde sale.» (sin gastos básicos: «Anotá tus gastos básicos y te decimos cuánto te queda hasta el día de pago.»)
4. La pestaña Deudas: «Tu plan está en Deudas» — «Abajo están las 4 pantallas. En «Deudas» ves a cuál le toca primero y cuándo terminás.»

===== SPEC 6e7 A extractos (paso 2, recibo) =====
- **Por qué se recomienda:** la frase de recomendación dice la regla: la más cara primero si ahorra una semana de trabajo (40 horas) o más en intereses; si no, la más pequeña primero, porque ver una deuda en cero antes ayuda a seguir. Si la más pequeña primero también sale más barata, se dice. Ya no sale «Elegí el que te motive» junto a la etiqueta «Recomendado». La regla de 40 horas es una decisión de producto: ningún estudio da ese número (ver fuentes en el informe de v7.27).
- **Textos que se corrigen en el mismo cambio:** el título del paso 4 y su explicación ya no dicen «extra» ni usan «bola de nieve» para algo que hacen los dos caminos; «Primero {name}, la más cara» dice que es la que cobra más intereses por cada colón (antes decía «cada mes», falso cuando un préstamo grande con tasa menor cobra más colones al mes); «unas 1 hora» pasa a «1 hora». Tu plan compara los caminos con la misma vara que el paso 4 (menos de una hora de trabajo de diferencia es «casi lo mismo»; antes usaba 2 horas) y ya no dice «Elegí el que te motive». En el paso 4, «Los otros {amount}» dice de qué: «de tu pago del mes». La hoja de cada camino va en cuatro líneas (qué hace, ejemplo, a favor, en contra) con el mismo texto; antes era un solo bloque de unas 70 palabras.
- **Tu plan, «Cuánto va a cada deuda»:** cada fila se puede tocar y abre la misma hoja que en «Tus deudas».
- **Datos de ejemplo variados:** además del ejemplo de siempre hay escenarios con deudas de tamaños y tasas distintas, para ver cómo cambia el plan y por qué se recomienda cada camino. Se eligen en Ajustes solo cuando los datos son de ejemplo (así nadie borra sus datos por error). **[v7.32: se ven siempre, con aviso y confirmación; ver 6e8 G]** Escenarios: el de siempre; tarjeta cara (una tarjeta grande al 36 % y un préstamo familiar sin intereses: la más cara primero ahorra mucho); muchas deudas pequeñas (con un préstamo familiar sin intereses); hipoteca, carro y un microcrédito; pago apretado (apenas sobre los mínimos). Todas las tasas de ejemplo respetan el tope legal (36,48 % en colones; microcrédito hasta 51,51 %) y los escenarios nuevos no usan nombres de bancos reales. Los pagos de ejemplo siguen el plan y salen de la fecha de hoy (4 meses atrás y este mes las que ya vencieron, siempre con al menos dos pendientes). Resultados con el motor, a hoy (28 de setiembre) y con el historial de 6e7 E: tarjeta cara, la más cara primero ahorra ₡404,354 (58 horas, se recomienda); muchas pequeñas, ₡26,596 (6 horas; se recomienda la más pequeña; «Crédito en la tienda» ya quedó pagada); hipoteca, ₡166,502 (12 horas; el microcrédito ya quedó pagado); apretado, ₡8,128 (2 horas) y «Hasta que te paguen» en −₡43,000. Con el tope legal, la diferencia entre los dos caminos casi siempre es menor a 40 horas: la más cara primero solo gana por mucho cuando una deuda grande y cara queda detrás de deudas pequeñas y baratas (por ejemplo, un préstamo familiar sin intereses).
- **Pago al mes sin «extra» confuso:** varias personas creyeron que «extra» era plata extra que tenían. «Extra» queda solo para «Me cayó plata extra». Lo que se paga arriba de los mínimos se dice con el monto («₡84,500 más que los mínimos»). Si en el paso 3 no alcanza, se muestra de dónde sale el faltante y hasta cuánto se puede apartar, sin letras rojas que asusten.
- **Hasta que te paguen:** la tarjeta dice «Ver de dónde sale ›» y toda la tarjeta abre una hoja tipo recibo: el período («Es para todo el mes: del 24 de setiembre al 24 de octubre»), las líneas Te llega al mes − Lo básico (tu cálculo) − Pago a deudas − Ahorro − Gastos del año (una parte cada mes) = Te queda hasta el {día} (o No alcanza por), cada una con «Cambiar». Debajo: «Si lo repartís parejo, son unos ₡1,376 por día» (lo del mes ÷ los días entre un pago y el siguiente, hacia abajo; nunca ÷ los días que faltan), «Tus deudas se llevan 62 de tus 173 horas de trabajo del mes» y la frase honesta: no es lo que tenés en el banco, la app no ve lo que gastás. Si no alcanza, sin rojo y con qué se puede bajar.
- **Debés en total:** la tarjeta dice «Ver deuda por deuda ›» y toda la tarjeta abre «Lo que debés, deuda por deuda»: un anillo (dona, lo que pidió Wilmer; la investigación lo apoya para «qué parte del total») de 150 px con el total en el centro, las deudas de la más grande a la más pequeña desde arriba en sentido del reloj, separaciones de 2 px y el % afuera de los pedazos de 8 % o más; una frase en palabras («Carro es más de la mitad de lo que debés» o «La más grande: …, con el …»); y la tabla en el mismo orden, con el puntito de color, saldo, % del total, tasa (con «supuesta» si se marcó «No la sé») y horas, más la fila Total. El % y las horas se reparten por resto mayor para que sumen lo mismo que Hoy. Un pedazo muy pequeño se dibuja con un mínimo de 1,5 % y la fila dice «menos de 1%». Con más de 6 deudas, las más pequeñas se juntan en «Otras N» en el anillo (la tabla muestra todas). Con una sola deuda no hay anillo. Las deudas en cero no entran. Tocar una fila abre esa deuda. El texto va en color de texto, nunca en el color de la deuda.

===== SPEC 6e7 D decisiones pendientes =====
### D. Para decisión de Wilmer (v7.27)

- **Seis colores nuevos, solo para el anillo de «Debés en total»** (no cambian los tokens de la interfaz; se asignan por puesto, de la más grande a la más pequeña, y no se usan en otra pantalla). Claro: #304DB5, #DC6E36, #0E9A7C, #9B4F96, #B98510, #C2578F. Oscuro: #4F72E8, #D66A33, #16997B, #B25CA8, #BA870F, #C95C94. Sin rojo (en la app el rojo es faltante). Validados con el script de daltonismo, incluido el cierre del anillo: en claro pasan todo con 2 a 6 deudas; en oscuro, con 4 a 6 deudas, un par queda en la banda mínima (ΔE 6,9), válido solo con las separaciones, el % y la tabla, que la hoja trae.
- **La barra del salario** en «Hasta que te paguen» (dónde se va el salario, en un vistazo): la investigación sugiere probarla con 5 personas antes; no se construye.
- «Tus deudas ya tienen su pago de este mes; los otros {rest} … anotalos con «Me cayó plata extra»»: usa el botón de plata de sorpresa para algo que no es sorpresa. ¿Se deja así o se agrega un botón propio?
- «Pagos mínimos» para préstamos: quien solo tiene préstamos piensa en «cuota». ¿«Mínimos y cuotas»? Hay que probarlo con personas.
- Probar el paso 2 y el 3 con 5 personas preguntando «¿Qué quiere decir este número?». Si alguna todavía cree que «₡84,500 más que los mínimos» es plata que le sobra, probar otra forma.
- «La más cara»: puede entenderse como «la más grande». Probar con una deuda grande de tasa baja y una pequeña de tasa alta.

===== TEXTOS ACTUALES (ES) del paso 2, 3, 5, Cambiar mi pago, gastos básicos y recibo =====
wz2_eb: Paso 2 de 4 · Tu pago al mes
wz2_h: ¿Cuánto podés pagar al mes, en total, a tus deudas?
wz2_b: Lo menos es {mins}: lo que suman los pagos mínimos de tus deudas. Si ponés más, la diferencia va a una sola deuda a la vez y terminás antes.
wz2_row_mins: Pagos mínimos
wz2_row_more: Más que los mínimos
wz2_row_total: Total al mes
wz2_extra: <strong>{extra}</strong> más que los mínimos. Eso es lo que acorta el camino.
wz2_extra_zero: Justo los mínimos. Está bien para empezar; si algún mes podés poner más, terminás antes.
wz2_err_min: Tiene que ser al menos {mins} para cubrir los pagos mínimos.
wz2_under: Ojo: este mes los intereses son unos {interest}. Si pagás eso o menos, la deuda no baja.
wz3_eb: Paso 3 de 4 · Tu ahorro
wz3_h: ¿Cuánto apartás al mes para imprevistos?
wz3_b: Un ahorro de emergencia evita que un imprevisto se vuelva deuda nueva. Empezá con poco. Primer paso: una semana de gastos básicos. Después, un mes. Cero también vale por ahora.
wz3_free: Te quedan <strong>{free}</strong> al mes para todo lo demás.
wz3_gap: Con estos números, la plata del mes no alcanza por {gap}. Para que alcance, podés apartar hasta <strong>{max}</strong> al mes.
wz4_h: ¿Cuál deuda querés terminar primero?
wz4_b: A todas les pagás el mínimo. Los otros {amount} de tu pago del mes van a una sola deuda. Cuando esa queda en cero, lo que le pagabas pasa a la siguiente. Los dos caminos funcionan así; lo que cambia es cuál va primero.
wz4_b_zero: A todas les pagás el mínimo. Cuando una queda en cero, lo que le pagabas pasa a la siguiente. Los dos caminos funcionan así; lo que cambia es cuál va primero.
wz5_h: Así arrancás
wz5_month: Este mes pagás <strong>{budget}</strong>:
wz5_min_more: mínimo {min} + {more}
wz5_first: {name} queda en cero en {m}. Ahí su pago de {min} se suma al de <strong>{next}</strong>.
wz5_fund: Y apartás {fund} al mes para imprevistos.
sh_budget_h: Cuánto pago al mes
sh_budget_sub: Lo menos es {mins}, lo que suman los mínimos. Si ponés más, la diferencia va a una sola deuda a la vez.
f_budget: Monto mensual a deudas
st_ess_t: Tus gastos básicos
st_ess_b: Alquiler, comida, recibos y transporte. Con eso sabemos cuánto te queda.
f_ess: Gastos básicos al mes
until_body: Libres después de lo básico, deudas, ahorro y gastos del año, hasta el {payday}.
hero_free: Después de eso, de lo básico y de tu ahorro, te quedan <strong>{free}</strong> libres hasta que te paguen el {payday}.
brk_income: Te llega al mes
brk_ess: Lo básico
brk_debts: Pago a deudas
brk_fund: Ahorro
brk_yearly: Gastos del año
brk_left: Te quedan al mes
brk_short: No alcanza por