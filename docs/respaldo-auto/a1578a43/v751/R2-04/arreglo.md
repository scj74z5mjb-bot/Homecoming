# R2-04 · «vence el 31» en meses de 30 días (y «29/30» en febrero) — listo

**Qué era.** Hoy («Lo que sigue» y la lista del mes) y Deudas («Cuánto va a cada deuda») mostraban `d.due` tal cual: el 10 de setiembre decía «vence el 31»; el 10 de febrero, «vence el 29», «30» y «31». El .ics ya ponía el recordatorio el último día real, y el día de pago ya se acotaba (spec 6e7 E).

**Arreglo mínimo** (`app/index.html`, 4 líneas):
- `function dueThisMonth(d){const n=today();return Math.min(d.due,daysIn(n.getFullYear(),n.getMonth()));}` junto a `daysIn`, con comentario `/* v7.51 · R2-04 · … */`.
- `ordDay(next.d.due)` → `ordDay(dueThisMonth(next.d))` (focus de Hoy).
- `ordDay(x.d.due)` → `ordDay(dueThisMonth(x.d))` en la lista del mes (Hoy) y en «Cuánto va a cada deuda» (Deudas; el hallazgo citaba dos líneas, pero la tercera usaba el mismo `due_on` y estaba igual de mal).
- Sin texto nuevo ni cambio de diseño: los textos `focus_body`/`due_on` ya existían; solo cambia el número que reciben. El dato guardado no cambia: «Tus deudas» (`due_day`), la hoja de la deuda y «Cambiar» siguen diciendo 31; el .ics no se tocó.
- `docs/HOMECOMING-v7-SPEC.md`: una línea nueva bajo 6e7 E («Día de vencimiento real (v7.51, R2-04)»), como pedía el hallazgo.
- **No** subí el caché de `app/sw.js` (sigue v7.50): lo hace quien integre v7.51, para no chocar con los otros parches.

**Prueba nueva** `pruebas/v751/r2-04.py` (APP y CHROME del entorno, reloj fijo, zona CR, assert, JSON):
setiembre con 31/30/29 → «29, 30, 30» y focus «Vence el 30.» (también el 30 de setiembre a las 9:30 p. m.); febrero 2027 → «28» ×3; 29 de febrero de 2028 → «29»; inglés → «due on the 28th»; controles: octubre no recorta nada, días 5 y 28 iguales, Deudas y la hoja siguen diciendo 31, el .ics sigue igual, recargar no cambia `S.debts[].due`, sin errores de consola.
- Sin el parche (index.html revertido con `git checkout --`, sin stash): falla en la primera aserción, `filas: ['vence el 29','vence el 30','vence el 31']`, exit 1.
- Con el parche: pasa, exit 0.

**Pruebas existentes** (exit 0 y valores leídos): `invariantes.py` (8 invariantes true, i18n 779/779 ok, errors []), `mathcheck.py` (240 escenarios, 0 mismatches; 400 nuevos, {}; split_sum_bad 0), `hoytest.py`, `v734test.py`, `v725test.py` (todos los `errors_*` vacíos, ningún `false`). Sin lookbehind en index.html (0 coincidencias de `(?<`).

**Cómo llegué aquí.** Supuse que «el mes de hoy» es el de `today()` (reloj fijo en las pruebas) y no el del período de pago; es lo mismo que hace el día de pago. Pesé más la consistencia con el .ics y con «hasta el {día}». Duda: si `d.due` viniera vacío, `Math.min(undefined,30)` da NaN y `ordDay` mostraría «NaN»; antes mostraba «undefined» y el campo se valida 1–31 al guardar, así que no lo toqué. Sesgo posible: aceptar el arreglo que propone el propio hallazgo sin buscar otro; lo compensé con los controles (octubre, días chicos, bisiesto, inglés).
