# Adversario · verificación 3 · Carril 2, paso 1: Puerta única + Ajustes B + bolsa de plata (spec 6l A: F4, F5, F6)

Worktree: `/home/user/Homecoming/.claude/worktrees/carril-2` (rama `proto/carril-2`), **HEAD `d7be5a5`**. Árbol limpio. No hice commits ni push.
La verificación 1 (4 bloqueantes) quedó guardada en `adversario-1.md`; la 2 (0 bloqueantes, sobre `49fab52`) en `adversario-2.md`.
Desde la 2 entraron 10 commits de otros pasos del carril (paso 4 «Camino C», «Sin apodos» D3-A y compra a cuotas). Esta vuelta revisa que **el paso F4/F5/F6 siga entero en el HEAD actual**, con lo que esos commits sumaron.

**Veredicto: no hay bloqueantes.** Quedan solo menores, y ninguno es nuevo de este paso.

## 1. Spec 6l contra el código del HEAD

| Lo que pide el spec | Estado en `d7be5a5` |
|---|---|
| F4 · `.door`: 44 px, 17 px (escala B), azul `--accent`, flecha, se toca la fila | **Está.** CSS l. 139–145; `door()` l. 1353 (la flecha lleva `aria-hidden`). Medí 36 casos a 320 px (7 ejemplos, una deuda y nombres largos, día y noche, ES y EN): todas las puertas miden 44 px y 17 px, la flecha queda dentro de la pantalla y nada de una puerta baja de 14 px. |
| F4 · puertas en Hoy, Deudas, Tu plata y «¿Cómo funciona esta pantalla?» | **Está.** Los pasos que vinieron después también la usan: «¿Por qué este orden? ›» en Deudas y «Mejor empezar por {name} ›» y «¿Cuál me conviene? ›» en el paso 4. |
| F5 · idioma y tema arriba | **Está.** Es lo primero en la hoja a 320 (`adv3-_collage-ajustes.png`). |
| F5 · nombre y tus números con un solo «Guardar» | **Está.** |
| F5 · «Tu respaldo ›» sin estado | **Está.** El texto de la puerta es solo «Tu respaldo» y la flecha. |
| F5 · «Más ›» (no «Datos»), y el subtítulo sin «borrar todo» | **Está.** El subtítulo es «Moneda, ejemplos, archivos y recorrido». |
| F5 · Más: moneda, ejemplos, archivos, recorrido y de último «Borrar todo» en `--red` como texto | **Está.** Ahora son 7 ejemplos: entró «Compras a cuotas» y cabe a 320. |
| F5 · las hojas de 6j siguen iguales detrás de la puerta | **Está.** `synctest` da 39 `true` y 0 `false`. |
| F6 · bolsa amarrada con trazo SVG, el mismo stroke y el símbolo como `<text>` dinámico | **Está.** ₡→¢, $→$, €→€, £→£, MX$→$, y cambia al instante desde «Más». El `<svg>` lleva `aria-hidden`. |
| Reglas: `(?<` / I18N / `esc()` | `(?<` aparece 0 veces. I18N tiene 809 claves en ES y 809 en EN (`ok true`). Un nombre de deuda con `<b>x</b>` se ve como texto y un nombre con `<img onerror>` no se ejecuta. |

## 2. Pruebas que corrí sobre `d7be5a5`, leídas valor por valor

Usé `CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome`. Las salidas están en `adv3-out-*.txt`.

| Prueba | Resultado leído |
|---|---|
| `botonestest.py` | `fuera []` y `cortado []`. La única `columnas` es `on\|>seg` (idioma y tema), que está PERMITIDO. `*-errores []` y el assert pasa. |
| `nametest.py` | 25 `true`, 0 `false`, `errors_* []`, `layout []`. |
| `journey.py` | Todo `true`. `reset_label` dice «Borrar todo y empezar de cero» y `after_reset_welcome` da `true`. `toggle_failures []`, `errors []`. |
| `v710.py` | Solo los 9 `*_insurance_shown` en `false`, que es lo esperado (pólizas solo en préstamos). `layout_problems []`, `errors_390/360/320 []`. |
| `invariantes.py` | i1–i8 en `true`, `i6_leaks []`, i18n 809/809 `ok`. Undo, confirmación y recorrido ok. `errors []`. |
| `synctest.py` | 39 `true`, 0 `false`. `off_block`, `key_fits_320`, `reset_says_copy_stays` y `deleted_on_server` en `true`. `errors []`. |
| `v727test.py` | 83 `true`, 0 `false`, `errors_* []`. |
| `v729test.py` | 88 `true`, 0 `false`, `errors_* []`. |
| `v734test.py` | 41 `true`, 0 `false`. `tab_named_tu_plata` y `english_tab` en `true`. |
| `cuotastest.py` | Sale con 0. Los `false` son datos de las deudas, no resultados, y el assert pasa. Es de otro paso; la corrí para ver que la puerta y «Más» no rompan nada. |

## 3. Intentos de romperlo (mis guiones)

- `adv3_rompe.py` (`adv3-resultados.json`, 1185 valores): da lo mismo que en la verificación 1. Lo único distinto es la puerta nueva «¿Por qué este orden?», que también mide 44 px y 17 px. `func-errors []`.
- `adv3_extra.py`: nombre accesible de las pestañas, Enter en la puerta, «Cambiar» al campo exacto, idioma dentro de Ajustes, cinco monedas, atrás del navegador desde «Más» a Ajustes y de ahí cerrado, «Tu respaldo» a 320 de noche sin desbordes, y «Borrar todo» que pregunta. En inglés con «Tarjeta cara» los números cuadran: Hoy = Tu plata = recibo (₡93,750) y Deudas = anillo (₡8,931,138). `errors_* []`.
- `adv3_scroll.py`: «Más» y «Tu respaldo» abren con `scrollTop 0` a 430, 390 y 320, con el título a la vista.
- `adv3_demos.py` (nuevo): los 7 ejemplos, una sola deuda y cinco nombres de 60 caracteres con HTML, a 320 de día y de noche, en ES y EN. Revisé las 4 pestañas, Ajustes, «Tu respaldo» y «Más», cada una al fondo. Resultado: **0 desbordes, 0 puertas fuera de medida, 0 textos de puerta bajo 14 px, 0 errores de consola**. «Te quedan» es igual en Hoy, Tu plata y el recibo, y «Debés en total» es igual a `totalDebt()` en los 36 casos.
- `grep`: no quedan «Respaldo y otros teléfonos», `set_sync_h`, `card-link`, `class="how"` sin puerta ni claves de I18N con «›» (solo `sy_install`, «Compartir › Agregar a inicio», que es una ruta de menú).
- Las pruebas no se debilitaron. Conté `R[` y `assert` en las 14 pruebas que se editaron desde `7e2ce8c`: todas tienen el mismo número o más (v727test pasó de 72 a 80). Lo de este paso solo cambió selectores (verificación 2). Lo que entró después (paso 4 y D3-A) cambia selectores de `wz-opt` a `wz-sug`, y `botonestest` es ahora más estricto: `PERMITIDO` perdió `methods-line`.

## 4. Hallazgos

### BLOQUEA
Ninguno.

### MENOR
- **M1 (sigue, espera a Wilmer, regla 1)** · `until_gap` dice «…Tocá para ver de dónde sale.» / «…Tap to see where it comes from.», pero la tarjeta ya no se toca: lo que se toca es la puerta, justo debajo. Propuesta: quitar la segunda frase.
- **M2 (sigue)** · El símbolo de la bolsa mide 9,5 px dentro de un ícono de 26 px. Se lee de día y de noche, activo y apagado (`adv3-_collage-nav.png`). Hay que anotarlo en la unión como excepción a «nada bajo 14 px».
- **M6 (sigue, viene de la base)** · Los `.hint` de Ajustes y «Más» miden 13 px; ahora son 10 textos, porque se sumó «Compras a cuotas». Los sube F1, en el carril 1.
- **M7 (opinión)** · Al volver de «Más» o «Tu respaldo», Ajustes queda arriba y las puertas quedan al fondo.
- **M8 (nuevo, viene de la base, fuera de este paso)** · Con «Tarjeta cara» a 320, la lista «Pagos de este mes» de Hoy parte los nombres sílaba por sílaba («Présta / mo de / la / cooper / ativa ›»). Se ve en `adv3-today-cards-320-dark.png`. El diff del paso no toca `#payList`. Lo reemplaza Hoy A (F4), pero conviene mirarlo en la unión.
- `.card-tap` sigue en CSS y en el manejador de teclado sin que nadie lo use. Se dejó así para no borrar lo que funciona; se puede limpiar en la unión.

## 5. Capturas (escala 2×; las miré)
- `adv3-{hoy,deudas,plata,ajustes,ajustes-fondo,mas,mas-fondo,respaldo,nav}-{base,cards}-{430,320}-{light,dark}.png`
- `adv3-{today,debts,savings,progress}-{cards,one,longname}-320-{dark,light}.png`
- `adv3-{settings,sync,more}-fondo-cards-320-{dark,light}.png`
- Collages: `adv3-_collage-ajustes.png`, `adv3-_collage-tabs.png` y `adv3-_collage-nav.png`.

El aviso «Logro nuevo: Tu plan armado» que tapa algo en varias capturas es la tostada de cargar el ejemplo: desaparece sola y viene de antes.

## Cómo llegué aquí
- **Supuse** que «Try again» pedía revisar otra vez el paso sobre el HEAD actual. La rama avanzó 10 commits de otros pasos desde mi verificación 2, y esos commits podían romper las puertas, Ajustes o la bolsa.
- **Pesé más** las pruebas de la suite y las medidas por programa (36 casos nuevos) que la lectura del código.
- **Dudas:**
  - no reviso a fondo los cambios de pruebas de los otros pasos (paso 4 y cuotas): les toca a sus adversarios;
  - el «¢» de 9,5 px sigue sin probarse en un iPhone real.
- **Sesgo posible:** soy el mismo modelo que construyó y que ya verificó dos veces. Por eso corrí todo otra vez en vez de fiarme de las salidas anteriores.
