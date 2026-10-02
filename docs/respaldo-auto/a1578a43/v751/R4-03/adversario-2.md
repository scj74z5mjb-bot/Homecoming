# R4-03 · Adversario 2

**Veredicto: aprobado.** El parche arregla lo que dice el hallazgo, incluida la línea de «Quitar» que pidió el adversario 1. No rompe nada en las 8 pruebas de la zona y cumple las reglas. Probé 12 casos borde (320 px, noche, inglés, hojas apiladas, carrera con la confirmación, última deuda, recargar, deudas y gastos nuevos): ninguno tira error. Lo que encontré fuera del parche no es motivo de rechazo y lo dejo anotado abajo.

Mi parche (`adversario-2.diff`) es **byte por byte igual** a `parche.diff` (`cmp` sin diferencias): no le cambié nada.

## Dónde probé
- Worktree `wf_781f4aea-675-71`. Venía en `f4146a1`; lo puse en `claude/dreamy-faraday-wt46rh` = **9666926** (sigue ahí al terminar). `git apply --check` y `git apply` pasan limpio.
- `CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome`. `synctest`, `syncfix` y `seguridadtest` tienen puertos fijos (8793, 8840, 8870). Los corrí en copias temporales con un puerto al azar entre 20000 y 59999 (27228, 33271, 31148), para no chocar con otros agentes. Borré las copias antes de `git add -A`.
- Salidas en `adv2/`.

## (1) ¿Arregla el hallazgo? Sí, en tres versiones
`pruebas/v751/r4-03.py` usa dos teléfonos con `servidor/local.mjs`:

| versión | EXIT | qué sale |
|---|---|---|
| sin parche (copia de 9666926) | 1 | `deuda`, `gasto`: `pageerror … (setting 'name')`; `quitar`: `(reading 'name')`; `pago`: sin error pero `hoja_abierta=true` (el `if(!d)return;` de v7.50 deja el botón muerto). Las cuatro hojas quedan abiertas. |
| ronda 1 (el parche sin la línea de `debtRemove`, armado por mí) | 1 | solo `quitar` falla: `reading 'name'`, `hoja_abierta=true` |
| con el parche | 0 | `errores=[]` en todo; las cuatro hojas cerradas; `pagos` 5→5; `d1/d2/y1_volvio=false`; `mismo_plan=true`; B con `['d3']`, sin `y1`, 5 pagos; `quitar`: `pregunta=false`, pagos 6=6, `B_deudas=[]`. Controles: `baja=22000` (40.000 − 18.000 de póliza), pagos 5→6, nombres guardados. |

Coincide con lo que dice el arreglador.

## (2) ¿Rompe algo alrededor? No (leí cada valor)
| prueba | EXIT | valores |
|---|---|---|
| `invariantes.py` | 0 | i1–i6 e i8 `true`, `i6_leaks=[]`, i18n es=779 en=779 ok, deshacer ok, confirmación ok, recorrido ok, `errors: []`. Idéntica a la del arreglador. |
| `mathcheck.py` | 0 | 240 escenarios, 0 desajustes; 400 nuevos, `{}`; `split_sum_bad: 0`. Idéntica. |
| `v729test.py` (hoja de deuda y de gasto del año) | 0 | 0 `false`, las 10 listas `errors_*` vacías. Idéntica salvo la ruta del aviso de Pillow. |
| `v725test.py` (pagos, historial) | 0 | 0 `false`, las 16 listas `errors_*` vacías. Idéntica. |
| `syncfix.py` | 0 | 80 `true`, 0 `false`, `errores: []`. Solo cambian los `segundos`. |
| `synctest.py` | 0 | 39 `true`, 0 `false`, `server_unit_detail: []`, `errors: []`. Idéntica. |
| `seguridadtest.py` | 0 | `errores_de_pagina: []`. Los `false` de `13_validador` son los rechazos esperados. Idéntica salvo el código al azar. |
| `campostest.py` (pagos imposibles, editar deuda) | 0 | `errores_consola: []`. Los `false` (`okShared`, `malo`, `dice_ya_anotaste`) son los que la prueba exige con `assert`. Idéntica. |

## (3) Reglas
- `grep -c '(?<' app/*.html`: 0 en los cuatro archivos.
- I18N: las líneas 383–1088 antes y después dan `cmp` idéntico. No hay clave nueva ni texto cambiado. El parche no llama a `t()` nuevo.
- `esc()`: el parche no mete nada en HTML; solo cierra la hoja y redibuja.
- Regla 4: antes de aplicar conté cada ancla con `grep -cF` y las cuatro dan 1 (`function payConfirm(id){const tot=num(`, `if(id){const o=S.debts.find(x=>x.id===id); /* v7.43`, `async function debtRemove(…);if(!await ask(`, `if(id){const o=S.yearly.find(…);if(edited('yName'))`).
- Cambian 4 líneas de `app/index.html` (1546, 1812, 1817, 2089), todas fuera del I18N. Ningún otro parche de `v751/` toca esas funciones, así que no hay choque al juntar.
- La matemática no cambia: con la deuda viva, `payConfirm` hace lo mismo que antes. Solo se movió el `find` antes del `if(pr<0||tot<=0)return;`.
- El `break` de `yearly-save` sale del `switch` (no hay ningún lazo en medio). El `else S.yearly.push(…)` sigue emparejado con `if(id)`: un gasto nuevo se guarda (E10).

## (4) Casos borde del arreglo (`adv2/bordes2.py`, dos teléfonos reales)
| caso | con el parche | sin el parche |
|---|---|---|
| E1 · 320 px y noche (`isDark()=true`): hoja de la deuda → «Cambiar» (pila de 2) → B quita → Guardar | sin error; hoja cerrada; `SH=0`, `navLevels=0`, `history.state={hc:1,h:0}`; no vuelve | `setting 'name'`, abierta |
| E2 · misma pila → «Quitar» | sin error, sin pregunta, cerrada, pila en 0 | `reading 'name'`, abierta |
| E3 · 320 px y noche: vista del gasto → «Cambiar» → B quita → Guardar | sin error, cerrada, pila en 0, `y1` no vuelve | `setting 'name'`, abierta |
| E6 · carrera: A toca «Quitar» con la deuda viva (se abre la pregunta), B la quita, A sincroniza y dice que sí | sin error, cerrada, los pagos conservan su nombre | igual (no depende del parche) |
| E7 · última deuda: B quita las tres; A tenía «Ya pagué» con el total **vacío** | sin error, cerrada, 0 deudas, `onb()=false`, Hoy dibujado, 5 pagos | abierta, botón muerto |
| E7 control · deuda viva y total vacío | el botón sigue sin hacer nada, como antes (no cambió) | igual |
| E8 · recargar con la hoja de una deuda borrada, y sincronizar | sin error, sin hoja, historial en 0 | igual |
| E9 · en inglés, Guardar en la hoja de una deuda borrada | sin error, cerrada (sin `i18n miss`) | `setting 'name'`, abierta |
| E10 · deuda y gasto **nuevos** (sin id) | se guardan (1→2 deudas, 3→4 gastos), sin error | igual |
| A y B al final de cada par (4 pares) | `mismo_plan=true` | `true` |

Revisé también qué hojas apilan «Ya pagué»: el botón `data-action="pay"` solo existe en `vToday` (líneas 1288 y 1298), nunca dentro de otra hoja. Así que `closeSheet(true)` en `payConfirm` no le quita a nadie una hoja de origen (spec 6e8). En `debtSave`/`debtRemove` la hoja de abajo es la de esa misma deuda borrada; cerrar todo es lo correcto y es lo que ya hace `debtRemove` normal.

## Lo que no es motivo de rechazo (para Wilmer y para quien arme v7.51)
- **«Ya lo pagué» en la vista de un gasto que el otro teléfono quitó** (E4): sin error, pero la hoja queda abierta y el botón no hace nada (`if(!y)break;`, de antes). Pasa lo mismo con **`extraConfirm`** (R4.md ya lo menciona, «sale sin decir nada»). Ninguno tira error y el «arreglo mínimo» de R4-03 no los incluye. Si Wilmer quiere, es la misma línea sin texto: `closeSheet(true);render(true)`. Lo dejaría como hallazgo aparte.
- **«Cambiar» en la hoja de una deuda borrada** (E5) abre «Nueva deuda» vacía, y en la de un gasto borrado abre el formulario de gasto nuevo. No tira error. Si la persona llena todo y guarda, nace una deuda nueva con otro id; no revive la vieja. Viene de antes y queda fuera del hallazgo.
- **El pago se descarta sin aviso:** con el parche, «Ya pagué» de una deuda borrada cierra la hoja sin el toast «Pago registrado». Antes el botón quedaba muerto. El aviso pide un texto nuevo: `dh_gone` dice «Ya la quitaste…» y no sirve cuando la quitó la pareja. Decide Wilmer (R8-04), como ya dice el arreglador.
- `app/sw.js` sigue en `homecoming-v7.50` y el spec no tiene nota v7.51. Las dos cosas las hace quien junte los parches (regla 3 y regla 1); no son de este parche.
- `pruebas/v751/r4-03.py` no está en la lista de CLAUDE.md. Hay que sumarla junto con las otras de `v751/` al armar la versión.
- Un arreglo central en `syncNow`, que cerrara las hojas cuyo registro ya no existe, cubriría todos los botones de una vez. Es otro diseño y no lo pide el hallazgo.

## Skills
- Usé **code-review** (nivel alto) sobre el diff. Salieron 10 observaciones y las comprobé contra la app y el spec:
  - Las de `extraConfirm`, «Ya lo pagué» y «Cambiar» son las de arriba: reales, fuera del alcance y sin error.
  - La de «closeSheet(true) cierra la hoja de origen» no aplica a `payConfirm`: «Ya pagué» nunca está dentro de otra hoja.
  - La del caché y el spec es del armado de v7.51.
  - La de la repetición del bloque es de estilo.
  - La de los archivos `_adv_*` eran mis copias temporales, ya borradas.
- No aplicaban: artifact-design, dataviz, docs y el resto, porque el informe es un archivo que pidió el orquestador, no una página ni un documento para compartir.

## Cómo llegué aquí
- **Supuse** que «arreglar R4-03» es cumplir su «arreglo mínimo, sin texto nuevo» en las hojas que nombra, más «Quitar», que el adversario 1 sumó con razón: tira error en la misma hoja. Lo que no tira error («Ya lo pagué», `extraConfirm`, «Cambiar») lo anoté y no lo usé para rechazar.
- **Pesé más** reproducir con dos teléfonos y servidor real, en tres versiones (sin parche, ronda 1, ronda 2), que leer el código. También comparé cada prueba de la zona contra la corrida del arreglador, valor por valor.
- **Dudas:**
  - «Volver a la app» es `syncNow()` y no un `visibilitychange` real.
  - Todo corrió en Chromium de escritorio, no en un iPhone.
  - Los casos de 320 px y noche solo comprueban que la hoja se cierra sin error; no miré capturas, porque el parche no cambia nada que se vea.
- **Sesgo posible:** el parche venía ya revisado una vez y era chico, y eso empuja a aprobar. Para compensar, busqué a propósito pilas de hojas, carreras con la confirmación, la última deuda y recargar, y pasé el diff por code-review.
