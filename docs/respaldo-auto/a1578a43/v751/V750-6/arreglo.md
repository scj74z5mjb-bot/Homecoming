# V750-6 · arreglo (rc-05, «a3 y a14 incompletos»)

Base: `claude/dreamy-faraday-wt46rh` en 9666926. El worktree `wf_781f4aea-675-80` venía de `main`; lo puse en esa rama antes de empezar. Parche: `parche.diff`. Aplica limpio sobre la rama y también encima de cada parche hermano (V750-1 a V750-5, uno por uno).

## Qué cambia (app/index.html, sin texto ni diseño nuevo)
Una función nueva, puesta después de `load()`:

```js
function normPlan(o){const f=(e,k,M)=>{if(e&&typeof e==='object'&&typeof e[k]==='number')e[k]=Math.min(M,Math.max(1,Math.round(e[k])||1));};
  if(o&&typeof o==='object'){f(o,'payday',31);(Array.isArray(o.debts)?o.debts:[]).forEach(d=>f(d,'due',31));(Array.isArray(o.yearly)?o.yearly:[]).forEach(y=>f(y,'month',12));}return o;}
```

- Usa la misma cuenta que ya hace la app al guardar en Ajustes (a14) y en «Cambiar» deuda: redondear y después acotar.
- Solo toca números. `null`, lo que falta o un texto quedan igual: eso es rc-06 (exigir `typeof==='number'` en `okShared`), otro ticket.

Dónde se llama:
1. `load()`: `S=normPlan(JSON.parse(r))`. Cubre lo que dejó guardado v7.49 (payday 15.5). No guarda; queda normalizado en el próximo `save`.
2. `restoreFromFile`: `S=normPlan(Object.assign(sample(),d))`.
3. `applyShared`: `normPlan(S)` al final.
4. `syncJoin`: `normPlan(R)` antes de aplicarlo. Así la copia común (`SY.base`) queda igual que `S`.
5. `syncNow`: `normPlan` sobre lo que llega (`R`) y sobre la copia común (`base`) al leerla.

**Me aparté de la sugerencia en el punto 5, y explico por qué.** La sugerencia nombraba load, restoreFromFile, applyShared y syncJoin. Si solo se normaliza `S`, la copia común queda cruda (15.5) y este teléfono en 16. `merge3` toma eso como un cambio de los dos lados y gana lo local. Resultado: un cambio que hace el otro teléfono en ese campo se pierde.

Lo probé con una variante que normaliza solo `S` (`variante.py`, `variante-conectar.out`). A, que traía su copia común de v7.50 (mes 13), le ganó al mes que puso el otro teléfono: los dos terminaron en mes 12 en vez de 3. Con el parche completo, los dos quedan en 3.

## Prueba nueva: `pruebas/v751/v750-6.py`
APP y CHROME salen del entorno. Usa assert, reloj fijo (2026-09-30 10:00, Costa Rica) e imprime JSON. `SOLO=archivo|otro|recargar|conectar|control` corre una parte.

Casos: mes 13, 0, 2,5 y −4; payday 15,5, 0 y 99; due 8,5, 0 y 1e9.

En cada caso revisa:
- el valor en `S` y en localStorage;
- la fila de Tu plata y la hoja del gasto del año: sin «undefined» y sin meses con decimales;
- que Hoy y el calendario den el mismo día de pago;
- el día de la deuda en el `.ics`.

Las partes:
- **archivo:** Restaurar un `.json` de verdad (input de archivo y «Sí»).
- **otro:** `okShared` + `applyShared`, como en pE3.
- **recargar:** localStorage con los valores de v7.49, después recargar. Incluye los tres juntos.
- **conectar:** servidor local en un puerto al azar.
  - A sube payday 15,5, due 8,5 y mes 13. B se conecta con el código.
  - «El teléfono viejo» sube cambios crudos directo a la bóveda: el día de pago 30 tiene que ganarle al 16 de B, y el mes 2,5 queda en 3. Después sube payday 0, que queda en 1.
  - A recarga. Los dos tienen que quedar iguales, sin seguir subiendo versiones (quedan en la 4) y sin error de respaldo.
- **control:** el ejemplo y los 6 escenarios quedan idénticos byte por byte al pasar por load, applyShared y archivo, y también al restaurar un archivo bueno de verdad.

**Sin el parche** (stash con etiqueta, solo de `app/index.html`):
- archivo, otro, recargar y conectar fallan; control pasa.
- Mensajes: «Marchamo undefined ₡210,000 ₡17,500 al mes», «Se paga en undefined: faltan 4 meses.». En conectar: Hoy 20261015 y calendario 20261016.
- Salidas en `sin-parche-*.out`.

**Con el parche** pasa todo, sin errores de consola (`con-parche.out`). Mes 13 → «Marchamo diciembre», mes 2,5 → «marzo… faltan 6 meses», payday 15,5 → Hoy y calendario el 16.

## Corpus
`normPlan` sacado tal cual del `index.html`, corrido sobre los estados de la verificación de v7.50 (`corpus.mjs`):
- `corpus-v749` (146), `corpus-v750` (146) y `corpus-viejas` (238, de v7.17 a v7.45).
- Cambian **0 de 530**.

## Pruebas existentes (leí cada valor)
- `mathcheck.py`: 240 + 400 escenarios, 0 diferencias, `split_sum_bad` 0.
- `campostest.py`:
  - a3_buenos todos true y a3_bueno_se_aplica true;
  - a3_malos con okShared false, que es lo esperado (se rechazan);
  - a14 [16, 16, true];
  - errores_consola [].
- `invariantes.py`: todo true, paridad 779/779, errors [].
- `seguridadtest.py`, con un puerto al azar (`puerto.py`, sin tocar el archivo):
  - 0 ejecuciones de HTML;
  - los false son los rechazos esperados (1_cur_joined, 5_clave_joined, 13_validador malos);
  - 9_bueno_vuelve_a_entrar true;
  - errores_de_pagina [].
- `synctest.py` (puerto al azar): las 38 claves en true, errors [].
- `syncfix.py` (puerto al azar): 98 valores, ningún false, sin errores.
- `journey.py`: ics_balanced true, ics_starts y reglas bien, errors [].
- `v734test.py`: ics_payday true, todas las listas de errores vacías.
- `v729test.py`, `v725test.py` y `hoytest.py`: ningún false, sin errores.

## Lo que no toqué
- **Caché de `sw.js`:** no lo subí. Ningún parche hermano lo sube; se sube una vez al juntar v7.51 (regla 3).
- **Spec:** no lo toqué. Es lo que ya pedía el plan a3 («payday, due y month se normalizan, no se rechazan»). Propuesta de línea para la nota v7.51: «a3 completo: el mes de un gasto del año, el día de pago y el día de cada deuda que llegan de un archivo, del otro teléfono o de una versión vieja se redondean y se acotan (1–12, 1–31), igual que al guardarlos en la app».
- **CLAUDE.md:** falta agregar `python v751/v750-6.py` a la lista de pruebas.
- **rc-06** (claves que faltan o `null` en mes, due y payday): sigue entrando, y con mes `null` todavía saldría «undefined». Es otro ticket: la regla `typeof==='number'` en `okShared`.
- **Lo que se ve con datos rotos:** quien tenga payday 15.5 guardado va a ver 16 en Hoy (antes 15) y en Ajustes. Es el redondeo que ya decidió a14, no un texto nuevo.
- El borrador guardado de Armá tu plan (`KEY+'.wiz'`) no se normaliza al cargar. Un `due` raro ahí entraría a `S` al terminar el plan y se corregiría al recargar. No lo vi pasar; lo dejo anotado.

## Skills
- **Usé `code-review`** (nivel bajo) sobre el diff: sin hallazgos. Aplica a medias, porque la revisión alta de v7.51 la corre el orquestador con todos los parches juntos.
- No aplicaban: los de artefactos, documentos y gráficos. Este informe es un archivo interno que pidió el flujo.

## Cómo llegué aquí
- **Supuse** que «normalizar» quiere decir la misma cuenta que ya hace la app al guardar (`Math.round` y después acotar), para que un valor llegue igual por cualquier camino.
- **Lo que más pesé** fue el respaldo entre dos teléfonos. Normalizar solo `S` habría dejado la copia común cruda, y `merge3` le habría dado la razón al teléfono equivocado. No lo supuse: lo vi fallar en la variante. Por eso agregué `normPlan` en `syncNow`, aunque la sugerencia no lo nombraba.
- **Dónde dudo:**
  - Al acotar, el mes 13 queda en diciembre y no en enero, como pedía «acotar» en el plan.
  - El servidor se queda con el valor crudo hasta que este teléfono suba otro cambio. Los teléfonos viejos lo siguen viendo así. No es un ciclo (las versiones se quedan quietas), pero tampoco «arregla» la bóveda.
- **Me equivoqué dos veces en la prueba, no en la app.** Comparé el día del calendario con «el próximo pago». El 30 de setiembre, con día 31, el calendario empieza hoy y Hoy muestra el 31 de octubre. Lo corregí comparando contra el pago de hoy cuando cae hoy, y el día de la deuda contra el largo del mes.
- **Sesgo posible:** después de encontrar el choque de `merge3`, pude haber agrandado el arreglo. Me quedé en normalizar los mismos tres campos en los mismos caminos por donde entran datos, nada más.
