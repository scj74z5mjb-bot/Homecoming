# cents() con isFinite (6bk.5, segunda vuelta) · Revisión xhigh, 9 nov 2026

**Pedido.** App, por la coordinación (19:13Z): revisar el cambio de `cents()` en proto/v7112 @ 9196ed69, el commit después de e6bcc72c. Hay que ver dos cosas: si el cambio es correcto y si rompe alguna cifra que la app muestra. Solo leí y corrí copias.

## Respuesta corta

- **El cambio es correcto y no rompe ninguna cifra.** La función nueva hace lo mismo que la v7.111 en vivo, con una sola excepción: entre 10^15 y el número más grande que se puede multiplicar por 100. Ahí hace lo de 6bk.5, que es lo que se buscaba.
- **Un error mío.** En mi revisión del 7 nov dije que la primera versión de 6bk.5 (cd7bfb28) «está bien». No corrí iniciotest `c6`, y esa versión dejaba guardar un saldo de 307 cifras. Probé montos enormes (1e21, 1e25, 22 cifras), pero no el borde donde ×100 desborda.

## 1. Lo que hace cada versión

Las tres versiones:

- **v7.111**: `Math.round((n+ε)*100)/100`.
- **cd7bfb28**: si |n| ≥ 10^15, devuelve n; si no, lo de la v7.111.
- **9196ed69**: si |n| ≥ 10^15 **y** n×100 es finito, devuelve n; si no, lo de la v7.111.

Qué da cada una, por tramo:

| Tramo | v7.111 | cd7bfb28 | 9196ed69 |
|---|---|---|---|
| \|n\| < 10^15, y NaN | redondeo al céntimo | igual | igual |
| 10^15 ≤ \|n\| ≤ 1.7976931348623156e306 | redondeo (pierde dígitos: 1e21 → 999,999,999,999,999,900,000) | n | n |
| \|n\| más grande (×100 desborda), ±Infinity | ±Infinity | **n (finito)** | ±Infinity |

**Por qué la condición es exacta.** La v7.111 daba Infinity justo cuando `(n+ε)*100` desborda. Con n tan grande, sumarle ε no cambia nada, así que es la misma condición que `isFinite(n*100)`.

**Lo que medí en Node.** Probé 3,000,027 valores con exponentes de −6 a 309, con signo, más los bordes. Los separé por tramo y comparé con `Object.is`:

- Bajo 10^15: 220,453 valores, **0** diferencias con la v7.111.
- En el medio: 2,761,787 valores, **0** diferencias con cd7bfb28.
- Donde ×100 desborda: 17,787 valores, **0** diferencias con la v7.111.

Comprobé el borde con búsqueda binaria:

- 1.7976931348623156e306 sigue siendo un número.
- 1.797693134862316e306 da Infinity en la v7.111 y en la nueva.
- 307 nueves dan Infinity en la v7.111 y en la nueva. En cd7bfb28 daban 1e307.

## 2. Pruebas

Corrí con Chromium 1194. «Antes» es e6bcc72c, que tiene el `cents()` de cd7bfb28. «Después» es 9196ed69. «v7.111» es el árbol de 9196ed69 con la app de beta-prueba.

| Prueba | v7.111 | antes | después |
|---|---|---|---|
| iniciotest `c6` (saldo de 307 cifras) | verde | **roja**: `precondicion_el_desborde_no_se_guarda`, `desborde_no_quita_la_de_la_bienvenida`, `sola_al_final` | verde |
| iniciotest completo | — | roja (solo `c6`) | verde |
| v751/v750-4 (mínimo 1e21) | **roja** | verde | verde |
| v750-5, mathcheck, invariantes, campostest, v770 `t70-r01`, qtest `q46` | — | verde | verde, con las mismas claves en falso |

En el pedido, App dijo que `c6` y V750-4 pasan. Lo comprobé y es cierto.

## 3. Lo que sigue igual (no bloquea)

Las dos cosas de la revisión del 7 nov siguen como estaban. El commit no toca estos lugares:

- Entre unos 9×10^13 y 10^15, `cents()` corre algunos enteros entre 0.06 y 0.1. Nunca medio colón.
- `app/presupuesto.html` sigue con el `cents()` de la v7.111.

## Archivos

En `/mnt/project-files/revision/cents-isfinite-revision-2026-11-09-guiones/`:

- `eq.js` y `eq.out`: la comparación en Node.
- `ctl.json`, `b.json` y `ctl.jsonl`: las corridas.
- Los registros de `c6` en las tres versiones.

Llamadas: modelo claude-opus-5-5, esfuerzo xhigh, sin subagentes. Empecé a las 19:14Z y terminé a las 19:29Z.

## Fuentes

- `app/index.html` de 9196ed69, de e6bcc72c y de la v7.111 (2a312312), y el spec 6bk.5 de 78729b01 (git). Son primarias.
- Mis corridas en Node y Playwright. Son primarias.
- La nota de la coordinación, que solo usé para saber qué pedía App.

## Cómo llegué aquí

Lo que más pesé fue la tabla por tramos. Si la nueva es igual a una versión ya revisada en cada tramo, solo hay que mirar los bordes. Los busqué con búsqueda binaria y con las pruebas.

No probé valores generados por la app en ese tramo: por ejemplo, la suma de dos saldos de 10^306. Por la tabla, darían lo mismo que en la v7.111 en vivo (inferido).

Mi error del 7 nov: confié en las pruebas de montos enormes que ya conocía y no busqué las que validan lo que se guarda.
