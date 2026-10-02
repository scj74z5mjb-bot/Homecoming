# R2-04 · adversario 1 · «vence el 31» en meses cortos

**Veredicto: aprobado.** El parche aplica limpio sobre `7e2ce8c` (punta actual de `claude/dreamy-faraday-wt46rh`; respecto a `6ed1d74` solo cambian CLAUDE.md y el spec, no `app/`). No encontré nada que lo tumbe.

Worktree: `/home/user/Homecoming/.claude/worktrees/wf_781f4aea-675-42`. Mi parche guardado: `adversario-1.diff` (idéntico al del arreglador salvo las líneas `index`; no cambié nada).

## 1 · ¿Arregla lo que dice el hallazgo?

Sí. Corrí `pruebas/v751/r2-04.py` contra el `index.html` sin parche (`APP=file://…/adv1/orig.html`): falla en la primera aserción con
`'filas': ['vence el 29', 'vence el 30', 'vence el 31']` el 10 de setiembre. Con el parche pasa (EXIT 0) y la lista dice `29, 30, 30`; «Lo que sigue» dice «Vence el 30.» con día 31 el 10 y el 30 de setiembre; febrero 2027 da 28 y febrero 2028 da 29; en inglés «due on the 28th»; octubre (31 días) no recorta nada; días 5 y 28 siguen igual.

Lo guardado no cambia (verificado en la misma prueba): «Tus deudas» dice «día 31», la hoja de la deuda muestra 31, `S.debts[].due` sigue `[31,30,29]` después de recargar, y el `.ics` sigue poniendo `DTSTART:20260930` (ya acotaba antes).

## 2 · ¿Rompe algo alrededor?

Todas con `CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome`, salidas en `adv1/*.out`; leí cada valor, no solo el código de salida:

| prueba | resultado |
|---|---|
| `invariantes.py` | i1–i8 `true`, i6_leaks `[]`, I18N es 779 / en 779 `ok:true`, errors `[]` |
| `mathcheck.py` | 240 escenarios, 0 mismatches; 400 nuevos, `new_mismatches {}`, `split_sum_bad 0` |
| `v725test.py` | todos los `errors_*` vacíos, EXIT 0 |
| `v727test.py` | todos los `errors_*` vacíos, EXIT 0 |
| `hoytest.py` | todos los `errors_*` vacíos, EXIT 0 |
| `v729test.py` | todos los `errors_*` vacíos, ningún `false`, EXIT 0 |
| `v751/r2-04.py` | EXIT 0, `errores_consola []` |

## 3 · Reglas

- `grep -c '(?<' app/index.html app/presupuesto.html` → 0 y 0.
- Paridad ES/EN: 779/779 (`invariantes.py`). El diff no toca ninguna línea del diccionario I18N; ninguna clave nueva, ningún texto cambiado. Las frases siguen siendo `due_on` y `focus_body` con otro número.
- `esc()`: el día pasa por `ordDay()`, que ya hace `esc(n)`; no entra texto de usuario nuevo.
- Ediciones: `git apply --check` limpio; `function dueThisMonth` aparece 1 vez; `dueThisMonth(` 4 veces (1 definición + 3 usos); no queda ningún `ordDay(x.d.due)` ni `ordDay(next.d.due)`. El único `ordDay(d.due)` que queda es la hoja de la deuda (dato guardado, a propósito).
- Las tres pantallas que decían «vence el»: `due_on` solo se usa en 2 lugares y los dos están acotados; el tercero es `focus_body`. Revisé todos los `.due` del archivo: el resto son guardado/validación/orden/ics.
- Math: `dueThisMonth` no toca `simulate` ni `monthPayments`; `mathcheck.py` pasa.
- Spec: una línea bajo 6e7 E, junto a «Día de pago real». Lo que afirma lo verifiqué (el calendario ya ponía el último día real).

## 4 · Casos borde propios (`adv1/borde.py`, reloj fijo, zona Costa Rica)

- `due` como texto `'31'` (archivo viejo) y `30.7`: setiembre muestra «vence el 30» en ambos, sin errores de consola (Math.min convierte; antes habría dicho «30.7»; en la práctica `debtSave` ya redondea).
- Sin deudas: Hoy muestra la tarjeta de «Ya pagaste todo» con el día de pago; `dueThisMonth` no se llama; sin errores.
- 320 px de noche, las tres deudas con día 31 en setiembre: Hoy «vence el 30» ×3, Deudas reparto «vence el 30» ×3 y «Tus deudas» «día 31» ×3; `scrollWidth <= innerWidth` en las dos pestañas; recargar mantiene `tab` y `dues [31,31,31]`.
- 31 de octubre a las 23:50: «vence el 31» (no recorta en meses de 31).
- Otro teléfono: `okShared` valida el plan completo y el parche no toca lo que se guarda ni se fusiona; el día acotado se calcula solo al pintar, con `today()` del teléfono que pinta (igual que «hasta el {día}»).

## Notas que no bloquean

- `app/sw.js` sigue en `homecoming-v7.50`. El parche no sube el caché; asumo que la subida a v7.51 se hace una vez al integrar todos los R2 (regla 3). Si este parche entra solo, hay que subirlo.
- El hallazgo citaba dos lugares y el arreglador tapó tres. Lo confirmé: el tercero («Cuánto va a cada deuda») tenía el mismo defecto.

## Skills

Revisé la lista: ninguno aplica a una verificación de parche (code-review está pensado para un diff en PR; el flujo pidió reproducir y correr pruebas, que es lo que hice). No cargué ninguno.

## Cómo llegué aquí

Supuse que la base correcta es la punta actual de la rama (`7e2ce8c`) y no `6ed1d74`: la diferencia es solo docs, y el parche aplicó limpio igual. Pesé más la reproducción del fallo original sin parche y leer los valores de las suites, que opinar sobre el código. Dudas: no probé en iPhone real ni la zona horaria de un teléfono fuera de Costa Rica (el comportamiento sigue al de «hasta el {día}», que ya está aprobado). Sesgo posible: el parche es pequeño y limpio y eso invita a aprobar rápido; por eso agregué los casos borde propios (texto, decimal, sin deudas, 320 de noche, 31 de octubre) antes de decidir.
