# V750-8 · arreglo (v7.51)

Hallazgo: H1 de `verificacion-v750/respaldo-y-fusion.md`. Desde v7.50, `okShared` rechaza datos que la app misma guardó:
- pagos con `total`, `interest` o `ins` en null;
- salario 0.

Con eso, el teléfono queda en «No se pudo respaldar», la clave de rescate falla y el archivo no se restaura.
Base: `claude/dreamy-faraday-wt46rh` en 9666926. El worktree venía de un commit viejo (v7.16); lo puse en esa punta antes de empezar.
Parche: `parche.diff`. `git apply --cached --check` contra la punta: aplica limpio.

## Qué cambia (sin texto nuevo ni diseño)
`app/index.html`. Antes de cada edición revisé que el texto apareciera una sola vez.
- **Función nueva `cleanPays(o)`**, justo antes de `okShared`. Pasa a 0 `total`, `interest` e `ins` de cada pago cuando son null o no son finitos. No toca lo que falta, lo negativo ni los textos.
- **Dónde se llama:**
  - `load()`;
  - `restoreFromFile`, antes de `okFile`;
  - `syncNow`, sobre lo que llega y antes de `okShared`;
  - `syncJoin`, antes de `okShared`.
- **`okShared`:** el salario vuelve a `ps(o,['salary'])` (0 o más), como en v7.49 y en el plan a3. Las horas siguen pidiendo > 0.
- **Lo que no cambié:** la regla de pagos de `okShared` sigue estricta. Lo null se limpia antes de revisar.
- **La copia común (`sy.base`) no se limpia, a propósito:**
  - `mergeList` hace ganar lo borrado sin mirar el contenido;
  - null → 0 es igual en todos los teléfonos.
  - Así no salen choques. Además, la primera vuelta vuelve a subir el plan limpio y el servidor queda sano.

`pruebas/campostest.py` a3:
- `salario_0` e `interes_null` salen de «malos»;
- entran en «buenos» como `salario_0` e `interes_null_limpio`, pasando por `cleanPays`, igual que la app;
- en «malos» entra `interes_negativo`, para que a3 siga revisando el rango de los pagos.

Spec, nota v7.50: una línea nueva después de a14, «Corrección de a3 en v7.51». No reescribí a3.

## Prueba nueva: `pruebas/v751/v750-8.py`
- APP y CHROME salen del entorno.
- Usa assert, reloj fijo (2026-09-30 10:00) e imprime JSON aunque falle.
- Levanta `servidor/local.mjs` en un puerto al azar entre 20000 y 59999 y lo apaga al final.
- `SOLO=abrir|archivo|clave|telefonos|rango` corre un caso.

| caso | v7.50 (HEAD, sin parche) | con parche |
|---|---|---|
| abrir: pagos viejos guardados; las 4 pestañas y 2 hojas antes y después de recargar | falla: siguen en null | pasa: quedan en 0 y el texto en pantalla es idéntico (6 de 6), sin «null» en el CSV |
| archivo: pagos con null y salario 0 | falla: «Ese archivo no es un respaldo de Homecoming.» | pasa: «Respaldo restaurado.» |
| clave: teléfono nuevo con la clave de rescate | falla: «No encontramos datos con esa clave…» | pasa: entra, con los pagos en 0 y con salario 0 |
| telefonos: C sube pagos con null, A deshace uno, pago y gasto del año | falla: A da `err` ×3 y «No se pudo respaldar» | pasa: 6 vueltas sin error, iguales, sin null, los dos «Respaldado hace un momento.» |
| rango: negativos, textos, horas 0, moneda «9» | falla en `pagos_null` y `salario_0` | pasa: lo malo sigue afuera (un archivo con pago −5 da el aviso y no cambia nada) |

Con el parche: `errores_consola: []`. Hay 3 `GET /v/… 404`, que son el primer GET de cada activación (esperado).
Para correrla «sin el parche» guardé mi `index.html` aparte y puse el de HEAD. Es lo mismo que `git stash`, pero sin tocar la pila de stash, que comparten otras sesiones. Después lo devolví y el sha256 queda igual.

## Reproducción y censo
- **`fusion.py` del verificador** (copia apuntando a este worktree): c6_, c6b y c7.
  - Sin parche: lo mismo que dice el informe.
  - Con parche:
    - c6_: 0 «err», C recibe el pago de A, A recibe el gasto de C, D entra con la clave, `okFile` true;
    - c6b: iguales;
    - c7: B se une y C recibe el pago.
  - Archivos: `repro-sin-parche.json` y `repro-con-parche.json`.
- **Censo de 2549 estados** (`censo_wt.py`), corrido como la app (`cleanPays` y después revisar):
  - v7.49 rechaza 0;
  - v7.50 rechazaba 159;
  - con el parche se rechazan 0;
  - la limpieza toca justo esos 159.

## Pruebas existentes con el parche (leí cada valor)
- **campostest:** sale con 0 y `errores_consola: []`. Hay 11 false, todos esperados:
  - 6 `okShared` de «malos» (rechazados);
  - 4 `malo` de a5;
  - `a11.dice_ya_anotaste`.
  - `a3_buenos`: los 10 en [true, true].
- **invariantes:** los 8 en true; i18n 779 = 779; deshacer ok; `errors: []`.
- **mathcheck:** 240 escenarios con 0 diferencias, 400 nuevos sin diferencias, `split_sum_bad 0`.
- **synctest** (copia con puerto al azar): 39 valores en true, `server_unit_detail: []` y `errors: []`.
- **seguridadtest** (copia con puerto al azar):
  - los 6 false de siempre (ataques rechazados: `1_cur_joined`, `5_clave_joined` y 4 de `13_validador`);
  - todos los `*_hits` vacíos;
  - `errores_de_pagina: []`.
- **syncfix** (copia con puertos al azar): 16 casos, 0 false, `errores: []`.
- **journey:** 0 false, `errors: []`.
- **Reglas:** `(?<` da 0. Sin cambios en I18N. Sin texto visible nuevo.

## Para quien junte v7.51
- **Choca con V750-2.** Los dos cambian lo mismo: la línea del salario en `okShared` y campostest a3. Quedarse con una de las dos. Mi campostest ya incluye `salario_0` en «buenos».
- **Choca con V750-6.** Los dos tocan las mismas cuatro líneas: `load`, `restoreFromFile`, `syncNow` y `syncJoin`. Hay que componer a mano:
  - `cleanPays` va antes de `okShared` y `okFile`;
  - `normPlan` va después.
  - Ejemplo: `S=normPlan(cleanPays(JSON.parse(r)))`.
- **Se apila limpio** sobre V750-1, V750-3, V750-4 y V750-5.
- **No subí el caché** de `app/sw.js` ni agregué la prueba a CLAUDE.md. Igual que en los otros arreglos, eso lo hace quien junte v7.51 (regla 3).

## Lo que espera decisión
- **Wilmer: limpiar en vez de rechazar** deshace la parte de PLAN a3 que decía rechazar los pagos con null. La línea nueva del spec lo dice. El plan a3 se contradecía con el salario: la línea 67 dice `salary>=0` y la prueba de la línea 73 pide rechazar `salary:0`.
- **Lo único que cambia hacia afuera** es el CSV de esos pagos viejos: dice «0» donde antes decía «null». En pantalla no cambia nada (verificado).
- **El texto engañoso al unirse** (B2 de v7.45) sigue esperando decisión. Ahora sale en menos casos.
- **Aparte, viene de antes:** con salario 0, la columna de horas del CSV dice «Infinity». Pasa en v7.49, en v7.50 y con el parche (`csv_salario0.py`); lo encontró el code-review. Arreglarlo es decidir qué se imprime (en pantalla se usa «—»), así que no lo toqué.

## Skills
- **Usé `code-review`** (nivel medio) sobre el diff. Dio dos cosas:
  - el caché sin subir: es a propósito, ver arriba;
  - el CSV con salario 0: es de antes, ver arriba.
- **No aplicaban:**
  - `artifact-design` y Docs: no hay página, y el informe va en el archivo que pidió la tarea;
  - `dataviz`: no hay gráfico;
  - los de Office.

## Cómo llegué aquí
- **Qué supuse:**
  - Que «quien coordina» ya eligió limpiar, porque la tarea pide ese arreglo. Igual lo dejo marcado para Wilmer.
  - Que un pago con null siempre viene de un monto absurdo viejo. Por eso 0 es lo mismo que ya se veía.
- **Qué pesé más:**
  - El censo y los casos reales del verificador, por encima de mi lectura del código.
  - Que la pantalla no cambie. Lo medí con el texto antes y después de recargar.
- **Dónde tengo dudas:**
  - No corrí los 68 estados de git uno por uno en teléfonos reales, solo el censo.
  - No probé tres teléfonos con versiones mezcladas, más allá de c6 y c7.
  - Simulé el «teléfono viejo» de la prueba nueva poniendo los pagos en memoria. La prueba tiene que vivir en el repo y no puede depender de copias de v7.49 en el scratchpad. El arnés del verificador sí usó v7.23 y v7.49 de verdad.
- **Sesgos:** el informe del verificador ya traía el arreglo sugerido, y lo seguí casi igual. Me aparté solo en no limpiar la copia común, y lo expliqué arriba.
