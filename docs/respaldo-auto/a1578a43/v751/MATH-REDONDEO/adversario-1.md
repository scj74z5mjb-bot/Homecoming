# Adversario 1 · MATH-REDONDEO · RECHAZADO

## Veredicto
Rechazado por una regresión en la parte (4), `budget-save`. Las partes (1), (2) y (3) están bien.

## Cómo se aplicó
- El worktree traía cambios de otro parche (EN-01-T4: `app/index.html` y `pruebas/v751/en-01-t4.py`). Los guardé en `adv1-restos/restos-worktree.diff` y `adv1-restos/en-01-t4.py`. Después dejé el worktree limpio.
- `git apply --check` dio OK y `git apply` aplicó limpio sobre la rama (HEAD 9666926 en este worktree).

## (1) ¿Arregla lo que dice el hallazgo?
Sí. Corrí `pruebas/v751/math-redondeo.py` contra la versión anterior (`adv1-restos/index-antes.html`), un caso a la vez:
- r1: falla antes. «No alcanza por ₡8,708», y las filas suman ₡8,707.
- r2: falla antes. Con aguinaldo ₡1,450,000: 600,002 + 594,999 + 255,000 = 1,450,001.
- r3: falla antes. `startingDebt()` = 5441.499999999999, «$85 pagados de $5,441» con Deudas en $5,357.
- r4: falla antes. Guardar sin tocar pasa 299.5 a 300.

Con el parche pasan los 4 y no hay errores de consola (`adv1-restos/nueva-despues.json`).

## La regresión: (4) `budget-save` con `edited('bAmt')`
Hay un caso en que el pago al mes queda por debajo de los mínimos. Ahí el campo de la hoja muestra `Math.max(0, round(budget − mins))`, o sea **0**. Antes, «Guardar» ponía `budget = mins()`. Con el parche, «Guardar» no hace nada. Y escribir «0» tampoco: el valor queda igual a `defaultValue`, entonces `edited()` da false. La única salida es escribir 1 o más.

Lo reproduje entero con la interfaz (`adv1-restos/real.py`, datos de ejemplo `base`, es-CR, reloj fijo):
1. «Ya pagué» la Tarjeta BAC completa (₡620,000). Los mínimos bajan de ₡435,500 a ₡380,000.
2. «Cambiar mi pago»: escribo 0 y Guardar. El pago queda en ₡380,000.
3. Progreso, «Deshacer» el pago. Los mínimos vuelven a ₡435,500 y el pago sigue en ₡380,000.
4. Deudas avisa: «Pagás ₡380,000 al mes, pero los mínimos suman ₡435,500. Faltan ₡55,500 para cubrirlos. Tocá «Cambiar mi pago»…».
5. Abro la hoja. Dice «Además de los mínimos: 0» y «En total: ₡380,000 al mes».

| | Antes (v7.50) | Con el parche |
|---|---|---|
| Guardar sin tocar | ₡435,500 (cubre los mínimos) | ₡380,000 (sigue sin cubrirlos) |
| Escribir 0 y Guardar | ₡435,500 | ₡380,000 |

La app le dice a la persona «Tocá Cambiar mi pago». La persona entra, ve 0 de más, que es justo lo que quiere, toca Guardar, y el aviso sigue ahí. Con el parche, la hoja no deja dejar el pago en los mínimos exactos. A ese estado también se llega por la fusión con el otro teléfono, sin usar Deshacer.

La misma prueba aislada (`adv1-restos/bajo.py`, `S.budget = mins() − 5000`) da lo mismo: antes 435,500 y con el parche 430,500.

### Arreglo sugerido (sin texto nuevo, lo probé)
```js
case 'budget-save':if(edited('bAmt')||S.budget<mins())S.budget=mins()+Math.max(0,num('bAmt')); ...
```
En `adv1-restos/index-fix.html`, `real.py` da 435,500 en los dos casos. `math-redondeo.py` pasa sus 4 casos; los únicos errores son `ERR_FILE_NOT_FOUND` de `stk/`, porque la copia está fuera de `app/`. Con este cambio, Guardar sin tocar con 299.5 ≥ mins sigue sin redondear. Hay que sumarle a la prueba un caso r5 con el recorrido de arriba.

## (2) Lo de alrededor
Revisé cada valor, no solo el código de salida:
- `invariantes.py`: los 8 invariantes en true, i18n es 779 y en 779 ok, sin fugas, `errors: []`.
- `mathcheck.py`: 240 escenarios con 0 diferencias, 400 nuevos sin diferencias, `split_sum_bad 0`, `errors: []`.
- `v725test.py` y `v734test.py`: 0 valores false y todas las listas de errores vacías.
- `campostest.py` (usa assert): sale con código 0 y `errores_consola: []`. Tiene 12 false: 7 `okShared` y 4 `malo` (rechazos esperados) más `dice_ya_anotaste`. Son los mismos 12 que en la corrida del arreglador.
- Parche guardado (sin cambios míos, solo el del arreglador) en `adversario-1.diff`.

## (3) Reglas
- `grep -c '(?<'` da 0 en `app/index.html` y en `app/presupuesto.html`.
- El I18N no cambia: los trozos del diff están en las líneas 1181 y siguientes, fuera del diccionario. No hay claves nuevas. La paridad es 779/779.
- `esc(tg.name)` sigue en la línea del aguinaldo.
- Ediciones únicas: `case 'budget-save':` y `edited('bAmt')` aparecen 1 vez cada uno.
- Cambio visible: solo números que antes sumaban mal; es la intención del hallazgo. No hay diseño nuevo.

## (4) Casos borde de (1)–(3)
- `freeCash` ahora es entero. `weekAmount` y «No alcanza» usan el mismo número que el recibo, como espera r1.
- Aguinaldo con `tg.balance` < 0,5: toDebt da 0, igual que lo que se veía antes. Con `ag` < 0,5 todo da 0 y la suma cuadra.
- `startingDebt` solo se usa en Progreso (línea 1422). Pasa r3 con cuatro combinaciones en $.
- No lo probé a 320 px ni de noche: el parche no toca CSS ni marcado.

## Cómo llegué aquí
- Supuse que `edited()` tapaba un caso donde el campo muestra un valor «arreglado» (con clamp) distinto al guardado. Busqué cuándo `budget < mins` y encontré un camino real por la interfaz: pagar todo, bajar el pago, deshacer.
- Le di más peso a la regresión que al arreglo cosmético de 299.5→300, porque deja a la persona sin poder cubrir los mínimos desde la hoja que la app misma le indica.
- Duda: no medí cuántas personas llegarían ahí. Podría ser un caso raro, pero lo empeora algo que antes funcionaba.
- Sesgo posible: como adversario busqué romperlo. Por eso lo comparé lado a lado con v7.50 y no me quedé con la sospecha.
