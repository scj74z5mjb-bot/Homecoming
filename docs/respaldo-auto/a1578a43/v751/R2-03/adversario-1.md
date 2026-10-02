# R2-03 · adversario 1 · APROBADO

Parche: `scratchpad/v751/R2-03/parche.diff` (3 ediciones en `app/index.html`, prueba nueva `pruebas/v751/r2-03.py`).
Base: `claude/dreamy-faraday-wt46rh` en 7e2ce8c (v7.50). Ojo: el worktree me lo dieron en f4146a1 (v7.16); lo reseteé a 7e2ce8c antes de aplicar. Ahí `git apply --check` y `git apply` pasan limpios.

## 1 · ¿Arregla lo del hallazgo?
Sí. Reproduje el caso original (R2.md, caso G) con la app SIN parche (`adv1/old.py`): reloj 23:58 del 30/9, `loadDemo('base')`, reloj a 00:05 del 1/10, `visibilitychange` + `pageshow`, y después 2 min de reloj:
- sin parche: «Hoy es miércoles 30 de septiembre.» en los tres momentos; `lastDay` no existe.
- con parche (`r2-03.py`): «Hoy es jueves 1 de octubre.» tras `visibilitychange`; «viernes 2 de octubre» tras `pageshow`; con hoja abierta la hoja sigue y «12345» sigue escrito, y al cerrarla Hoy se pone al día a los 30 s; medianoche con la app abierta cambia sola; en Armá tu plan no se toca y «Prueba medianoche» se queda. Sin cambio de día, 0 renders. Sin errores de consola. exit=0.

## 2 · ¿Rompe algo alrededor? (todo con el parche aplicado, CHROME 1194)
| prueba | resultado |
|---|---|
| invariantes.py | i1–i8 true; i6_leaks []; I18N es=779 en=779 ok; undo ok; errors [] |
| journey.py | toggle_failures []; errors [] |
| hoytest.py | errors_1/light/dark/ess/wiz []; exit 0 |
| onbtest.py | errors_es/en [] (el único `false` es `"onb": false` tras terminar la bienvenida, esperado) |
| v725test.py | errors_1..5 []; ningún `false` |
| v727test.py, v729test.py, v734test.py | errores []; ningún `false` |
| campostest.py | exit 0 (usa assert); los `false` son `okShared:false` y `malo:false` en los rechazos esperados |
| mathcheck.py | 240 escenarios, 0 mismatches; 400 nuevos, {} ; split_sum_bad 0 |
| synctest.py | exit 0 (assert); 0 `false`; sin errores |
Las de reloj fijo (v725/v727/v729/v734/campos) importan porque `dayTimer` arma un `setTimeout` hasta la medianoche: con `clock.install` ninguna se descuadró.

## 3 · Reglas
- `grep -c '(?<' app/*.html` → 0 en los cuatro.
- Regla 4: las tres cadenas reemplazadas aparecen una sola vez en HEAD (grep -c = 1, 1, 1).
- Regla 6: el parche no mete texto de usuario en HTML.
- Regla 7: el diff no toca el diccionario (hunks en 1256, 1278, 2098; I18N va de 383 a 1087); paridad 779/779.
- Regla 10: no toca el motor; mathcheck pasa.
- Sin texto visible nuevo ni diseño nuevo. Sin lookbehind.
- Caché `sw.js` sigue en v7.50: el parche no lo sube. Es lo correcto para un parche aislado; lo sube quien integre v7.51.

## 4 · Casos borde del propio arreglo (`adv1/adv.py`, `adv1/e2.py`, todos sin errores de consola)
- Noche + 320 px + scroll 600: medianoche por temporizador → 1 render, scroll sigue en 600, tema sigue oscuro, sin desborde horizontal.
- Sin deudas (onboarded, `S.debts=[]`): la fecha cambia, Hoy se dibuja.
- Bienvenida: 5 `visibilitychange` + medianoche + 2 min → 0 renders, sigue en bienvenida, `lastDay=''`. No saca de la bienvenida.
- Hoja abierta + 3 `visibilitychange` + 3 `pageshow`: 0 renders con la hoja; al cerrar, exactamente 1 render (las cadenas de 30 s repetidas no duplican el dibujo).
- Recorrido abierto (tourI=0): no se toca; al `endTour()`, se pone al día a los 30 s.
- Pregunta (`ask`) abierta: no se toca; al cerrarla, se pone al día.
- Recargar al otro día: `lastDay` queda con el primer render; `pageshow` y `visibilitychange` → 0 renders extra.
- Pestaña Progreso a medianoche: se redibuja sin error, sigue en `progress`.
- Reloj hacia atrás (1/10 → 29/9): también redibuja («martes 29 de septiembre»).
- Dos medianoches seguidas: el temporizador se vuelve a armar (1 de octubre, luego 2 de octubre).
- App oculta a medianoche: 0 renders; al volver visible, 1 render y fecha nueva.
- Pagar a las 23:59:50 y pasar la medianoche: el pago queda (5→6) y Hoy dice el día siguiente.
- Datos de ejemplo: todos los casos usan `loadDemo('base')`.
- Otro teléfono: `visibilitychange` ya llamaba `syncNow()`; el `dayCheck` se suma después; synctest pasa.

## Observaciones menores (no bloquean)
1. **Un campo dentro de `#view`:** Tu plata tiene `#agui` (aguinaldo) en la pestaña, no en hoja, y guarda en `change`. Si alguien está escribiendo ahí justo cuando pasa la medianoche con la app abierta, `render(true)` lo devuelve al valor guardado y le cierra el teclado (`e2.py`: escribí 5000, medianoche, volvió a 1450000 y perdió el foco). Es una ventana de un segundo al día y solo con el teclado abierto en ese campo; al cambiar de app el `change` ya lo guardó. Si se quiere cerrar también eso, bastaría con esperar cuando `document.activeElement` sea un input dentro de `#view`. Decisión del integrador; no es motivo de rechazo.
2. En la bienvenida cada `visibilitychange`/`pageshow` arranca una cadena de reintentos de 30 s que vive hasta terminar la bienvenida (lastDay=''). Sin efecto visible; mueren solas tras el primer render.

## Cómo llegué aquí
- Supuse que la base correcta es 7e2ce8c (la rama que nombra la tarea), no el f4146a1 del worktree; lo reseteé.
- Pesé más reproducir el caso original sin parche y buscar lugares donde `render(true)` pisara algo escrito (hojas, pregunta, recorrido, bienvenida, campos sueltos) que los textos, porque el parche no toca I18N.
- Dudas: en iPhone real Safari puede recargar la PWA al volver; eso ya lo cubre el primer render. No probé en iPhone.
- Sesgo posible: el campo `#agui` lo encontré buscando defectos y pude inflarlo; por eso lo dejo como observación con la ventana real que tiene.
