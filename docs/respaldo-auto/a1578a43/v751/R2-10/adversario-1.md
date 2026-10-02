# R2-10 · adversario 1 · APROBADO

Parche: `scratchpad/v751/R2-10/parche.diff` (idéntico a `adversario-1.diff`, que guardé desde el worktree).
Base: `claude/dreamy-faraday-wt46rh` en 7e2ce8c (v7.50). `git apply --check` y `git apply` limpios.

Ojo con el worktree: me lo entregaron en f4146a1 (v7.16, caché `homecoming-v7.16`), donde el parche NO aplica (hunk de `fmtDate`: `ordDay` todavía sin `esc()`). Lo moví con `git reset --hard claude/dreamy-faraday-wt46rh` y ahí sí aplica limpio. No es culpa del parche.

## 1. ¿Arregla lo que dice el hallazgo?
Sí. La prueba nueva `pruebas/v751/r2-10.py` corrida contra una copia de v7.50 falla en `assert esp['date'] in T` («miércoles 30 de septiembre» no sale entera de `t()`); con el parche pasa: las tres frases (fecha de Hoy, «when» de `sav_goal`, «₡N al mes» de los gastos del año) salen enteras de `t()` en ES y EN, y el chequeo del fuente confirma que ya no quedan los tres pegados (`} de ${m}`, `monthName(...)+' '+d.getFullYear()`, `+' '+t('per_mo_short')`).

## 2. ¿Rompe algo alrededor?
Corrí y leí valor por valor:
- `invariantes.py`: i1–i8 true, i6_leaks [], i18n es 782 / en 782 ok, errors [].
- `v729test.py` (hoja de gasto del año, ahorro por escalones, Hoy): 0 valores false, todos los `errors_*` [].
- `v725test.py`: 0 false, 16 listas `errors_*` vacías, sale 0 (usa assert).
- `hoytest.py` (la fecha del saludo): 0 false, `errors_*` vacíos.
- `mathcheck.py`: 240 escenarios, 0 mismatches; 400 nuevos, 0; split_sum_bad 0 (no toca números, lo corrí igual).

## 3. Reglas
- `grep -c '(?<' app/*.html` → 0 en los cuatro html.
- Regla 4: los 5 textos reemplazados aparecen UNA vez en v7.50 (`^function fmtDate`, `when:monthName(d.getMonth())+' '+d.getFullYear()`, `+' '+t('per_mo_short')`, las dos líneas `date_my:`), y ninguna de las tres claves nuevas existía.
- Regla 6: `esc()` no cambia; lo que entra a las frases nuevas es fecha, mes del diccionario y `money()`. El nombre del gasto sigue con `esc(y.name)`.
- Regla 7: diff del diccionario antes/después (sin la línea WEBP) = solo 3 claves nuevas por idioma con el mismo texto que ya se veía. Paridad 782 = 782.
- Sin cambio visible: comparé el texto de las tres frases en v7.50 contra el parche en 480 combinaciones (4 fechas: 30/9, 1/10, 31/12, 1/2 × 320/390 px × 6 datos de ejemplo × ES/EN × día/noche, más sin deudas ni gastos del año con fondo 0, con ₡1 al mes, gastos raros de ₡1 y ₡123.456,78 «una sola vez», y recargar). 0 diferencias de texto, 0 errores de consola en el parche, 0 desbordes a 320. (Mi script marcó un «⟨» falso: lo trae el `<script>` inline en `innerHTML`, no la pantalla.)
- `plural()` ahora pasa por encima de las tres frases: revisé sus patrones (`1 meses`, `1 horas`, `unos 1 mes`, `unas 1 hora`); ninguno puede calzar con «{wd} 1 de {month}», «{month} 2026» ni «₡N al mes». Probado con día 1 (1/10 y 1/2).

## 4. Bordes propios
Recargar, noche, 320 px, sin deudas, los 6 datos de ejemplo: cubiertos arriba. «El otro teléfono»: no aplica, el parche no toca estado ni lo que viaja; las claves viven en el diccionario del código.

## Notas (no bloquean)
- `per_mo_short` («al mes» / «a month») queda huérfana en ES y EN: nadie la usa ya. Paridad intacta. Se puede quitar en una limpieza aparte o dejarla.
- El parche no sube el caché de `app/sw.js` (sigue `homecoming-v7.50`); se asume que v7.51 lo sube una vez al cerrar la tanda.
- La prueba nueva vive en `pruebas/v751/`, carpeta que no está en la lista de CLAUDE.md; agregarla al cerrar.

## Cómo llegué aquí
Supuse que la base correcta es `claude/dreamy-faraday-wt46rh` y no el commit donde me dejaron el worktree (lo dice la tarea; además el caché v7.16 lo confirma). Pesé más la comparación v7.50-contra-parche sobre 480 casos que la prueba del arreglador, porque esa prueba la escribió quien hizo el parche. Dudas: no probé Safari real; el riesgo nuevo es `plural()` sobre las frases y lo descarté leyendo los regex y con día 1. Sesgo posible: el cambio es pequeño y limpio, así que tendía a aprobar rápido; por eso busqué efectos del `plural()` y el huérfano `per_mo_short` antes de cerrar.
