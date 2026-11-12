# F8 · «Ya pagué» con una versión nueva esperando: la página recarga antes del aviso del pago

Veredicto: **confirmado**. Regresión de v7.51 (la introdujo 2be34bb, R9-01). Gravedad: media.

## Qué dice el hallazgo
Con una versión nueva del service worker esperando (`swPend=true`), `payConfirm` → `closeSheet()` → `navSync()` → `swFresh()` programa
`location.reload()` con `setTimeout(…,0)`. El aviso «Pago registrado. N horas a casa.» y el carrete salen en el `setTimeout(…,260)` de
`payConfirm`, después. El pago queda guardado, pero la persona no ve la confirmación.

## Código (HEAD 67d7f8b)
- `app/index.html:1529` `swFresh()`: si no hay bienvenida, Armá tu plan, hoja, confirmación, recorrido ni campo con el cursor, `swPend=false; setTimeout(()=>location.reload(),0)`.
- `app/index.html:1519` `closeSheet()` termina en `navSync()`, y `navSync()` empieza con `swFresh()`.
- `app/index.html:1567` `payConfirm()`: `save(); closeSheet(); … setTimeout(()=>{transition(()=>render(true));toast(t('pay_toast',…));},260)`.
- `app/index.html:2149` `controllerchange` → `swPend=true; swFresh()` (con la hoja abierta queda pendiente).
- `app/sw.js`: `skipWaiting()` + `clients.claim()`, así que `controllerchange` sí llega con la app abierta.
- Lo introdujo **2be34bb** («Arreglo: al volver a la app llega la versión nueva sin perder lo abierto», R9-01). En 9666926 (v7.50) no hay
  `controllerchange`, `swPend` ni `location.reload` (grep sobre `git show 9666926:app/index.html`): la app nunca se recargaba sola.

## Escenario real (no es rebuscado)
La persona paga en la app del banco y vuelve a Homecoming para anotarlo. Al volver (`visibilitychange`), R9-01 pide `update()`. El
service worker nuevo baja la app (5,3 MB) mientras ella toca «Ya pagué» y escribe el monto. Toma la página con la hoja abierta: queda
`swPend=true`. Al confirmar, la página recarga. Pasa una vez por versión publicada, justo en la acción principal de la app.

## Reproducción (Chromium 1194, servidor local con ETag como Netlify, reloj fijo 2026-09-30 10:00)
Script: `cr/F8/repro.py` (basado en `pruebas/v751/r9-01.py`). Carga `loadDemo('base')`, toca `[data-action=pay]` en Hoy, escribe
50000, publica otra versión, simula volver a la app, espera 6 s (queda `swPend=true` con la hoja abierta y el cursor en `pTotal`) y toca
«Confirmar». Un `MutationObserver` instalado antes del script de la app anota en `sessionStorage` cada vez que se enciende el aviso y
cada `pagehide`.

| versión | recargó | avisos antes de recargar | después de recargar | pagos |
|---|---|---|---|---|
| v7.50 (9666926) | no | «Pago registrado. 4 horas a casa.», «Logro nuevo: Dos meses al día» | — | 5 → 6 |
| v7.51 HEAD, 4 corridas | sí (título «Homecoming V2») | **ninguno** | «Logro nuevo: Dos meses al día» (sale en el primer render) | 5 → 6 |
| v7.51 + parche | sí | «Pago registrado. 4 horas a casa.», «Logro nuevo…» | ninguno (no se repite) | 5 → 6 |

En `prueba.py` (misma idea, otro orden de espera) HEAD sí alcanza a encender el aviso, pero la página se va **~550 ms** después
(5 corridas: 559, 601, 541, 524, 555 ms). Es que `location.reload()` se pide a los 0 ms, pero la página vieja sigue viva hasta que llega
la nueva. En el iPhone, con la app de 5,3 MB por la red (el SW navega primero a la red, con copia a los 3 s), el aviso puede verse entre 0 y
unos 3 s y se corta. En v7.50 dura 2,6 s y no hay recarga. En los dos casos, la recarga deja a la persona en Hoy (la pestaña no se guarda)
y el carrete del pago se corta o no sale.

Conclusión: el hallazgo es cierto. Un matiz: «antes de que aparezca» depende de cuánto tarda la recarga. Lo seguro es que la confirmación
no se ve completa: a veces no sale, a veces dura medio segundo.

Lo mismo pasa con otros cierres que avisan enseguida (el aviso sí se enciende, pero la página se va a los ~750 ms):
`fund-save` («Ahorro actualizado…»), deshacer el pago, restaurar respaldo, datos de ejemplo, unirse al respaldo.
Lo comprobé con `fund-save` (c3 de la prueba). «Sacar el respaldo» no se corta: la hoja de Ajustes sigue abierta durante el `await`.
No se pierde ningún dato: en todos esos caminos `save()` va antes de `closeSheet()`/`answer()`, o en el `.then` (microtarea) antes del
`setTimeout`.

## Arreglo (en el worktree, `cr/F8/parche.diff`)
La lógica de R9-01 no cambia: recarga cuando no hay nada abierto y, si hay algo, espera a que se cierre. Solo cambia el momento:
- `swBusy()`: las mismas condiciones de antes, en una función.
- `swFresh()`: si no hay nada abierto, programa `swGo` a los 700 ms (más que los 260 ms de `payConfirm`) en vez de recargar a los 0 ms.
- `swGo()`: si mientras tanto se abrió algo, vuelve a quedar `swPend=true` (lo retoma el próximo `navSync`). Si el aviso de abajo está
  encendido, revisa cada 300 ms. Si no, recarga.
- Con `swPend=false` (siempre, salvo después de un `controllerchange`), `swFresh` sale en la primera condición, igual que antes.
  Ninguna otra prueba ve el cambio.
- Spec (regla 1): la línea de R9-01 en la nota de v7.51 dice «y después de que se va el aviso de abajo (F8…)».
- No hay texto nuevo, `(?<` ni texto del usuario. Las ediciones son exactas (el texto reemplazado aparecía una sola vez).

### ¿Cambia algo visible?
Arreglado, se ve lo de v7.50, que es lo aprobado: el aviso del pago 2,6 s y el carrete. Después llega la recarga de R9-01, unos 2,9 s
después de confirmar en vez de enseguida. Esa recarga ya espera la decisión de Wilmer (CIERRE.md, punto 3; spec «Se nota»). Marco
`cambia_algo_visible=false`, pero el momento de la recarga conviene decidirlo junto con R9-01. Otras opciones, por si Wilmer prefiere:
(a) no recargar nunca con la app a la vista: aplicar la versión al volver del fondo con nada abierto, o en la próxima apertura (cambia R9-01);
(b) dejar R9-01 como está y aceptar que el aviso se corte una vez por versión.

### Lo que el parche no cubre (cuento todo)
- Si el pago gana un sticker, `achDrop` (la caída del sticker en el álbum, en memoria) se pierde con la recarga, a menos que la persona
  entre a Progreso en esos ~3 s. En HEAD se conservaba de rebote: la recarga pasaba antes de `checkAchievements`, que corría después.
  El sticker sí queda ganado y «Logro nuevo» sí sale. Pasa lo mismo hoy si iOS cierra la app en el fondo. No lo metí para no
  complicar el parche (`jarPending`, la animación del tarrito, necesitaría una bandera nueva).
- Cambiar de pestaña con `swPend=true` también recarga (render → navSync). Ahora lo hace a los ~700 ms y no a los 0 ms, y la
  persona cae en Hoy. Es comportamiento de R9-01, no de F8.
- Desde v7.50: cuando el pago gana un logro, «Logro nuevo…» reemplaza «Pago registrado…» a los ~80 ms (es el mismo aviso). No es F8.

## Pruebas
`cr/F8/prueba.py` (assert, reloj fijo, servidor con ETag, `APP=` carpeta app; `SOLO=c2` corre uno):
- c1, control sin versión nueva: el aviso sale y no recarga. Pasa con HEAD y con el parche.
- c2, «Ya pagué» con una versión esperando: el aviso del pago se ve ≥ 2 s antes de recargar, la versión llega, el pago se guarda una vez
  y «Logro nuevo» no se repite después. **HEAD falla** (574 ms). Con el parche: 2868 ms.
- c3, «Agregar al ahorro» con una versión esperando: lo mismo. **HEAD falla** (756 ms). Con el parche: 2821 ms.
- c4, R9-01 sigue igual: con Ajustes abierto no recarga y al guardar sí, sin perder el nombre. Pasa con HEAD y con el parche.

Con el parche:
- `invariantes.py`: todo `true`, i18n 784/784, `errors: []`, exit 0.
- `journey.py`: sin `false`, `errors: []`, exit 0.
- `syncfix.py`: sin `false`; `sw_art04_art05` y `sw_redireccion` en `true`; `errores: []`; exit 0.
- `v751test.py`: 38 de 38 `ok`, exit 0, ninguna lista de errores con contenido. R9-01 pasa entero con el parche: c1 llega la versión con
  una sola navegación; c2 con hoja no recarga y al cerrar sí, con el nombre; c3 con Armá tu plan no recarga y al salir sí; c4 la primera
  instalación no recarga. R9-02 y R9-05 también `ok`.

## Nota de higiene
Un `&` mal puesto en mi primera corrida (el `cd` quedó en el primer trabajo de fondo) dejó un archivo `/journey.out` en la raíz, con
solo el error «can't open file …/wf_9fce0d22-9d9-8/journey.py». La herramienta no me dejó borrarlo; se puede borrar sin problema.
`/inv.out` en la raíz no es mío (nombra otro worktree, wf_781f4aea-675-42).
