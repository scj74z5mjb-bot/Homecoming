# EN-03-T1 · ronda 2 · «Lo que sigue» y «Me cayó plata extra» vuelven sin recargar

**Qué pasaba.** `justPaid` se ponía en `true` en «Ya pagué» y no bajaba hasta recargar. Mientras siguiera en `true`, Hoy escondía la tarjeta «Lo que sigue» con sus dos botones y mostraba el consejo. En toda la app quedaban 0 botones «Me cayó plata extra».

**Qué rechazó el adversario en la ronda 1:**
1. El parche bajaba `justPaid` en el render de Hoy. Con eso, el tarrito de Progreso ya no rodaba después del pago (spec 6h, línea 613): reels 2 → 0.
2. Cualquier `render(true)` en Hoy borraba el consejo: tocar el tema o que llegara el respaldo del otro teléfono.

**Arreglo de ahora: dos líneas en `app/index.html`, sin texto nuevo**
- `render()`, línea 1281: `if(lastTab!==tab)justPaid=false;` va justo antes de `lastTab=tab;`. El consejo dura mientras sigás en Hoy, aunque toqués el tema, el logo o llegue el respaldo, porque ninguno de esos cambia de pestaña. Al venir de otra pestaña, incluido el atrás del navegador, vuelve la tarjeta.
- `payConfirm`, línea 1550: junto a `justPaid=true;` va `for(const k in rolled)delete rolled[k];`. Después de cada pago, cada pantalla rueda sus horas una vez (spec 6h), aunque `justPaid` ya se haya bajado. Es la línea que propuso el adversario.

Las dos líneas llevan el comentario `/* v7.51 · EN-03-T1 · … */`.

**Prueba nueva:** `pruebas/v751/en-03-t1.py`. Corre en ES y EN, reloj 2026-10-02 10:00, toques reales en la barra de pestañas. Mide `.reel` antes de que aterricen los carretes.
- **Sin parche** (con `git stash` de `app/index.html`): falla en «vuelta» con `justPaid True, extra 0, focus 0, tip True`.
- **Con el parche de la ronda 1:** falla en el paso del tema (`tip False`). Sin esa aserción, falla en Progreso (`reels 0`). La prueba atrapa las dos cosas que el adversario rechazó.
- **Con este parche:** pasa. Valores en ES y EN:

| momento | qué se ve |
|---|---|
| justo tras el pago | tip, focus 0, Hoy reels 6 |
| tema y `render(true)` | tip se queda |
| Progreso | reels 2 |
| Hoy de vuelta | extra 1, focus 1, sin tip, `justPaid` false |
| 2.º pago | tip; Deudas → Hoy: tarjeta de vuelta |
| Progreso | reels 2; la segunda visita reels 0 |
| recargar en Hoy | extra 1, sin tip |

Errores `[]`.

**Suites con el parche (leí los valores, no solo el código de salida):** hoytest, v725test, v727test, v729test, v734test, invariantes (i18n 779/779, i1–i8 true, deshacer ok), achtest (reel_present 2, reveal_reels 3), journey y mathcheck (240 + 400 escenarios, 0 diferencias). Todas dan 0 `false`, todos los `errors_*` en `[]` y ningún Traceback.

**Casos borde, comparados con v7.50** (`bordes.py`, `bordes.json`):
- Atrás del navegador: vuelve la tarjeta.
- Datos de ejemplo después de pagar: vuelve la tarjeta.
- Noche a 320 con «reducir movimiento»: sin carretes, el tarrito en texto (75), `scrollWidth` 320.
- Logo en Hoy: el consejo se queda.

Ningún caso tiene errores de consola.

**Cambio visible que sí hay, y por qué:** en v7.50, mientras `justPaid` quedaba pegado, Hoy y Progreso rodaban en cada visita hasta recargar. Ahora cada pantalla rueda una vez después de cada pago, como dice 6h («la primera vez que se abre cada pantalla en la sesión y después de cada pago»). Hoy rueda justo al pagar y no otra vez al volver. Lo mismo hacía la variante del adversario.

**Lo que no arreglé, a propósito:** «Borrar todo» después de un pago, y luego la bienvenida. El primer Hoy del plan nuevo sale con el consejo y sin tarjeta, igual que en v7.50 (medido: sin parche y con parche dan lo mismo, sin errores). Con el parche, la tarjeta vuelve al cambiar de pestaña; ya no hace falta recargar. Para que no salga el consejo de un pago borrado, se agrega `justPaid=false` en `case 'reset'`. Es otro hallazgo, fuera del mínimo de T1.

**Reglas:**
- Lookbehind `(?<`: 0.
- Cada texto reemplazado aparecía una sola vez (grep -c 1).
- I18N sin tocar (diff solo en las líneas 1281 y 1550).
- Sin texto visible nuevo.
- La matemática no cambia.
- `sw.js` sigue en v7.50; el caché se sube al cerrar v7.51.

El parche aplica limpio sobre `claude/dreamy-faraday-wt46rh` (9666926), comprobado con `git apply --cached --check` sobre un índice armado desde esa rama.

**Skills:** usé `code-review` (nivel bajo) sobre el diff: no encontró nada. Revisó solo `app/index.html`; la prueba nueva quedó fuera. Los demás no aplicaban, porque esto es un parche y no una página, un gráfico ni un documento.

**Un error mío:** al lanzar suites en paralelo con una variable mal puesta, dejé cinco archivos sueltos en la raíz: `/exit.txt`, `/v725test.txt`, `/invariantes.txt`, `/achtest.txt` y `/mathcheck.txt`. Cada uno trae una línea de «can't open file». No pude borrarlos porque el sistema bloquea `rm` en `/`. Hay que borrarlos a mano.

## Cómo llegué aquí
- **Qué supuse.** Que «una sola vez» en el spec 6b significa «la visita a Hoy en que pagaste», no «el primer render». Cambiar de pestaña es lo único que la termina. Así se resuelven las dos objeciones con una condición, y es la alternativa que sugirió el adversario.
- **Qué pesé más.** La letra de 6h sobre los carretes, más que dejar idéntica la animación de v7.50. Esa animación rodaba sin parar por el mismo bug.
- **Por qué la condición sirve a cualquier pestaña y no solo al entrar a Hoy.** Para Hoy da lo mismo. En las otras pantallas, el borrado de `rolled` ya garantiza que ruedan una vez por pago.
- **Dudas.**
  - Wilmer podría preferir que el consejo dure más, toda la sesión, sin esconder la tarjeta. Eso cambia la hoja de Hoy y pide su decisión.
  - El caso de «Borrar todo» queda como estaba.
- **Sesgo posible.** La prueba la escribí yo, a la medida de mi arreglo. Para compensar, la corrí también contra el parche de la ronda 1 y contra v7.50, y las dos versiones fallan donde debían.
