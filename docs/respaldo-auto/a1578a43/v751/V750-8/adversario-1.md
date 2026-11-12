# V750-8 · adversario 1

**Veredicto: aprobado.** No encontré nada que el parche rompa. Encontré tres cosas que no bloquean; van abajo.

Base: `claude/dreamy-faraday-wt46rh` en 9666926. Mi worktree venía de un commit viejo (f4146a1) y lo puse en esa punta antes de empezar.
- `git apply --check` y `git apply`: limpios.
- No cambié nada. Mi parche (`adversario-1.patch`) es idéntico byte por byte a `parche.diff`.

## 1 · ¿Arregla el hallazgo H1?

Sí. Lo probé de tres formas.

**El arnés del verificador**, no el del arreglador. Copié `verificacion-v750/rf/fusion.py`, cambié solo su v7.50 por la parcheada y corrí `c6_`, `c6b` y `c7` (`adv1/rf/out_c6c7.json`):
- `c6_`: 0 `err`. C recibe el pago de A y A recibe el gasto de C. Los dos dicen «Respaldado hace un momento.». D entra con la clave y `okFile` da true.
- `c6b`: 0 `err` e `iguales: true`.
- `c7`: B entra con la clave, C recibe el pago y `okFile` da true.

**La prueba nueva sin el parche.** La corrí contra la `index.html` de HEAD (copia en `adv1/v750/`). Falla en los 5 casos, con los síntomas del hallazgo:
- abrir: los pagos siguen en null;
- archivo: «Ese archivo no es un respaldo de Homecoming.»;
- clave: «No encontramos datos con esa clave. Revisala letra por letra.»;
- teléfonos: `err` ×3, «No se pudo respaldar»;
- rango: `pagos_null` y `salario_0` se rechazan.

Con el parche pasan los 5 y `errores_consola: []`.

**Mi propio censo** (`adv1/rf/censo_adv.py`). Usa los 2549 estados del censo de v7.45, revisados como la app: limpiar y después revisar.

| | rechaza |
|---|---|
| v7.49 | 0 |
| v7.50 | 159 |
| con el parche | 0 |

- Ningún estado queda más estricto ni más laxo que en v7.49.
- `cleanPays` cambió solo null → 0: `total` en 159 estados e `interest` en 144. No tocó nada más del estado (0 casos) y aplicarlo dos veces da lo mismo (0 casos distintos).

## 2 · ¿Rompe algo alrededor?

Corrí 9 pruebas sobre el worktree parcheado. Las que levantan servidor las corrí en una copia de `pruebas/` con puertos al azar (los fijos chocan con otros agentes). Leí cada valor.

| prueba | resultado |
|---|---|
| campostest | sale con 0 y `errores_consola: []`. `a3_buenos`: los 10 en [true, true], incluidos `salario_0` e `interes_null_limpio`. Los `false` son los esperados: 6 `okShared` de «malos» con `igual: true`, 4 `malo` de a5 y `a11.dice_ya_anotaste`. |
| invariantes | los 8 en true; i18n 779 = 779; deshacer ok; `errors: []` |
| mathcheck | 240 escenarios con 0 diferencias; 400 nuevos sin diferencias; `split_sum_bad: 0` |
| journey | 0 `false`, `errors: []` |
| synctest | 39 valores en true; `server_unit_detail: []`, `errors: []` |
| seguridadtest | idéntico a HEAD (lo corrí también sin el parche como control): solo cambia el código al azar. Los 6 `false` son ataques rechazados. |
| syncfix | 16 casos, 0 `false`, `errores: []` |
| v725test | código 0, sin `false`, todos los `errors_*` vacíos |
| v734test | código 0, sin `false`, todos los `errors_*` vacíos |

Además, `cleanPays` con 16 formas raras de JSON (`adv1/cp_fuzz.js`):
- no lanza nunca: si lanzara dentro de `load()`, el `catch` mandaría a la bienvenida;
- no contamina prototipos;
- deja lo negativo, los textos y los objetos para que `okShared` los rechace.

## 3 · Reglas

- **Regla 5:** `grep -c '(?<'` da 0 en `app/index.html` y en `app/presupuesto.html`.
- **Regla 7 (I18N):** sin cambios. Todos los cambios están después de la línea 1087, e invariantes da 779 = 779.
- **Regla 6 (`esc()`):** el parche no pone nada nuevo en HTML.
- **Regla 4:** los 6 textos reemplazados aparecían una sola vez en HEAD (`grep -F -c` = 1 cada uno). `cleanPays` no existía (0).
- **Texto visible:** ninguno nuevo ni cambiado.
- **Regla 10:** mathcheck pasa.
- **Regla 1:** el spec trae su línea en la nota v7.50 y dice que espera el visto bueno de Wilmer.

## 4 · Casos borde

**Pantallas** (`adv1/bordes.py`). Abrí la misma localStorage con pagos viejos en null en v7.50 y en la parcheada. Comparé las 4 pestañas y hasta 11 hojas: deuda por deuda, «Debés en total», «Hasta que te paguen», ¿Y si…?, Ajustes, ahorro y presupuesto. Combinaciones: 4 estados (con deudas, sin deudas con pagos de deudas quitadas, datos de ejemplo, salario 0), día y noche, 320 y 390 px.
- **Texto:** idéntico en las 16 combinaciones.
- **HTML:** distinto solo en Progreso, en 2 de 16. Es la animación (nivel del tarrito y carretes): `progreso_html.py` muestra la misma diferencia entre v7.50 y v7.50.
- **Sin rarezas:** ni «NaN», «Infinity», «undefined» ni «null», y 0 errores de consola.
- **El CSV** pasa de «null» a «0» en esos pagos viejos. Es lo único que cambia hacia afuera, y el arreglador ya lo avisó.

**Recargar:** cubierto por el caso «abrir» de la prueba nueva y por journey.

**El otro teléfono, con versiones mezcladas.** Casos `c15` y `c16`, agregados a mi copia de `fusion.py`: uno pasa a la parcheada y el otro se queda en v7.50, en los dos sentidos.
- 0 `err` en todas las vueltas.
- Los dos quedan iguales y sin null.
- Llegan el pago de A y el gasto de C.
- Deshacer funciona.
- Un teléfono nuevo con el parche entra con la clave.

## Lo que encontré (no bloquea)

1. **Con versiones mezcladas, el servidor puede quedar con null un rato.**
   - **Evidencia:** `c15` y `c17` (`adv1/rf/out_mezcla.json` y `out_orden.json`). A tiene el parche y C sigue en v7.50.
     - Después de actualizar, el servidor queda en la versión 4 con null (lo descifré sin limpiar).
     - Un teléfono que **sigue en v7.50** no entra con la clave: «No encontramos datos con esa clave…».
     - Cuando A anota un pago, el servidor pasa a la versión 6 limpio y ese teléfono sí entra.
   - **Causa:**
     - C (v7.50) sube su plan con null;
     - A limpia `R` en el mismo objeto (`okShared(cleanPays(R))`) antes de `SJ(M)!==SJ(R)`;
     - así A no ve diferencia y no vuelve a subir.
   - **Por qué no bloquea:**
     - sin el parche tampoco entraba nadie y A quedaba trabado para siempre;
     - con el parche, todo teléfono v7.51 entra y respalda bien;
     - un teléfono nuevo baja la última versión.
   - **Corrige el informe del arreglador.** La frase «la primera vuelta vuelve a subir el plan limpio y el servidor queda sano» vale solo si la copia común del teléfono con el parche trae null y nadie subió antes.
2. **De antes, no del parche:** el pago viejo de 1e308 deja la página de 3093 px de ancho, en v7.50 igual que con el parche (`adv1/desborde.py`).
   - Con el parche, ese pago vuelve a viajar al otro teléfono, como en v7.49.
   - Arreglarlo cambia un número visible, así que lo decide Wilmer.
3. **Caché:** `app/sw.js` sigue en `homecoming-v7.50` (regla 3). Lo marcó `code-review`. El arreglador lo dejó a propósito para quien junte v7.51; sin subirlo, los teléfonos siguen con v7.50 y trabados.

**Sigue esperando a Wilmer:** limpiar en vez de rechazar deshace la parte de PLAN a3 que decía rechazar. El spec ya lo dice.

## Skills

- **Usé `code-review`**, en nivel medio, sobre el diff aplicado. Solo marcó el caché (punto 3). Confirmó las cuatro entradas limpiadas y el manejo de la copia común. Lo que dejé fuera: `--fix` y `--comment`, porque no hay PR y la tarea es revisar.
- **No aplicaban:**
  - artifact-design, dataviz y Docs: el informe es un .md en una ruta fija para quien coordina;
  - los de Office;
  - los demás son de otras tareas.

## Archivos

Todo en `scratchpad/v751/V750-8/adv1/`:
- `nueva-con.out` y `nueva-sin-*.out|err`: la prueba nueva con y sin el parche;
- `rf/out_c6c7.json`, `rf/censo_adv.out`, `rf/out_mezcla.json` y `rf/out_orden.json`: hallazgo, censo y versiones mezcladas;
- `out-*.out`: las 9 pruebas; `head-seguridadtest.out`: el control;
- `bordes.py|out`, `progreso_html.py|out`, `desborde.py|out` y `cp_fuzz.js`: casos borde.

Ningún servidor quedó prendido: cada script apaga el suyo.

## Cómo llegué aquí

- **Qué supuse:**
  - Que el caché y la línea en CLAUDE.md los hace quien junte v7.51, como en los otros arreglos.
  - Que un teléfono que siga en v7.50 es raro, porque el service worker actualiza.
- **Qué pesé más:**
  - Correr el código de verdad: el arnés del verificador, un censo propio y la comparación de pantallas entre versiones. Pesó más que leer el diff.
  - Busqué lo que el arreglador no probó: versiones mezcladas, todas las hojas, noche y 320 px, y formas raras de JSON.
- **Dónde tengo dudas:**
  - Solo Chromium y `servidor/local.mjs`; no probé en iPhone ni en Netlify real.
  - En el punto 1 me equivoqué primero de hipótesis (creí que dependía del orden de las vueltas). La sonda del servidor mostró que pasa en los dos órdenes.
- **Sesgos:**
  - Como adversario busco romper. Por eso separé lo que es del parche de lo que viene de antes, con un control sin el parche en cada caso.
  - El diff es chico y bien comentado, y eso pudo bajarme la guardia. Lo compensé corriendo más casos que los del arreglador.
