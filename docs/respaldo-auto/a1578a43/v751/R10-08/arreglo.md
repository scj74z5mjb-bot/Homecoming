# R10-08 · «reducir movimiento» y el desplazamiento suave de los accesos con data-scroll

**Estado: listo.** Parche en `parche.diff` (aplica sobre `claude/dreamy-faraday-wt46rh`, commit 6ed1d74).

## Qué pasaba
Al tocar un acceso con `data-scroll` («Gastos del año» desde el recibo de «Hasta que te paguen», la lista del mes, «Aguinaldo»), la app hacía `scrollIntoView({behavior:'smooth'})` siempre. La regla CSS de `prefers-reduced-motion` no toca el scroll de JS, así que con «reducir movimiento» seguía deslizándose.

## Reproducción
`pruebas/v751/r10-08.py` espía `Element.prototype.scrollIntoView`, carga el ejemplo, abre el recibo y toca la fila; también toca `payList` en Hoy. Sin el parche, con reducir movimiento: `behavior: 'smooth'` en `yearlyCard` y `payList` → falla. Con el parche: `'auto'` con reducir movimiento y `'smooth'` sin él (control) → pasa. Comprobado las dos veces (con la app de la rama y con el parche).

## Arreglo (una línea, sin cambio visible)
`app/index.html`, `case 'tab'` (línea 2010): `behavior: matchMedia('(prefers-reduced-motion:reduce)').matches ? 'auto' : 'smooth'`, con comentario `/* v7.51 · R10-08 · … */`. Misma forma que ya usan `transition()`, `slotRoll()` y el tarrito.
`app/sw.js`: caché a `homecoming-v7.51` (regla 3). Si otro arreglo de v7.51 ya lo sube, esa línea del parche choca y se descarta sin problema.

Sin texto nuevo, sin I18N, sin cambios de matemática.

## Pruebas corridas (todas con exit 0 y sin ningún `false` ni error de consola)
- `pruebas/v751/r10-08.py`: falla sin parche, pasa con parche.
- `v727test.py` (hojas «Hasta que te paguen»/«Debés en total», atrás con historial), `v734test.py` (Tu plata, recibo, orden cuando te pagan), `hoytest.py` (Hoy, recorrido), `invariantes.py` (i18n 779/779, invariantes), `mathcheck.py` (240 + 400 escenarios, 0 diferencias).

## Cómo llegué aquí
- El worktree venía en un commit viejo (f4146a1, «Add files via upload»), no en la rama meta; me pasé a `claude/dreamy-faraday-wt46rh` para que el parche aplique limpio. Supuse que eso era lo que se quería.
- La prueba no mide píxeles del scroll (en un `file://` con 60 ms de espera es frágil); mide qué `behavior` recibe `scrollIntoView`, que es exactamente lo que el hallazgo describe. Duda: no verifica que el usuario «no vea» movimiento, solo que la app pide el desplazamiento instantáneo.
- El caso `agui` solo se prueba si el acceso está a la vista con el ejemplo `base` (en setiembre no lo está); `yearlyCard` y `payList` sí se ejercitan.
- No toqué `wizErr` (línea 1613): ya no pasa `behavior`, así que respeta el valor por defecto del navegador.
- No usé `git stash` (pila compartida); comprobé «sin parche» con `git checkout <rama> -- app/…` sobre un commit WIP y después lo deshice.
