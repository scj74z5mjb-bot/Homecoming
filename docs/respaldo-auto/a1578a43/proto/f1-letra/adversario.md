# Adversario · F1 «Letra B (tres tamaños) con los cuatro arreglos» — informe consolidado

Worktree: `/home/user/Homecoming/.claude/worktrees/carril-1` (rama `proto/carril-1`). No hice commits ni push. Tres pasadas:

- **Verificación 1** (HEAD `1415ca7`, commits del paso `409ed07`, `98e924a`, `1415ca7` sobre `7e2ce8c`): 4 bloqueantes y 7 menores. Texto completo en `adversario-1.md`.
- **Verificación 2** (HEAD `68f1d83`, ronda 1 del constructor `4366e7c`, `04cab2e`, `2945d4d`, `77bf3ed`, `0a958cf`, `68f1d83`): los 4 bloqueantes arreglados. Texto completo en `adversario-2.md`.
- **Verificación 3 (esta, HEAD `c8cb991`)**: la rama siguió con F3, Hoy A y el nombre al llegar a Hoy encima de F1. Volví a correr las seis pruebas y mi barrido para ver si lo de F1 sigue en pie con lo que vino después. Logs en `adv3-logs/`, barrido `adv7.py` → `adv3-logs/adv7.json`, capturas `adv-r3-*.png`.

## 1. Diff del paso contra el spec 6l A

Commits de F1: `409ed07`, `98e924a`, `1415ca7`, `4366e7c`, `04cab2e`, `2945d4d`, `77bf3ed`, `0a958cf`, `68f1d83`. Solo tocan `app/index.html` (CSS al final de `<style>`, `vDebts()`, `shTotal()`, `aprAssumed()`, `onbFinish`, `debtSave()`, `vToday()`, `shHist()`, I18N `apr_note`). Ningún archivo de `pruebas/` cambió en esos commits.

| Pide el spec | Estado en HEAD `c8cb991` | Evidencia |
|---|---|---|
| 14 rótulos / 17 lectura / 22 títulos | Está | `--t-rotulo/--t-lectura/--t-titulo`; lo que agregaron los pasos de después usa esas mismas variables (`git diff 68f1d83..HEAD`: solo `var(--t-rotulo)`, `var(--t-lectura)` y un `1.25rem`) |
| Nada bajo 14 px en ninguna pantalla ni hoja | Está en la interfaz | `adv7.py`: mínimo 14 px en 8 escenarios × 4 combinaciones de ancho, tema e idioma, 4 pestañas, 19 hojas (incluye `shMonth`, `shFundLog`, `shMethod`, `shSyncKey`) y pasos 1, 4 y 5. Lo único bajo 14 son los textos SVG de los stickers que dibuja el código en Progreso (M3, arte provisional) |
| Gris solo en rótulos | Está | Fuera de `.money` (a propósito) y los «›», ningún texto gris pasa de 14,5 px |
| De 9–10 tamaños a 5–7 | Está | Medición del constructor (5–7); la mía coincide |
| «¿Qué es?» azul | Está | `.term-q{color:var(--accent)}`, 17 px |
| «Cambiar mi pago» y «¿Y si…?» en columna, ES y EN, 320/360/390/430 | Está | `btnrow col`; 234/274/304/344 px de ancho, una línea cada uno, 52 px de alto los dos |
| Clave de rescate fuera de la regla | Está | `.sync-key` 19 px monoespaciada con su espaciado; `shSyncKey` medido sin desbordes |
| Cifra bajo el número grande sigue gris | Está | `.money` 17 px `--muted` |
| `botonestest` y `margenestest` con la escala nueva | Está | Pasan (abajo) |
| Nota del interés supuesto, letra normal, en Hoy y en la hoja de la deuda | Está, también después de Hoy A | 17 px color `--text` dentro de `#hoursCard` (la tarjeta chica de Hoy A) y en `shHist`; 20 % con la deuda de la bienvenida, 36.48 % con «No la sé»; EN «I assumed 20% interest a year. If you know your rate, change it in Debts.». Se apaga al cambiar la tasa (también con 20 escrito a mano), se queda al cambiar solo el nombre; `onbFinish` crea la marca. Captura `adv-r3-onb-320-dark-hoy-nota.png` (la miré) |

## 2. Pruebas corridas por mí en HEAD `c8cb991` (`CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome`), leídas valor por valor

- **botonestest.py**: exit 0. `fuera` y `cortado` vacíos en 320/360/390 × día/noche; `errores` vacíos; `columnas` solo trae los dos grupos permitidos de siempre (`on|>seg` Español/Claro en Ajustes; `term|card>hint methods-line` Bola de nieve/Avalancha a 390).
- **margenestest.py**: exit 0. 184 claves; `malos`, `fuera`, `anchos`, `dos` y `errores` vacíos.
- **v710.py**: exit 0. `layout_problems: []`; `errors_*: []`; los únicos `false` son los nueve `*_insurance_shown` de hojas que no son de préstamo (esperado).
- **invariantes.py**: exit 0. i1–i6 e i8 `true`; `i6_leaks: []`; i18n es 791 / en 791 `ok: true`; deshacer 6→5 pagos (9,003,000 → 9,200,000) ok; confirmación cancela (`still: 3`); recorrido ok; `errors: []`.
- **hoytest.py**: exit 0. 48 claves, ninguna `false` ni lista con contenido.
- **v727test.py**: exit 0. 86 claves, ninguna `false` ni lista con contenido (incluye las hojas a 320: `receipt_no_overflow_*`, `total_no_overflow_*`).
- **Mi barrido `adv7.py`**: `errores: {}` (cero errores de consola y de página). Anillo de «Debés en total» a 14 px en todos los casos, también con ₡245,620,000 y con «You owe / in total» en dos líneas. Aviso flotante EN a 320: 284 × 46, una línea.

## 3. Lo que intenté para romperlo

320 px de noche con «Tarjeta cara» y «Muchas deudas pequeñas»; una sola deuda; sin gastos básicos; nombres de deuda de 90 caracteres; inglés a 320 y 390; la deuda de la bienvenida; «No la sé»; totales de cien millones o más. Además: `(?<` 0 veces; `apr_note` recibe `esc(a.apr)` en Hoy y en la hoja; paridad I18N; los pasos que vinieron después no meten tamaños fuera de la escala; la regla `#payList` bajo 390 px sigue aplicando porque `shMonth()` (Hoy A) conserva `id="payList"`; Armá tu plan no pierde la marca porque deja fuera la deuda de la bienvenida (`wizOpen` filtra `isOnbDebt`). Pruebas no debilitadas por F1: ningún commit del paso toca `pruebas/`. Los cambios en `pruebas/` que hay en la rama (`7e2ce8c..HEAD`) son de F3 y Hoy A; los revisan sus adversarios.

Notas sobre mi barrido (no son hallazgos): `shPay('d1')` da error en «cards», «small» y «onb» porque esos ejemplos no tienen una deuda con id `d1` (es mi script, no la app). En el paso 1 de Armá tu plan, el rango del texto de las deudas anotadas pasa del ancho, pero está recortado con `text-overflow:ellipsis` y `scrollWidth` = ancho de pantalla (M2, igual que antes).

## 4. Hallazgos

### BLOQUEA
Ninguno. Los cuatro de la verificación 1 (B1 título del paso 4 bajo el círculo a 320; B2 nombres partidos letra por letra en «Pagos de este mes»; B3 total del anillo a 12 px; B4 segunda línea de «Cuánto va a cada deuda» a 17 px `--text`) siguen arreglados en HEAD.

### MENOR
- **M2** Paso 1 de Armá tu plan: las deudas ya anotadas se recortan con «…» a 320 (venía de antes; Camino C y F2 rehacen ese paso).
- **M3** Texto de 4–8 px dentro de los stickers que dibuja el código en Progreso («homecoming No. 15», «8 HORAS»). Es arte provisional hasta los de Astra (regla 8). «Nada bajo 14» se cumple en la interfaz, no dentro de esos SVG.
- **M4** Con «No la sé», Hoy dice lo mismo en la nota y en el próximo paso «Revisá una tasa». Decisión de Wilmer (SUPUESTO 2 del constructor).
- **M5** Con varias deudas con tasa supuesta, la nota habla de una sola sin decir cuál. Opinión.
- **M6** «Debés en total» a 320 con nombres larguísimos: filas de muchos renglones, sin desborde.
- **M8** «Borrar todo y empezar de cero» a 320 en español pasa a dos líneas (Ajustes B lo rehace).
- **M9** Avisos flotantes largos en español a 320 ocupan 3–4 renglones (`fund_week_toast` 288 × 97).
- **M10** Con más de 15 caracteres (montos de billones), el total del anillo toca el aro. Monto irreal; declarado por el constructor.
- **M11 (nuevo, a la vista con Hoy A)** La regla «la cifra bajo el número grande sigue gris» quedó atada a `.money`, que ahora vive en la tarjeta chica de horas. El número grande de Hoy ahora es el pago, y lo que va debajo («Préstamo de la cooperativa / Toca pagar el 8») sale en `--text`. No contradice el spec (Hoy A es otro paso), pero conviene que Wilmer lo vea al revisar Hoy A.

## 5. Veredicto
F1 · Letra B está bien: lo que pide el spec 6l A está, sigue en pie con los pasos que vinieron después, las seis pruebas pasan con los valores leídos, ninguna prueba se debilitó y no encontré bloqueantes. Quedan nueve menores, ninguno contra el spec ni contra CLAUDE.md.
