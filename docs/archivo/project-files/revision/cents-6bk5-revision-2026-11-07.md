# cents() con 10^15 o más (spec 6bk.5) · Revisión xhigh, 7 nov 2026

**Pedido.** App, por la coordinación, 13:26Z: revisar el cambio a `cents()` antes de subir la v7.112 (proto/v7112 @ cd7bfb28). Comprobar que nada cambia bajo 10^15. Solo leí y corrí copias.

## Respuesta corta

- **El cambio está bien.** Por debajo de 10^15 no cambia nada. No lo saqué de una muestra: lo leí en el código, y la muestra lo confirma.
- Con 10^15 o más, `cents()` devuelve el número igual. V750-4 pasa de rojo a verde.
- Quedan dos cosas chicas, ninguna con montos reales (sección 3).

## 1. Bajo 10^15 no cambia nada

**Lo que dice el código.**

- Antes: `Math.round((Number(n)+Number.EPSILON)*100)/100`.
- Ahora: `n=Number(n)`; si `|n| ≥ 1e15`, devuelve `n`; si no, `Math.round((n+Number.EPSILON)*100)/100`.
- Con `|n| < 1e15`, es la misma expresión con el mismo `Number(n)`. Con NaN, la comparación da falso y sigue el camino de antes.
- Es el único cambio de la app entre 07da0b81 y cd7bfb28 (`git diff --stat`: 1 línea de `app/index.html`).

**Lo que medí.** Corrí las dos funciones en Node con 3,000,027 valores, comparando con `Object.is`:

- enteros, céntimos y medios céntimos, de 10^-6 a 10^15, con signo;
- NaN, ±Infinity, −0, null, undefined, textos y booleanos;
- los bordes junto a 10^15.

Hubo **0 diferencias**. Con 10^15 o más, la nueva devuelve el mismo número en 1,000,000 de 1,000,000. Con 1e21, antes daba 999999999999999900000 y ahora da 1e21.

## 2. Pruebas antes y después

Corrí cada prueba con la app de antes (07da0b81, que tiene el mismo `cents()` que la v7.111) y con la de ahora (cd7bfb28). Navegador: Chromium 1194.

| Prueba | Antes | Ahora |
|---|---|---|
| v751/v750-4 | **roja**: «Ya pagué» con mínimo 1e21 trae 999,999,999,999,999,900,000 | verde |
| mathcheck | verde | verde |
| invariantes | verde | verde |
| v751/v750-5 (22 dígitos) | verde | verde |
| campostest (saldo 1e25) | verde | verde |
| v770 `t70-r01` (1e15 entre los valores al azar) | verde | verde |
| qtest `q46` (salario 1e21) | verde | verde |

En las 6 que pasan con las dos apps, las claves en falso son las mismas antes y después.

## 3. Lo que queda (no bloquea)

**a) Entre ₡90,071,992,547,409.92 (2^53 ÷ 100) y 10^15, `cents()` todavía no devuelve exactos los enteros.**

- En ese tramo, multiplicar por 100 ya no da un número exacto.
- Probé 2,000,000 de enteros al azar. 378,352 volvieron corridos entre 0.06 y 0.1. Ejemplo: 798,161,846,792,418 da …417.9.
- Ninguno se corrió medio colón o más.
- Eso no cambia con este arreglo: ahí la función vieja y la nueva son la misma.
- Efecto, inferido: ruido en los céntimos. Al redondear hacia arriba, una fila puede pedir ₡1 más, nunca menos.
- La frase de 6bk.5 «a ese tamaño la computadora ya no guarda céntimos» es cierta desde unos 9×10^13, no desde 10^15.
- Bajar el umbral a 2^53 ÷ 100 lo cerraría. Es una regla de cálculo, así que la decide Wil. No lo recomiendo para la beta: ningún monto real llega a ₡90 billones.

**b) `app/presupuesto.html` tiene su propia copia de `cents()`, la vieja.**

- Con saldo = mínimo = 1e21, su `dueMin` da 999,999,999,999,999,900,000. Lo corrí en Node con el código copiado; no abrí la página.
- 6bk.5 no la nombra. Es el mismo caso absurdo.

## Archivos

En `/mnt/project-files/revision/cents-6bk5-revision-2026-11-07-guiones/`:

- `eq.js` y `eq.out`: la comparación en Node.
- `ctl.json` y `ctl.jsonl`: las 14 corridas.
- `v_v4.log` y `n_v4.log`: V750-4 antes y después.

Llamadas: modelo claude-opus-5-5, esfuerzo xhigh, sin subagentes. Empecé a las 13:26Z y terminé a las 13:33Z.

## Fuentes

- `app/index.html` y `app/presupuesto.html` de cd7bfb28 y de 07da0b81, más el spec 6bk.5 de 2259b20b (git). Son primarias.
- Mis corridas en Node y Playwright. Son primarias.
- La nota de la coordinación, que solo usé para saber qué pedía App.

## Cómo llegué aquí

Lo que más pesé es que, bajo 10^15, las dos funciones son la misma expresión. Eso lo prueba mejor que cualquier muestra. La muestra y las pruebas solo confirman que no hay otro cambio.

Lo del tramo entre 9×10^13 y 10^15 es una medida de la función, no de pantallas. Que «pide ₡1 más, nunca menos» lo inferí de cómo se redondea hacia arriba. No lo vi en la app.
