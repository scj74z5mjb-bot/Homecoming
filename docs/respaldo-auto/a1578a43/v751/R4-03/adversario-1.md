# R4-03 · Adversario 1

**Veredicto: rechazado (por una línea que falta).** Lo que el parche toca está bien hecho y lo verifiqué; pero en la **misma hoja de la deuda**, con el **mismo escenario** del hallazgo, el botón «Quitar» (`debtRemove`) sigue tirando `pageerror` y la hoja queda abierta con el botón muerto. Es el mismo síntoma que R4-03 describe y el mismo arreglo de una línea. Parche corregido (el del arreglador + esa línea) en `adversario-1.diff`.

## Dónde probé
- Worktree `wf_781f4aea-675-34`. Ojo: el worktree me lo crearon desde `f4146a1` (un commit viejo, «Add files via upload») y ahí el parche **no aplicaba**. Lo puse en `claude/dreamy-faraday-wt46rh` tal como está hoy (**7e2ce8c**, no 6ed1d74 como dice el arreglador; 7e2ce8c solo suma spec y regla 11) y ahí `git apply --check` y `git apply` pasan limpio.
- `CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome`, `servidor/local.mjs` en puerto al azar, reloj fijo (el de la prueba nueva).

## (1) ¿Arregla lo que dice el hallazgo? Sí
- `pruebas/v751/r4-03.py` **sin parche** (`APP=` copia de HEAD): EXIT 1, `pago.hoja_abierta=true`, `deuda` y `gasto` con `pageerror: Cannot set properties of undefined (setting 'name')`, las tres hojas abiertas. Igual a lo que reporta el arreglador.
- **Con parche**: EXIT 0, `errores=[]`, `hoja_abierta=false` en los tres, `pagos` 5→5, `d1_volvio/d2_volvio/y1_volvio=false`, `mismo_plan=true`, B con `['d3']`, sin `y1`, 5 pagos. Controles: `control_pago` 5→6 pagos, `baja=22000` = 40.000 − 18.000 de póliza; nombres guardados. Salidas en `adv/r403_con.out`, `adv/r403_sin.out`.

## (2) ¿Rompe algo alrededor? No (valores leídos)
- `syncfix.py`: EXIT 0, 0 `false`, `errores: []` (`adv/syncfix.out`).
- `synctest.py`: EXIT 0, 39 `true`, `server_unit_detail: []`, `errors: []`; igual que la corrida del arreglador (él dijo 40, su archivo también tiene 39).
- `v729test.py` (hoja de deuda y de gasto del año): EXIT 0, 0 `false`, 10 listas `errors_*` vacías.
- `invariantes.py`: EXIT 0, i1–i8 `true`, i18n es=779 en=779 ok, `errors: []`.
- `mathcheck.py`: 240 escenarios 0 desajustes, 400 nuevos 0, `split_sum_bad: 0`.

## (3) Reglas
- `grep -c '(?<' app/*.html`: 0 en los cuatro.
- Diccionario I18N (líneas 383–1087) antes y después: `cmp` idéntico. Ningún texto nuevo ni cambiado.
- `esc()`: el parche no mete texto de usuario en HTML (solo cierra la hoja).
- Ediciones: 3 líneas, cada una única (el diff aplica limpio; conté el `debtRemove` con `grep -c` = 1 antes de tocarlo).
- `app/sw.js` sigue en `homecoming-v7.50`: el arreglador lo dice; el salto lo da quien arme v7.51.

## (4) Casos borde del propio arreglo (`adv/bordes.py`, A a 320 px y de noche)
| caso | resultado con el parche del arreglador |
|---|---|
| **«Quitar» en la hoja de la deuda que B ya quitó** | **`pageerror: Cannot read properties of undefined (reading 'name')`, `hoja_abierta=true`, sin pregunta.** Es `debtRemove`, línea 1817: `t('remove_confirm',{name:d.name})` con `d` en `undefined`. |
| Apiladas: hoja de la deuda → «Ya pagué», B quita, confirmar | sin error, hoja cerrada, `SH=0`, `SHCUR=null`, `NAV.h=0`, `navLevels()=0`, `history.state={hc:1,h:0}`; no se guardó pago. |
| Apiladas: vista del gasto → editar, B quita, guardar | sin error, `SH` 1→0, hoja cerrada, nada vuelve. |
| Sin deudas: B quita la última con «Ya pagué» abierta | sin error, hoja cerrada, `deudas=0`, Hoy se dibuja. |
| Recargar con la hoja de un gasto borrado abierta y sincronizar | sin error, hoja cerrada, `y2` fuera. |
| Después de todo, A y B | `mismo_plan=true`. |

Con `if(!d){closeSheet(true);render(true);return;}` al inicio de `debtRemove` (mismo patrón, mismo comentario, sin texto): `quitar_vecino` queda `errores=[]`, `hoja_abierta=false`; y vuelven a pasar `r4-03.py` (EXIT 0), `syncfix.py` (EXIT 0, 80 `true`, 0 `false`) y `v729test.py` (EXIT 0, 0 `false`). Salidas `adv/*2.out`.

## Lo que no es motivo de rechazo (lo anoto)
- `go_back()` después de cerrar sale de la página: el historial queda en 0 niveles, igual que con `debtRemove`; es el comportamiento normal (atrás sin hojas = salir), no defecto.
- `extraConfirm` sin aviso y la vista previa con el nombre viejo: ya lo dice el arreglador; decisión de Wilmer.
- La prueba nueva no cubre «Quitar»; si se acepta la línea extra, convendría sumarle ese caso (`[data-action=debt-remove]` con d1 borrada → `errores=[]`, hoja cerrada).

## Cómo llegué aquí
- Supuse que «la hoja de la deuda» del hallazgo incluye todos sus botones, no solo «Guardar»: la persona que tiene abierta la hoja de una deuda borrada puede tocar cualquiera de los dos. Si el orquestador lee el alcance al pie de la letra (tres funciones nombradas), el parche cumple y lo de «Quitar» sería un hallazgo nuevo; lo marqué como rechazo porque el arreglo es idéntico y CLAUDE.md pide cero errores de consola.
- Pesé más reproducir con dos teléfonos reales que leer código. Los casos borde salieron de preguntarme qué más hay en esas tres hojas y qué pasa con la pila de hojas y el historial.
- Dudas: «volver a la app» es `syncNow()`, no un `visibilitychange` real; todo en Chromium de escritorio, no iPhone.
- Sesgo posible: después de hallar «Quitar» no seguí buscando otros botones de otras hojas (historial de pagos, «Deshacer») con un registro borrado; están fuera de las tres hojas del hallazgo.
