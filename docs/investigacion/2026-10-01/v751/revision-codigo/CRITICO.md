# Crítico de completitud: v7.51 (9666926..67d7f8b)

Trabajé en un worktree aparte con `git checkout --detach 67d7f8b` (`.claude/worktrees/wf_9fce0d22-9d9-11`). No toqué `/home/user/Homecoming` ni los carriles, y el worktree quedó sin cambios. Todo lo que corrí está en esta carpeta (`cr/`).

## Resumen

| Id | Qué | Nivel |
|---|---|---|
| C1 | Si la versión nueva llega durante la bienvenida, al terminarla la app se recarga encima del recorrido. Se pierden para siempre el recorrido de Hoy y los consejos de las demás pestañas | **BLOQUEA** |
| C2 | La recarga sola (R9-01) siempre te deja en Hoy y arriba: estando quieto en Progreso, al terminar Armá tu plan (se corta «Tu plan está listo.» y no caés en Deudas) y al tocar una pestaña | MENOR, pero Wilmer tiene que saberlo antes de decidir R9-01 |
| A1 | campostest a3 se quedó sin ningún caso de salario rechazado, y el null en pagos ahora se prueba solo con `cleanPays` a mano | MENOR (la cobertura pasó a `v751/v750-2.py` y `v750-8.py`) |
| B1 | V750-7 hace **menos** que su parche: los montos en null (saldo, mínimo, tasa, gasto, ahorro) siguen entrando | MENOR (sin NaN en 4 pestañas, 14 hojas ni el CSV) |
| B2 | V750-6 y V750-8 hacen **más** que su parche: normalizan y limpian también al rotar la clave con un respaldo en camino (`syncConfirm`). Ninguna prueba pasa por esa rama | MENOR (no se ve) |
| B3 | La prueba de R6-01 ajustada en la integración: da por vistos los consejos antes de medir | MENOR (es preparación; no quita ningún assert) |

No hay nada bloqueante en (a), (b) ni (d). El único bloqueante es C1, en (c).

---

## (a) Las cuatro pruebas viejas que cambiaron

Corrí las tres pruebas tocadas en HEAD y pasan:
- `v727test`: 86 claves, ningún `false`, listas de errores vacías.
- `synctest`: 41 claves, ningún `false`, `errors: []`.
- `campostest`: los únicos `false` son los esperados: los 6 `okShared` de `a3_malos`, los `malo` de `a5` y `a11.dice_ya_anotaste`.

### synctest.py (00ac013): verifica lo mismo
```diff
-    R['activated_toast']='Listo: tu respaldo está activado.' in await A.inner_text('#toast')
+    R['activated_toast']='Listo: tu respaldo está activado.' in await A.evaluate("document.getElementById('toast').textContent")
 (igual en joined_toast y others_removed)
```
Antes, `innerText` leía el aviso aunque ya tuviera opacidad 0, porque seguía en el árbol. Ahora el aviso queda `visibility:hidden` y `innerText` da vacío. `textContent` devuelve el último texto puesto, que es lo mismo que comprobaba antes. No se quitó ningún assert.

### v727test.py (00ac013): verifica más que antes
```diff
-    R['jar_toast']='Prueba' in await pg.inner_text('body')
+    R['jar_toast']='Prueba' in await pg.evaluate("window.__jt")   # __jt = texto del #toast mientras tiene .on, muestreado cada 60 ms
```
Antes bastaba con que «Prueba» apareciera en cualquier parte del body. Ahora tiene que estar en el aviso mientras se ve.

### campostest.py (de1ab6f V750-2, 8875f2e V750-8): los casos cambian de lado, ningún assert se borra
```diff
+      buenos['salario_0']=…d.salary=0;return [okShared(d),okFile(d)]
+      buenos['interes_null_limpio']=…d.payments[0].interest=null;…total=null;…ins=null;cleanPays(d);return [okShared(d),okFile(d)]
-      casos={'saldo_negativo':…,'salario_0':"d.salary=0",'horas_0':…,'moneda_9':…,'interes_null':"d.payments[0].interest=null",…}
+      casos={'saldo_negativo':…,'horas_0':…,'moneda_9':…,'interes_negativo':"d.payments[0].interest=-1",…}
```
- `salario_0` pasó de rechazado a aceptado. Eso es justo el cambio de V750-2 (el plan a3 decía `salary>=0`), no un aflojamiento.
- `interes_null` dejó de ser rechazo porque V750-8 lo limpia a 0. Lo reemplazó `interes_negativo`, así que el camino del archivo sigue probando un rechazo en un campo del pago.
- **A1 (MENOR):** campostest ya no tiene ningún caso de salario rechazado. `salario_negativo` y `salario_null` solo se prueban en `pruebas/v751/v750-2.py`, caso «rango», con `assert rg=={…'salario_negativo':[False,False]…}`, y en `v750-8.py`, caso «rango». Además, `interes_null_limpio` llama a `cleanPays(d)` a mano antes de `okShared`. Así prueba la función, no que `load`, `syncNow`, `syncJoin` y `restoreFromFile` la llamen. Esos caminos sí los cubre `v750-8.py` (archivo, teléfonos y clave). Como `v751test.py` ya está en la lista de CLAUDE.md, la cobertura total no bajó. Ojo: si Wilmer no aprueba V750-8 (el spec dice «espera el visto bueno»), también hay que revertir este cambio de campostest.

### stktest.py (eb91fe0, commit del cierre): no se afloja
Solo agrega `pg.clock.install(time='2026-09-30T10:00:00-06:00')` y deja los asserts iguales. Del 1 al 4 de cada mes ya no se prueba la caída de 4 stickers con «Madrugador», pero `achtest` cubre `s_early`.

---

## (b) Los 21 commits hechos a mano contra su `parche.diff`

Método (scripts en `cr/b/`):
1. `cmp3.py` compara, por fragmentos de tokens, lo que cada diff mete y saca en `app/` (multiconjunto exacto).
2. `cmp4.py` revisa además dónde va cada fragmento: los 10 tokens de antes y de después.
3. `tests.py` reconstruye la prueba `pruebas/v751/*.py` del parche y la compara con la del commit.
4. `files.py` compara la lista de archivos.

La línea `const WEBP=` se reemplaza por un marcador y no se imprime.

| Commit | Id | App: commit contra parche | Prueba v751 | Veredicto |
|---|---|---|---|---|
| 31130fe | R7-01 | igual (1 inserción) | igual | lo mismo |
| 302f676 | R2-03 | igual (4) | igual | lo mismo |
| 9b34ec4 | R2-08 | igual (8). Además agrega la línea del spec 6f («falta que Wilmer lo apruebe») | igual | lo mismo; ya está en la lista de decisiones |
| 31526db | R6-01 | igual (6 + 6 borrados) | **difiere**: preparación `S.tips={…}` | lo mismo (B3) |
| fa196e8 | R10-04 | igual (3) | igual | lo mismo |
| 1d41170 | R10-06 | igual (23). Además metía `scroll3/4.err/.out`, que ccc52cf quitó | igual | lo mismo |
| 843136b | R10-08 | igual (2). Sin el salto de caché del parche (ya estaba en v7.51) | igual | lo mismo |
| f31bfc5 | R7-08 | igual salvo dónde va un `;` | igual | lo mismo |
| 30a8906 | R6-09 | igual (5 + 2) | igual | lo mismo |
| 2be34bb | R9-01 | igual (4) | igual | lo mismo |
| 462cc8e | R9-05 | igual (`sw.js`, 3) | igual | lo mismo |
| d076565 | EN-03-T1 | igual (cambia solo el contexto por R6-01) | igual | lo mismo |
| d727a8f | EN-10-T1 | igual (contexto de R7-08) | igual | lo mismo |
| e809796 | V750-1 | igual (`index` 4+2, presupuesto 2+1) | igual | lo mismo |
| de1ab6f | V750-2 | igual (3) | igual | lo mismo |
| ab64826 | V750-3 | igual (`index` 2, presupuesto 2) | igual | lo mismo |
| 2eeadc3 | V750-4 | igual (contexto de EN-06-T6 en `field`) | igual | lo mismo |
| 1c5bb36 | V750-5 | igual (contexto de R4-03 en `payConfirm`) | igual | lo mismo |
| 0c23849 | V750-6 | parche + `normPlan` en `syncConfirm` (rotar la clave, R4-02) | **difiere**: el control de `load` ignora `aguiYear` | **de más** (B2) |
| d40bbc1 | V750-7 | `rq()` (clave presente, null sirve) en vez de `typeof==='number'` para balance/min/apr/amount, y sin `typeof o.fund.balance==='number'` | **difiere**: los null de montos pasan de rechazo a «entra sin NaN» | **de menos** (B1) |
| 8875f2e | V750-8 | parche + `cleanPays` en `syncConfirm`; lo del salario ya lo traía V750-2 | igual | **de más** (B2) |

Nada de lo de más cambia la pantalla ni la matemática.

**B1 (MENOR), V750-7 de menos.** El parche rechazaba saldo, mínimo, tasa, monto del gasto y saldo del ahorro en null. El commit los deja entrar como 0, como v7.45 y R1-02, y lo dice en su mensaje y en el spec (línea 1002). Ojo, los dos informes no concuerdan: el del parche dice «0 de 481 estados de 84 versiones se rechazan», y el commit dice que 20 versiones viejas guardaron null (montos de 309 dígitos).
- Lo probé (`cr/probe_null.py`) con un null en cada campo y con todos a la vez. Revisé Hoy, Deudas, Tu plata, Progreso, 14 hojas (`shDebt`, `shTotal`, `shUntil`, `shWhatIf`, `shPay`, `shYearlyView`, `shYearly`, `shFund`, `shFundLog`, `shEss`, `shBudget`, `shMethod`, `shExtra`, `shHist`) y el CSV.
- Resultado: no hay NaN, undefined, null ni Infinity, y no hay errores de página. Sin efecto visible.

**B2 (MENOR), V750-6 y V750-8 de más.** En la rama de `syncConfirm` que junta lo que el otro teléfono subió mientras rotabas la clave, se agregan `normPlan(R)`, `normPlan(JSON.parse(o.base))` y `okShared(cleanPays(R))`. Es lo mismo que el parche hace en `syncNow`, y es coherente. Pero ni `v750-6.py` ni `v750-8.py` pasan por esa rama: `v750-8.py`:61 usa `sync-confirm` solo para activar. Código sin prueba propia.

**B3 (MENOR), R6-01.** La prueba del commit agrega `S.tips={debts:true,…}` para que los consejos no tapen el encabezado en una máquina lenta, igual que `journey.py`. No quita ningún assert.

---

## (c) `app/sw.js` y la recarga sola (R9-01, R9-02, R9-05)

Leí `sw.js` completo y el código de R9-01 en `index.html` (`swFresh`, `swPend`, `swHad` y el `controllerchange`). Probé con un servidor local (`http.server` con ETag por contenido, `max-age=0`, como Netlify) en Chromium, con `cr/probe_sw.py`, casos g1 a g7.

### ¿Puede dejar a alguien con una versión vieja para siempre? No encontré cómo
- **R9-05** (`mismaCopia`) solo evita escribir en la caché cuando el ETag es el mismo (o la misma fecha y el mismo tamaño). Cada versión sube `CACHE` (regla 3) y la instalación guarda `./index.html` sin comparar nada. Por eso un falso «igual» dura a lo sumo hasta la versión siguiente, y en línea la navegación igual sirve la red.
- **R9-02**: con red lenta, la copia sale a los 3 s y la red sigue por detrás (`e.waitUntil(red)`, que es válido porque se llama dentro de la cadena todavía pendiente). Probé la app con 6 s de retraso: la versión nueva llegó a los 10,7 s (g2).
  - Límite teórico, por código: si la red es tan mala que la descarga de 5,3 MB nunca termina antes de que el sistema mate el service worker (sesiones cortas), la versión nueva se atrasa varias aperturas. Antes de R9-02 la persona esperaba en blanco. Es la decisión de diseño de R9-02, no un «para siempre».
- **`swHad`**: si la página carga sin controlador con el SW ya activo (recarga forzada en escritorio), el primer `controllerchange` de una versión nueva se traga y esa sesión no recarga. La próxima apertura sí trae la versión nueva. Informativo.

### ¿Puede recargar mientras escribe? No mientras el cursor está en el campo
- g3: el único campo fuera de hojas es `#agui` (Tu plata). Lo demás vive en hojas, en la bienvenida o en Armá tu plan, y en esos casos la recarga espera.
- g1: escribiendo en el aguinaldo, la versión llega y no recarga (`pend:true`, el valor sigue en el campo). Al tocar otra pestaña se guarda con `change` y después recarga. No se pierde nada de lo escrito.

### C1, BLOQUEA: la recarga se come el recorrido y los consejos de la primera vez
**Qué pasa.**
1. `onbFinish()` hace `render()` → `navSync()` → `swFresh()`. En ese momento `tourI` todavía es -1, así que programa `setTimeout(reload,0)`.
2. Justo después, `startTour()` muestra el recorrido.
3. La recarga lo borra. Después de recargar, `S.toured` sigue en false y `S.tips` queda `undefined`. Nada vuelve a lanzar el recorrido, porque solo lo lanzan `onbFinish` y `onb-demo`. `tipsMaybe()` sale si falta `S.tips`, así que tampoco aparece ningún consejo de pestaña. Para esa persona, el recorrido y los consejos se pierden para siempre. Solo quedan los botones de ayuda de cada pestaña.

Además, el spec (línea 988) dice que no recarga «con recorrido».

**Cómo reproducirlo.** Correr `SOLO=g6 python cr/probe_sw.py`:
1. Teléfono nuevo en la bienvenida.
2. Se publica una versión nueva y se simula volver a la app (`pend:true`).
3. Se termina la bienvenida.

Salida:
```
{'t':'Homecoming','tourI':0,'tour':True,'toured':False,'tips':'undefined'}   ← sale el recorrido
{'t':'Homecoming V1','tourI':-1,'tour':False,'toured':False,'tips':'undefined'} ← recargó: sin recorrido
en Deudas: {'tourI':-1,'tour':False,'tips':'undefined'}                         ← tampoco consejos
```
El control sin versión pendiente (g7) da `tour:True`.

**Cuándo pasa.** Basta con que Wilmer publique mientras alguien hace la bienvenida y esa persona salga y vuelva, por ejemplo a revisar el banco para ver cuánto debe. Es nuevo de v7.51. Y el plan de pruebas (A5b) mide justo el primer uso.

**Arreglo probado.** Es de una línea, no cambia nada en pantalla, y lo probé en una copia, `cr/appfix/`. La condición se vuelve a revisar dentro del `setTimeout`:
```js
swPend=false;setTimeout(()=>{if(onb()||wiz||sheetOpen()||askOpen()||tourI>=0){swPend=true;return;}location.reload();},0);
```
Con eso, g6 deja el recorrido en pantalla, y la recarga llega al cerrarlo, porque `endTour` llama a `navSync`, ya con `S.toured=true` guardado.

### C2, MENOR (va con la decisión de R9-01 y con F8): la recarga sola te deja en Hoy
`tab` no se guarda en ningún lado, así que toda recarga abre en Hoy, arriba.
- g5: quieto en Progreso, con el scroll en 400 → llega la versión → `{'tab':'today','y':0}`.
- g4: si la versión llega con Armá tu plan abierto (la recarga espera, como está diseñado), recarga justo al terminar. «Tu plan está listo.» desaparece en menos de 250 ms y caés en Hoy, no en Deudas como manda `wizFinish`. Pasa siempre que llegó una versión durante el armado. Es la misma familia que F8 («Ya pagué»), pero F8 no lo menciona.
- g1: tocás Progreso después de escribir el aguinaldo → recarga → quedás en Hoy.

CIERRE y el commit dicen «sin perder lo abierto». Para la pestaña no es cierto. No se pierden datos. Un arreglo genérico serviría también para F8: esperar a que se vaya el aviso (`#toast.on`) y guardar la pestaña en `sessionStorage` antes de recargar. Pero eso cambia lo que se ve, así que decide Wilmer.

---

## (d) La matemática

Corrí todo en el worktree propio, en 67d7f8b, con `CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome`.
- **mathcheck** (código 0): `{"scenarios":240,"mismatches":0,"paid_off_scenarios":239,"max_interest_diff_colones":0,"new_scenarios":400,"new_mismatches":{},"split_sum_bad":0}`. Con v7.50 (`index.html` y `mathcheck.py` de 9666926, en `cr/base750/`) da exactamente lo mismo, también los 239 de 240 saldados, así que el que no termina viene de antes. `mathcheck.py` no cambió.
- **El motor no cambió:** `simulate`, `principalOf`, `payHours` y `fundMonths` son iguales byte a byte a v7.50. Lo que tocó la matemática alrededor:
  - `freeCash`: `(S.fund.monthly||0)`.
  - `dueThisMonth`: nueva; solo cambia el día que dice «vence el».
  - `num`/`numD`: quitan invisibles.
  - `normPlan`: redondea y acota el día de pago, el día de la deuda y el mes del gasto.
  - `cleanPays`: null a 0 en los pagos.

  Nada de eso cambia una cuenta con datos válidos.
- **v725test** (código 0, 108 s): ningún `false` en todo el JSON y las 16 listas `errors_*` vacías.
  - `inv1_ok`: los 7 escenarios suman 520 000 = presupuesto.
  - `hours`: 132 en `floor`, `payHours`, `hoy`, `jar` y `rows`.
  - `rev_toast_matches`: 14 horas en la vista previa y en el aviso.
  - `fund_log_sheet`: 1 750 000 = 1 750 000.
  - `scroll_kept`: 391/391.
  - `rev_long_name_widths`: 320 en las 5 vistas.

---

## Lo que no hice
- No probé en un iPhone real ni en Netlify. El ETag de Netlify lo imité.
- No volví a correr la suite completa: solo `mathcheck`, `v725test`, `v727test`, `synctest` y `campostest`, más mis sondas.
- No revisé los 17 commits que se aplicaron solos.

## Skills
No cargué ninguno.
- `code-review` es la revisión que produjo F1–F10. Mi trabajo era lo que esa revisión no miró, no repetirla.
- `docs` no aplicaba, porque el orquestador pidió este archivo local.
- Los demás (artifact-design, dataviz, etc.) no tienen que ver con esto.

## Cómo llegué aquí
- **Supuse:**
  - Que «hace lo mismo» se puede medir comparando lo que cada diff mete y saca, por tokens y por lugar. Los commits a mano fallaron por contexto, no por contenido, y eso se confirmó en 17 de 21.
  - Que el `parche.diff` de cada carpeta es la versión final, después del adversario.
- **Pesé más:**
  - Lo nuevo de v7.51 que la persona puede notar.
  - Probar en el navegador en vez de razonar. C1 lo encontré leyendo `onbFinish` contra `swFresh`, y lo confirmé con g6 y el control g7.
- **Dudas:**
  - Qué tan seguido coincide una publicación con una bienvenida a medias. Depende de cuánto publique Wilmer durante la beta.
  - La sonda de null no abre Armá tu plan.
  - Mi servidor no es Netlify.
- **Sesgo posible:** buscar defectos en R9-01 porque CIERRE ya lo marcaba como delicado. Lo compensé con los controles g7 (sin versión pendiente) y la corrida contra v7.50.
