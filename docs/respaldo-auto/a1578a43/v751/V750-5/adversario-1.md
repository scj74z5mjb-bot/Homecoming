# V750-5 · adversario 1

**Veredicto: aprobado.** El parche aplica limpio y arregla rc-03. También cierra el IBAN que saldaba la deuda. No rompe nada de lo que probé. No cambia ningún texto ni el diseño.

Base: `claude/dreamy-faraday-wt46rh` en 9666926. Worktree `wf_781f4aea-675-87`, rama `adv-v750-5`. El parche que guardé (`adversario-1.diff`) es idéntico byte a byte a `parche.diff`: no le cambié nada. Las salidas están en `scratchpad/adv5/`.

## 1 · ¿Arregla el hallazgo?
Sí. Reproduje los dos casos con v7.50, cambiando `app/index.html` por la base, y después con el parche.

| Caso | v7.50 | Con el parche |
|---|---|---|
| rc-03: Total 22 nueves + Intereses 22 nueves (bienvenida, 390) | guarda `{total:1e22, interest:1e22, gave:[pay1, ontime1]}` | no guarda; `earned` vacío |
| Préstamo: Total 22 + póliza 22 | guarda `{total:1e22, ins:1e22}` | no guarda |
| IBAN `CR05…` solo en Total, saldo 512.000 | **saldo 0**; gave `pay1, ontime1, h8, h40, debt1, debtall` | no guarda |
| IBAN `CR10…` (≥ 1e19) en Total, saldo 512.000 | **saldo 0**, mismos stickers | no guarda |
| IBAN con guiones `CR05-0152-…` en Total, saldo 512.000 | **saldo 0** | no guarda |
| 19 nueves + 19 nueves (= 1e19) | guarda con capital 0; regala pay1 y ontime1 | no guarda |
| `9,999,…` (22 dígitos con comas) en los dos campos | guarda 1e22 | no guarda |

La prueba nueva `pruebas/v751/v750-5.py` falla con v7.50 en bienvenida, póliza e iban (exit 1, con el assert exacto). La parte de control pasa con v7.50 y con el parche. Con el parche, todo pasa y la consola queda sin errores.

## 2 · ¿Rompe algo alrededor?
Corrí estas pruebas con el parche y leí cada valor:
- `campostest.py`: exit 0.
  - En a2_malos (22 nueves, 308 nueves, IBAN), `n` no cambia.
  - a2_normal da 620000 → 520000 → Deshacer 620000 → recargar 620000.
  - a4 lee bien «¢150.000», «₡60.000,50» y «36,48».
  - errores [].
- `invariantes.py`: todo true, i8_badPaymentRejected true, i18n 779/779, errores [].
- `mathcheck.py`: 240 + 400 escenarios, 0 diferencias, split_sum_bad 0.
- `v725test.py`: todo true, incluidos `undo_exact`, `undo_exact_cents`, `overpay_capped`, `rev_toast_matches_ok` y `rev2_undo_gave`. Los 16 grupos de errores están vacíos.
- `achtest.py` y `hoytest.py`: exit 0, sin errores, todos true.
- `stktest.py`: falla `drop_ok` (cae 4 en vez de 3). **Falla igual con v7.50**: la corrí con la base. No es del parche. El cuarto sticker es `s_early` («pagaste antes del día 5»): hoy es 1 de octubre y stktest no fija el reloj.
- Junto con V750-4 (`plainIn`, rc-02): V750-5 aplica encima sin fuzz, y las dos pruebas pasan. Un mínimo de 1e21 ahora se ve entero en el campo, y V750-5 no lo guarda. Es lo que pide a2, y el assert de V750-4 («se guarda lo que se ve, o no se guarda») lo acepta.

Pagos normales con el parche:
- «180.000,50» + «60.000,25» se guarda exacto (saldo 3.379.999,75).
- «000180000» se guarda.
- ₡150.000 con ₡50.000 de intereses y póliza de 18.000, de noche a 320, se guarda (9.200.000 → 9.118.000). Deshacer vuelve a 9.200.000 y quita solo `ontime2`.

## 3 · Reglas
- `grep -c '(?<'` da 0 en index, presupuesto, guía y encuesta.
- Regla 4: el texto reemplazado aparece una sola vez en la base (`grep -c` = 1). La diferencia toca solo la línea 1546, que está fuera del diccionario I18N. `const WEBP=` no cambia.
- No hay texto visible nuevo ni cambiado: I18N queda igual y la paridad sigue en 779/779.
- No hay HTML nuevo con texto del usuario, así que no hace falta `esc()`.
- La matemática no cambia: mathcheck pasa.

## 4 · Casos borde
Todos los corrí desde el botón real «Ya pagué» de Hoy:
- **Noche a 320 (ejemplo):**
  - IBAN + IBAN no guarda. La vista previa dice `pay_bad`, porque los intereses pasan el total.
  - Sin desborde y sin errores.
  - Recargar deja todo igual. Después, un pago normal y Deshacer funcionan.
- **Inglés (ejemplo «cards», préstamo):** 22+22 e IBAN no guardan, sin errores.
- **Recargar** después de cada rechazo deja el estado idéntico. Lo verifica la prueba nueva, y yo lo vi en noche_320.
- **Sin deudas:** no hay botón «Ya pagué». Si se llama `payConfirm` con la hoja cerrada, falla en `num('pTotal')` antes de la línea nueva, igual que en v7.50.
- **Datos de ejemplo:** el préstamo de 6.400.000 con un IBAN ya no se salda.
- **El otro teléfono:** el parche no toca la sincronización.

## Lo que no es motivo de rechazo, pero hay que saberlo
1. **Debajo de 20 dígitos sigue pasando todo (el spec lo permite; decide Wilmer).** Pasa igual en v7.50 y con el parche:
   - 19 ochos + 19 ochos: guarda con capital 0 y regala pay1 y ontime1.
   - Una cuenta cliente SINPE de 17 dígitos (`15202001026284066`) o el IBAN sin «CR» ni dígito de control (18 dígitos), pegados en Total: **saldan la deuda entera**, con debt1, debtall y stickers de horas. Pasa con 3.500.000 y con 512.000.
   - Es la regla de v7.25 (lo que sobra va a intereses).
   - El arreglador ya avisó de los 16–18 dígitos. Yo sumo que una cuenta cliente pegada por error es más probable que un IBAN.
2. **Vista previa contra Confirmar (rc-04).** En los casos rechazados, la vista previa sigue prometiendo («Bajan ₡512,000… 93 horas») y Confirmar no hace nada.
   - Ya pasaba en v7.50 con 21 dígitos, y es lo que dice el spec («igual que hoy uno en 0»).
   - Ojo: el arreglo.md dice que rc-04 «es V750-4». No es así. V750-4 es rc-02 (`plainIn`), y ningún V750 de esta tanda toma rc-04.
   - Si se ataca rc-04, conviene sacar la condición de esta línea a una función y usarla también en `upd()`.
3. **Del otro teléfono o de un archivo sigue entrando** un pago `{total:1e22, interest:1e22}`: `okShared` dice true. Es terreno de a3, no de este parche. Lo dejo para otro ticket.
4. **Caché:** `app/sw.js` sigue en `homecoming-v7.50`. Ningún V750 lo sube. Hay que subirlo una vez al juntar v7.51 (regla 3), junto con la nota v7.51 del spec.
5. Rechaza 20 dígitos con ceros a la izquierda que valen ₡180.000. Es lo que dice el spec, y nadie escribe así un pago.

## Skills
- Usé `code-review` (nivel medio) sobre la diferencia.
  - Me marcó el caché sin subir: es el punto 4, a cargo del cierre de v7.51.
  - Me marcó la vista previa que promete: es el punto 2, rc-04, que espera decisión.
  - Ninguno de los dos es un defecto de este parche.
- No aplicaban `artifact-design` ni `docs`: esto es un informe de trabajo para el flujo, no una página. Tampoco `dataviz`.

## Cómo llegué aquí
- **Supuse** que «20 dígitos» del spec habla de lo que la persona escribe. Ese mismo supuesto usó el arreglador, y por eso no le cuento como error que rechace ceros a la izquierda.
- **Pesé más** si el parche cumple el spec y si no rompe pagos normales. Por eso comparé cada sondeo contra v7.50 y separé lo que el parche cambia de lo que ya estaba.
- **Dudas:**
  - No lo probé en un iPhone real. Pegar en Safari puede meter invisibles; `\D` los quita, pero no lo vi en el teléfono.
  - No levanté el servidor para probar dos teléfonos de verdad. Revisé `okShared` directo.
- **Sesgos:**
  - Quería encontrar algo: eso me empujó a probar cuentas de 17 y 18 dígitos. Las encontré, pero el spec no las cubre, así que no las uso para rechazar.
  - El resumen de code-review lo leí sabiendo ya la respuesta. Pudo pesarme a favor de descartarlo.
