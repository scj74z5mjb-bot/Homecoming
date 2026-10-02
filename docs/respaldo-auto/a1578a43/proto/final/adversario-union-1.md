# Adversario de la unión v7.51 + prototipo · ronda 1 (sobre `13dfeae`)

- Rama revisada: `proto/union`, HEAD **`13dfeae`** (worktree `.claude/worktrees/union`, `git status` limpio). No toqué el worktree: todo corrió sobre una copia con `git archive HEAD` en `scratchpad/proto/final/adv1r/head/`. Sin commits, sin push. La línea `const WEBP=` nunca se imprimió.
- Esta ronda reemplaza la anterior sobre `3ddf8d4` (guardada en `adv1r/adversario-union-1.previo-3ddf8d4.md`), que bloqueaba por **B1** (R2-09 ponía el año en todos los pagos de Progreso B, contra 6l F4). Entre `3ddf8d4` y HEAD solo hay un commit, `13dfeae`, que es justo el arreglo de B1. Su mensaje dice «lo dejó a medias un agente que cortó un reinicio»: lo revisé entero.

## Veredicto

**No bloquea.** B1 está arreglado como se pidió, en los cinco puntos. Lo demás (los 38 arreglos y los 8 de la revisión de código, la fusión del diccionario y la matemática) se volvió a comprobar sobre HEAD y da lo mismo que en la ronda anterior.

## B1 · cerrado

`13dfeae` toca 4 archivos (20 líneas más, 6 menos):

1. **`dateWords`** (`app/index.html`): volvió a `t(+m[1]===today().getFullYear()?'date_dm':'date_dmy',…)`, que es la línea del prototipo `2d409ae`, y conserva el control del día que agregó la unión (`!(+m[3]>=1&&+m[3]<=31)` → `esc(iso)`, F1). Es la única línea de código que cambia.
2. **`achtest.py`**: `date_html_escaped_ok` vuelve a esperar `'cola':'19 de septiembre'`, igual que en el prototipo (`2d409ae`, línea 177). Mismo caso, mismo assert.
3. **Caso nuevo `date_other_year`** en `achtest.py`, en ES y EN, en «Ver los N pagos» y en Progreso B: un pago del año en curso sale sin año («19 de septiembre», «5 de enero»), uno de 2025 sale con él («20 de diciembre de 2025», «December 20, 2025»). En HEAD: `date_other_year_ok: true`.
4. **`pruebas/v751/r2-09.py`**: espera «15 de septiembre» en Progreso y «15 de septiembre de 2026» en la hoja de la deuda. El assert `hoja[0]==fechas[0]` pasa a `hoja[0]==esperado_hoja and hoja[0].startswith(fechas[0])`. **No se debilitó**: los mismos casos y assert (el conteo de `assert` sube de 5 a 6 solo porque el comentario nuevo dice «assert»), y ahora la hoja se fija a un valor exacto, cosa que antes no pasaba. Lo que cuida R2-09 (`not crudas`, nunca «2026-09-15») sigue igual. Usa reloj fijo (`2026-09-30`), así que no se rompe en enero.
5. **Spec**: nota bajo R2-09 en la nota v7.51 («En el prototipo (6l F4, unión v7.52): … con el año solo si el pago es de otro año … La hoja de la deuda sigue con la fecha larga»). Cumple la regla 1, y 6l F4 queda sin tocar.

**Comprobado corriendo:**
- `r2-09.py` sobre HEAD: pasa. ES `["15 de septiembre","5 de septiembre","20 de agosto"]`, hoja `"15 de septiembre de 2026"`; EN `["September 15",…]`, hoja `"September 15, 2026"`; consola limpia.
- **Mutación**: con la versión de `3ddf8d4` (año siempre) en una copia de HEAD, `r2-09.py` **falla** (`fechas_historial: ['15 de septiembre de 2026', …]`). La prueba agarra la regresión en las dos direcciones: sin año en Progreso (este assert) y crudo (`not crudas`).
- `achtest.py` sobre HEAD: exit 0, **ningún `false` arriba**, 7 listas de errores vacías, `date_html_escaped` = `{img:false, texto:true, cola:"19 de septiembre"}`.
- **F1** (mi copia adaptada, `adv1r/F/F1/prueba.py`): ajusté solo lo que la ronda anterior anticipó en su punto 4. El pago del año en curso en «Ver los N pagos» espera «15 de septiembre» y `fmtLong` sigue esperando «… de 2026». **Pasa** en ES y EN: 5 fechas raras salen tal cual, sin «NaN» ni «undefined», en la lista y en la hoja.

## 1. Arreglos de v7.51 (46 ids de CIERRE más F1–F6, F8, F10)

- **`v751test.py` sobre la copia de HEAD**, sola, nada más corriendo: **38 de 38**, exit 0. Los **434 `false`** que imprime son **idénticos, ruta por ruta,** a los de la ronda anterior y a los de la corrida final del integrador (`diff` vacío). Todos son datos (rechazos, `pend`, `B_queda_fuera`, «no se desborda»), ninguna lista de errores con contenido.
- **Código:** el único cambio desde `3ddf8d4` es la línea de `dateWords`. La tabla por arreglo de la ronda anterior sigue valiendo tal cual (copia en `adv1r/adversario-union-1.previo-3ddf8d4.md`, sección 1). Lo único que cambia es la fila de R2-09: ahora es «`dateWords` con año solo en otro año; nunca crudo», y no pisa 6l F4.
- **F2–F6, F8, F10**: no los volví a correr. `13dfeae` no toca nada de lo que miden (foco, reloj del día, carretes, dos teléfonos, aviso del service worker, medidas de stickers). En `3ddf8d4` pasaban (F2 con la salvedad M1).

## 2. Cambios del prototipo pisados

- **Ninguno.** El único que había (`dateWords`, B1) volvió a ser la línea del prototipo, más el control de F1.
- La fusión por función, por conflicto y por `case` de la ronda anterior no cambia: `13dfeae` solo toca `dateWords` y su comentario.

## 3. Pruebas debilitadas

- **Ninguna.** En los 38 archivos de `pruebas/v751/`, el número de `assert` contra `bbc864a` es igual, salvo `v750-4` (23 → 26, caso nuevo `cuotas`) y `r2-09` (5 → 6, pero el 6 es la palabra en el comentario).
- `achtest.py` pasa de 50 a 52 lecturas `R[…]` contra el prototipo: se suma `date_other_year`.
- Las 9 líneas que `pruebas/` quita contra el prototipo son reemplazos: lecturas del aviso por `textContent` (R10-03), reloj fijo, los casos de `okShared` de V750-2 y V750-8 que vienen de v7.51, y `hoja_redibujada_ok`/`hoja_vuelve_ok`, que suman condiciones sin quitar ninguna.

## 4. Paridad ES/EN y claves

- Fusión de tres vías clave por clave, recalculada sobre HEAD: **856 = 856, 0 diferencias** en `es` y en `en`. Mismas claves, mismos `{…}` y mismas etiquetas en las 856.
- Ningún `t('…')` literal apunta a una clave que no exista. `date_dm` se usa (en `dateWords` y en `r_lead`).
- Sin uso, de antes de la unión, quedan las mismas 7 por idioma (M4).

## 5. La matemática

- **`mathcheck.py`** sobre HEAD: exit 0, con salida **idéntica byte por byte** a la de la ronda anterior (que era idéntica a la del prototipo `2d409ae`):
  - `scenarios 240`, `mismatches 0`, `max_interest_diff 0`;
  - `new_scenarios 400`, `new_mismatches {}`;
  - `cuotas_scenarios 88`, `cuotas_mismatches 0`;
  - `seq_mismatches 0`, `hits_mismatches 0`;
  - `plan_end_mismatches 0`.
- **`cuotastest.py`** sobre HEAD: exit 0, con salida **idéntica byte por byte** a la de la ronda anterior (y a la del prototipo).

## Menores (no bloquean)

- **M0 (nuevo) · El informe del integrador quedó viejo.** `UNION-v751.md` (21:38) todavía dice que R2-09 pone «19 de septiembre de 2026» en Progreso B (fila `a062ba8`, punto 4 «R2-09 choca con 6l F4. Lo decide Wilmer»). Con `13dfeae` eso ya no es así: hay que actualizarlo antes de enseñárselo a Wilmer. También hay que decirle que «el año siempre» queda como opción que él decide, cambiando primero 6l F4.
- **M0b (nuevo) · El mensaje de `13dfeae` dice «a medias», pero el arreglo está completo.** Le faltaba solo la prueba F1 adaptada, que vive fuera del repo. Ya está en `adv1r/F/F1/` y pasa.
- **M0c · «setiembre» o «septiembre».** 6l F4 escribe «12 de setiembre» y la app dice «septiembre». Viene de antes (decisión abierta de 6e5 D); la unión no lo cambió.
- **M1–M7, igual que en la ronda anterior:**
  - M1: la condición de F2 que falla es de la prueba (Playwright baja la página bajo la barra de pestañas), no de la app, y falla igual en el prototipo.
  - M2: el spec no tiene nota v7.52 para el monto a medias en la bienvenida (`e9178b1`), la hoja que no salta al primer campo (`917fad0`), la tarjeta que se queda tras «Ya pagué» y la píldora sin `aria-pressed`.
  - M3: el prototipo ya construye F7 (volver a donde estabas), que v7.51 dejó esperando a Wilmer.
  - M4: 7 claves sin uso por idioma, de antes de la unión.
  - M5: las pruebas F no están en `pruebas/`.
  - M6: `CLAUDE.md` sigue en v7.51 y no lista `primerusotest.py`.
  - M7: `r7-04` b4 y `v750-2` usan `onbStep=5`, y `en-01-t4` usa 4.

## Lo que no revisé

- No corrí la suite entera de `CLAUDE.md`, solo `v751test`, `achtest`, `r2-09`, F1, `mathcheck` y `cuotastest` sobre HEAD.
- No volví a correr F2–F6, F8 ni F10 (ver sección 1).
- No hubo iPhone ni capturas.

## Skills

- No cargué ninguno. `code-review` aplicaría a medias a un commit de una línea de código. Lo cubrí con lectura directa, la prueba, la mutación y la comparación con la línea del prototipo.
- `artifact-design`, `dataviz` y los de documentos no aplicaban: el encargo pide un Markdown de trabajo en el scratchpad.

## Cómo llegué aquí

- **Supuse** que la ronda anterior (sobre `3ddf8d4`) sigue valiendo para todo lo que `13dfeae` no toca. Lo confirmé por diff (4 archivos, una línea de código) y volviendo a correr la suite v751 entera, con los mismos 434 `false`.
- **Pesé más** que la línea quedara igual a la del prototipo y que las pruebas siguieran agarrando el defecto (mutación). Que pasaran no me alcanzaba.
- **Duda:** `today()` depende del reloj. Una prueba sin reloj fijo que mire fechas de Progreso cambiaría en enero; `r2-09` y `achtest` lo fijan.
- **Sesgo posible:** reusé mis propios guiones de la ronda anterior (`falses.py`, `i18n.js`), así que un punto ciego de ellos se repite.
