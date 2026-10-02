# R2-03 · Si el día cambia con la app abierta, Hoy no se actualiza — arreglado

## Reproducción
Reloj fijo 23:58 del 30 de setiembre (zona `America/Costa_Rica`), datos de ejemplo. Se pasa el reloj a las 0:05 del 1 de octubre y se dispara `visibilitychange`. Sin el parche, `.lead` sigue diciendo «Hoy es miércoles 30 de septiembre.» (confirmado con `pruebas/v751/r2-03.py` sobre el `index.html` de HEAD).

## Cambio (app/index.html, sin texto ni diseño nuevo)
- `lastDay` se declara junto a `tab` y `render` guarda `lastDay=localISO()` cada vez que dibuja una pestaña.
- En el boot: `dayCheck()` vuelve a dibujar con `render(true)` (deja el scroll donde estaba, no rueda carretes) solo si la app está visible y `localISO()!==lastDay`. Si hay bienvenida, Armá tu plan, una hoja, una pregunta o el recorrido abiertos, no toca nada y vuelve a probar en 30 s.
- `dayTimer()` programa un aviso 2 s después de la próxima medianoche (y se reprograma), para el caso de la app abierta cuando cambia el día.
- `dayCheck` va en `visibilitychange` y `pageshow`. El `visibilitychange` del respaldo queda igual.

Comentarios `/* v7.51 · R2-03 · … */` en los tres lugares. Sin lookbehind, sin I18N nuevo, sin cambio en la matemática.

## Prueba nueva: pruebas/v751/r2-03.py
1. Volver a la app al día siguiente: la fecha cambia (`visibilitychange` y `pageshow`); el mismo día no se vuelve a dibujar (0 renders).
2. Hoja «Ya pagué» abierta con ₡12345 escrito: la hoja sigue abierta y lo escrito sigue; al cerrarla, en menos de 40 s Hoy dice 1 de octubre.
3. App abierta a las 23:59:30: al pasar la medianoche, Hoy cambia sola.
4. En Armá tu plan con un nombre a medio escribir: no se toca.
Falla sin el parche (caso 1), pasa con él, sin errores de consola.

## Pruebas existentes corridas (valores leídos)
- hoytest.py: todo true, listas `errors_*` vacías.
- mathcheck.py: 240 escenarios, 0 mismatches; 400 nuevos, 0.
- journey.py: 27 claves, ningún false, `toggle_failures` y `errors` vacíos.
- invariantes.py: i1–i8 true, I18N es=en=779, errors [].
- v729test.py: 98 claves, ningún false, `errors_*` vacíos.

## Ojo
- No subí el caché en `app/sw.js` (regla 3) para que el parche no choque con los otros arreglos de v7.51; hay que subirlo a `homecoming-v7.51` al integrar.
- Si el día cambia con una hoja abierta y la persona la cierra, Hoy se pone al día hasta 30 s después, no al instante. Es el precio de no meter un `render` en `closeSheet` (que otras hojas devuelven a la anterior).
- iPhone real: PLAUSIBLE en el hallazgo; queda por confirmar en el teléfono que `visibilitychange` llega al volver a la PWA instalada.

## Cómo llegué aquí
Seguí el arreglo del hallazgo (lastDay + visibilitychange/pageshow) y sumé el temporizador de medianoche porque la tarea lo pide. Pesé más no perder lo escrito: por eso se espera y reintenta en vez de dibujar encima. Dudas: el reintento de 30 s es un número elegido a ojo. Dos tropiezos propios: primero declaré `lastDay` después del `render()` del arranque (error de zona muerta) y la prueba contaba un render de más porque `evaluate` invoca la función que devuelve la expresión; ambos corregidos. Sesgo posible: probé solo en Chromium con reloj falso.
