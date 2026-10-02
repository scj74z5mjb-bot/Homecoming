# Adversario 2 · MATH-REDONDEO (ronda 2) · RECHAZADO

## Veredicto
Rechazado por una regresión pequeña en Progreso, causada por la parte (3), `startingDebt`. El arreglo es una sola palabra y no cambia textos.
La parte (4), `budget-save`, ya está bien: se corrigió la regresión de la ronda 1. Las partes (1) y (2) también están bien.

## Cómo se aplicó
- El worktree venía en `f4146a1`, 222 commits atrás de `claude/dreamy-faraday-wt46rh`. Era mi propia rama y estaba limpia, así que la moví a `9666926`, la punta de la rama.
- `git apply --check` dio OK, y `git apply` aplicó limpio.
- `adversario-2.diff` es idéntico byte por byte a `parche.diff` (`cmp`). No le metí cambios míos.

## (1) ¿Arregla lo que dice el hallazgo? Sí.
Corrí `pruebas/v751/math-redondeo.py` caso por caso contra v7.50 (copia en `adv2/antes/`):
- r1 falla: «No alcanza por ₡8,708», y las filas suman 8,707.
- r2 falla: 600,002 + 594,999 + 255,000 = 1,450,001.
- r3 falla: `start` = 5441.499999999999, y sale «$85 pagados de $5,441».
- r4 falla: Guardar sin tocar pasa 299.5 a 300.
- r5 pasa: en v7.50, Guardar subía el pago a los mínimos.

Con el parche pasan los 6 casos (r5 y r5_dolares incluidos) y `console_errors` queda vacío (`adv2-nueva.json`).

## La regresión: el porcentaje de Progreso con todo pagado
`vProgress` sigue calculando `pct=start>0?paid/start*100:0`. Ahí `paid` va **sin redondear** y `start` ahora va **redondeado por partes**. Antes, con todo pagado, `start === paid` y el porcentaje daba 100 exacto. Ahora puede dar 99 o 101.

Lo reproduje con la interfaz real (`adv2/sonda.py`, caso P1): en $, una deuda con saldo `X`, «Ya pagué» por `X` completo con interés 0, después Progreso.

| Saldo pagado completo | v7.50 | Con el parche |
|---|---|---|
| $40.30 | «$40 pagados de $40 · 100% del camino», barra 100.0% | «$40 pagados de $40 · **101%** del camino», barra 100.7% |
| $60.60 | «$61 pagados de $61 · 100% del camino», barra 100.0% | «$61 pagados de $61 · **99%** del camino», barra 99.3% |
| $85.60 | 100%, barra 100.0% | 100%, barra 99.5% |
| $150.40 | 100%, barra 100.0% | 100%, barra 100.3% |
| $5,441.40 | 100% | 100% |

Pasa cuando el total es menor de unos $100 y tiene centavos. Es raro. Pero lo provoca este parche, en la misma tarjeta que arregla, y rompe su propia regla: lo que se muestra tiene que cuadrar con lo que se muestra. «99 %» aparece justo cuando la persona ya terminó de pagar.

### Arreglo sugerido (probado, sin texto nuevo)
`adversario-2-sugerencia.diff` aplica limpio encima del parche (`git apply --check` OK). Es una sola palabra en la línea 1422, y el texto viejo aparece una sola vez:
```js
pct=start>0?Math.round(paid)/start*100:0
```
`Math.round(paid)` es justo lo que `money(paid)` muestra como «pagados». Con esto, el porcentaje sale de los mismos dos números que se ven.
Lo probé en la copia `adv2/fix/`. En P1 los 5 casos dan «100% del camino» con barra 100.0%. `math-redondeo.py` pasa sus 6 casos, r3 da los mismos textos y la consola queda limpia. En las pruebas, solo `v727test` menciona «del camino», y no lee el porcentaje.

## (2) Lo de alrededor (con el parche; leí cada valor, no solo el código de salida)
- `invariantes.py`: los 8 en true, i18n es 779 = en 779, `i6_leaks: []`, deshacer ok, `errors: []`.
- `mathcheck.py`: 240 escenarios con 0 diferencias, 400 nuevos sin diferencias, `split_sum_bad 0`.
- `v734test.py` (Tu plata, recibo, semana, aguinaldo): 48 valores, ningún false, todas las listas `errors_*` vacías. Incluye `left_equals_freecash`, `receipt_same_number`, `today_same_number` y `week_in_dollars`.
- `v725test.py`: 147 valores, ningún false; los pares suma/pago dan 520000/520000 y las horas 132 en las cinco vistas.
- `v727test.py` (86 valores) y `v729test.py` (98, incluido `budget_sheet_saves_mins_plus_more` y `budget_save_returns_to_receipt`): ningún false, sin errores.
- `hoytest.py`: 45 valores, ningún false, sin errores.
- `campostest.py`: sale con 0. Tiene 12 false, y todos son condiciones de éxito de sus `assert`: 7 `okShared` y 4 `malo` (rechazos) más `a11.dice_ya_anotaste`. Son los mismos 12 de las rondas anteriores.

## (3) Reglas
- `grep -c '(?<'`: 0 en `index.html`, `presupuesto.html`, `guia.html` y `encuesta.html`.
- I18N: las líneas 1–1150 (CSS y diccionario) son idénticas byte por byte antes y después. No hay claves nuevas y la paridad es 779/779.
- `esc(tg.name)`: 4 veces antes y 4 después.
- Ediciones exactas: los 4 textos reemplazados aparecían 1 vez cada uno en v7.50.
- Texto visible: no hay nada nuevo. Solo cambian números que antes no cuadraban, más la regresión de arriba.
- `app/sw.js` sigue en v7.50. El arreglador dice que lo sube quien junte v7.51; lo anoto para no perderlo.

## (4) Casos borde (`adv2/sonda.py`, misma sonda contra antes y después)
- **Datos de ejemplo** (base, cards, small, house, tight, split, con aguinaldo 777,777): freeCash, startingDebt, el texto del aguinaldo, Progreso, la tarjeta de Hoy y el recibo dan **idénticos** antes y después. Con enteros no cambia nada.
- **`budget-save`:**
  - Pago a centavos debajo de los mínimos: Guardar sin tocar lo sube a los mínimos, igual que v7.50.
  - Muy debajo, escribiendo 50: mínimos + 50, igual.
  - Campo vacío o con «abc»: mínimos, igual.
  - Pago a centavos encima de los mínimos (mínimos + 0.4): sin tocar, o escribiendo 0, queda 187.4. En v7.50 quedaba 187. No se nota: todo muestra $187.
- **El otro teléfono** (cambio con la hoja abierta, más `render(true)`):
  - Si el otro sube el pago, Guardar sin tocar ya no lo pisa: 687 contra 247 en v7.50. Es una mejora (syn-06).
  - Si el otro agrega una deuda que sube los mínimos, queda mínimos nuevos + lo de más del campo, igual que v7.50.
- **Sin deudas:** Guardar sin tocar deja 120.6. En v7.50 quedaba 121. No se nota.
- **Recargar:** la hoja no se reabre sola, igual que antes. Al abrirla otra vez y guardar sin tocar, el pago queda igual (435,500.4).
- **320 px de noche:** el recibo, Tu plata y Progreso no tienen desborde horizontal (`scrollWidth` 320, igual que antes).

### Observación que no bloquea: Armá tu plan, paso 3, contra Hoy
`wizFundPreview` (línea 1641) sigue restando sin redondear. Con **una** parte con centavos, el paso 3 y Hoy siempre coinciden (lo verifiqué con la cuenta). Con **dos** partes de 50 centavos ya no. Por ejemplo, en $: lo básico $500.50, lo de más $0.50, ahorro $449.
- v7.50: el paso 3 dice «Te quedan $0», Hoy dice «$0» y el recibo dice «Te quedan $0», pero sus filas suman −$1. Ese es el hallazgo R1-03.
- Con el parche: el paso 3 dice «Te quedan $0», pero Hoy y el recibo dicen «No alcanza por $1». El recibo cuadra.

Es un intercambio: el descuadre se pasa del recibo a la vista previa del paso 3, y hacen falta dos montos de 50 centavos. No lo cuento como razón de rechazo. Si se quiere cerrar, `wizFundPreview` tendría que redondear las mismas partes. Eso mueve el «máximo» que sugiere el paso 3, así que conviene que lo decida quien junte v7.51.

## Archivos
- Parche (el del arreglador, sin cambios): `adversario-2.diff`.
- Arreglo sugerido: `adversario-2-sugerencia.diff`.
- Sonda y resultados: `adv2/sonda.py`, `adv2/sonda-antes.json`, `adv2/sonda-despues.json`, `adv2/sonda-fix-P1.json`, `adv2/nueva-fix.json`.
- Salidas de las pruebas: `adv2/*.out`; casos contra v7.50: `adv2/antes-r1.out` … `antes-r5.out`.

## Skills
- Usé `code-review` (nivel medio) sobre el diff. No encontró bugs. Vio la división de `paid` sin redondear entre `start` redondeado, pero la descartó porque «solo se corre una fracción». La sonda muestra que con totales chicos sí se ve («101 %», «99 %»). También avisó del caché de `sw.js`.
- No aplicaban `artifact-design` ni `dataviz`: el informe es un archivo para el orquestador, sin página ni gráfico.

## Cómo llegué aquí
- **Qué supuse:** que la ronda 2 cerraba bien lo de la ronda 1. Lo comprobé, y está bien. Entonces busqué en lo que nadie había mirado: quién más usa cada número que cambió. `startingDebt` se usa en una sola línea, y esa misma línea calcula el porcentaje con `paid` sin redondear.
- **Qué pesé más:** que el fallo se reprodujera con la interfaz real y que v7.50 no lo tuviera. Lo tiene solo el parche. Por eso rechazo, aunque el caso sea raro (deudas en $ que suman menos de unos $100).
- **Dudas:** no sé cuántas personas de la beta tienen deudas en dólares tan chicas; puede que nadie. Si el orquestador considera que eso no merece otra ronda, el parche es aceptable con la sugerencia como seguimiento. Pero son cuatro caracteres, y sin ellos hay un «101 %» posible.
- **Sesgos:** como adversario busco romper, así que puedo inflar un caso borde. Para compensar, corrí la misma sonda contra v7.50 y solo cuento como regresión lo que cambia de antes a después. El caso del paso 3 lo dejé como observación porque v7.50 también descuadraba ahí (en el recibo). `code-review` pensó distinto sobre el porcentaje; le di más peso a la medición que al razonamiento.
