# V750-2 · adversario 1

**Veredicto: aprobado.** El parche arregla lo que dice el hallazgo, también arregla la pareja ya conectada (que nadie había corrido), y no rompe nada de lo que probé. No agrega texto visible ni cambia el diseño.

Parche revisado: `parche.diff`. Mi parche, `adversario-1.diff`, es idéntico byte por byte (`cmp`). No le cambié nada.

## Aplicar
- El worktree arrancó en f4146a1, que no es la rama objetivo. Lo puse en `claude/dreamy-faraday-wt46rh` (9666926) con `git reset --hard`, solo en la rama del worktree.
- `git apply --check` pasa y `git apply` pasa. Toca 4 archivos: `app/index.html` (1 línea, la 1922), el spec (1 línea), `campostest.py` y la prueba nueva.

## 1 · ¿Arregla el hallazgo? Sí
La lógica cambia justo lo que tiene que cambiar. Antes: `salary==null || (número finito && >0)`. Ahora: `p0` = `null || (número finito && >=0)`. Las horas siguen con `>0`.

Copia de v7.50 sin el parche, fuera del worktree (difiere solo en la línea 1922). Corrí la prueba nueva caso por caso:

| caso | sin parche | con parche |
|---|---|---|
| restaurar | `pregunta: False`, «Ese archivo no es un respaldo de Homecoming.», salario 700000 | «Respaldo restaurado.», salario 0, mismo plan |
| conectar | `conectado: False`, «Ese código no existe o ya venció. Pedí uno nuevo en el otro teléfono.» | conectado, sin error, mismo plan |
| rango | `salario_0: [False, False]` | `[True, True]`; salario −1 y horas 0 siguen en `[False, False]` |

**La pareja ya conectada (script `adv1/pareja.py`).** El hallazgo lo dejó «por lectura del código». La prueba del arreglador no lo demuestra sin parche, porque sin parche se cae antes, al conectar. Lo corrí así: A y C se conectan con salario normal, después A queda con salario 0 y sube un gasto del año.
- **Sin parche:** C queda en «No se pudo respaldar. Se intenta de nuevo solo.» No recibe el gasto de A, y A no recibe el de C. Encima A dice «Respaldado hace un momento.». O sea, la pareja queda trabada en silencio.
- **Con parche:** los dos quedan iguales, C con salario 0, cada gasto llega al otro teléfono y los dos dicen «Respaldado hace un momento.». `errores: []`.

## 2 · ¿Rompe algo alrededor? No (leí cada valor)
- `v751/v750-2.py` (prueba nueva): todo según lo esperado, `errores_consola: []`. El único 4xx es `GET /v/… 404`, que es la primera consulta a la bóveda al activar.
- `campostest.py`: sale con 0, pasan sus assert. `a3_buenos.salario_0: [true, true]`. `a3_bueno_se_aplica: true`. Los 6 malos siguen rechazados con `igual: true`. `errores_consola: []`.
- `invariantes.py`: los 8 en true, i18n 779 = 779, deshacer ok, `errors: []`.
- `mathcheck.py`: 240 escenarios con 0 diferencias, 400 nuevos sin diferencias, `split_sum_bad 0`.
- `synctest.py`, copia con puerto al azar: 41 valores en true, `errors: []`.
- `seguridadtest.py`, copia con puerto al azar: todos los `*_hits` vacíos, `13_validador_ok: true`, `errores_de_pagina: []`. Hay 6 false y los 6 son ataques que se rechazan, como antes: `1_cur_joined`, `5_clave_joined`, `tipo_con_html`, `id_constructor`, `id_tostring` y `moneda_html`.
- `syncfix.py`, copia con puerto al azar: 133 líneas, 0 false, `errores: []`.

Las copias con puerto al azar están en `adv1/`, porque las originales usan los puertos fijos 8793, 8870 y 8840.

## 3 · Reglas
- `grep -c '(?<'` da 0 en los 4 `app/*.html`.
- **Regla 4:** el texto viejo (`['salary','hours'].every(`) aparecía 1 vez. El nuevo `ps(o,['salary'])` aparece 1 vez.
- **I18N:** `JSON.stringify(I18N)` sale igual con y sin parche (`6_i18n_igual: true`, 779 y 779). No hay texto visible nuevo ni cambiado.
- **esc():** no entra texto nuevo del usuario a HTML. En Ajustes, el salario pasa por `field()`, que ya usa `esc(val??'')`.
- **Spec:** la línea 168 («Salario en 0 en Ajustes: no se acepta», nota de v7.25) sigue valiendo, porque Ajustes sigue con `if(v>0)`. La nota a3 corregida habla de lo que llega de afuera. No se contradicen. El PLAN.md, línea 12, todavía lista «salario 0» como dato imposible, pero su detalle de a3 (línea 67) dice `salary>=0`. El parche sigue el detalle.
- **Regla 1:** la línea del spec cambia. Wilmer la tiene que ver, igual que dice el arreglador.

## 4 · Casos borde (script `adv1/bordes.py`)
- **320 px, de noche:** restaurar da «Respaldo restaurado.». Al recargar queda `onb: false`, salario 0 y sigue de noche. En las 4 pestañas no aparecen NaN, undefined, Infinity, null ni «-0», y el ancho es 320. En Ajustes el campo dice «0», y «Guardar» sin tocar nada deja el salario en 0. En Armá tu plan, los pasos 0 a 5 salen sin valores raros y caben en 320.
- **Sin deudas ni pagos, con salario 0:** se restaura y las 4 pestañas salen limpias.
- **Datos de ejemplo cargados y después restaurar:** con el parche se restaura y `demo` se va. Pasa lo mismo que con un respaldo de salario 700000, así que el salario 0 no cambia nada ahí. Sin parche, el respaldo con salario 0 se rechaza.
- **Salario `-0` en un archivo hecho a mano** (`JSON.parse` da −0): ahora entra. Pero no aparece «-0» en ningún lado: las pestañas salen limpias y Ajustes dice «0». Ninguna versión escribe −0. Además, los otros montos con `ps` ya aceptaban −0 en v7.50.
- **El otro teléfono:** ya conectados, los cambios van y vienen (lo prueba la del arreglador y `pareja.py`). Si un teléfono sigue en v7.50 y el otro pasa a v7.51, el de v7.50 sigue rechazando hasta actualizarse. Eso es inevitable y se resuelve al subir el caché.

## Lo que encontré, pero no es del parche
**El CSV de pagos dice `Infinity` en la columna de horas cuando el salario es 0.** También dice `NaN` si el capital del pago es 0. La causa está en `csv()` (`app/index.html:1468`): `(principalOf(p)/hourly()).toFixed(1)` divide sin preguntar `hourly()>0`.
- **Viene de antes:** sale igual con y sin parche (`5_csv_con` y `5_csv_sin`: `"121000","Infinity"`). El teléfono que quedó con salario 0 desde v7.17–v7.24 ya lo exporta así en v7.49 y en v7.50. El parche solo hace que también le pase al teléfono que restaura o se conecta, igual que en v7.49.
- **El informe del arreglador dice algo que no es cierto:** que «`hourly()` y todos los que dividen por ella preguntan antes `hourly()>0`». El CSV no pregunta. El `code-review` que corrí también lo marcó.
- **Por qué no rechazo:** el parche no lo empeora para nadie que hoy funcione. Sin parche, ese teléfono no puede restaurar ni conectarse.
- **Sugerencia aparte (otro arreglo, sin texto visible):** dejar la celda vacía cuando `hourly()` no sea mayor que 0. Wilmer decide si va vacía o con «—».

## Detalles menores (no bloquean)
- El comentario dice «v7.17–v7.24». El tope es correcto, porque Ajustes rechaza el 0 desde v7.25. El piso puede ser más viejo: el otro informe dice «v7.0–v7.23». Es un comentario y no se ve.
- No se subió el caché de `sw.js` y la prueba nueva no está en la lista de CLAUDE.md. El arreglador avisa que eso lo hace quien junte v7.51.

## Skills
- **Usé `code-review`** (nivel medio, sobre el diff aplicado). Marcó el CSV. Lo verifiqué corriéndolo con y sin parche: viene de antes.
- **No aplicaban:** `artifact-design` y Docs, porque el informe va en el archivo que pidió la tarea. Tampoco `dataviz` (no hay gráfico) ni los de Office.

## Cómo llegué aquí
- **Qué supuse.** Que «arreglar» quiere decir volver a lo que aceptaba v7.49 sin aflojar el resto del rango. Que las copias de las pruebas, con puerto al azar y apuntando al worktree, valen lo mismo que las originales: solo cambié el puerto y la ruta.
- **Qué pesé más.** Correr cada caso con y sin parche, y no solo con parche. Por eso corrí la pareja ya conectada: era la parte del hallazgo que nadie había reproducido, y la que más le dolería a una pareja real.
- **Dónde tengo dudas.** No abrí v7.20 de verdad: puse `S.salary=0` en el almacenamiento, igual que el arreglador. Tampoco probé en Safari ni en iPhone. El cambio es lógica pura (`>=` en vez de `>`), así que no espero diferencias, pero no lo medí.
- **Sesgos.** Como adversario busco romper. Pude inflar lo del CSV, y por eso lo corrí con y sin parche antes de decidir. También pude quedarme corto en casos raros: probé −0, null y −1, pero no un salario como texto («0»). Ese ya se rechazaba antes y sigue igual por el `typeof`.
