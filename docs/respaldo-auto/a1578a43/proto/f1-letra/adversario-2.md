# Adversario · F1 «Letra B (tres tamaños) con los cuatro arreglos» — verificación 2 (ronda 1 del constructor)

Worktree revisado: `/home/user/Homecoming/.claude/worktrees/carril-1` (rama `proto/carril-1`, HEAD `68f1d83`; ronda 1 = `4366e7c`, `04cab2e`, `2945d4d`, `77bf3ed`, `0a958cf`, `68f1d83` sobre `1415ca7`). No hice commits. Diff de la ronda 1: solo `app/index.html`, 7 líneas más y 3 menos (CSS y una línea de `shTotal()`); `pruebas/` sin cambios desde `7e2ce8c` (`git diff 7e2ce8c..HEAD --stat -- pruebas/` vacío: ningún assert ni caso tocado). Scripts de esta ronda en esta carpeta: `adv2.py`, `adv3.py`, `adv4.py` repetidos (B1, B2, B4, toast), `adv5.py` (fila de pagos a 320/360/375/389/390/430 en ES/EN con una fila pagada de verdad, todos los `.btn` de 4 pestañas, 15 hojas y 5 pasos a 320/430, los 17 textos de toast en ES/EN a 320, anillo con 12/19/20 caracteres), `adv6.py` (botones de dos líneas, base contra nuevo) y `adv.py` (barrido de 8 escenarios × anchos/temas/idiomas). Salidas en `adv2-logs/`. Capturas nuevas: `adv-r2-*.png`.

## 1. Lo que marqué en la verificación 1: ¿quedó arreglado?

| Hallazgo | Estado | Evidencia (medido por mí, esta ronda) |
|---|---|---|
| **B1** paso 4 a 320 ES: título bajo el círculo | **Arreglado** | `adv4.py`: «La más pequeña primero» en 2 líneas, texto termina en x=113, círculo en 260, `overlap:false`; 320 EN, 360 ES, 390 EN una línea sin tocar (221/268/158 contra 261/300/330). CSS: `.wz-opt[role=radio] .wz-opt-t{padding-right:30px}`; `role="radio"` solo lo lleva la opción del paso 4 (una sola aparición en el código) |
| **B2** «Pagos de este mes» a 320: nombre en 28–37 px, letra por letra | **Arreglado** | `adv5.py`: a 320/360/375/389 el nombre mide 234/274/289/303 px (todo el ancho), **una línea** en `cards`, `small` y EN; monto a la izquierda (x=43) y «Ya pagué» pegado al borde derecho de la fila (`btn.r == row.r` = 277/317/332/346), 44 px de alto; la fila pagada con el botón real deja «₡55,000» tachado y ✓ a la derecha (107 px de alto). A 390 y 430 la fila sigue en una línea como antes. Capturas `adv-r2-paylist-320-es-dark.png`, `adv-r2-paylist-389-es-dark.png`, `adv-r2-paylist-390-en-light.png` (las miré: nada cortado, el ✓ y el botón alineados con el monto) |
| **B3** total del anillo a 12 px con ≥ 12 caracteres | **Arreglado** | `adv5.py`: «₡159,820,000» (12) a **14 px**, 85 px de ancho en el hueco de 106; `adv.py` escenario `gigante` ya no lista ningún `<text>` del anillo bajo 14. Código: `fsz=tt.length>9?14:16` |
| **B4** segunda línea de «Cuánto va a cada deuda» a 17 px `--text` | **Arreglado** | `adv2.py`: `.wz-row small.hint` y `.row-btn .name small` las dos `14px rgb(207,210,220)` de noche; Deudas a 320 pasa de 3159 a 3048 px de alto |
| **M1** toast de 160 px a 320 | **Arreglado** | `adv2.py`: «New achievement: Your plan built» 283 × 46, una línea (antes 160 × 97). `adv5.py`: los 17 textos de toast en ES y EN a 320 caben en ≤ 288 px (90 vw), centrados (16–304) |
| **M7** `.btn.soft` 54 y `.btn` 52 | **Arreglado** | `adv5.py`: en las 4 pestañas, 15 hojas y 5 pasos a 320 y 430, ES y EN, todo `.btn` con texto mide 44 (small) o 52, salvo los que ya se partían en dos líneas en la base (abajo) |
| M2, M3, M4, M5, M6 | Sin cambio, declarados por el constructor | Los acepto: M2 y M6 los rehace un paso posterior; M3 es arte provisional; M4 y M5 son decisión de Wilmer |

## 2. Spec 6l A, punto por punto (vuelto a revisar con HEAD)

Igual que en la verificación 1: escala 14/17/22 (medida), nada bajo 14 px en la interfaz (mínimo 14 en los 8 escenarios × 4 anchos/temas/idiomas, 4 pestañas, 15 hojas, pasos 1, 4 y 5; lo único bajo 14 son los textos SVG de los stickers de código, M3), gris solo en rótulos (fuera de `.money` y los chevrones «›», ningún texto gris pasa de 14 px), los cuatro arreglos (azul 17 px en «¿Qué es?»; «Cambiar mi pago» y «¿Y si…?» a 234/274/304/344 px una línea cada uno en ES y EN; clave de rescate 19 px monoespaciada; `.money` gris), la nota del interés en Hoy y en la hoja («Supuse un 20 % …» con la deuda de la bienvenida, «36.48 %» con «No la sé»; se apaga al poner la tasa, también si escribe 20 a mano; `onbFinish` crea la marca). `botonestest` y `margenestest` corridos con la escala nueva (abajo). Caché de `sw.js` en v7.50: correcto, se numera al unir (6l E).

## 3. Pruebas corridas (worktree, `CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome`), leídas valor por valor (`adv2-logs/*.log`)

- **botonestest.py**: exit 0. `fuera` y `cortado` vacíos en 320/360/390 × día/noche; `*-errores` vacíos; `columnas` solo los dos grupos permitidos (`on|>seg` «Español/Claro» en Ajustes; `term|card>hint methods-line` «Bola de nieve/Avalancha» a 390).
- **margenestest.py**: exit 0. 184 claves; `malos`, `fuera`, `anchos`, `dos` y los 8 `*-errores` vacíos; `pad` (22,22) en las hojas; `alturas` solo `{"48": n}` en las 176 entradas con campos.
- **v710.py**: exit 0. `layout_problems: []`; `errors_390/360/320: []`; los únicos `false` son los nueve `*_insurance_shown` de hojas que no son de préstamo (esperado); el resto `true`.
- **invariantes.py**: exit 0. i1–i6 e i8 `true`; `i6_leaks: []`; i18n es 780 / en 780 `ok: true`; deshacer 6→5 pagos (saldo 9,003,000 → 9,200,000) ok; confirmación cancela (`still: 3`); recorrido ok; `errors: []`.
- **hoytest.py**: exit 0. Todas las claves `true`; `errors_*` vacíos; `reel_aligned_light/dark` true; `piggy_night_face` true; orden de Hoy H1 → lead → how → focus-card → hoursCard → stepsCard → untilCard → payList.
- **v727test.py**: exit 0. 86 claves, ninguna `false` ni lista con contenido; incluye `receipt_no_overflow_*` y `total_no_overflow_*` a 320 (base_390, house_320, tight_320) y `method_sheet_matches_plan`.
- Mis scripts: `errores: {}` / `errs: []` en todos (cero errores de consola y de página); `(?<` 0 veces; `apr_note` sigue recibiendo `esc()`; el toast usa `textContent`; la única línea de JS tocada en la ronda 1 (`fsz`) no toca texto del usuario.

## 4. Lo nuevo que busqué en la ronda 1 y qué dio

- **Fila de pagos en el límite 389/390** (`adv5.py`): a 389 va en dos renglones y a 390 en uno; en los dos el botón queda dentro de la fila y el monto no se parte. A 390 en inglés «Préstamo familiar ›» se parte en dos líneas con «›» solo en la segunda (`adv-r2-paylist-390-en-light.png`): ya era así antes del paso (la fila de una línea no cambió a 390), no lo cuento.
- **Botones de dos líneas** (`adv6.py`, base contra nuevo, 320 y 430, ES y EN): los mismos que en la base (`Recordármelos en el calendario`, `Revisar mi plan paso a paso`, `Seguir con «La más pequeña primero»`, `Descargar respaldo`/`Exportar pagos (CSV)` a 430, `Erase everything…` en EN), 76 px en vez de 75. Uno nuevo: **«Borrar todo y empezar de cero»** a 320 en español ahora se parte en dos líneas (antes cabía en una); no se corta ni desborda. En la base a 430 EN «Change my payment»/«What if…?» medían 75 px desparejos (168/166); con la columna nueva los dos miden 52 × 344.
- **Toasts** (`adv5.py`): el más largo en español a 320, `fund_week_toast` («¡Ya tenés una semana de lo básico guardada! Siguiente paso: …»), ocupa 288 × 97 px, 4 renglones; `pay_toast`, `sy_err_net`, `sy_gone`, `restore_bad`, `rem_done`, `demo_loaded` 3 renglones. Antes de la ronda 1 eran peores (160 px de ancho). Sin recorte.
- **Anillo con montos imposibles**: con 19–20 caracteres (₡24 billones, ₡240 billones) el total a 14 px mide 130–137 px de los 106 del hueco y toca el aro, y las filas de la tabla a 320 se parten letra por letra (`adv-r2-ring16-320-dark.png`). El constructor lo declaró (SUPUESTO 6: hasta 15 caracteres cabe). Un total así no existe para una persona en Costa Rica; menor.
- **`.btn.soft.small` con `padding:9px 15px`**: el borde queda dentro y mide 44 como `.btn.small`; medido en «Ya pagué» (107 × 44 ES, 76 × 44 EN), «Me cayó plata extra» (189 × 44), «Deshacer el último pago».
- **Progreso, nombres largos, una deuda, sin básicos, «No la sé», bienvenida, inglés a 320 y 390**: igual que en la verificación 1; nada nuevo.

## 5. Hallazgos

### BLOQUEA
Ninguno. Los cuatro bloqueantes de la verificación 1 están arreglados y demostrados con medidas; la ronda 1 no rompió nada que las seis pruebas o mis barridos detecten; ninguna prueba se debilitó.

### MENOR
- **M8 (nuevo)** · «Borrar todo y empezar de cero» en Ajustes a 320 px, español, ahora en dos líneas (76 px); antes de F1 cabía en una. Cabe y no se corta; Ajustes B (carril 2) rehace esa hoja.
- **M9 (nuevo)** · Toasts de 3–4 renglones a 320 en español con la letra de 17 px (`fund_week_toast` 288 × 97). Legibles y centrados; viene del tamaño nuevo, no de un error.
- **M10 (nuevo, declarado por el constructor)** · Anillo de «Debés en total» con más de 15 caracteres: el total toca el aro. Monto irreal.
- M2, M3, M4, M5, M6 de la verificación 1 siguen como quedaron (ver §1).

## 6. Veredicto

Listo para dar por cerrado F1 · Letra B: lo que pide el spec 6l A está, los cuatro bloqueantes que encontré están arreglados con medidas que repetí yo mismo, las seis pruebas pasan con todos los valores leídos y ningún archivo de `pruebas/` cambió. Lo que queda son tres menores nuevos (M8–M10) y los cinco menores declarados, ninguno contradice el spec ni CLAUDE.md.
