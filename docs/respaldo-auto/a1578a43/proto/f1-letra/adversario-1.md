# Adversario · F1 «Letra B (tres tamaños) con los cuatro arreglos» — informe

Worktree revisado: `/home/user/Homecoming/.claude/worktrees/carril-1` (rama `proto/carril-1`, commits `409ed07`, `98e924a`, `1415ca7` sobre `7e2ce8c`). No hice commits. Scripts propios en esta carpeta: `adv.py` (8 escenarios × 4 anchos/temas/idiomas; mide tamaño mínimo de texto visible, gris fuera de rótulos, desbordes, botones, pestañas, anillo, nota), `adv2.py` (base contra nuevo: toast, paso 1, anillo de «house», segundas líneas), `adv3.py` (columna del nombre en «Pagos de este mes»), `adv4.py` (título del paso 4 contra el círculo). Salida cruda: `adv-salida.json`. Capturas: `adv-*.png`. Logs de las pruebas: `adv-logs/`.

## 1. Spec 6l A, punto por punto

| Pide el spec | Estado | Evidencia |
|---|---|---|
| 14 rótulos / 17 lectura / 22 títulos de tarjeta | **Está** | CSS nuevo con `--t-rotulo/--t-lectura/--t-titulo`; medido 14/17/22 en las cuatro pestañas, 15 hojas y pasos 1, 4 y 5 |
| Nada bajo 14 px en ninguna pantalla ni hoja | **Casi**: dos excepciones | (a) el total del anillo de «Debés en total» baja a **12 px** cuando pasa de 11 caracteres (≥ ₡100,000,000; `fsz=tt.length>11?12:…` quedó sin tocar). (b) Los stickers que dibuja el código en Progreso llevan texto SVG a 4–8 px efectivos («homecoming No. 15», «8 HORAS»): es arte provisional, no interfaz; lo anoto, no lo cuento |
| Gris (`--muted`) solo en rótulos | **Está, con una grieta** | Fuera de `.money` (a propósito) y los chevrones «›», ningún texto gris pasa de 14 px. Pero la segunda línea de las filas de «Cuánto va a cada deuda este mes» (`.wz-row small.hint`) pasó de 13 px gris a **17 px en `--text`**, mientras la misma línea en «Tus deudas» (`.row-btn .name small`) quedó a 14 px gris: el mismo rótulo con dos tamaños en la misma pantalla |
| De 9–10 tamaños a 5–7 | **Está** | Medición del constructor (5–7); la mía coincide (14, 17, 22 más h1/.big) |
| Arreglo 1: «¿Qué es?» azul | **Está** | `.term-q{color:var(--accent)}`; medido 17 px azul en ES/EN |
| Arreglo 2: «Cambiar mi pago» y «¿Y si…?» en columna, ES y EN a 320/360/390/430 | **Está** | `btnrow col`; medidos a todo el ancho (234/274/304/344 px), una línea cada uno, en los 8 casos |
| Arreglo 3: clave de rescate fuera de la regla | **Está** | `.sync-key` no entra en la lista; 19 px monoespaciada con su espaciado (revisión del constructor, la confirmé en la hoja de Ajustes) |
| Arreglo 4: la cifra bajo el número grande sigue gris | **Está** | `.money` sube a 17 pero conserva `--muted` |
| `botonestest` y `margenestest` con la escala nueva | **Está** | Los corrí: pasan (abajo) |
| Nota del interés supuesto, en letra normal, en Hoy la primera vez y en la hoja de esa deuda | **Está** | `apr_note` ES/EN; 17 px `--text`; sale con la deuda de la bienvenida (20 %) y con «No la sé» (36.48 %); se apaga al cambiar la tasa (también si la persona escribe 20 a mano); editar solo el nombre la deja; `onbFinish` crea la marca |
| Texto exacto «Supuse un 20 % de interés al año. Si sabés tu tasa, cambiala en Deudas.» | **Está** | idéntico; EN «I assumed 20% interest a year. If you know your rate, change it in Debts.» |

Lo que el constructor marcó como SUPUESTO (nota mientras siga supuesta, no una sola vez; una frase para los dos casos; marca `aprAssumed`; etiquetas del anillo a 14; `label`/`.hint` a 17; rótulos que se parten a 320) me parece razonable y está dicho; no lo cuento como hallazgo.

## 2. Pruebas corridas (worktree, `CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome`), leídas valor por valor

- **botonestest.py**: exit 0. `fuera` y `cortado` vacíos en todas las 320/360/390 × día/noche; `errores` vacíos. `columnas` solo con los dos grupos permitidos (`on|>seg` en Ajustes; `term|card>hint methods-line` a 390). Sin assert fallido.
- **margenestest.py**: exit 0. 184 claves; `malos` vacío; `pad` (22,22) en las 128 hojas y (0,0) en Armá tu plan; alturas de campo solo {48} (120 campos); `fuera`, `anchos`, `dos` vacíos; `errores` vacíos.
- **v710.py**: exit 0. `layout_problems: []`; `errors_390/360/320: []`; los únicos `false` son los nueve `*_insurance_shown` de hojas que no son de préstamo (esperado).
- **invariantes.py**: exit 0 (la primera corrida en paralelo con otras dos salió 1 sin log; la repetí sola y pasó). i1–i8 true, `i6_leaks: []`, i18n es 780 / en 780 ok, deshacer ok, confirmación ok, recorrido ok, `errors: []`.
- **hoytest.py**: exit 0. Todo true; `errors_*` vacíos; `reel_aligned_*` true; `piggy_night_face` true.
- **v727test.py**: exit 0. 86 claves, ningún `false` ni lista no vacía (incluye `receipt_no_overflow_*` y `total_no_overflow_*` a 320).
- Pruebas no debilitadas: `git diff 7e2ce8c..HEAD --stat` toca solo `app/index.html`; ningún archivo de `pruebas/` cambió.
- Sin errores de consola en ninguno de mis escenarios (`errores: {}` en `adv-salida.json`).
- Otras verificaciones: `(?<` 0 veces; `apr_note` recibe `esc(d.apr)` en los dos usos; I18N con paridad; caché de `sw.js` sigue en v7.50 (el spec 6l E dice que se numera al unir: correcto no tocarlo).

## 3. Hallazgos

### BLOQUEA

**B1 · Paso 4 a 320 px en español: el título «La más pequeña primero» (22 px) se mete debajo del círculo de selección.**
Cómo: `loadDemo('cards')` (o cualquier ejemplo con dos caminos), Armá tu plan hasta el paso 4, 320 px. Medido con `adv4.py`: texto termina en x=268, el círculo `.wz-radio` empieza en x=260, misma altura → se solapan. En la base (`7e2ce8c`, 18.4 px) el texto terminaba en 230: lo introdujo este paso. A 360 y en inglés no choca. Evidencia: `adv-paso4-320-nuevo.png` (la «o» final bajo el círculo) contra `adv-paso4-320-base.png`; también se ve en la captura del constructor `capturas/cards-320-light-paso4.png`. Arreglo: `padding-right` en `.wz-opt-t` del ancho del círculo (o el círculo fuera del flujo del título). Ojo: Camino C (carril 2) reemplaza este paso, pero este paso no debe dejarlo roto.

**B2 · «Pagos de este mes» en Hoy a 320 px: la columna del nombre queda en 28–37 px y las palabras se parten letra por letra («Prés / tam / o de / la coop / erati / va», «Toda / s / mis / deu / das»).**
Cómo: Hoy, 320 px, cualquier ejemplo (`cards`, `small`, el de siempre en inglés, la deuda de la bienvenida). Medido con `adv3.py`: nombre 37 px de ancho y filas de 193–244 px de alto (base: 53 px y 109–154 px). A 360 queda en 77 px (base 93), tolerable. Ya venía mal en la base, pero la letra de 17 px en el monto y en el botón «Ya pagué» (109 px, antes 100) lo vuelve ilegible. Evidencia: `adv-paylist-320-nuevo.png` contra `adv-paylist-320-base.png`; `adv-cards-320-dark-today.png`, `adv-onb-320-dark-hoy-nota.png`, `adv-small-320-dark-today.png`. `botonestest` no lo ve porque mide botones, no la columna del nombre. Arreglo posible: a 320 esa fila en dos renglones (nombre a todo el ancho; monto y botón debajo), como ya hace la fila de «Hasta que te paguen».

**B3 · Nada bajo 14 px: el total del anillo de «Debés en total» baja a 12 px con 12 o más caracteres (deuda total ≥ ₡100,000,000).**
Cómo: `S=sample();S.debts[1].balance=150000000;S.debts[2].balance=95000000;shTotal()`. `adv.py` mide «₡245,620,000» a 12 px a 320/390/430. Código: `fsz=tt.length>11?12:tt.length>9?14:16` en `shTotal()` no se tocó. Un total de cien millones es una casa en Costa Rica (el ejemplo «house» da ₡50 M, que queda en 14). Evidencia: `adv-gigante-320-dark-total.png`. Arreglo: tope en 14 (`tt.length>11?14:…`) y, si no cabe, partir o reducir el espaciado.

**B4 · El mismo rótulo con dos tamaños: la segunda línea de las filas de «Cuánto va a cada deuda este mes» (Tu plan) quedó a 17 px en `--text`; la misma línea en «Tus deudas» a 14 px gris.**
Cómo: Deudas con `cards`; `adv2.py` mide `.wz-row small.hint` = 17 px `--text` y `.row-btn .name small` = 14 px `--muted` (base: 13 px gris las dos). Pasa porque `.hint` entró en la lista de lectura y pisa al `small`. Contradice la escala del spec (rótulos 14, gris solo en rótulos) y a 320 cada fila ocupa 4–5 renglones («Préstamo de la cooperativa / pagado el 8», «Celular a cuotas / mínimo ₡18,000 + ₡84,000 · vence el 10»). Evidencia: `adv-cards-320-dark-debts.png`, `adv-small-320-dark-debts.png`. Arreglo de una línea: `.wz-row small.hint{font-size:var(--t-rotulo);color:var(--muted)}`.

### MENOR

- **M1 · Toast angosto y alto a 320 en inglés**: «New achievement: Your plan built» en 160 × 97 px (base 160 × 62). El toast ya medía 160 de ancho en la base (`left:50%` sin `width:max-content` lo encoge a la mitad de la pantalla); con 17 px pasa de 3 a 4 renglones. Viene de antes; la letra lo agrava. `adv-toast-320-dark-en-nuevo.png` / `-base.png`.
- **M2 · Paso 1 de Armá tu plan**: las deudas ya anotadas («Préstamo de la cooperativa · ₡244,950») se recortan con «…» a 320 (antes a 15 px también, menos). No es desborde (tiene `text-overflow:ellipsis`); `adv-wiz1-320-dark-nuevo.png`.
- **M3 · Texto bajo 14 px dentro de los stickers que dibuja el código** (Progreso, 4–8 px efectivos en «homecoming No. NN» y «8 HORAS»). Es arte provisional hasta que lleguen los de Astra (regla 8: el código no dibuja ilustraciones, y esos se van). Lo dejo dicho para que nadie lo cuente como «nada bajo 14» cumplido a ciegas.
- **M4 · La nota con «No la sé»** dice «Supuse un 36.48 % de interés al año» y además sigue el próximo paso «Revisá una tasa» y «(el máximo legal)» en las filas: tres veces lo mismo en Hoy. El constructor lo declaró (SUPUESTO 2). Decisión de Wilmer, no error.
- **M5 · Con varias deudas con tasa supuesta**, la nota de Hoy habla de una sola («Supuse un 20 %») sin decir cuál; «cambiala en Deudas» alcanza. Opinión.
- **M6 · Hojas a 320 con nombres largos** («Préstamo personal del Banco Nacional de Costa Rica número 3 refinanciado…»): todo cabe y se parte, pero las filas de «Debés en total» ocupan 10 renglones (`adv-largos-320-dark-total.png`). Igual que antes en proporción; la letra lo alarga.
- **M7 · `.btn.soft` 54 px y `.btn` 52 px en la columna nueva** (borde de 1 px); el constructor lo anotó; venía de antes (50/52).

## 4. Lo que está bien y lo probé a propósito

320 px de noche con «Tarjeta cara» y «Muchas deudas pequeñas», una sola deuda, sin gastos básicos, nombres largos, inglés a 320 y 390, la deuda de la bienvenida, «No la sé», totales gigantes: en todos, mínimo 14 px (salvo B3 y M3), ningún texto gris fuera de rótulos (salvo B4 al revés: un rótulo que dejó de ser rótulo), `scrollWidth` igual al ancho de pantalla, cero errores de consola. El anillo en inglés («You owe / in total») en dos líneas no toca el aro (`adv-cards-320-dark-en-total.png`). La nota del interés: aparece y desaparece como debe (`nota-tras-nombre: true`, `nota-tras-tasa: false`, `nota-20-a-mano: false`, `onbFinish-marca: true`). Los campos miden 48 px en las 128 hojas. Las pestañas a 14 px caben a 320 en ES y EN sin recorte.

## 5. Veredicto

No está listo para dar por cerrado: B1 lo introdujo este paso y es visible en el ejemplo de referencia a 320; B2 era un problema viejo que la letra nueva convierte en texto partido letra por letra en la pantalla principal; B3 y B4 son dos grietas chicas en las dos reglas centrales del spec («nada bajo 14», «gris solo en rótulos»), cada una de una línea. Los cuatro arreglos y la nota del interés están bien hechos y las seis pruebas pasan con valores leídos.
