# R9-05 · la app ya no se reescribe en la caché en cada apertura

## Qué pasaba
`app/sw.js`, rama de navegación: con cada respuesta `ok` hacía `c.put('./index.html', copia)`. Con internet, cada apertura o recarga volvía a escribir los 5,3 MB en la caché aunque el servidor contestara 304 (nada cambió). Reproducido con Playwright: la copia guardada cambiaba de «vez» (cabecera contadora del servidor de prueba) en cada recarga, tanto con un servidor que siempre contesta 200 como con uno que contesta 304.

## Arreglo (mínimo, sin cambio visible)
- `app/sw.js`: nueva función `mismaCopia(h,res)` con comentario `/* v7.51 · R9-05 · … */`. Antes de `put`, compara la copia guardada con la respuesta nueva: mismo `ETag` = no se escribe; sin ETag, misma `Last-Modified` y mismo `Content-Length` = no se escribe; en cualquier otro caso (sin copia, sin cabeceras, o distintas) se guarda como antes. Cuando no se escribe, se cancela el cuerpo del clon para no retenerlo en memoria.
- La rama caché-primero (íconos, guía, stk) no se toca: solo escribe cuando no hay copia.
- No subí `CACHE` (`homecoming-v7.50`): lo sube quien arme la versión v7.51 (regla 3), para no chocar con los demás parches. El navegador igual detecta el `sw.js` nuevo byte a byte.

## Prueba nueva
`pruebas/v751/r9-05.py` (usa assert, reloj fijo, imprime JSON; `SOLO=200` o `SOLO=304`). Servidor local en puerto al azar 20000–59999 con ETag y contador `X-Vez`, dos modos (siempre 200 / 304 si coincide el ETag). Por modo:
1. instala y guarda la copia; 2. tres recargas con internet (el servidor recibe las 3 navegaciones) → la copia guardada tiene la misma «vez» y el mismo ETag; 3. control: el servidor cambia la app (versión 2, ETag nuevo) → la pantalla y la caché muestran la versión 2; 4. se apaga el servidor → sin internet abre la versión 2; 5. sin errores de consola.
- Sin el parche: falla en los dos modos (`vez` 4→15 y 3→14).
- Con el parche: pasa en los dos modos (`vez` 3→3, versión nueva guardada, sin internet abre).

## Pruebas existentes
- `syncfix.py` `SOLO=sw_art04_art05,sw_redireccion`: todos los valores `true`, `errores: []`.
- `synctest.py` solo revisa estáticamente que `sw.js` salte `/api/` (sigue igual).
- `mathcheck.py` y las demás no tocan `sw.js` (todas cargan la app por `file://`, sin service worker); la matemática no cambia.

## Dudas
- Netlify manda ETag para `index.html` (R9 lo confirma). Si algún día el servidor no manda ni ETag ni Last-Modified, el comportamiento vuelve a ser el de hoy (guardar siempre): no empeora nada.
- No probé en Safari real; el Cache API guarda cabeceras igual en Safari, pero conviene el chequeo de 2 minutos en iPhone.

## Cómo llegué aquí
Supuse que la señal correcta era el ETag porque el hallazgo y R9 lo confirman en Netlify; pesé más no romper la actualización (por eso el control con versión 2 y sin internet). Elegí un contador de cabecera como forma de «contar escrituras» porque desde la página no se puede espiar `c.put` del SW. Sesgo posible: buscar el arreglo más chico me llevó a no tocar la rama caché-primero ni el número de versión; lo dejo dicho para que lo decida quien arme v7.51.
