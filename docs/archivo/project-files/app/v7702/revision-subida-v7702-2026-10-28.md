# Revisión de subida · v7.70.2 (spec 6t) · 2026-10-28

Revisé `proto/v7702-codigo` @ f296a9a (worktree `…/scratchpad/w7702c`, árbol limpio) para unirla a `beta-prueba` @ 83cab04 (v7.70.1). Solo leí y corrí casos sueltos; no cambié nada. Todo lo que corrí fue en Chromium (chromium-1194) de este contenedor. **No comprobado en iPhone ni en Safari.**

## Veredicto: se puede subir a beta-prueba diciendo esto

Al subirla, decirle a Wilmer (cosas que va a notar o que él no aprobó):
1. **En la hoja de un gasto del año pagado tarde (en la gracia) sale un texto que él no aprobó:** «Pagado ✓ el {fecha}. Contó para el de {mes} que pasó: seguís apartando para {mes} de {año}.» (`yv_paid_grace`, `app/index.html:1025` ES y `:1434` EN). Es la frase de la opción B de 6t.2 b; él eligió A (la pregunta). La frase es cierta y mejor que la de hoy («Volvés a apartar desde…», que sería falsa en la gracia). Mostrársela como texto nuevo sin aprobar (foto 2c). Lo marcaron las dos revisiones anteriores (F3, A4) y sigue igual.
2. **Después de la gracia, «Ya lo pagué» otra vez cuenta como el del año siguiente, sin aviso:** Riteve de setiembre marcado el 28 oct con «El que pasó»; el 1 dic la hoja vuelve a «Se paga en setiembre: faltan 9 meses» con «Ya lo pagué», y si lo toca otra vez la app deja de apartar ₡1,208 hasta setiembre de 2027 (código `yearly-paid` fuera de la gracia, `:3778`). Es lo que dice el spec para esta versión (6t.2 b «Bordes que quedan»); el arreglo es 6t.6 (v7.70.3, decidido C), que **no está** en esta candidata (comprobado: `yv_again` no existe en el código).
3. **Con el último pago de una deuda, «Tu mes» dice «Por pagar −₡33» aunque no quede nada que pagar** (X29 de t65-p26: la parte traía ₡33 de interés estimado que el banco no cobró). Es literal a 6t.1; el arreglo es 6t.7 (v7.70.3, decidido 4A), que tampoco está en esta candidata (comprobado: la rama `pend<=0` de `monthPayments`, `:1817`, no lleva `all` ni `rest`).
4. «Pagado ✓ −₡20,000» va en verde y con el «−»: se lee como algo que falta. Es lo que dice 6t.1 (las dos filas suman lo mismo que antes). Y «Por día» sube (₡12,000 → ₡12,900) cuando «Lo que te queda» sube con «Sí, era todo».
5. «Terminás en…» se corre con «Sí, era todo» (`MARCA_MUEVE_PLAN=true`): él lo decidió a las 13:16:24Z (spec 6t.5 punto 7, dd35630). Recordárselo porque lo va a ver.
6. El inglés de las dos hojas nuevas (`pa_*`, `yv_which_*`, `yv_paid_grace`) lo escribió quien construye; 6t.4 pide que lo lea una persona antes de la beta. Mi lectura: correcto y natural («Did you pay all of {name} this month?», «Yes, that was all», «No, I still owe some», «Which {month} is this payment for?», «The one that passed / The next one»).
7. Cerrar «¿Pagaste todo?» por el fondo o arrastrando cancela el pago sin guardar nada (el pago vuelve a pedirse). No está en el spec ni en las pruebas; no es error, pero es un camino que puede tomar.

## Hallazgos, del más grave al menos grave

### H1 · El resumen de la pasada afirma «prueba independiente 13/13 con las dos letras en 5a593c1», pero ese log no está en las carpetas que nombra (media; lo cubrí corriendo yo)
- `m7702/v7702test-indep.log` y `-angosta.log` son de las 08:12 y 08:18: anteriores a 5a593c1 (09:20, el arreglo F1) y a 415f236 (t13); no contienen `t13` (grep: 0). Lo único posterior es `t10-f1.log` / `t10-f1-ang.log` (09:22, solo t10). `m7702b` no tiene ningún log de v7702test. `v7702test` tampoco aparece en la lista de `exit=` del resumen.
- Lo que corrí yo en la construcción (f296a9a, app igual a 5a593c1), una prueba a la vez, logs en `…/scratchpad/rev7702d/`: **t13 PASA** con la letra del contenedor y con `letra-angosta.conf` (55 `ok_` verdaderos, 0 falsos, 0 errores de consola en las 9 combinaciones); **t11 PASA** (121 `ok_`, 0 falsos, 0 errores; `ok_g_terminas_con_la_marca` verdadero). **t12 contra la v7.70.1** (`…/scratchpad/app7701`): FALLA en 57 `ok_` y 0 `ok_control_` falsos (la prueba falla por lo que busca). El revisor anterior ya había corrido t10 en 5a593c1 y 6dab6eb.
- Qué decir: la afirmación era cierta pero sin prueba a mano; la regla del 1 oct («no revisar lo que se entrega») aplica al resumen, no a la app.

### H2 · Dos pruebas viejas fallaron en la pasada (v760test en r1, v765test en r2) y los logs de la falla se sobreescribieron con la repetición (baja)
- `m7702b/resumen.txt`: `v760test exit=1` (r1) y `v765test exit=1` (r2); en r3 las dos `exit=0`. Solo queda un `v760test.log` (14:19) y un `v765test.log` (14:40), los de la repetición. Las fechas cuadran con los arreglos: debc19c (12:23, `v760test` m-09 toca «No, me falta pagar») y 3481187 (14:08, `t65-p33` igual). O sea, las fallas eran las pruebas viejas modelando la regla vieja, no la app; pero no lo puedo ver en el log, lo infiero de los commits.
- `tourtest exit=1` en `m7702` (b1, 10:40): 3 casos «chica» a 320×568 (`today3`, `debts0`, `debts1`; `termina: false`, desfase 0,41–0,42). En `m7702b` (11:36) pasa con 0 falsos. El resumen dice «con carga y pasó sola». Es la prueba inestable del registro del 21 oct, que pide arreglarla por la causa con 12 corridas con carga; no está hecho. No bloquea esta subida (no toca lo de 6t), pero sigue abierto.

### H3 · Comentario del código ya viejo: `MARCA_MUEVE_PLAN` dice «PREGUNTA ABIERTA a Wilmer» (`app/index.html:1842`) y ya se decidió (dd35630) (cosmético)
- No cambia ningún comportamiento. Se puede arreglar en la v7.70.3 sin subir caché aparte.

### H4 · Las pruebas viejas puestas al día: ninguna esconde una regresión (bien, con una debilidad)
Los 10 archivos de `git log 83cab04..f296a9a -- pruebas/` que no son la prueba nueva:
- **Por 6t.1 (dos filas), fallan con la v7.70.1:** `v759test` p6-01 (ed55f01), `rtest` r20 (a791890), r05 (3d46950), rc3 (85f7f81), `v765/t65-p26` (c070e07). r05 y rc3 los corrí yo: con `app7701` **FALLA** (r05: `ok_es_{390,320}_1234567_dos_filas_apartado_y_por_apartar`; rc3: una fila «Por pagar» ₡520,000) y con la construcción **PASA** (rc3: «Pagado ✓» 50,000 y «Por pagar» 470,000). Los números siguen 6t.1 (₡1,234,567 − ₡60,000 = ₡1,174,567; 520,000 − 50,000 = 470,000). r20, p6-01 y p26 los verificó así el revisor anterior; no los repetí.
- **Por 6t.4 B (si sale la pregunta, tocan «No, me falta pagar»):** `v725test` (639add0), `v751/v750-7` (2ca43e1), `cazatest` (a6d83fa), `v760test` m-09 (debc19c; el cambio está en la función `m_10`, que es el caso m-09), `v765/t65-p33` (3481187). «No» guarda el pago sin marca (`payCommit(..., false)`), que es exactamente el camino de la v7.70.1, así que no pueden tapar una regresión de 6t; lo de 6t.4 lo cubre t11/t12. Debilidad: v725test registra la pregunta como `info_` (no `ok_`), v750-7 y m-09 no registran nada; t65-p33 sí (`info_*_pregunta_6t4`: salió en sus 8 casos, lo corrí: PASA, pagos guardados iguales a los de antes).
- **Caché:** `v760b` t3-01, `v760test` s-01, `v764/q24` (818a7f0): piden `homecoming-v7.70.2`.
- Spec 6t.3 (e197297) nombra las 8 de reglas; las 3 de caché van en el commit 818a7f0.

### H5 · Lo que comprobé del diff de `app/index.html` (83cab04 → f296a9a; +79 líneas) y de las reglas
- Sin lookbehind: `grep -c '(?<'` = 0.
- `esc()` en todo texto del usuario de las hojas nuevas: `esc(d.name)` en `pa_q` (`:2770`), `esc(y.name)` y `esc(id)` en `shYearlyWhich` (`:3423–3425`); `toast()` usa `textContent` (`:2710`), así que `yv_paid_toast` con `y.name` sin `esc` está bien.
- Claves nuevas en ES y EN, 12: `pa_q`, `pa_plan`, `pa_paid`, `pa_yes`, `pa_no`, `pa_line`, `yv_paid_grace`, `yv_which_q`, `yv_which_prev`, `yv_which_next`, `yv_which_prev_s`, `yv_which_next_s`. Paridad 1034 = 1034 (`m7702b/invariantes.log`, 16:03, posterior al último cambio de la app).
- Caché: `app/sw.js:2` `homecoming-v7.70.2`, una sola línea cambiada; «v7.70.1» queda en `index.html` solo en 3 comentarios de 6s; no hay versión visible en la interfaz.
- 6t.6 y 6t.7 no están: `yv_again` ausente; `monthPayments` rama `pend<=0` (`:1817`) sin `all`/`rest`; esos dos puntos existen solo en el spec de `origin/proto/v7702` (5a9860f, f326b1a), posteriores a la unión f296a9a. La candidata no los trae ni en spec ni en código.
- Código contra spec 6t.1–6t.5 (puntos que miré): `yrK/yrCubre/yrInGraceToday/yrCounts0/yrGracePaid/yrDone` (`:1844–1850`) son la fórmula de 6t.5 punto 5; `yearlyMonthly` usa `yrCounts0`; `monthParts` calcula `pm` del mes de calendario y `rest` solo con `all:1` de este mes en deudas vivas, `debt = plan − rest` (`:1836`); `debtsDone` con `p.debt` (`:2264`); `payAsk` (`:2765`) exige fecha de este mes, no `pre`, que no salde, fila pendiente, `rest ≥ 1` y `paidNow ≥ dueMin(monthBase([d])[0])` (saldo de inicio de mes, punto 3); `okShared` acepta solo `all===1` y `next===1` (`:3542–3543`); `monthEnd` con `sinMarca` solo si el interruptor está en false (`:2870`); `yearly-which` guarda, `closeSheet()` y `render(true)` (F1 arreglado, `:3779`). Coincide con lo que dicen las revisiones anteriores y con la de matemática (Revisión 2).
- Un commit por cambio: sí (6 de app, 1 de caché, 10 de pruebas, el resto spec y uniones). Mensajes en español. Sin nombres de modelos fuera del trailer. Sin datos privados.

### H6 · La unión a `beta-prueba` es limpia y no devuelve `app/presupuesto.html`
- `git merge-tree --write-tree 83cab04 f296a9a` → árbol 5046baf, sin conflictos. CLAUDE.md cambió en las dos ramas en líneas distintas (la línea de `bovedatest.mjs` en beta-prueba; la de `v7702test.py` en la candidata).
- Base común 80fc1db. La candidata no toca `app/presupuesto.html`, `netlify.toml`, `netlify/functions/sync.mjs` ni `pruebas/bovedatest.mjs` desde esa base (diff stat), así que la unión conserva lo que beta-prueba decidió (sin presupuesto.html, con la bóveda nueva). Ojo: el diff directo 83cab04..f296a9a sí muestra esos archivos, pero es porque beta-prueba avanzó, no porque la candidata los traiga.

### H7 · Hallazgos de las revisiones anteriores: estado
- F1 (pila de hojas tras «Guardar»): arreglado en 5a593c1, con prueba que falla sin el arreglo (t10 a/b, verificado por el revisor 2). F2 (pruebas viejas rojas): arregladas, 10 commits, y nombradas en 6t.3. F3/A4 (texto B sin aprobar): **abierto, se dice** (punto 1 de arriba). F4 (texto del spec): arreglado en 29e27ac. F5/A5 («Terminás»): decidido por Wilmer, ya no es pregunta. F6 (hojas a 320/EN/noche): t13, pasa con las dos letras. A1 (foto 2a con el aviso encima): las fotos se rehicieron a las 10:19; la 2a de día ya no tiene el aviso (la miré). A2 (₡33): va a 6t.7, se dice. A3 (fotos 4 y 5): lo revisó la revisión de la página (revision-pagina-2), «se puede entregar». A6 (debilidades de pruebas viejas): no se tocaron; no bloquean.

## Lo que no pude revisar
- iPhone y Safari: las dos hojas nuevas, el gesto de atrás sobre ellas (mismo `closeSheet`, no visto), VoiceOver con el «✓ » del pseudoelemento, la letra SF Pro.
- La suite completa: me apoyé en los logs de `m7702`/`m7702b` (leí los `exit=`, los `_resultado` y los `ok_` falsos de los que fallaron) y corrí una muestra (t13 ×2 letras, t11, t12 contra 7.70.1, rtest r05/rc3 contra las dos, t65-p33). No repetí tourtest con carga.
- La fusión de tres vías con `all:1` y `next:1` entre dos teléfonos: solo razonada por los revisores anteriores (`merge3` campo por campo), no corrida.
- El inglés lo leí yo, no una persona que hable inglés como pide 6t.4.
- Las fotos para Wilmer las revisó otra revisión (`revision-pagina-2-2026-10-28.md`); yo miré solo la 2a.

## Cómo llegué aquí
- Partí de no creer el resumen: busqué cada log que nombra y comparé horas con los commits. Ahí salió H1 (afirmación sin log) y H2 (logs sobreescritos).
- Pesé más la matemática y las reglas de CLAUDE.md que la forma; lo visual lo cubren t06/t13 y las fotos, que ya tenían dos revisiones.
- Corrí pocas cosas y a propósito las que nadie había corrido después del último cambio (t13 con dos letras, t11 en f296a9a, rc3/r05 contra la 7.70.1, p33).
- Dudas: si tourtest a 320×568 es solo inestable o algo real a esa pantalla (no la reproduje); y si Wilmer va a tropezar con el punto 2 (marcar dos veces) antes de la v7.70.3.
- Sesgo posible: tres revisiones anteriores decían «listo», y eso empuja a confirmar; por eso elegí verificar lo nuevo desde la última y no repetir lo ya verificado.
