# Unión de v7.51 en el prototipo (spec 6l)

- Worktree: `/home/user/Homecoming/.claude/worktrees/union`, rama `proto/union`. Sin push.
- Entra `claude/dreamy-faraday-wt46rh` entera: primero hasta `ae87402` (merge `7b5485b`) y después `bbc864a`, que llegó mientras tanto y solo trae el spec 6l G (merge `e1bc9ed`). `git merge-base --is-ancestor claude/dreamy-faraday-wt46rh HEAD` da sí.
- HEAD final: **`3ddf8d4`**. `git status` limpio.
- Caché: `homecoming-v7.52` en `app/sw.js` (commit aparte `fd3381c`, regla 3).
- Este trabajo se hizo en dos tandas. La primera se cortó por un reinicio del contenedor después de `3e1f858` y no dejó informe. Esta segunda revisó lo hecho, corrió lo que faltaba, arregló dos cosas más y escribe este informe.

## 1. Conflictos y cómo se resolvieron

`git merge claude/dreamy-faraday-wt46rh` (estilo diff3, base `7e2ce8c`) dio conflicto en 2 archivos. Git unió solos `pruebas/campostest.py`, `stktest.py`, `synctest.py`, `v727test.py`, el spec y los archivos nuevos de v7.51 (`pruebas/v751/`, `v751test.py`, `docs/investigacion/2026-10-01/`).

### `CLAUDE.md`
Las dos ramas agregaron una línea de prueba en el mismo lugar. Quedan las dos: `cuotastest.py` (prototipo) y `v751test.py` (v7.51). El «Estado» es el de v7.51.

### `app/index.html`: diccionario I18N
Fusión de tres vías **clave por clave**, en ES y en EN. v7.51 agrega 5 claves por idioma (`date_wdm`, `date_my_plain`, `per_mo_amt`, `aria_theme`, `aria_settings`) y no cambia ni quita ninguna que el prototipo tocara: 0 conflictos de clave. Resultado: **856 = 856** (851 del prototipo + 5). Lo comprobé de nuevo en esta tanda con `i18nverify.js`: 0 diferencias contra la fusión de tres vías. Las 5 claves se usan una vez cada una.

### `app/index.html`: código (32 bloques)
Regla: se queda la pantalla del prototipo (Hoy A, Progreso B, Camino C, Ajustes B, puerta única, compra a cuotas, primer uso) y encima se aplica lo que hace cada arreglo. El guion con la decisión de cada bloque está en `resolve.py`.

| # | Lugar | Cómo |
|---|---|---|
| 0 | HTML del recorrido y del aviso | capas del prototipo + `aria-labelledby`/`aria-describedby` del recorrido (R10-04) + `role=status` del aviso (R10-03) |
| 1–2 | I18N `es`/`en` | lo del prototipo + `aria_theme` y `aria_settings` (R6-01) |
| 3 | `load()` | `normPlan`, `cleanPays` y `aguiYear` de v7.51 (V750-6, V750-8, R2-08) + español al primer arranque del prototipo (6l F2) |
| 4 | `fmtDate` / `dateWords` | `fmtDate` del diccionario (R2-10) + `dateWords` del prototipo |
| 5 | `renderOnb` | bienvenida del prototipo (píldora, sin el paso del nombre) + `headLabels()` (R6-01) |
| 6 | pasos de la bienvenida | prototipo + `plainIn` en el campo (V750-4) |
| 7 | `render` / `renderNav` | `onbDraft` y `render` de v7.51 + `cueSoon(400)` y `onb-first` del prototipo + `aria-current` en la pestaña (R10-06) |
| 8 | Hoy A, pago grande | prototipo + día acotado `dueThisMonth` («toca pagar el 30» en setiembre, R2-04) |
| 9 | «Hasta que te paguen» y la lista del mes | prototipo (la lista vive en `shMonth`; R2-04 se aplicó allá en `b02af59`) |
| 10 | Tu plan, los dos órdenes | prototipo + `aria-pressed` (R10-06) |
| 11 | «Cuánto va a cada deuda» | prototipo + `dueThisMonth` (R2-04) |
| 12 | Progreso | Progreso B del prototipo (R2-09 se aplicó en `dateWords`, `a062ba8`) |
| 13 | `ask`/`answer` | recorrido y «Más abajo» del prototipo + `body.asking` (R7-06) |
| 14 | pila de hojas | `SHFOC`/`SHRET`, `focKey`/`focTwin` de v7.51 (R7-08, F2) + `startTour(tb,from)` del prototipo |
| 15 | `openSheet`/`closeSheet` | dónde abre cada hoja (prototipo; cubre EN-10-T1) + foco, `inert` y nombre de la hoja (R7-08, R10-04) + `cueSoon`/`tourBack` del prototipo |
| 16 | `payConfirm` | v7.51 (deuda quitada desde otro teléfono R4-03, 20 dígitos V750-5) + sin campo de intereses en compra a cuotas (prototipo) |
| 17 | `isOnbDebt` / `aprAssumed` | `isOnbDebt` de v7.51 (V750-9) + `aprAssumed` del prototipo |
| 18 | paso 1 | `plainIn` (V750-4) + compra a cuotas (prototipo) |
| 19 | `renderWiz` | Camino C (prototipo) + `headLabels()` (R6-01) |
| 20 | tipo en el paso 1 | tres botones del prototipo + `aria-pressed` (R10-06) |
| 21 | paso 2 | `payKey` del prototipo + `plainIn` (V750-4) |
| 22 | hoja de la deuda | tres tipos y cajas de cuotas (prototipo) + `aria-pressed` (R10-06) + `plainIn` en la cuota/mínimo (V750-4) |
| 23 | `debtSave` | compra a cuotas (prototipo) + deuda quitada desde otro teléfono (R4-03) |
| 24 | Ajustes B y «Más» | prototipo + `aria-pressed` en la moneda (R10-06) |
| 25 | `okShared` | salario, lo básico y pago obligatorios, salario 0 (R1-02, V750-2) + compra a cuotas (prototipo) |
| 26 | teclado | prototipo (Enter en `#hName`, sin `.wz-opt` ni `onbName`) + Escape = atrás (R7-08) |
| 27 | acción `tab` | recorrido y lista del mes (prototipo) + año del aguinaldo (R2-08) + reducir movimiento (R10-08) |
| 28 | `wizTypeUI` | prototipo + `aria-pressed` (R10-06) |
| 29 | cambio de tema | álbum/pagos/camino/moneda en «Más» (prototipo) + el aviso en pantalla se guarda (EN-01-T4) |
| 30 | `yrep`, `dtype` | prototipo + `aria-pressed` (R10-06) |
| 31 | arranque | borrador de la bienvenida (R7-04) con los pasos del prototipo (0 bienvenida, 1–3 preguntas, 4 tus horas; sin nombre) + formulario de edición (R7-01) + recorrido a medias (prototipo) |

Al terminar: 0 marcadores, `node --check` del script pasa, 0 `(?<` en los 4 HTML y en `sw.js`.

### Comprobación de la unión, hecha en esta tanda
Con `difflib`, contra la base `7e2ce8c`:
- **Lo que agregó el prototipo:** todo está en la unión salvo 7 trozos. Los 7 son cambios a propósito: `dateWords` (R2-09), `shMonth` (R2-04), un comentario viejo de `aprAssumed` y los `aria-pressed` agregados.
- **Lo que agregó v7.51:** todo está salvo 15 trozos, y los 15 están adaptados a la pantalla nueva:
  - `headLabels` y `plainIn` con otro contexto;
  - `render` con `cueSoon`;
  - el día acotado en Hoy A;
  - R2-09 en `dateWords`;
  - `openSheet`;
  - `onbName`, que ya no existe;
  - el borrador de la bienvenida.
- **Código viejo que una rama borró:** no queda en la unión. El prototipo borró 9 trozos de la base, y los 9 están en la unión porque el mismo prototipo los movió de lugar. De lo que v7.51 cambió para arreglar algo, no queda nada viejo: 0 trozos largos y 0 cortos (cada uno buscado con 30 caracteres de contexto).

## 2. Commits

| Commit | Qué |
|---|---|
| `7b5485b` | Merge de v7.51 (`ae87402`) en `proto/union` (`2d409ae`), conflictos de arriba |
| `fd3381c` | Caché `homecoming-v7.52` (regla 3) |
| `b02af59` | R2-04 en la hoja de la lista del mes (Hoy A): «toca pagar el 30» en setiembre |
| `a062ba8` | R2-09 en Progreso B: los pagos con la fecha larga y el año («19 de septiembre de 2026»). `achtest` espera esa fecha (mismo caso, mismo assert) |
| `e9178b1` | R7-04 en la bienvenida del prototipo: el monto a medio escribir vuelve al recargar (el nombre ya no está en la bienvenida) |
| `3e1f858` | 16 pruebas de `pruebas/v751/` al prototipo: cambian pasos, selectores y textos esperados; ningún assert ni caso quitado (mismo conteo de `assert` en los 38 archivos, revisado otra vez en esta tanda) |
| `917fad0` | **Esta tanda.** Una hoja que se vuelve a dibujar, o a la que se vuelve desde otra, ya no salta hacia arriba. Detalle abajo |
| `e1bc9ed` | **Esta tanda.** Merge de `bbc864a` (spec 6l G, solo `docs/HOMECOMING-v7-SPEC.md`, sin conflictos), para que `proto/union` contenga la rama entera |
| `3ddf8d4` | **Esta tanda.** V750-4 en el campo nuevo «cuántas cuotas quedan» de Armá tu plan (`#wLeft`). Detalle abajo |

### `917fad0`: la hoja que salta (no lo trajo la unión)
**Qué falló.** `achtest` falló en la corrida de la tanda anterior: `hoja_redibujada_ok` daba false, porque Ajustes abajo, en 575, quedaba en 129 a 320 × 568. Corrido solo pasaba.

**La causa.** `openSheet` pone el foco en el primer campo a los 300 ms, con `focus()` sin `preventScroll`, y eso sube la hoja hasta el campo. La prueba leía a los 200 ms, así que pasaba por el reloj. Con la máquina cargada, la lectura llegaba después de los 300 ms y fallaba.

**No es de la unión.** Medí el mismo salto en `proto/union` antes del merge (`2d409ae`):
- Ajustes redibujada: de 575 a 129 a 320 px, y de 463 a 86 a 390 px;
- Ajustes abajo → «Más ›» → atrás: el mismo salto.

En v7.51 sola no se ve igual, porque ahí toda hoja vuelve a abrir arriba (EN-10-T1).

**Se ve en el uso normal.** Bajás hasta «Más ›», entrás, volvés, y a los 300 ms Ajustes sube sola hasta «Tu nombre». Es el tipo de salto que Wilmer pidió que no pase.

**El arreglo.** Cuando la hoja se queda donde estaba (la misma hoja redibujada o la de atrás), el foco va al mismo campo con `preventScroll`. Una hoja nueva y «Cambiar» al campo exacto siguen igual.

**La prueba.** `achtest` mira también a los 700 ms y la vuelta desde «Más ›» (claves nuevas `ajustes_redibujada_tarde`, `mas` y `ajustes_tras_mas`; ningún assert quitado):
- sin el arreglo falla siempre: 129 y 86;
- con el arreglo pasa: 575/575/575 y 463/463/463.

### `3ddf8d4`: V750-4 en compra a cuotas
**El hueco.** V750-4 dice que ningún campo que se llena solo escribe «1e+21». El prototipo trajo un campo nuevo que se llena solo al editar una compra a cuotas en Armá tu plan: `$('wLeft').value=String(cuoLeft(d))`. Con 1e21 cuotas decía «1e+21».

**El arreglo.** Ahora usa `plainIn`, como `#dLeft` de la hoja, que ya pasaba por `field()`.

**La prueba.** `v750-4.py` suma el caso `cuotas`:
- sin el arreglo falla: `'wLeft': '1e+21'`;
- con el arreglo pasa: `1000000000000000000000`, y la compra normal sigue en «6» en los dos campos.

Corrí `V750-4` entera (146 s), `cuotastest`, `wiztest` y `hoytest`: pasan, con los mismos `false` esperados que antes.

## 3. Pruebas

CHROME=`/opt/pw-browsers/chromium-1194/chrome-linux/chrome`. Una por una, sin nada más corriendo. Leí cada valor con `leer.py`: todos los `false`, y las listas de errores, problemas, `fuera`, `cortado` y `columnas`.

**Corrida final sobre HEAD `3ddf8d4`, árbol limpio** (salidas en `scratchpad/proto/final/final/`, con `head.txt` y `status.txt`). Las 13 pedidas, más `journey`, `nametest` y `v710`:

| Prueba | Código | s | Lo que leí |
|---|---|---|---|
| `invariantes` | 0 | 14 | i1–i6 e i8 `true`, `i6_leaks []`; i18n **856 = 856** `ok`; deshacer `ok`; confirmación `open True`; recorrido `hidden False`; `errors []` |
| `mathcheck` | 0 | 2 | 240 escenarios, `mismatches 0`, `paid_off 239`, `max_interest_diff 0`; 400 nuevos, `new_mismatches {}`; `split_sum_bad 0`; cuotas 88 con 0; `seq` y `hits` en 0; `plan_end` 288 con 0 |
| `wiztest` | 0 | 25 | 3 `false`, los de siempre: «No la sé» apagado en 2 deudas y `after.banner` (el aviso se va al terminar el plan). `method_screen` todo `true`, filas 260000 = presupuesto 260000, `errors_390/360/320 []`, `layout_problems []` |
| `hoytest` | 0 | 34 | 55 claves, 0 `false`. Orden de Hoy: H1, lead, puerta, pago, «¿Te cayó plata extra?», horas, «Hasta que te paguen». Todos los `errors_* []` |
| `v725test` | 0 | 114 | 118 claves, 0 `false`. Horas 132 en las 5 vistas (`hours_match`) |
| `v727test` | 0 | 85 | 4 `false`: son el dato `balance>0` de las dos deudas en ₡0 de `zero_debt_rows`, ES y EN. `zero_debt_row_no_due` y `_en` en `true` |
| `v729test` | 0 | 72 | 98 claves, 0 `false`, errores vacíos (ver abajo la corrida intermedia) |
| `v734test` | 0 | 21 | 48 claves, 0 `false`, `errors_* []` |
| `cuotastest` | 0 | 117 | Pasan todos los assert. Hay 18 `false`, que son datos: qué cajas se ven según el tipo y la compra terminada. `wiz_err_*` trae el rechazo esperado («Falta cuántas cuotas quedan.»). Los mismos de antes |
| `primerusotest` | 0 | 298 | 88 claves, 0 `false`, errores vacíos |
| `campostest` (solo) | 0 | 77 | 11 `false`, los esperados: 6 `okShared` de `a3_malos` (rechazados), 4 `malo` de a5 y `a11.dice_ya_anotaste`. `errores_consola []` |
| `achtest` | 0 | 91 | 22 `*_ok` en `true`. Ajustes: abajo / redibujada / a los 700 ms / tras «Más» = 575/575/575/575 a 320 × 568 y 463/463/463/463 a 390 × 664. Los 20 `ve: false` de `tocable_al_abrir` son de las alturas intermedias, que la prueba no exige. `date_html_escaped.img` es false porque no se inyecta la imagen |
| `v751test` | 0 | 925 | **38 de 38.** Los 38 JSON se leen (R10-08 con «OK r10-08» aparte). Ninguna lista de errores con contenido. 434 `false`, los mismos uno por uno que en la corrida `t8` (V750-4 suma el caso `cuotas`, sin `false`). Todas usan assert |
| `journey` | 0 | 17 | 28 claves, 0 `false` |
| `nametest` | 0 | 25 | 38 claves, 0 `false` |
| `v710` | 0 | 22 | Los 9 `false` son `*_insurance_shown`: la póliza solo sale en préstamos |

Ningún stderr trae errores. Solo aparece el DeprecationWarning de Pillow en `v729test`.

En la corrida `t8` (HEAD `e1bc9ed`) también pasaron, leídas igual:
- `botonestest`: sin `fuera` ni `cortado`; la única `columnas` es la permitida de Ajustes (idioma y tema);
- `margenestest`: 200 claves, 0 problemas;
- `synctest` y `syncfix`: 0 `false`;
- `seguridadtest`: los `false` son rechazos, `1_cur_joined`, `5_clave_joined` y 4 de `13_validador` (HTML, `constructor`, `toString`, moneda con HTML); `13_validador_ok true`;
- `stktest` y `v740test`: 0 `false`;
- `onbtest`: solo `after.onb` (ya salió de la bienvenida).

### Lo que pasó en el camino (corrida `t8`, HEAD `e1bc9ed` + `917fad0`)
- Las 13 pedidas y 11 más (`journey`, `onbtest`, `nametest`, `v710`, `botonestest`, `margenestest`, `synctest`, `syncfix`, `seguridadtest`, `stktest` y `v740test`) salieron con código 0, **salvo `v729test`**. Falló en `pg.click('#view .how')`: los consejos de Tu plata («Lo que te queda») salieron tarde y tapaban el botón.
- Fue por carga. Mientras corría, yo tenía andando un `difflib` pesado (la comprobación de la sección 1).
  - Corrida sola, inmediatamente después, pasa: 98 claves, 0 `false`, errores vacíos.
  - Una sonda de la misma sección, sobre `3e1f858` y sobre HEAD, no reabre el recorrido nunca.
  - La app hace lo correcto: si volvés atrás antes de que salgan los consejos, salen después en esa pestaña, porque todavía no los viste.
- Los `false` de cada prueba son los mismos que en las corridas de la tanda anterior (`t1`, `t3`). Los comparé uno por uno: `invariantes`, `wiztest`, `hoytest`, `v725`, `v727`, `v734`, `cuotastest` y `primerusotest`.

## 4. Lo que no se pudo conservar tal cual, y por qué

1. **R10-06 en la bienvenida.** v7.51 pone `aria-pressed` en «Español / English». En el prototipo (6l F2) el idioma es una sola píldora que dice el otro idioma, así que no hay «apretado». El lector sabe el idioma por el `lang` de la página. La prueba `c5` verifica eso y que la píldora no diga que está apretada.
2. **R7-04: el nombre a medio escribir.** El prototipo ya no pregunta el nombre en la bienvenida: lo pregunta en la tarjeta de Hoy (6l F2). Lo que vuelve al recargar es el monto a medio escribir de la pregunta. El nombre de un borrador viejo se ignora (`b5 nombre_html`).
3. **EN-03-T1: la tarjeta del pago.** En v7.51, después de «Ya pagué» la tarjeta del pago se escondía. En Hoy A (6l F4) es el único lugar con el pago que sigue, así que se queda. Lo que cuida el arreglo sigue igual:
   - el consejo sale después del pago;
   - se va al volver de otra pestaña;
   - las horas ruedan una vez por pago.
4. **R2-09 choca con el spec 6l F4. Lo decide Wilmer.**
   - 6l F4 pide los tres últimos pagos de Progreso B con «12 de setiembre», sin año.
   - La tarea pidió aplicar R2-09, «la fecha larga del historial en Progreso B». `a062ba8` lo hizo: «19 de septiembre de 2026».
   - R2-09 espera el visto bueno de Wilmer (CIERRE de v7.51) y choca también con «setiembre o septiembre» (6e5 D).
   - Si Wilmer prefiere lo de 6l F4, se revierte `a062ba8` solo, con su línea de `achtest`.
5. **El español en el primer arranque.** v7.51 elegía el idioma del teléfono. El prototipo (6l F2, D1 b) arranca siempre en español. Queda lo del prototipo.
6. **V750-4 solo cubría los campos de v7.51.** Se extendió al campo nuevo del prototipo (`3ddf8d4`).

Sigue igual que en v7.51 (no es de la unión):
- esperan a Wilmer F7, F9, R7-02, R7-05 y MATH-REDONDEO;
- todo lo visible de v7.51 espera su visto bueno: R7-06, R2-04, R2-08, R2-09, EN-05-T3, R6-08 y R9-01.

## 5. Para quien siga

- **El spec 6l G (el recorrido que no se mueve al bajar) ya está en esta rama**, sin código.
  - `917fad0` arregla un salto de las hojas, no del recorrido.
  - El salto del recorrido al bajar, que muestran los videos de Wilmer, sigue sin tocar. Es el trabajo de 6l G.
- `primerusotest.py` no está en la lista de pruebas de `CLAUDE.md`, ni antes ni ahora. El «Estado» de `CLAUDE.md` es el de v7.51: no dice v7.52 ni el prototipo.
- **`campostest` y `achtest` dependen del reloj cuando la máquina está cargada.** Hay que correrlas solas. `achtest` ya no depende de los 300 ms.

## Skills

No cargué ninguno:
- **docs:** el orquestador pidió este informe como archivo local.
- **code-review:** es un paso aparte del spec 6l E, después de la unión.
- **artifact-design y dataviz:** no hay página ni gráfico.

## Cómo llegué aquí

- **Supuse** que «su HEAD es 53b78a4 o posterior» quería decir traer la rama entera. Por eso uní también `bbc864a`, que es solo spec y no tiene conflictos.
- **Lo que pesé más:** que cada arreglo de la unión falle sin el cambio y pase con él (las dos sondas), y que ninguna prueba pierda un caso. Por eso el arreglo de la hoja que salta lleva una prueba más fuerte y no un tiempo de espera más largo.
- **Dudas:**
  1. `917fad0` arregla algo del prototipo que la unión no trajo. Lo hice porque la prueba pedida fallaba por eso y porque contradice una regla que la misma prueba ya tenía: «la misma hoja que se vuelve a dibujar no se mueve». Se puede revertir solo.
  2. R2-09 en Progreso B choca con 6l F4 (punto 4 de arriba).
  3. No probé en un iPhone real.
- **Sesgos posibles:** confiar en el guion de la tanda anterior para las 32 resoluciones. Lo compensé con la comprobación de la sección 1, que mira las tres versiones del archivo y no los mensajes de commit.
