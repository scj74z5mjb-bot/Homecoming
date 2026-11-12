# F5 · Hoy vuelve a rodar las horas en cada render(true) después de pagar

**Veredicto: confirmado. No es regresión de v7.51. Gravedad baja.** Hay parche de una línea, con prueba.

## Qué dice el hallazgo
`render()` (app/index.html:1295 en 67d7f8b) rueda los carretes si `!rolled[tab]||justPaid||rollNext`. Desde EN-03-T1, `payConfirm` ya vacía `rolled`, así que cada pantalla rueda una vez por pago. Pero `justPaid` sigue en true mientras la persona no cambie de pestaña. Entonces cada `render(true)` de Hoy vuelve a rodar las horas: tocar el tema, que llegue el respaldo, el cambio de día (`dayCheck`), guardar lo básico, etc.

## Código
- `||justPaid` en la condición viene de `ccc7fa1` (2026-09-26, la subida original). No lo trajo v7.51.
- v7.51 (`d076565`, EN-03-T1) agregó `justPaid=false` al cambiar de pestaña y `for(const k in rolled)delete rolled[k]` en `payConfirm`. Su comentario dice «cada pantalla rueda sus horas una vez (spec 6h), aunque justPaid ya no quede encendido». Con `||justPaid` todavía en la condición, Hoy no cumple ese «una vez».
- Spec 6h (línea 615): ruedan «la primera vez que se abre cada pantalla en la sesión y después de cada pago». No dice nada de volver a rodar al tocar el tema.
- Pagar solo se puede desde Hoy (`data-action="pay"` solo está en `vToday`, líneas 1302 y 1312). «Deshacer» solo está en Progreso, y para llegar ahí se cambia de pestaña, lo que ya baja `justPaid`. Quitar `||justPaid` no cambia Deshacer.
- El adversario 2 de EN-03-T1 ya lo había anotado como observación 4 («v7.50 hacía lo mismo»).

## Reproducción (`repro.py`, reloj fijo 2026-10-02 10:00, `loadDemo('base')`, 390 px)
Cuento las llamadas a `slotRoll` (la envuelvo) y los `.reel` en `#view` 150 ms después de cada acción.

| momento | HEAD 67d7f8b | v7.50 9666926 |
|---|---|---|
| control: tema en Hoy, antes de pagar | 0 llamadas, 0 reels | 0, 0 |
| «Ya pagué» | 2 llamadas, 6 reels, consejo | 2, 6, consejo |
| tema (1.ª vez) | **2, 6** | **2, 6** |
| tema (2.ª vez) | **2, 6** | **2, 6** |
| `render(true)` (como el respaldo) | **2, 6** | **2, 6** |
| `dayCheck` con el día cambiado | **2, 6** | (no existe en v7.50) |
| ir a Deudas | 0, 0 | 0, 0 |
| volver a Hoy | 0, 0 | **2, 6** (justPaid pegado) |
| tema después de volver | 0, 0 | **2, 6** |

Salidas: `repro-head.json`, `repro-v750.json`. Sin errores de consola en ninguna.

En v7.50 pasaba lo mismo y peor: `justPaid` no bajaba nunca, así que Hoy rodaba en cada render hasta recargar. v7.51 lo achicó a «mientras te quedés en Hoy después de pagar». Por eso **regresion_v751 = false**. Lo único nuevo es un disparador más (`dayCheck`, R2-03), pero el defecto es el mismo.

## Arreglo (`parche.diff`)
Una línea en `render()`: `if(!rolled[tab]||justPaid||rollNext){` → `if(!rolled[tab]||rollNext){`, con su comentario `/* v7.51 · F5 · … */`. El texto a reemplazar aparecía una sola vez. Sin texto nuevo, sin I18N, sin `(?<`, sin datos del usuario.

Qué queda igual (medido):
- Pagar rueda Hoy una vez y deja el consejo (2 llamadas, 6 reels).
- Progreso rueda una vez después del pago (1 llamada, 2 reels) y no otra vez.
- Un segundo pago vuelve a rodar Hoy.
- El consejo sigue en pantalla con el tema, el respaldo y el cambio de día.
- «Me cayó plata extra» sigue usando `rollNext` y rueda igual.

Qué cambia: tocar el tema, que llegue el respaldo o que cambie el día **ya no vuelven a rodar** las horas de Hoy después de pagar. Es lo que dice el spec 6h. El CIERRE trató igual a EN-03-T1 («Vuelve lo que ya existía»), por eso marco `cambia_algo_visible=false`. Si Wilmer prefiere que esto también pase por él, es una animación de 0,9–1,8 s que deja de repetirse; no hay texto ni diseño nuevo.

### Borde que mide el parche (`borde.py`)
Si se toca el tema **en los primeros ~260 ms** después de confirmar el pago (antes del `render(true)` que programa `payConfirm`), con el parche el carrete arranca en el render del tema y el render de los 260 ms lo corta: el pago casi no se ve rodar (`borde-parche.out`: llamadas en 221 ms y nada después; reels 0). En HEAD el carrete arranca dos veces (`borde-head.out`: 205 ms y 432 ms). Hace falta tocar el tema en menos de 300 ms después de «Listo», con la hoja cerrándose. Lo dejo anotado. Si se quiere cerrar también ese borde: mover `for(const k in rolled)delete rolled[k];` de `payConfirm` adentro del `setTimeout`, justo antes de `transition(()=>render(true))`. No lo hice para que el parche siga de un token.

## Prueba (`prueba.py`)
ES y EN, reloj fijo, toques reales. Exige: el pago rueda Hoy; con el consejo en pantalla, tema ×2, `render(true)` y `dayCheck` dan 0 llamadas y 0 reels y el consejo sigue; Progreso rueda una vez; volver a Hoy trae la tarjeta; un segundo pago rueda y el tema después no.
- Con el parche: exit 0, sin errores (`prueba-parche.out`).
- HEAD sin parche: falla en `tema_1` → `{'rolls': 2, 'reels': 6, 'tip': True}` (`prueba-head.out`).
- v7.50: falla igual en `tema_1` (`prueba-v750.out`).

## Suite con el parche (`suite/`, leí cada valor)
- `invariantes.py`: i1–i8 true, i18n 784 = 784, undo ok, errors [] (exit 0).
- `pruebas/v751/en-03-t1.py`: pasa ES y EN. «tema» ahora da reels 0 (en HEAD 6, según el adversario 2); el resto igual: pago 6, Progreso 2 y 0 la segunda vez, vuelta con tarjeta y «Me cayó plata extra», recarga 6. errores [].
- `achtest.py`: reel_back_to_text true, reel_present 2, reveal_reels 3, errores y layout vacíos.
- `hoytest.py`: todo true, reel_aligned claro y oscuro true (fila 0), errores vacíos.
- `journey.py`: toggle_failures [], errors [] (el «reveal» con dígitos corridos es el carrete de la bienvenida a media vuelta, igual que siempre).
- `v727test.py`, `v725test.py`: todas las listas de errores vacías, sin `false`.
- `pruebas/v751/r2-03.py` (cambio de día): 1_mismo_dia_renders 0, fechas correctas, errores [].
- `pruebas/v751/en-01-t4.py` (tema no borra avisos): exit 0, errores [].

No subí el caché de `sw.js`: eso se hace al cerrar la versión.

## Archivos
Todo en `/tmp/claude-0/-home-user-Homecoming/a1578a43-80b8-53b9-834a-5835530c6961/scratchpad/v751/cr/F5/`: `repro.py`, `repro-head.json`, `repro-v750.json`, `prueba.py`, `prueba-*.out`, `borde.py`, `borde-*.out`, `parche.diff`, `correr.sh`, `suite/*.out`, `v750.html`, `head.html`. El cambio queda sin commit en el worktree `wf_9fce0d22-9d9-5` (HEAD separado en 67d7f8b).

## Skills
No usé ninguno. Esto es una verificación de un hallazgo con un parche de una línea, no una página, un gráfico ni un documento. `code-review` no aplicaba: el pedido era reproducir un hallazgo concreto, no revisar un diff.

## Cómo llegué aquí
- **Supuse** que «cada pantalla rueda una vez después de cada pago» (spec 6h y el comentario de EN-03-T1) es la regla aprobada, y que repetir el carrete al tocar el tema no es algo que Wilmer pidió.
- **Pesé más** lo medido en Chromium (llamadas a `slotRoll` y `.reel`) que la lectura del código, y comparé siempre contra v7.50 con el mismo script.
- **Dudas:** `cambia_algo_visible`. El parche quita una animación repetida que el spec no pide; lo traté como arreglo de un defecto, igual que el CIERRE trató EN-03-T1. Si Wilmer lo cuenta como cambio de conducta, pasa a su lista. También el borde de los 260 ms: es real pero casi imposible de tocar a mano.
- **Sesgo posible:** el adversario 2 ya lo había visto y dicho «no es regresión»; pude haberme anclado en eso. Lo compensé corriendo yo el mismo escenario contra v7.50.
