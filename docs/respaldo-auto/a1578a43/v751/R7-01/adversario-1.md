# R7-01 · Adversario 1 · recargar mientras se edita una deuda en Armá tu plan

**Veredicto: APROBADO.** No encontré forma de romperlo.

## Qué es el parche
Una línea en `app/index.html` (línea 2098, justo después del primer `render()` del arranque) y la prueba nueva `pruebas/v751/r7-01.py`. `git diff --stat`: `app/index.html | 1 +`. Ninguna línea del diccionario I18N, del CSS ni de otro archivo. Comentario `/* v7.51 · R7-01 · … */` presente una sola vez.

## Aplicación
- Mi worktree venía en `f4146a1` (viejo, sw.js v7.16); lo puse en `claude/dreamy-faraday-wt46rh` (`7e2ce8c`, v7.50) con `git reset --hard`. Ahí: `git apply --check` limpio y `git apply` limpio.
- Mi parche (`adv1/adversario-1.diff`) es byte por byte igual al del arreglador (solo difiere la línea `index`): no cambié nada.

## (1) ¿Arregla lo del hallazgo?
Sí. Corrí `r7-01.py` contra una copia de `index.html` **sin** el parche (sacada de `git show HEAD:app/index.html`):
- c1 falla en `('type', …)`: después de recargar el préstamo Popular (loan/6400000) aparecía como `card`.
- c2 falla: préstamo con «No la sé» y póliza pierde casilla, tasa y póliza.
- c3 falla: la tarjeta vuelve con formulario vacío.
- c4 falla: `edit: 99`, título «Editá esta deuda», `cancel: true` y 2 errores de consola.
- c5 falla solo por `ERR_FILE_NOT_FOUND` de la copia (sin sw.js/manifest al lado): no es un caso del arreglo, es control.

Con el parche, los 5 casos pasan, `errores: []`. Leí los valores: c1 `antes == despues` campo por campo (type loan, bal 6400000, apr 18, min 165000, due 15, insWrap true, edit 1, on [1]) y `guardada == orig`, `n == n0 == 3`. c2: `unk true`, `aprOff true`, `apr ''`, `ins 20000`; guardar con solo el nombre cambiado deja `{…orig, name:'Préstamo Coope Ande'}`, sigue `loan`, `apr 36.48` (tope). c4: las tres variantes raras terminan con `edit null`, sin botón Cancelar, 0 errores; paso 2 se queda en paso 2.

## (2) ¿Rompe algo alrededor?
Corridas en el worktree con el parche, `CHROME=/opt/pw-browsers/chromium-1194/...`:
- `wiztest.py` rc 0: `wizard_debts` 3 deudas intactas, `result_rows_sum 260000 == result_budget`, `errors_390/360/320: []`, `layout_problems: []`, `en_wizard true`.
- `hoytest.py` rc 0: `wiz_edit_hint/title/filled/type_ins/buttons/saved/cancel_keeps` todos `true`, `errors_wiz: []`, `logo_wizard_stays true`, todos los `errors_*: []`.
- `invariantes.py` rc 0: i1–i8 `true`, `i6_leaks []`, `i18n es 779 / en 779 ok true`, undo ok, `errors: []`.
- `mathcheck.py` rc 0: `mismatches 0`, `new_mismatches {}`, `split_sum_bad 0` (el parche no toca números; lo corrí igual).

## (3) Reglas
- `grep -c '(?<' app/*.html` → 0 en los cuatro archivos.
- Paridad ES/EN: 779/779 (arriba). El diff no toca el diccionario: no hay texto nuevo ni cambiado. Lo visible («Editá esta deuda», «Guardar cambios», «Cancelar») ya existía.
- esc(): el parche no escribe HTML; `wizFill` llena `.value` de inputs (no es HTML). La lista `wz-item` ya usaba `esc(d.name)`.
- Edición única: la línea nueva es una inserción, no un reemplazo; el comentario `v7.51 · R7-01` aparece 1 vez.
- Sin cambio visible: confirmado por el diff.
- El parche no sube el caché de `sw.js` (sigue `homecoming-v7.50`). Eso se hace al cerrar la versión, no por parche; lo anoto para que no se olvide.

## (4) Casos borde propios (`adv1/borde.py`, reloj fijo, sin errores de consola)
- **b1 · noche, 320 px, préstamo con «No la sé» y póliza**: recargar una y dos veces deja el formulario idéntico (`r1 == r2 == antes`: loan, unk true, ins 20000, insWrap true, «Cuota del mes», `navLevels 3`), `scrollWidth 320 == innerWidth` (nada desborda). Tocar el tema conserva todo. `history.back()` sale de la edición (`edit null`, «Deuda 5», `navLevels 2`), como el gesto de atrás del iPhone. Captura `adv1/b1-320.png`.
- **b2 · deuda ya pagada (saldo 0)**: recargar en edición muestra `bal '0'`, guardar deja `balance 0`, `type card`, sin error (lo de v7.50 g2-A6 sigue).
- **b3 · sin onboarding** con un borrador con `edit` en localStorage: `wiz` no se carga (`onb() true`), el parche no corre.
- **b5 · inglés**: «Edit this debt», «Monthly installment»; recargar deja `antes == desp`.
- **El otro teléfono**: lo que llega con Armá tu plan abierto no re-dibuja (línea 1955, syn-13) y conectar borra el borrador (línea 1987); el parche solo corre en el arranque, antes de `syncNow()`. Datos de ejemplo: Ajustes no es alcanzable dentro de Armá tu plan; `loadDemo` desde consola más `wizOpen` arranca con `edit:null`.
- **b4 · borrador roto (`debts: null`) con `edit: 0`**: `renderWiz` revienta en `wiz.debts.length` (línea 1668) **antes** de llegar a la línea del parche. Es de antes, no lo introduce ni lo empeora el parche (el `(wiz.debts||[])` del parche nunca se alcanza en ese caso). No es motivo de rechazo; lo dejo anotado como posible hallazgo aparte (borrador corrupto tumba el arranque).

## Observaciones menores (no bloquean)
- `wizFill` hace `tb.click()` sintético en el arranque; pasa por el manejador `wiz-type`, que solo cambia clases y etiquetas. No llama `render` ni `wizDraft`. Sin efectos colaterales que viera.
- La rama `else` (`wiz.edit=null; render()`) dibuja dos veces en el arranque solo cuando el borrador no cuadra; no se nota.

## Archivos
- Parche aplicado: `/tmp/claude-0/-home-user-Homecoming/a1578a43-80b8-53b9-834a-5835530c6961/scratchpad/v751/R7-01/adv1/adversario-1.diff` (igual al del arreglador).
- Salidas: `adv1/r701-con.txt`, `adv1/r701-sin-c1..c5.txt`, `adv1/wiztest.txt`, `adv1/hoytest.txt`, `adv1/invariantes.txt`, `adv1/mathcheck.txt`, `adv1/borde.py`, `adv1/b1-320.png`.

## Skills
Revisé la lista: ninguno aplica a una revisión adversarial de un parche de una línea (code-review es para diffs de la rama y no agrega nada a lo que ya corrí a mano; dataviz, docs, artefactos no aplican). No cargué ninguno.

## Cómo llegué aquí
- Supuse que «rompe algo alrededor» se mide con las suites que tocan Armá tu plan y el arranque (wiztest, hoytest, invariantes) y no con las 25; mathcheck fue de más.
- Pesé más la reproducción sin parche caso por caso que la palabra del arreglador: ahí vi que c5 «falla» sin parche solo por archivos faltantes de mi copia, no por el bug.
- Duda: b4 (borrador corrupto) es un cuelgue real del arranque, pero de antes; lo marqué como hallazgo aparte y no como defecto del parche. Si el criterio fuera «el parche debería aprovechar para blindar eso», sería otro arreglo, no este.
- Sesgo posible: el parche es chico y limpio, y eso invita a aprobar rápido; por eso agregué noche/320/inglés/historial/saldo 0 además de los 5 casos del arreglador.
