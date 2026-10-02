# R4-01 · Adversario 1 · «Deshacer» del ahorro con la pregunta abierta

**Veredicto: APROBADO.** El parche hace lo que dice, no rompe nada alrededor y cumple las reglas.

## Qué se aplicó
- Worktree: `/home/user/Homecoming/.claude/worktrees/wf_781f4aea-675-35`. Venía parado en `f4146a1` (base vieja): lo moví a `claude/dreamy-faraday-wt46rh` (`7e2ce8c`) y ahí `git apply --check` y `git apply` pasaron limpios.
- Cambia una sola línea de `app/index.html` (2083, `case 'fund-undo'`) y agrega `pruebas/v751/r4-01.py`. No toca I18N, CSS, `sw.js` ni `simulate`.

## 1 · ¿Arregla el hallazgo? Sí, reproducido
`pruebas/v751/r4-01.py` (dos teléfonos con `servidor/local.mjs`, puerto al azar, reloj fijo):
- **Con v7.50 (sin el parche):** falla en la línea 111. A deshace sus 100.000 con la pregunta abierta mientras B agregó 70.000: en los dos teléfonos el log queda `[60000, 60000, −35000, 60000]`, saldo 1.870.000 y «Lo que ya tenías» sube de 1.655.000 a 1.725.000. Es decir: los 70.000 de B desaparecen del historial y se disfrazan de saldo inicial. En el caso 4 (B ya lo había deshecho) v7.50 descuenta dos veces: saldo 1.750.000 y log `[60000, 60000, −35000]`.
- **Con el parche:** pasa. `deshecho` A = B = `{saldo 1870000, log [60000,60000,−35000,60000,70000], ya_tenias 1655000}`, `mismo_plan` true; la hoja tras confirmar muestra los 70.000; `control` (sin nadie en medio) sigue quitando el último; `ya_no_estaba` no descuenta dos veces (saldo 1.800.000, log original). `errores: []`.

## 2 · Pruebas existentes de la zona (con el parche), valores leídos
| Script | Resultado |
|---|---|
| synctest.py | 40 banderas todas `true`, `errors: []` |
| v725test.py | `fund_undo`, `fund_log_adds_up`, `fund_logged`, `rev_undo_keeps_stickers`, `rev2_undo_gave`, `rev2_gave_undone`: `true`; sin tracebacks |
| campostest.py | `deshacer: 620000` y `deshacer: ["ess"]` como antes; los `okShared: false` son rechazos esperados de datos malos |
| achtest.py | `errors_rm/390/360/320: []`, `layout: []` |
| invariantes.py | i1–i8 `true`, `i18n es 779 / en 779 ok`, `errors: []` |
| mathcheck.py | 240 escenarios, 0 mismatches; 400 nuevos, `{}`; `split_sum_bad 0` |
| syncfix.py | `errores: []` |
| seguridadtest.py | los `false` son «no se conectó / no se aplicó» (esperados); sin tracebacks |

## 3 · Reglas
- `grep -c '(?<' app/*.html` → 0 en los cuatro.
- Edición única: `case 'fund-undo'` aparece una vez.
- I18N: el diff no toca el diccionario (779/779 antes y después). Ningún texto visible nuevo o cambiado; la pregunta sigue diciendo «¿Deshacer +₡60,000? El ahorro vuelve a como estaba.»
- `esc()`: la línea no mete texto de usuario en HTML.
- Matemática: no se toca; mathcheck pasa.

## 4 · Casos borde propios (`adv1/bordes.py`, sin errores de consola)
- Datos de ejemplo: deshacer quita f4 (60.000), «ya tenías» no cambia (1.655.000).
- Último movimiento **sin id** (como vendría de un archivo restaurado): se quita por identidad, bien.
- Recargar con la pregunta abierta: nada cambia, la pregunta no vuelve, no saca de la app.
- Sin deudas: deshacer funciona igual.
- Log vacío: el botón no está.
- Noche a 320 px, movimiento que dio el sticker `fund0`: el sticker se va con el movimiento, hoja abierta y sin desborde.
- Otro teléfono: cubierto por la prueba nueva (depósito en medio y el mismo movimiento deshecho en B).

## Nota, no bloquea
Si el movimiento elegido **no tiene id** y mientras la pregunta está abierta el log se reemplaza por copias (una fusión), el parche no encuentra el movimiento y no hace nada (probado: saldo y log intactos). Solo pasa con entradas sin id, que la app nunca crea (`id:uid()` desde 3d59d80); solo entrarían por un archivo restaurado, y con ellas la fusión por listas ya está rota desde antes (`mergeList` exige id). v7.50 en ese caso borraba el último de la copia vieja, peor. No es regresión.

Lo que falta lo pone la versión, no el parche: subir el caché en `app/sw.js` y agregar `pruebas/v751/r4-01.py` a la lista de CLAUDE.md.

## Cómo llegué aquí
- Supuse que la base correcta es `claude/dreamy-faraday-wt46rh`, como dice la tarea; el worktree venía en otro commit y lo moví antes de aplicar. Si el orquestador esperaba la base vieja, el parche no aplica ahí (`patch failed: app/index.html:2080`).
- Pesé más la reproducción con y sin parche que la lectura del código: los números dicen lo mismo que el hallazgo.
- Duda: el caso «sin id + fusión» lo califiqué de nota porque la app no genera esos datos; si Wilmer quiere blindarlo, sería dar id al restaurar, otro parche.
- Sesgo posible: la prueba nueva la escribió el arreglador; por eso agregué `bordes.py` propio y leí los valores de 8 scripts existentes en vez de fiarme de los códigos de salida.
